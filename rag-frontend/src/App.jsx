
import FileUpload from "./components/FileUpload";
import ChatWindow from "./components/ChatWindow";
import "./App.css";

function App() {

  return (
    <div className="app">

      <header>
        <h1>Document AI Assistant</h1>
        <p>Upload documents and ask questions using AI</p>
      </header>

      <FileUpload />

      <ChatWindow />

    </div>
  );
}

export default App;
