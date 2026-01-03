import Upload from "./Upload";
import Search from "./Search";

export default function App() {
  return (
    <div className="p-6 ] flex flex-col justify-between gap-10 items-center">
      <h1 className="text-[2.5rem] font-bold text-[orangered] mb-4">
        Enterprise PDF Search
      </h1>
      <Upload />
      <Search />
    </div>
  );
}
