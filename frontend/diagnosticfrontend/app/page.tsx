import Topbar from "./components/topbar";
import CoverHome from "./components/coverhome";
import Sidebar from "./components/sidebar";


export default function Home() {
  return (
    <main className="relative min-h-screen">
      <Topbar />
      <Sidebar />
      <CoverHome />
    </main>
  );
}
