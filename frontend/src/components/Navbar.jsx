import { FaDatabase } from "react-icons/fa";

function Navbar() {
    return (
        <nav className="bg-blue-700 text-white shadow-lg">
            <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">

                <div className="flex items-center gap-3">

                    <FaDatabase size={28} />

                    <div>

                        <h1 className="text-2xl font-bold">
                            SQL Generation Assistant
                        </h1>

                        <p className="text-sm text-blue-200">
                            Natural Language → SQL using Gemini + FastAPI
                        </p>

                    </div>

                </div>

            </div>
        </nav>
    );
}

export default Navbar;