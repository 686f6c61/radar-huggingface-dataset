# VCLab-PolyU/StreamDuo-4B

## Resumen

StreamDuo-4B es un modelo de vision-lenguaje especializado en comprension de video en streaming, desarrollado por VCLab-PolyU (Universidad Politecnica de Hong Kong). Se trata de un ajuste fino (finetune) del checkpoint Qwen/Qwen3-VL-4B-Instruct, con 4.437.815.808 parametros en pesos completos, orientado a responder preguntas sobre videos largos combinando memoria historica (subtitulos de fotogramas pasados) con la observacion de fotogramas recientes.

El modelo resuelve el problema de la comprension de video en streaming: en lugar de procesar todo el video de una vez, mantiene una memoria de hasta 16 fotogramas historicos (descritos mediante subtitulos generados independientemente) y una vista actual de hasta 4 fotogramas recientes a 1 fps. En inferencia, un unico lector combina ambas vistas sin necesidad de verificadores ni profesores externos.

Su relevancia radica en el enfoque de auto-mejora mediante destilacion on-policy complementaria: dos profesores congelados (uno de memoria historica y otro de fotogramas recientes) supervisan al estudiante durante el entrenamiento, con divergencia KL inversa sobre el vocabulario completo en la primera posicion de respuesta. El modelo se publica como checkpoint BF16 completo con adaptadores LoRA de rango 16 fusionados en las proyecciones de atencion y MLP del modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL, vision-lenguaje) |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint BF16 completo; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

StreamDuo-4B se construye sobre Qwen/Qwen3-VL-4B-Instruct, un modelo multimodal de vision-lenguaje. El ajuste fino consiste en actualizaciones LoRA de rango 16 fusionadas en las proyecciones de atencion y MLP del modelo de lenguaje, por lo que el checkpoint resultante es un modelo BF16 completo que incluye pesos, codificador de vision, tokenizador y procesador, ejecutable sin adaptadores separados.

El entrenamiento emplea destilacion on-policy auto-supervisada con dos profesores congelados que parten del mismo checkpoint base: un profesor de Historia que recibe subtitulos de memoria (hasta 16 fotogramas historicos agrupados en bloques de hasta 4, descritos sin ver la pregunta ni subtitulos previos) y un profesor Realtime que recibe hasta 4 fotogramas recientes a 1 fps. El estudiante ve la pregunta junto con fotogramas historicos y recientes en bruto. En la primera posicion de respuesta se minimiza la divergencia KL inversa sobre el vocabulario completo respecto a cada profesor seleccionado, promediando ambas perdidas cuando se seleccionan las dos vistas. El enrutamiento offline se realizo con un verificador Qwen3-VL-235B sobre el dataset StreamDuo-56K, reteniendo preguntas donde la entrada combinada y al menos una vista individual aciertan. Las respuestas de referencia guian el enrutamiento pero no entran en los prompts de los profesores ni en la perdida de destilacion.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre video (video question answering).
- Comprension de video en streaming con memoria historica mediante subtitulos de fotogramas pasados.
- Razonamiento multimodal sobre fotogramas recientes (hasta 4 a 1 fps) combinados con memoria.
- Entrada de video, pregunta y tiempo de consulta opcional en segundos; salida con respuesta, subtitulos historicos e indices de fotogramas muestreados.
- Capacidades de vision-lenguaje heredadas de Qwen3-VL-4B-Instruct (descripcion de imagenes, dialogo conversacional multimodal).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles (en).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Vigilancia y analisis de video en directo: el modelo puede responder preguntas sobre eventos ocurridos minutos antes combinando subtitulos historicos con fotogramas recientes, util para monitorizacion de seguridad donde la ventana de atencion humana es limitada.
- Asistentes de accesibilidad para video: generar descripciones y responder preguntas sobre contenido audiovisual en tiempo real, aprovechando la memoria de hasta 16 fotogramas historicos para recordar detalles que ya no aparecen en pantalla.
- Analisis deportivo automatizado: seguimiento de jugadas y eventos en retransmisiones, donde la memoria historica permite recordar acciones anteriores (por ejemplo, que llevaba puesto un piloto o un jugador) aunque los fotogramas recientes no lo muestren.
- Moderacion de contenido en plataformas de video: deteccion de eventos a lo largo de clips largos mediante preguntas especificas con marca temporal, usando el parametro de tiempo de consulta.
- Sistemas de preguntas y respuestas sobre grabaciones de reunion o clases: consultas sobre lo dicho o mostrado en momentos anteriores del video, con subtitulos historicos como memoria comprimida.
- Investigacion en comprension de video en streaming: banco de pruebas para evaluar tecnicas de memoria, destilacion y atencion sobre video largo con el checkpoint BF16 y el dataset StreamDuo-56K.
- Integracion en pipelines de analisis de video con Transformers: carga directa mediante `Qwen3VLForConditionalGeneration` y `AutoProcessor` para procesamiento por lotes de clips.

