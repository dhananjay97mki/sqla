import { useState } from "react";

import Navbar from "./components/Navbar";
import QueryBox from "./components/QueryBox";
import SQLCard from "./components/SQLCard";
import ExplanationCard from "./components/ExplanationCard";

import api from "./services/api";

function App() {

    const [query, setQuery] = useState("");

    const [loading, setLoading] = useState(false);

    const [response, setResponse] = useState(null);

    const [error, setError] = useState("");

    const generateSQL = async () => {

        if (!query.trim()) return;

        try {

            setLoading(true);

            setError("");

            const res = await api.post("/query", {
                query
            });

            setResponse(res.data);

        }

        catch (err) {

            setError(
                err.response?.data?.detail ||
                "Something went wrong."
            );

        }

        finally {

            setLoading(false);

        }

    };

    return (

        <div className="min-h-screen bg-slate-950">

            <Navbar />

            <div className="max-w-7xl mx-auto px-6 py-10 space-y-8">

                {/* Query Box */}

                <QueryBox

                    query={query}

                    setQuery={setQuery}

                    loading={loading}

                    generateSQL={generateSQL}

                />

                {/* Error */}

                {error && (

                    <div className="bg-red-500/20 border border-red-500 rounded-xl p-4 text-red-300">

                        {error}

                    </div>

                )}

                {/* Generated SQL */}

                {response && (

                    <SQLCard

                        sql={response.generated_sql}

                    />

                )}

                {/* AI Explanation */}

                {response && (

                    <ExplanationCard

                        explanation={response.explanation}

                    />

                )}

            </div>

        </div>

    );

}

export default App;