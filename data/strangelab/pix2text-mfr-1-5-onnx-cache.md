# strangelab/pix2text-mfr-1.5-onnx-cache

## Resumen

Pix2Text MFR 1.5 ONNX Cache es una exportación optimizada del modelo de reconocimiento de fórmulas matemáticas Pix2Text MFR 1.5, desarrollado originalmente por BreezeDeus. Strange Lab ha reconstruido el decodificador del checkpoint original y lo ha exportado a ONNX con una ruta de inferencia que reutiliza el estado de atención (KV cache) entre tokens generados, lo que reduce el coste computacional por fórmula. El modelo resuelve la tarea de convertir imágenes de fórmulas matemáticas en LaTeX, un paso habitual en pipelines de digitalización de documentos científicos y técnicos.

La relevancia de esta exportación es puramente de rendimiento: mantiene los pesos originales del codificador y del decodificador en FP32 y garantiza salidas LaTeX idénticas al modelo base en las pruebas realizadas, pero acelera la inferencia en CPU. Sobre un Apple M4 con dos hilos de ONNX Runtime, el tiempo mediano por fórmula recortada baja de 177 ms a 107 ms (un 39,4 % menos), y el procesamiento de cuatro páginas PDF con alta densidad de ecuaciones pasa de 15,10 s a 11,77 s.

El paquete FP32 ocupa 119,83 MB (frente a 119,65 MB del original) y existe una variante FP16 de 76,22 MB con salidas idénticas en 32 imágenes de UniMER-Test. La licencia es MIT y el modelo base es `breezedeus/pix2text-mfr-1.5`. No se dispone de información sobre el número de parámetros, la longitud de contexto ni los idiomas soportados en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (transformer) exportado a ONNX con KV cache en el decodificador |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (paquete principal, 119,83 MB); FP16 en almacenamiento para el codificador (paquete alternativo, 76,22 MB) |
| Idiomas soportados | no disponible (la tarea es OCR de fórmulas a LaTeX, inherentemente multilingüe en notación matemática) |
| Licencia | MIT |
| Formato de pesos | ONNX (exportado vía Optimum); compatible con transformers y onnxruntime |
| Tamano del repo | 0,1 GB |
| Pipeline | image-to-text |
| Modelo base | breezedeus/pix2text-mfr-1.5 |
| Runtime probado | Python 3.12, onnxruntime 1.32.0, optimum 1.27.0, pix2text 1.1.7 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura vision-encoder-decoder típica de los sistemas de OCR de fórmulas: un codificador visual procesa la imagen de la fórmula y un decodificador autorregresivo genera la secuencia LaTeX. La innovación de esta exportación no está en el entrenamiento (los pesos son los del checkpoint original de BreezeDeus, sin reentrenamiento) sino en la inferencia: Optimum fusiona las rutas de decodificador inicial y cacheada para que compartan pesos, y el decodificador reutiliza el estado de atención entre tokens generados. Esto elimina el recálculo de las claves y valores de atención en cada paso de decodificación.

Los pesos del codificador y del decodificador se conservan en FP32 en el paquete principal. La variante FP16 solo almacena los pesos del codificador en media precisión, manteniendo el mismo decodificador cacheado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. Las pruebas de equivalencia se hicieron sobre 32 imágenes de UniMER-Test (ocho por categoría) y 12 ejemplos públicos de Pix2Text, con coincidencia exacta del LaTeX postprocesado.

## Capacidades

- Reconocimiento de fórmulas matemáticas en imagen y conversión a LaTeX.
- Procesamiento de fórmulas recortadas individuales y de páginas completas o PDF mediante el pipeline de Pix2Text.
- Integración con los componentes de página, texto y tabla de Pix2Text para OCR de documentos completos y exportación a Markdown.
- Inferencia en CPU con ONNX Runtime mediante el proveedor `CPUExecutionProvider`.
- Decodificación con KV cache activable con `use_cache=True` en el constructor de Pix2Text.
- Equivalencia de salida con el modelo base en las pruebas publicadas (32 fórmulas de UniMER-Test, 12 ejemplos de Pix2Text, 80 recortes en prueba separada).
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalización de artículos científicos: extraer las ecuaciones de un PDF y convertirlas a LaTeX para recompilar el documento o indexarlo en una base de conocimiento, usando el pipeline de página de Pix2Text con el decodificador cacheado.
- Migración de apuntes y libros escaneados: procesar páginas con alta densidad de fórmulas y exportar a Markdown con `to_markdown`, aprovechando la reducción de tiempo en CPU (de 15,10 s a 11,77 s por cuatro páginas en el benchmark).
- Generación de bancos de ejercicios: convertir imágenes de problemas matemáticos en LaTeX editable para plataformas de e-learning, con la ventaja de que el modelo corre en CPU sin GPU dedicada.
- Servicio de OCR bajo demanda en servidores sin GPU: al ejecutarse con ONNX Runtime en CPU y ocupar menos de 120 MB, encaja en contenedores ligeros o funciones serverless con límites de memoria ajustados.
- Preprocesado en pipelines de RAG técnico: normalizar fórmulas a LaTeX antes de indexar documentación científica, manteniendo coherencia de notación con el modelo base.
- Herramientas de accesibilidad: convertir fórmulas de imágenes en texto LaTeX que pueda ser leído por lectores de pantalla o renderizado con MathJax.
- Edición asistida de documentación técnica: integrar el reconocimiento en un editor que permita al usuario recortar una fórmula de una captura y obtener el LaTeX para pegarlo en un README o en una wiki.

