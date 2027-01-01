# valentinenzeakor/fly2-4B

## Resumen

fly2-4B es un modelo de generación 3D a partir de imágenes (image-to-3D) desarrollado por el usuario valentinenzeakor y publicado en Hugging Face con acceso restringido (gated). Pertenece a la familia TRELLIS 2, una librería y arquitectura orientada a la síntesis de mallas o representaciones 3D a partir de una o varias imágenes de entrada, según indican los tags `trellis2` e `image-to-3d` del repositorio.

El modelo tiene aproximadamente 4.000 millones de parámetros, según sugiere el sufijo "4B" del nombre, y su repositorio ocupa 16,2 GB, un tamaño coherente con pesos en precisión alta (fp16/bf16) o múltiples variantes de pesos. Está etiquetado únicamente para inglés (`en`), se distribuye bajo licencia MIT y referencia el artículo arXiv 2512.14692.

Su relevancia radica en ser un modelo abierto (aunque con acceso restringido) para reconstrucción y generación 3D desde imagen, una tarea con aplicaciones en diseño, videojuegos, impresión 3D y visión por computador. No obstante, el repositorio no registra descargas ni "likes" en el momento de la consulta y la ficha no dispone de model card detallada, por lo que muchos datos técnicos quedan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (familia TRELLIS 2, orientada a image-to-3D) |
| Parámetros totales | ~4.000 millones (inferido del nombre "4B") |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 16,2 GB; probablemente safetensors u otro formato de la librería trellis2) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo pertenece a la librería `trellis2`, asociada a la generación de activos 3D desde imagen. El artículo de referencia es arXiv 2512.14692; no se proporcionan detalles en la información disponible sobre el tipo exacto de arquitectura (transformer, difusión, modelo de campos o representaciones latentes 3D), el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF/DPO.

Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa, atención lineal u otras. El tamaño de ~4.000 millones de parámetros y el repositorio de 16,2 GB sugieren un modelo de tamaño medio-grande para tareas visoespaciales, pero estos extremos no están confirmados en la información disponible.

## Capacidades

- Generación y reconstrucción 3D a partir de imágenes (pipeline `image-to-3d`).
- Integración con la librería `trellis2` para inferencia y postprocesado de activos 3D.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el tag de idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponibles o no documentadas; la tarea principal es image-to-3D.

## Casos de uso

- Reconstrucción 3D de productos para comercio electrónico: a partir de fotos de un objeto, generar una malla 3D navegable para visores web o configuradores.
- Prototipado rápido en diseño industrial: convertir bocetos o renders 2D en mallas 3D preliminares para iterar antes de modelado CAD.
- Preparación de activos para videojuegos y experiencias XR: generar modelos 3D base a partir de concept art o capturas de referencia, que luego se retocan en el pipeline artístico.
- Impresión 3D bajo demanda: obtener una representación 3D inicial desde una imagen del objeto deseado, sujeta a validación de malla antes de fabricar.
- Visión por computador e investigación en reconstrucción 3D: usar el modelo como baseline o componente en experimentos de single-image 3D reconstruction.
- Catalogación patrimonial o inmobiliaria: generar representaciones 3D aproximadas de objetos o espacios a partir de fotografías, con fines de visualización.
- E-commerce y realidad aumentada: crear modelos 3D ligeros para previsualización de productos en AR desde imágenes existentes del catálogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~4.000 millones de parámetros, en fp16 se situaría en torno a 8-10 GB solo para pesos, más memoria para el pipeline de generación 3D (estimación orientativa, no confirmada).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar GPUs con 16 GB o más (RTX 4090, A100, H100), pero no está documentado.
- ¿Cabe en GPU de consumo?: probablemente en GPUs de gama alta (RTX 3090/4090) en cuantización reducida, aunque no hay datos confirmados.
- Opciones de despliegue: librería `trellis2` (según el tag de la librería); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fly2-4B | image-to-3D | ~4B (inferido) | no disponible | MIT | Gated en HF |
| TRELLIS (versión 1) | image-to-3D | no disponible | no disponible | no disponible | Público en HF/GitHub |
| TripoSR | image-to-3D | no disponible | no disponible | MIT (según repo público) | Público |
| Shap-E (OpenAI) | text/image-to-3D | no disponible | no disponible | MIT | Público |

Nota: los datos de comparación son orientativos según conocimiento general y no están confirmados en la información de la búsqueda; solo los datos de fly2-4B proceden del repositorio.

## Limitaciones y advertencias

- Repositorio con acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Sin métricas publicadas de benchmarks ni model card detallada, lo que dificulta evaluar la calidad real del modelo.
- Idioma limitado al inglés según el tag de idioma.
- Riesgo de alucinación y artefactos geométricos: en modelos image-to-3D es habitual que la malla generada presente geometría incompleta, texturas inconsistentes o escalas incorrectas; se recomienda validación humana.
- Sesgos conocidos: no disponibles.
- Licencia MIT: permite uso comercial con atribución y conservación del aviso de copyright, aunque conviene verificar las condiciones adicionales del acceso gated.
- Cero descargas y cero "likes" en el momento de la consulta: modelo sin adopción pública demostrada, lo que aumenta el riesgo de mantenimiento o soporte limitado.
- Requisitos exactos de hardware y formatos de pesos no documentados; es necesario consultar el repositorio tras aceptar las condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/valentinenzeakor/fly2-4B
- Artículo de referencia: https://arxiv.org/abs/2512.14692
