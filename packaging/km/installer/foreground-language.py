"""Keep the native Inno Setup 7.1.1 language dialog above ordinary windows."""

import ctypes
import sys
from ctypes import wintypes
from pathlib import Path


kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)


def short_string(value):
    return bytes([len(value)]) + value


def patch_form(form):
    header = b"TPF0" + short_string(b"TSelectLanguageForm") + short_string(b"SelectLanguageForm")
    assert form.startswith(header), "Unexpected Inno Setup language dialog resource"
    assert b"FormStyle" not in form, "The language dialog already sets FormStyle"
    # Delphi streams enum values as a vaIdent tag (7) and a short string.
    style = short_string(b"FormStyle") + b"\x07" + short_string(b"fsStayOnTop")
    return header + style + form[len(header):]


def winapi(name, result, *arguments):
    function = getattr(kernel32, name)
    function.restype = result
    function.argtypes = arguments
    return function


def checked(result):
    if not result:
        raise ctypes.WinError(ctypes.get_last_error())
    return result


def read_form(path, resource_type, resource_name):
    load = winapi("LoadLibraryExW", wintypes.HMODULE, wintypes.LPCWSTR, wintypes.HANDLE, wintypes.DWORD)
    unload = winapi("FreeLibrary", wintypes.BOOL, wintypes.HMODULE)
    find = winapi("FindResourceExW", wintypes.HRSRC, wintypes.HMODULE, ctypes.c_void_p, wintypes.LPCWSTR, wintypes.WORD)
    size = winapi("SizeofResource", wintypes.DWORD, wintypes.HMODULE, wintypes.HRSRC)
    read = winapi("LoadResource", wintypes.HGLOBAL, wintypes.HMODULE, wintypes.HRSRC)
    lock = winapi("LockResource", ctypes.c_void_p, wintypes.HGLOBAL)
    callback = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HMODULE, ctypes.c_void_p, wintypes.LPCWSTR, wintypes.WORD, wintypes.LPARAM)
    enumerate_languages = winapi(
        "EnumResourceLanguagesW", wintypes.BOOL, wintypes.HMODULE, ctypes.c_void_p, wintypes.LPCWSTR, callback, wintypes.LPARAM
    )
    languages = []

    @callback
    def add_language(_module, _type, _name, language, _parameter):
        languages.append(language)
        return True

    module = checked(load(str(path), None, 2))  # LOAD_LIBRARY_AS_DATAFILE
    try:
        checked(enumerate_languages(module, resource_type, resource_name, add_language, 0))
        assert len(languages) == 1, "Expected one native language dialog resource"
        language = languages[0]
        resource = checked(find(module, resource_type, resource_name, language))
        form = ctypes.string_at(checked(lock(checked(read(module, resource)))), checked(size(module, resource)))
        return language, form
    finally:
        checked(unload(module))


def main():
    path = Path(sys.argv[1]).resolve(strict=True)
    resource_type = 10  # RT_RCDATA
    resource_name = "TSELECTLANGUAGEFORM"
    language, original = read_form(path, resource_type, resource_name)
    form = patch_form(original)

    begin = winapi("BeginUpdateResourceW", wintypes.HANDLE, wintypes.LPCWSTR, wintypes.BOOL)
    update = winapi(
        "UpdateResourceW", wintypes.BOOL, wintypes.HANDLE, ctypes.c_void_p, wintypes.LPCWSTR, wintypes.WORD, ctypes.c_void_p, wintypes.DWORD
    )
    end = winapi("EndUpdateResourceW", wintypes.BOOL, wintypes.HANDLE, wintypes.BOOL)
    handle = checked(begin(str(path), False))
    try:
        checked(update(handle, resource_type, resource_name, language, ctypes.create_string_buffer(form), len(form)))
    except OSError:
        end(handle, True)
        raise
    checked(end(handle, False))
    assert read_form(path, resource_type, resource_name) == (language, form)
    print("Patched only the native Inno Setup language dialog to stay on top.")


if __name__ == "__main__":
    main()
