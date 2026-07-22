import { FaRobot } from "react-icons/fa";

function ExplanationCard({ explanation }) {

    if (!explanation) return null;

    return (

        <div className="bg-slate-900 rounded-2xl shadow-xl border border-slate-700 mt-8">

            <div className="border-b border-slate-700 p-6 flex items-center gap-3">

                <FaRobot className="text-cyan-400 text-xl"/>

                <h2 className="text-xl font-bold text-white">

                    AI Explanation

                </h2>

            </div>

            <div className="p-6">

                <p className="text-slate-300 text-lg leading-8">

                    {explanation}

                </p>

            </div>

        </div>

    );

}

export default ExplanationCard;