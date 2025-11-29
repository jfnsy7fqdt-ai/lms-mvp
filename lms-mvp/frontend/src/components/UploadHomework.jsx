import React, { useState } from 'react';
import axios from 'axios';

const UploadHomework = ({ courseId }) => {
  const [file, setFile] = useState(null);

  const handleFileChange = (e) => {
    // Проверка размера файла (до 100 МБ)
    if (e.target.files[0].size > 100 * 1024 * 1024) {
      alert("Файл слишком большой! Максимум 100 Мб.");
      return;
    }
    setFile(e.target.files[0]);
  };

  const handleSubmit = async () => {
    const formData = new FormData();
    formData.append("file", file);

    try {
      await axios.post(`http://localhost:8000/upload/file/${courseId}`, formData);
      alert("Домашнее задание загружено!");
    } catch (error) {
      console.error("Ошибка загрузки", error);
    }
  };

  return (
    <div className="upload-box">
      <h3>Загрузить решение</h3>
      <input type="file" onChange={handleFileChange} />
      <button onClick={handleSubmit}>Отправить</button>
    </div>
  );
};

export default UploadHomework;