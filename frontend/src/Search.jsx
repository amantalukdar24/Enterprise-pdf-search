import { useState,useRef } from "react";

export default function Search() {
  const [query, setQuery] = useState("");
  const [results, setResults] = useState([]);
  const inputRef=useRef(null);
  const search = async () => {
    const res = await fetch(
      `http://localhost:8000/search?q=${query}`
    );
    const data = await res.json();
    setResults(data.results);
  };

  return (
    <div className="flex flex-col items-center gap-5 mt-5">
      <input
        ref={inputRef}
        className="border p-2 text-[1.2rem] font-mono w-[25vw] h-[7vh] text-white rounded-xl bg-gray-600"
        value={query}
    
        onChange={(e) => setQuery(e.target.value)}
      />
  
      <button
        className="ml-2 border px-3 py-2 w-[10vw] h-[5vh] bg-blue-500 text-white rounded-2xl"
        onClick={search}
      >
        Search
      </button>

      <div className="mt-4 border-2 rounded-2xl p-4">
        <h1 className="font-mono text-[2rem] font-black underline text-center">Result</h1>
        {results.map((r, i) => (
          <p key={i} className="mb-2 text-[1.2rem] text-orange-500 font-[Arial]">
            {r}
          </p>
        ))}
      </div>
    </div>
  );
}
