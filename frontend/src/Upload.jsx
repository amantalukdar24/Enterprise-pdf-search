import { useRef } from "react";

export default function Upload() {
  const upload = async (e) => {
    const file = e.target.files[0];
    const form = new FormData();
    form.append("file", file);

    await fetch("http://localhost:8000/upload", {
      method: "POST",
      body: form
    });

    alert("PDF uploaded & indexed");
  };
  const inRef=useRef(null);
  return (
  <div className="flex flex-row justify-center items-center">
      <input
      ref={inRef}
      type="file"
      className="hidden"
      onChange={upload}
    />
    <div className="flex justify-center items-center w-[25vw] h-[15vh] rounded-2xl border-4 border-dashed border-green-300 ">
     <button onClick={()=>{inRef.current.click()}} className="w-[10vw] h-[5vh] cursor-grabbing bg-red-400 text-white text-[1.3rem] rounded-2xl">
        Upload Pdf
     </button>
    </div>
  </div>
  );
}
