# strangelab/pix2text-mfr-1.5-onnx-cache

## Resumen

Pix2Text MFR 1.5 ONNX Cache es una exportación optimizada del modelo de reconocimiento de fórmulas matemáticas (MFR, *math formula recognition*) de Pix2Text 1.5, desarrollada por el usuario strangelab sobre el checkpoint original de breezedeus. Su propósito es convertir imágenes de fórmulas matemáticas impresas en su representación LaTeX, y su rasgo diferencial es que el decodificador ONNX se ha exportado con gestión explícita del estado de atención (la caché KV) entre tokens generados, lo que acelera de forma notable la inferencia en CPU.

La arquitectura es un encoder-decoder visión-texto (los tags indican vision-encoder-decoder) exportado a ONNX con ONNX Runtime como motor de ejecución, manteniendo el codificador original y los pesos del decodificador en FP32. El paquete completo ocupa 119,83 MB, y el autor ofrece una variante equivalente en almacenamiento FP16 de 76,22 MB. La licencia es MIT, lo que permite uso comercial sin restricciones relevantes.

Su relevancia radica en el rendimiento en hardware de consumo: según las mediciones del autor en un Apple M4 con CPU, la versión con caché procesa 80 recortes de fórmulas en 10,71 s frente a 31,43 s de la versión estándar (2,9 veces más rápida), con salidas LaTeX idénticas en los 80 casos y una mediana de 107 ms por fórmula frente a 177 ms. Está integrado como lector opcional en la aplicación MathClip 0.2.1 para Windows, lo que facilita su uso offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder exportado a ONNX (decodificador con caché KV) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (límite de generación de 256 tokens observado en las pruebas del autor) |
| Tipos de cuantizacion | FP32 (paquete de 119,83 MB); variante con almacenamiento FP16 del codificador (76,22 MB) |
| Idiomas soportados | no disponible (orientado a LaTeX y notación matemática) |
| Licencia | MIT |
| Formato de pesos | ONNX (con ONNX Runtime) |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder: un codificador de visión procesa la imagen de la fórmula y un decodificador autorregresivo genera la secuencia LaTeX. La exportación a ONNX conserva el codificador original y los pesos del decodificador en FP32, y utiliza Optimus para fusionar las rutas inicial y con caché del decodificador de modo que compartan pesos. La innovación principal es reutilizar el estado de atención del decodificador entre tokens generados (caché KV), lo que reduce el coste por paso de decodificación; el modelo base es breezedeus/pix2text-mfr-1.5, y la exportación se apoya en la referencia arXiv:1706.03762 en sus tags.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. Las pruebas de evaluación del autor emplean recortes de UniMER-Test y páginas de PDF con alta densidad de ecuaciones.

## Capacidades

- Reconocimiento de fórmulas matemáticas en imagen y conversión a LaTeX.
- Inferencia en CPU mediante ONNX Runtime, con caché KV activable con `use_cache=True`.
- Procesamiento por recorte individual de fórmula o por página completa de documento.
- Salida determinista respecto al modelo original: el autor reporta coincidencia de LaTeX en 80/80 recortes y en 123/123 fórmulas completadas de 144.
- Integración en la herramienta MathClip 0.2.1 para Windows como lector offline.
- Uso en modo local sin descarga adicional cuando se selecciona en MathClip.
- No disponible: generación de texto general, tool calling, agentes, visión más allá de fórmulas o capacidades de audio.

## Casos de uso

- Digitalización de publicaciones científicas: convertir páginas de PDF con ecuaciones densas en LaTeX; en las mediciones del autor, la mediana por página baja de 15,10 s a 11,77 s en Apple M4 CPU.
- Edición de apuntes y libros de matemáticas: recuperar la notación LaTeX de fotografías o capturas de fórmulas para reutilizarlas en editores como Overleaf.
- OCR offline en escritorio: la integración en MathClip 0.2.1 permite convertir capturas de pantalla de ecuaciones sin conexión ni descarga adicional de modelos.
- Transcripción de apuntes manuscritos o impresos para docentes: procesar bancos de fórmulas en lotes (80 recortes en 10,71 s con cuatro hilos) para generar material digital.
- Pipelines de accesibilidad: convertir fórmulas de material académico a LaTeX para lectores de pantalla o sistemas de síntesis matemática.
- Indexación de corpus técnicos: extraer notación matemática de documentos escaneados para búsquedas y análisis semánticos.
- Prototipado en entornos sin GPU: validación de OCR matemático en Mac o equipos de escritorio con CPU, gracias a la exportación ONNX.

## Benchmarks y rendimiento

Resultados declarados por el autor (mediciones propias, no verificadas por terceros) en Apple M4 CPU:

