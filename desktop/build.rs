// Embeds the Xinema icon into Xinema.exe (Windows only; a no-op elsewhere).
fn main() {
    #[cfg(target_os = "windows")]
    {
        let mut res = winres::WindowsResource::new();
        res.set_icon("icon.ico");
        res.compile().expect("failed to embed the Windows icon");
    }
}