## Benchmarks y rendimiento

Los datos disponibles son de latencia y equivalencia de salida, no de precisión matemática absoluta. El benchmark se ejecutó en un Apple M4 con CPU, dos hilos de ONNX Runtime (cuatro hilos en las pruebas separadas), batch size uno y excluyendo la inicialización del modelo.

| Tarea nativa | Entradas distintas | Mediana stock | Mediana cacheada |
|---|---:|---:|---:|
| Fórmulas recortadas | 32 | 177 ms | 107 ms |
| Páginas PDF con muchas ecuaciones | 4 | 15,10 s | 11,77 s |
| Recortes de fórmula, prueba separada con cuatro hilos | 80 | 31,43 s total | 10,71 s total |
| Recortes modernos y de archivo, mediana de dos pasadas en caliente | 40 | 6,43 s total | 3,53 s total |

En las 32 imágenes de UniMER-Test y en los 12 ejemplos públicos de Pix2Text, ambas versiones devolvieron exactamente el mismo LaTeX postprocesado. La prueba de 80 recortes mostró una aceleración de 2,9×. No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) ni mediciones de velocidad o memoria en GPU.

## Requisitos de hardware

- VRAM estimada: no aplica en la configuración probada (inferencia en CPU). Para GPU no se han publicado mediciones de memoria.
- GPU recomendadas: no disponible; el benchmark solo cubre CPU (Apple M4).
- CPU: el modelo está pensado para ejecutarse en CPU con ONNX Runtime; funciona en Apple silicon y, por la naturaleza de ONNX Runtime, en x86 con `CPUExecutionProvider`.
- Cabe en cualquier equipo consumer: el paquete FP32 ocupa 119,83 MB y la variante FP16 76,22 MB, por lo que no requiere GPU dedicada.
- Opciones de despliegue: Pix2Text 1.1.7 con onnxruntime y optimum; el paquete se descarga con `hf download` y se pasa como `model_dir` al constructor de `LatexOCR` o `Pix2Text`.
- Latencia: 107 ms medianos por fórmula recortada en Apple M4 con dos hilos; 11,77 s para cuatro páginas PDF con alta densidad de ecuaciones.
- Throughput: no disponible de forma agregada; la prueba de 80 recortes con cuatro hilos tardó 10,71 s en total con la versión cacheada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Pix2Text MFR 1.5 ONNX Cache (este) | no disponible | no disponible | OCR de fórmulas a LaTeX con KV cache en ONNX | MIT | ONNX |
| breezedeus/pix2text-mfr-1.5 | no disponible | no disponible | OCR de fórmulas a LaTeX (modelo base) | MIT | safetensors / PyTorch |
| strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage | no disponible | no disponible | Variante FP16 del codificador, mismo decodificador cacheado | MIT | ONNX |

No se dispone de información sobre otros modelos comparables de la misma categoría (Texify, Nougat, pix2tex) en la documentación proporcionada, por lo que no se incluyen en la tabla para no introducir datos no verificados.

## Limitaciones y advertencias

- La equivalencia de salida con el modelo base solo se ha verificado en 32 imágenes de UniMER-Test, 12 ejemplos de Pix2Text y 80 recortes; no garantiza precisión matemática en todas las fórmulas.
- No se han medido velocidad ni uso de memoria en GPU; el rendimiento publicado es exclusivamente en CPU.
- El modelo reconoce notación matemática, no texto general; para OCR de texto hay que usar los otros componentes de Pix2Text.
- No se dispone de información sobre sesgos, tasas de alucinación ni idiomas soportados más allá de la notación LaTeX.
- El tiempo de PDF depende de la densidad de fórmulas y del tiempo dedicado a los demás componentes del pipeline (extracción de página, texto y tablas).
- Los tiempos publicados excluyen la inicialización del modelo, la extracción de página y la revisión humana.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base `breezedeus/pix2text-mfr-1.5` y de las dependencias (Pix2Text, cnstd, cnocr) antes de desplegar en producción.
- El paquete FP16 solo cuantiza el codificador; el decodificador sigue en FP32, por lo que el ahorro de memoria es parcial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache
- Variante FP16: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage
- Modelo base: https://huggingface.co/breezedeus/pix2text-mfr-1.5
- Checkpoint original (revisión concreta): https://huggingface.co/breezedeus/pix2text-mfr-1.5/tree/1cef9f0bdcd6a4c63df7de1311fb0894593340cc
- Issue de referencia del usuario: https://github.com/breezedeus/Pix2Text/issues/202
- Dataset UniMER-Test: https://huggingface.co/datasets/wanderkid/UniMER_Dataset/tree/2343ddd963290469da36ca83e3a56c66e068add9
- Release de Pix2Text 1.1.7: https://pypi.org/project/pix2text/1.1.7/
- Datos de benchmark: benchmark.json y benchmark-followups.json (incluidos en el repositorio del modelo)
