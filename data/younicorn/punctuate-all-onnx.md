# Younicorn/punctuate-all-ONNX

## Resumen

punctuate-all-ONNX es la conversión a formato ONNX del modelo kredor/punctuate-all, un sistema de restauración de puntuación y mayúsculas basado en la arquitectura XLM-RoBERTa. El autor de la conversión es el usuario de Hugging Face Younicorn, mientras que el modelo original procede de kredor. La función del modelo es insertar signos de puntuación y recuperar mayúsculas en textos que carecen de ellos, una tarea típica en pipelines de reconocimiento automático de voz (ASR) y en la normalización de transcripciones.

El repositorio empaqueta en un único espacio todas las precisiones disponibles del grafo ONNX, con los pesos externos almacenados junto a cada fichero (`*.onnx_data`). Esto permite cargar el modelo directamente desde cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js), sin dependencia de la librería transformers ni de PyTorch en tiempo de inferencia.

La relevancia actual del modelo radica en su despliegue ligero: las variantes cuantizadas reducen el peso hasta 279 MB (fp8) y permiten ejecución en GPU de consumo, WebGPU o NPU. El repositorio ocupa 2,6 GB en total, pero cada precisión individual es mucho más pequeña, lo que facilita su integración en aplicaciones de producción con requisitos de latencia y memoria ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa, modelo base kredor/punctuate-all) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q4f16, q8f16 |
| Idiomas soportados | no disponible en la model card (evaluado en fleurs-en y fleurs-fr) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente, kredor/punctuate-all, es un encoder XLM-RoBERTa adaptado a la tarea de puntuación y capitalización. La conversión a ONNX preserva la topología del modelo original y genera grafos separados por componente y precisión, siguiendo el esquema `onnx/{component}_{precision}.onnx`. Los pesos externos se almacenan en ficheros `*.onnx_data` adyacentes a cada grafo.

La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste supervisado. Tampoco se documentan innovaciones arquitectónicas adicionales más allá de la propia cuantización. Las variantes que perdían calidad respecto al grafo float32 de referencia fueron descartadas y no se publican; los grafos float32 originales tampoco se incluyen en el repositorio, solo sirven como referencia interna de fidelidad.

## Capacidades

- Restauración de puntuación: inserta signos de puntuación en texto sin ellos.
- Recuperación de mayúsculas: reconstruye la capitalización de nombres propios e inicios de frase.
- Procesamiento multilingüe: evaluado en inglés (fleurs-en) y francés (fleurs-fr); el alcance idiomático real no se especifica.
- Ejecución multiplataforma: los grafos ONNX se cargan desde Python, C++, C#, transformers.js, WebGPU y NPU.
- Cuantización flexible: cinco precisiones con distintos compromisos de tamaño, velocidad y calidad.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Post-procesado de transcripciones ASR: el modelo recibe texto sin puntuar procedente de un sistema de reconocimiento de voz y devuelve el texto con puntuación y mayúsculas, mejorando la legibilidad de subtítulos y actas.
- Normalización de texto para motores de búsqueda: insertar puntuación y mayúsculas antes de indexar documentos facilita la segmentación en frases y mejora la calidad de los índices.
- Preprocesado en pipelines de traducción automática: la puntuación correcta ayuda a los modelos de traducción a segmentar oraciones y a preservar el sentido.
- Despliegue en el navegador con transformers.js: la variante q4f16 (433 MB) o fp16 (555 MB) permite ejecutar la puntuación en cliente mediante WebGPU sin servidor.
- Procesamiento en dispositivos de borde: la variante int16 (856 MB) está pensada para NPU, útil en entornos con aceleradores dedicados y bajo consumo.
- Servicio de bajo coste en GPU de consumo: la variante q4f16 alcanza 1389,6 items/s con 889 MB de VRAM en una RTX 4070 Ti, adecuada para APIs de normalización de texto a gran escala.
- Enriquecimiento de corpus históricos o legales: textos digitalizados sin puntuación pueden procesarse por lotes para facilitar su lectura y análisis.

## Benchmarks y rendimiento

Resultados medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 (CUDA salvo precisiones solo CPU). La calidad se mide con punct_f1 (mayor es mejor) sobre los datasets fleurs-en y fleurs-fr.

| Precision | Tamano | Calidad fleurs-en (punct_f1) | Calidad fleurs-fr (punct_f1) | Velocidad (items/s) | VRAM (MB) |
|---|---|---|---|---|---|
| fp16 | 555 MB | 80,14 % | 87,81 % | 1253,3 | 2044 |
| fp8 | 279 MB | 80,38 % | 87,12 % | no disponible | no disponible |
| int16 | 856 MB | 80,14 % | 87,81 % | no disponible | no disponible |
| q4f16 | 433 MB | 80,22 % | 87,25 % | 1389,6 | 889 |
| q8f16 | 476 MB | 80,14 % | 87,81 % | 1327,3 | 1757 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 889 MB (q4f16) y 2044 MB (fp16) en GPU; fp8 e int16 no tienen medición publicada.
- GPU recomendadas: RTX 4070 Ti como referencia medida; cualquier GPU con soporte CUDA para las variantes CUDA; WebGPU para fp16 y q4f16 en navegador.
- Cabe en GPU de consumo: sí, todas las variantes medidas caben en GPUs con 8 GB o más; q4f16 es la más ligera en VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, wasm, TensorRT (fp8) y NPU (int16).
- Latencia y throughput: 1253,3 items/s (fp16), 1389,6 items/s (q4f16) y 1327,3 items/s (q8f16) en RTX 4070 Ti; sin datos para fp8 e int16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| punctuate-all-ONNX | no disponible | no disponible | punct_f1 80,14 % (en), 87,81 % (fr) | MIT | ONNX, múltiples precisiones |
| kredor/punctuate-all | no disponible | no disponible | no disponible | MIT | transformers (modelo base) |
| Alternativas de puntuación (p. ej. oliverguhr/fullstop-punctuation-multilang-large) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa rigurosa con modelos de la misma categoría; la información proporcionada solo cubre el modelo base y esta conversión.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluación de robustez ante dominios específicos.
- Riesgo de alucinación: al ser un modelo de puntuación, puede insertar signos incorrectos o alterar la capitalización en textos ambiguos o con errores ortográficos.
- Alcance idiomático no confirmado: solo hay evaluación en inglés y francés; el rendimiento en castellano no está medido en la información disponible.
- Longitud de contexto no especificada: no se documenta el máximo de tokens de entrada, lo que dificulta dimensionar lotes largos.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base kredor/punctuate-all, que también es MIT.
- Los grafos float32 de referencia no se publican; la fidelidad de las variantes cuantizadas se mide por similitud coseno frente a ellos, pero esa métrica no se incluye en la tabla.
- Las variantes fp8 e int16 carecen de mediciones de velocidad y VRAM, lo que limita su planificación en producción.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni informes de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/punctuate-all-ONNX
- Modelo base: https://huggingface.co/kredor/punctuate-all
- ONNX Runtime: https://onnxruntime.ai/
- transformers.js: https://github.com/huggingface/transformers.js
- Dataset fleurs: https://huggingface.co/datasets/google/fleurs