| Prueba | Estándar | Con caché |
|---|---|---|
| 80 recortes de fórmulas, tiempo total (4 hilos) | 31,43 s | 10,71 s |
| 32 recortes de UniMER-Test, mediana por fórmula (2 hilos) | 177 ms | 107 ms |
| 4 páginas de PDF con muchas ecuaciones, mediana por página | 15,10 s | 11,77 s |
| Coincidencias LaTeX idénticas sobre 80 recortes | — | 80/80 |
| Tamaño de los ficheros del modelo | 119,65 MB (referencia) | 119,83 MB |

Comparativa MathClip 0.2.1 en Apple M4 CPU, 144 fórmulas de UniMER-Test (los tiempos excluyen los fallos):

| Métrica | Lector por defecto | Con caché |
|---|---|---|
| Fórmulas devueltas de 144 | 123 | 123 |
| Mediana por fórmula devuelta | 142 ms | 77 ms |
| Coincidencias con la referencia (sin espacios) | 60 | 60 |
| Salidas idénticas entre ambos lectores | 123/123 | 123/123 |
| Fallos por límite de longitud (256 tokens) | 21 | 21 |

Fórmulas complejas impresas de UniMER-Test (48 casos, sin reintento, salida ausente puntúa cero):

| Métrica | Valor |
|---|---|
| Salidas LaTeX devueltas de 48 | 27 |
| Salidas compiladas por pdfLaTeX de 48 | 27 |
| Coincidencias CDM completas de 48 | 20 |

Nota: los resultados presentados son mediciones del autor del modelo y están marcados como no verificados.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse en ONNX Runtime sin GPU; el autor lo ha medido en un Apple M4 con dos y cuatro hilos.
- Tamaño en disco/memoria: 119,83 MB en FP32; 76,22 MB en la variante FP16 de almacenamiento.
- GPU recomendadas: no disponible; no se documentan requisitos de VRAM ni resultados en GPU.
- Compatibilidad con GPU de consumo: no disponible; el foco del paquete es CPU.
- Despliegue: ONNX Runtime, ONNX con la librería transformers (library_name: transformers), integración en MathClip 0.2.1 (Windows); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 107 ms por fórmula (mediana, UniMER-Test, 2 hilos) y 77 ms por fórmula en MathClip; 10,71 s para 80 recortes con 4 hilos; 11,77 s por página densa en ecuaciones.
- Limitación observada: el decodificador trunca a 256 tokens, lo que provocó 21 fallos de longitud en 144 fórmulas complejas, compartidos con la versión estándar.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Caché KV | Licencia | Observaciones |
|---|---|---|---|---|---|
| strangelab/pix2text-mfr-1.5-onnx-cache | Exportación ONNX del MFR de Pix2Text 1.5 | 119,83 MB (FP32) | Sí | MIT | 2,9× más rápido en CPU, salidas idénticas |
| breezedeus/pix2text-mfr-1.5 (modelo base) | MFR de Pix2Text 1.5 | 119,65 MB (referencia) | No (ruta estándar) | MIT | Base de esta exportación |
| strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage | Variante con codificador FP16 | 76,22 MB | Sí | MIT | Salidas idénticas en 32 imágenes de UniMER-Test |

No se dispone de datos de benchmarks de modelos de OCR matemático alternativos (como UniMER-Net o LaTeX-OCR) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no documentado; el autor advierte que hay que revisar la salida antes de usarla, ya que un LaTeX equivalente puede diferir en la ortografía de comandos.
- Límite de longitud: el decodificador se detiene a los 256 tokens; en las pruebas del autor, 21 de 144 fórmulas complejas fallaron por esta causa y no se reintentaron (en el conjunto de 48 fórmulas complejas solo se devolvieron 27).
- Precisión en fórmulas complejas: en 48 fórmulas complejas, 20 coincidieron completamente con la referencia CDM y 27 compilaron con pdfLaTeX.
- Idiomas: no se especifican; la salida es notación LaTeX, no texto en lenguaje natural.
- Licencia: MIT, sin restricciones apreciables para uso comercial, pero conviene revisar las condiciones del modelo base breezedeus/pix2text-mfr-1.5.
- Los resultados de rendimiento son mediciones del autor, marcadas como no verificadas; dependen del hardware (Apple M4) y del número de hilos.
- El paquete está orientado a CPU; no hay garantías de rendimiento en GPU documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache
- Modelo base: https://huggingface.co/breezedeus/pix2text-mfr-1.5/tree/1cef9f0bdcd6a4c63df7de1311fb0894593340cc
- Variante FP16 de almacenamiento: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage
- Issue de reporte de usuario: https://github.com/breezedeus/Pix2Text/issues/202
- MathClip 0.2.1 (Windows): https://github.com/KnightChaser/MathClip/releases/tag/v0.2.1
- Código de motores MathClip: https://github.com/KnightChaser/MathClip/tree/c475718d9a4536e822f666570a0342253f055e6a/mathclip/ocr
- Referencia de arquitectura: arXiv:1706.03762
