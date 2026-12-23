# s1lvrn0/whiscribe-diarization

## Resumen

`whiscribe-diarization` es un repositorio de modelos ONNX para diarización de hablantes (identificar quién habla y cuándo) publicado por el usuario s1lvrn0. No es un modelo de lenguaje, sino un paquete de dos componentes de audio: un modelo de segmentación de hablantes derivado de pyannote segmentation 3.0 y un extractor de embeddings de voz basado en ReDimNet2-B3. Ambos están pensados para ejecutarse en CPU mediante ONNX Runtime dentro de Whiscribe, una aplicación Android de transcripción en el dispositivo.

El repositorio incluye además builds compilados para la NPU Hexagon de varios chips Snapdragon (8 Elite Gen 5, 8 Elite, 8 Gen 3 y 8 Gen 2), lo que permite acelerar la extracción de embeddings en móviles compatibles con el runtime QNN de Qualcomm. El tamaño total del repositorio es de unos 0,2 GB y la licencia es MIT.

Su relevancia radica en que ofrece un pipeline de diarización ligero y ejecutable localmente, sin depender de servicios en la nube, con artefactos concretos, hashes verificables y una receta de agrupación (clustering por enlace promedio sobre distancia coseno con corte en 0,6) documentada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Segmentación: red neuronal de segmentación de hablantes tipo pyannote 3.0 (salida powerset de 7 clases). Embedding: ReDimNet2-B3 (red convolucional de reconocimiento de hablante) |
| Parametros totales | No disponible de forma explícita; los artefactos ONNX ocupan 5,99 MB (segmentación) y 18,04 MB (embedding) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica. Ventana de segmentación de 10 s a 16 kHz (160.000 muestras); embedding admite audio de longitud variable |
| Tipos de cuantizacion | No disponible. Los builds NPU se compilan en fp16; los ONNX de CPU se distribuyen sin cuantizar de forma explícita |
| Idiomas soportados | No disponible (el modelo trabaja sobre audio, no sobre texto; el autor menciona pruebas con conversaciones en ocho idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17) y binarios QNN context para NPU Hexagon |

## Arquitectura y entrenamiento

El pipeline combina dos modelos. Por un lado, `pyannote-segmentation-3.0.onnx` es la conversión ONNX, sin cambios, del modelo de segmentación de pyannote (CNRS) publicado por k2-fsa/sherpa-onnx. Recibe un tensor `x` float32 de forma `[batch, 1, 160000]` (10 s a 16 kHz) y devuelve `y` de forma `[batch, 589, 7]`, con las puntuaciones de 7 clases powerset (nadie, hablante 1, 2, 3, 1+2, 1+3, 2+3), es decir, hasta tres hablantes simultáneos por ventana.

Por otro, `redimnet2-b3-vox2-lm.onnx` es ReDimNet2-B3 de Palabra.ai, exportado a ONNX desde los pesos `b3-vox2-lm.pt` de la release v1.0.0 con el exportador TorchScript de PyTorch. Recibe `wav` float32 `[1, samples]` mono a 16 kHz en [-1, 1] de cualquier longitud y devuelve un embedding `emb` de `[1, 192]` dimensiones, comparables por similitud coseno. El modelo se entrenó únicamente con VoxCeleb2; no se ha reentrenado nada y los embeddings coinciden con los de PyTorch (coseno 1,000000 en audios de 0,5 a 10 s).

Los builds NPU exportan ReDimNet2-B3 a longitud fija de 3 s (`wav` `[1, 48000]`) y se compilan con Qualcomm AI Hub (QAIRT 2.53; 2.50 hasta el 2026-12-13) para la NPU Hexagon en fp16. Para la NPU se reescribe una capa (`stage4.2`, convolución depthwise 1x4 con stride 4, que consumía el 73 % del tiempo de NPU) como multiplicaciones y suma equivalentes, con salida idéntica a PyTorch (coseno 1,0). Whiscribe rellena o trocea el audio en bloques de 3 s y promedia sus vectores unitarios; según el autor, en las reuniones AMI obtiene la misma puntuación que longitud variable en CPU.

## Capacidades

- Segmentación de hablantes por ventanas de 10 s, con detección de hasta tres hablantes simultáneos mediante salida powerset.
- Extracción de embeddings de voz de 192 dimensiones para comparación por similitud coseno.
- Diarización completa mediante pipeline propio: segmentación cada 2,5 s, un embedding por hablante y ventana, clustering por enlace promedio sobre distancia coseno con corte en 0,6 y fusión de clústeres pequeños en el más cercano en el tiempo.
- Ejecución en CPU con ONNX Runtime, sin GPU.
- Aceleración en NPU Hexagon de Snapdragon 8 Elite Gen 5, 8 Elite, 8 Gen 3 y 8 Gen 2 mediante runtime QNN.
- No es un modelo generativo: no hay generación de texto, tool calling, agentes ni capacidades multilingües de texto.

