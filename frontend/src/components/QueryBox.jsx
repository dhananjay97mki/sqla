import { FaPaperPlane } from "react-icons/fa";

function QueryBox({
    query,
    setQuery,
    loading,
    generateSQL
}) {

    return (

        <div className="bg-slate-900 rounded-2xl shadow-xl border border-slate-700 p-8">

            <h2 className="text-2xl font-bold text-white mb-6">

                📝 Ask in Natural Language

            </h2>

            <textarea

                rows={5}

                value={query}

                onChange={(e) => setQuery(e.target.value)}

                placeholder="Example: Show all customers from Nagpur"

                className="w-full rounded-xl bg-slate-800 border border-slate-700 text-white p-5 resize-none outline-none focus:ring-2 focus:ring-blue-500"

            />

            <button

                onClick={generateSQL}

                disabled={loading}

                className="mt-6 w-full bg-gradient-to-r from-blue-600 to-cyan-500 hover:from-blue-700 hover:to-cyan-600 transition text-white font-semibold py-4 rounded-xl flex justify-center items-center gap-3"

            >

                {

                    loading

                        ?

                        <>

                            <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white"></div>

                            Generating SQL...

                        </>

                        :

                        <>

                            <FaPaperPlane />

                            Generate SQL

                        </>

                }

            </button>

        </div>

    );

}

export default QueryBox;