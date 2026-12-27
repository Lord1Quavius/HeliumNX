def sub(f,a,b): s=open(f).read(); assert s.count(a)==1,(f,a,s.count(a)); open(f,'w').write(s.replace(a,b))
P='source/platform/nx/platform_nx.cpp'
D='static void diagMemory(const char* what, bool always) { static u64 at = 0, looked = 0; static size_t last = 0, first = 0, high = 0; const u64 now = armTicksToNs(armGetSystemTick()) / 1000000; if (!always && now < looked + 500) return; looked = now; const size_t heap = size_t(mallinfo().uordblks); if (!first) first = heap; if (heap > high) high = heap; const size_t moved = heap > last ? heap - last : last - heap; if (!always && moved < (2u << 20) && now < at + 10000) return; u64 total = 0, used = 0; svcGetInfo(&total, InfoType_TotalMemorySize, CUR_PROCESS_HANDLE, 0); svcGetInfo(&used, InfoType_UsedMemorySize, CUR_PROCESS_HANDLE, 0); LOG("diag: %s: heap %zu KB, at start %zu KB, highest %zu KB, process %llu of %llu MB", what, heap >> 10, first >> 10, high >> 10, static_cast<unsigned long long>(used >> 20), static_cast<unsigned long long>(total >> 20)); ltnx::log::keep(); at = now, last = heap; }\n'
sub(P,'#include <cstdio>\n','#include <cstdio>\n#include <malloc.h>\n')
sub(P,'#include "hbl_data.inc"\n','#include "hbl_data.inc"\n'+D)
sub(P,'bool waitInput(Input& out, int timeoutMs) override {','void diag(const char* what) override { diagMemory(what, true); } bool waitInput(Input& out, int timeoutMs) override {')
sub(P,'gfx_->setTv(appletGetOperationMode() == AppletOperationMode_Console);','gfx_->setTv(appletGetOperationMode() == AppletOperationMode_Console); diagMemory("running", false);')
sub(P,'bool runApp(AppletApplication& a, u64 id, std::string& error) {','bool runApp(AppletApplication& a, u64 id, std::string& error) { diagMemory("before a game starts", true); if (home_) sounds_.close(); LOG("diag: sound %s", home_ ? "closed for the game" : "left open"); ltnx::log::keep();')
sub(P,'void openSounds() override { sounds_.open(romfsPath(kSoundFile)); }','void openSounds() override { wantSounds_ = true; sounds_.open(romfsPath(kSoundFile)); }')
sub(P,'sounds_.tick(nowMs(),','if (home_ && wantSounds_ && !appOpen_) sounds_.open(romfsPath(kSoundFile)); sounds_.tick(nowMs(),')
sub(P,'SoundPlayer sounds_;','SoundPlayer sounds_; bool wantSounds_ = false;')
sub('source/platform/nx/sound_nx.cpp','if (thread_.joinable()) thread_.join();\n}','if (thread_.joinable()) thread_.join();\nquit_ = false;\n}')
sub('source/platform/platform.hpp','virtual void openSounds() {}','virtual void openSounds() {} virtual void diag(const char*) {}')
sub('source/app.cpp','p_.setFrameTap(settings_.frameTap);','p_.setFrameTap(settings_.frameTap); if (static int shown = -1; shown != int(screen_)) { shown = int(screen_); p_.diag(("screen " + std::to_string(shown)).c_str()); }')
M='source/main.cpp'
sub(M,'#include <ctime>\n','#include <cstdlib>\n#include <ctime>\n#include <exception>\n#include <new>\n')
sub(M,'log::open();\n','log::open();\nLOG("diag: test build, log::write is at %p", reinterpret_cast<void*>(&log::write));\nstd::set_new_handler([] { std::set_new_handler(nullptr); LOG("diag: OUT OF MEMORY"); log::keep(); });\nstd::set_terminate([] { LOG("diag: terminate was called"); log::keep(); std::abort(); });\n')
sub(M,'LOG("%s", end ==','LOG("diag: leaving main"); LOG("%s", end ==')
G='source/core/steamgrid.cpp'
sub(G,'const bool whole = !p.empty();','LOG("diag: full picture %d x %d", p.w, p.h); const bool whole = !p.empty();')
sub(G,'std::string base = kNames[int(job.picture.kind)];','std::string base = kNames[int(job.picture.kind)]; LOG("diag: downloaded: HTTP %d, %zu KB", int(r.status), data.size() >> 10);')
sub('source/screens/look_screen.cpp','const_cast<unsigned char*>(t.data.data()), int(t.data.size()));','const_cast<unsigned char*>(t.data.data()), int(t.data.size())); if (!image && !t.data.empty()) LOG("diag: preview of %zu KB not shown", t.data.size() >> 10);')
sub('source/gfx/icon_cache.cpp','e.icon.failed = !e.icon.image;','e.icon.failed = !e.icon.image; if (e.icon.failed) LOG("diag: no room for a %d x %d picture", d.pixels.w, d.pixels.h);')
sub('source/platform/platform.hpp','virtual std::string userName() = 0;','virtual std::string userName() = 0; virtual std::vector<uint8_t> userPicture() { return {}; }')
sub(P,'std::string userName() override {','std::vector<uint8_t> userPicture() override { std::vector<uint8_t> out; AccountUid uid {}; AccountProfile profile; if (!currentUser(uid) || R_FAILED(accountGetProfile(&profile, uid))) return out; u32 size = 0, got = 0; if (R_SUCCEEDED(accountProfileGetImageSize(&profile, &size)) && size && size < (1u << 20)) { out.resize(size); if (R_FAILED(accountProfileLoadImage(&profile, out.data(), size, &got)) || got > size) got = 0; out.resize(got); } accountProfileClose(&profile); LOG("diag: user picture: %u bytes", got); return out; } std::string userName() override {')
H='source/screens/home_screen.hpp'
sub(H,'user_ = std::move(name), applet_ = applet; }','user_ = std::move(name), applet_ = applet; picture_ = std::make_shared<const std::vector<uint8_t>>(p_.userPicture()); icons_.forget("userpic"); }')
sub(H,'std::string user_, running_, status_;','std::string user_, running_, status_; std::shared_ptr<const std::vector<uint8_t>> picture_;')
sub('source/screens/home_screen.cpp','ui::drawSymbol(vg, Symbol::User, x + 22, 50, 28, theme::ink(), 2);','ui::drawSymbol(vg, Symbol::User, x + 22, 50, 28, theme::ink(), 2); if (picture_ && !picture_->empty()) if (const Icon pic = icons_.get("userpic", IconSource {"", 0, 0, picture_}, 88); pic.image) ui::fillImage(vg, pic.image, x, 28, 44, 44, 22);')
