import { FaCopy, FaCode } from "react-icons/fa";
import { Prism as SyntaxHighlighter } from "react-syntax-highlighter";
import { oneDark } from "react-syntax-highlighter/dist/esm/styles/prism";
import toast from "react-hot-toast";

function SQLCard({ sql }) {

    const copySQL = () => {

        navigator.clipboard.writeText(sql);

        toast.success("SQL copied successfully!");

    };

    if (!sql) return null;

    return (

        <div className="bg-slate-900 rounded-2xl shadow-xl border border-slate-700 mt-8">

            <div className="flex justify-between items-center p-6 border-b border-slate-700">

                <div className="flex items-center gap-3">

                    <FaCode className="text-cyan-400 text-xl"/>

                    <h2 className="text-xl font-bold text-white">

                        Generated SQL

                    </h2>

                </div>

                <button

                    onClick={copySQL}

                    className="flex items-center gap-2 bg-blue-600 hover:bg-blue-700 px-4 py-2 rounded-lg text-white transition"

                >

                    <FaCopy />

                    Copy

                </button>

            </div>

            <SyntaxHighlighter

                language="sql"

                style={oneDark}

                customStyle={{
                    margin:0,
                    borderBottomLeftRadius:"16px",
                    borderBottomRightRadius:"16px",
                    padding:"25px",
                    fontSize:"15px"
                }}

            >

                {sql}

            </SyntaxHighlighter>

        </div>

    );

}

export default SQLCard;