## Casos de uso

- Transcripción con etiquetas de hablante en Android: la app Whiscribe ejecuta ambos ONNX en el dispositivo y asigna cada fragmento transcrito a un hablante identificado, sin enviar audio a la nube.
- Actas de reuniones: el pipeline de segmentación y clustering permite separar intervenciones en grabaciones de varios participantes; el autor lo ha medido en reuniones del corpus AMI.
- Identificación de voz en aplicaciones móviles: el embedding de 192 dimensiones sirve para comparar una voz nueva con perfiles almacenados mediante similitud coseno.
- Verificación de locutor en dispositivos de gama alta: los builds NPU para Snapdragon reducen el coste de cómputo del extractor de embeddings en chips compatibles con QNN.
- Anonimización o etiquetado de audio: asignar identificadores de hablante a cada tramo permite marcar o sustituir voces antes de publicar una grabación.
- Análisis de llamadas o entrevistas offline: el pipeline funciona en CPU con ONNX Runtime, adecuado para procesar lotes en servidores modestos sin GPU.
- Integración en pipelines de audio con sherpa-onnx: al reutilizar el modelo de segmentación publicado por k2-fsa, encaja en despliegues que ya usan esa cadena de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona evaluaciones cualitativas en reuniones AMI y conversaciones en ocho idiomas, y que los embeddings ONNX coinciden con PyTorch (coseno 1,000000), pero no se aportan métricas de DER ni tablas comparativas.

## Requisitos de hardware

- VRAM: no aplica; los modelos están pensados para ejecutarse en CPU con ONNX Runtime.
- Memoria y almacenamiento: repositorio de 0,2 GB; el modelo de segmentación pesa 5,99 MB y el de embedding 18,04 MB en ONNX; los binarios NPU rondan los 21 MB cada uno.
- GPU: no se requiere. No hay datos de ejecución en GPU en la información disponible.
- Móvil: builds NPU para Snapdragon 8 Elite Gen 5 (Hexagon V81), 8 Elite (V79), 8 Gen 3 (V75) y 8 Gen 2 (V73), ejecutables solo con el runtime QNN de Qualcomm.
- Despliegue: ONNX Runtime (proveedor CPU) y runtime QNN para los binarios NPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-diarization (este repo) | Segmentación + embedding ONNX | 5,99 MB + 18,04 MB | Ventana de 10 s; embedding de longitud variable | MIT | Hugging Face, builds NPU incluidos |
| pyannote segmentation 3.0 | Segmentación de hablantes | Origen del ONNX incluido | Ventana de 10 s | MIT | pyannote / k2-fsa/sherpa-onnx |
| ReDimNet2-B3 | Embedding de hablante | Origen del ONNX incluido | Longitud variable (3 s fijos en NPU) | MIT (pesos VoxCeleb2) | PalabraAI/redimnet2 |
| ReDimNet2 con pesos VoxBlink2 | Embedding de hablante | No disponible | No disponible | CC BY-NC-SA | No usado en este repositorio |

## Limitaciones y advertencias

- La segmentación solo distingue hasta tres hablantes simultáneos por ventana de 10 s; solapamientos mayores no se modelan.
- El umbral de clustering (0,6 sobre distancia coseno) es una elección del autor; en escenarios con muchas voces o ruido puede requerir ajuste.
- Los embeddings se entrenaron solo con VoxCeleb2, cuyos audios provienen de entrevistas de YouTube; puede haber sesgo hacia ese dominio y hacia voces mayoritariamente anglófonas.
- Los datos de entrenamiento de VoxCeleb2 tienen metadatos CC BY-SA 4.0, pero los vídeos conservan los derechos de sus propietarios; conviene revisar implicaciones antes de uso comercial.
- Los builds NPU solo funcionan en los chips Snapdragon listados y con el runtime QNN; no son portables a otros dispositivos.
- Los builds NPU usan longitud fija de 3 s; audios más largos se trocean y promedian, lo que puede perder información en grabaciones muy cortas o con cambios rápidos de hablante.
- El repositorio no está afiliado ni respaldado por pyannote, CNRS, k2-fsa ni Palabra.ai.
- No hay métricas publicadas de DER ni de precisión de identificación; el rendimiento real depende del pipeline de la app Whiscribe.

## Enlaces

- Hugging Face: https://huggingface.co/s1lvrn0/whiscribe-diarization
- pyannote-audio: https://github.com/pyannote/pyannote-audio
- k2-fsa/sherpa-onnx (modelos de segmentación): https://github.com/k2-fsa/sherpa-onnx/releases/tag/speaker-segmentation-models
- ReDimNet2 (PalabraAI): https://github.com/PalabraAI/redimnet2