## Benchmarks y rendimiento

Resultados reportados en el paper (tablas 1 y 2 de la model card). La tabla 1 corresponde a OVO-Bench, donde la puntuacion global es la media de Backward Tracing y Real-Time Visual Perception, con igual peso por tarea. La tabla 2 corresponde a StreamingBench (2.498 preguntas de precision, segun el texto disponible).

| Benchmark | Metrica | StreamDuo-4B | StreamDuo-8B |
|---|---|---|---|
| OVO-Bench | Overall | 72,65 % | 74,51 % |
| StreamingBench | Accuracy | no disponible (texto truncado en la model card) | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) ni comparativas numericas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 completo ocupa 8,9 GB en el repositorio; en inferencia BF16 se estima en torno a 9-10 GB de VRAM para pesos, mas memoria para el codificador de vision, el procesador y los fotogramas de entrada (no disponible cifra exacta en la informacion proporcionada).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, una GPU con 16 GB o mas (RTX 4090, A100, H100) es adecuada para BF16.
- Cabe en GPU de consumo: si, en GPUs con al menos 16 GB de VRAM en BF16 (por ejemplo RTX 4090); con cuantizacion a 8 bits o 4 bits cabria en GPUs de 8-12 GB, aunque no se documentan tipos de cuantizacion especificos.
- Opciones de despliegue: Transformers (`Qwen3VLForConditionalGeneration`, `AutoProcessor`), con demo de inferencia incluida en el repositorio (`inference/demo.py`). No se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StreamDuo-4B | 4.437.815.808 | no disponible | OVO-Bench Overall 72,65 % | no disponible | Hugging Face (VCLab-PolyU) |
| StreamDuo-8B | no disponible | no disponible | OVO-Bench Overall 74,51 % | no disponible | Hugging Face (VCLab-PolyU) |
| Qwen/Qwen3-VL-4B-Instruct (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (Qwen) |

No se dispone en la informacion proporcionada de datos de benchmarks de los modelos comparables ni de otras alternativas de la misma categoria (comprension de video en streaming), por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Qwen3-VL-4B-Instruct hereda los sesgos del modelo base.
- Riesgo de alucinacion: no se documenta evaluacion especifica; la memoria basada en subtitulos generados por el escritor puede introducir errores de descripcion que afecten a respuestas sobre eventos pasados.
- Limitaciones de contexto o idioma: solo ingles (en); la longitud de contexto no esta documentada. La memoria historica se limita a 16 fotogramas y la vista actual a 4 fotogramas a 1 fps, lo que acota la cobertura temporal del video.
- Restricciones de licencia para uso comercial: la licencia no esta disponible en la informacion proporcionada; debe verificarse antes de uso comercial, especialmente por la relacion con el modelo base Qwen3-VL-4B-Instruct.
- Caveats para produccion: el modelo se publica con `inference: false` en los metadatos del Hub; la demo de inferencia requiere Python 3.12 en Linux y `huggingface-hub==0.34.0`. El enrutamiento offline y los profesores solo existen en entrenamiento; en inferencia el lector combina memoria y fotogramas recientes sin verificador. El texto de la model card esta truncado en la seccion de StreamingBench, por lo que faltan resultados de esa tabla.

## Enlaces

- Hugging Face: https://huggingface.co/VCLab-PolyU/StreamDuo-4B
- Paper (arXiv:2612.26075): https://arxiv.org/abs/2612.26075
- Project page: https://polyu-vclab.github.io/StreamDuo-page/
- Resultados y ablaciones: https://polyu-vclab.github.io/StreamDuo-page/#results
- Demo: Stephen Curry at the 2022 NBA Finals: https://polyu-vclab.github.io/StreamDuo-page/?demo=finals#demo
- Demo: The Secret Life of Walter Mitty: https://polyu-vclab.github.io/StreamDuo-page/?demo=pilot#demo
- GitHub: https://github.com/PolyU-VCLab/StreamDuo
- Instrucciones de evaluacion: https://github.com/PolyU-VCLab/StreamDuo/blob/main/docs/EVALUATION.md
- Dataset StreamDuo-56K: https://huggingface.co/datasets/VCLab-PolyU/StreamDuo-56K
- StreamDuo-8B: https://huggingface.co/VCLab-PolyU/StreamDuo-8B
- Demo de inferencia incluida: https://huggingface.co/VCLab-PolyU/StreamDuo-4B/tree/main/inference
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
