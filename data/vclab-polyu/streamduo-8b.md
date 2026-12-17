# VCLab-PolyU/StreamDuo-8B

## Resumen

StreamDuo-8B es un modelo multimodal de comprension de video en streaming desarrollado por VCLab-PolyU (Universidad Politecnica de Hong Kong), obtenido mediante ajuste fino del checkpoint Qwen/Qwen3-VL-8B-Instruct. Resuelve el problema de responder preguntas sobre eventos pasados en videos largos cuando los fotogramas recientes ya no muestran la informacion relevante, combinando una memoria de captions historicos con la vision de los fotogramas actuales.

El modelo emplea una arquitectura de destilacion auto-supervisada on-policy ("self-distillation") con dos profesores congelados que parten del mismo checkpoint base: uno procesa captions historicos y otro los fotogramas recientes. En inferencia, un unico lector fusiona ambas vistas sin necesidad de verificadores ni profesores. Cuenta con 8.767.123.696 parametros en BF16 (17,5 GB en el repositorio) y esta especializado en tareas de streaming video question answering (OVO-Bench, StreamingBench).

Su relevancia radica en que aborda el "olvido" de informacion en videos largos mediante memoria textual comprimida (hasta 16 fotogramas historicos en grupos de 4) en lugar de extender la ventana de contexto visual, lo que reduce el coste computacional frente a alternativas de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL: vision encoder + LLM) con adaptadores LoRA rank-16 fusionados en proyecciones de atencion y MLP |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint completo); no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

StreamDuo-8B parte de Qwen/Qwen3-VL-8B-Instruct y aplica actualizaciones LoRA de rango 16 fusionadas en las proyecciones de atencion y MLP del modelo de lenguaje. El pipeline de inferencia consta de tres componentes: un "writer" que genera captions de hasta 16 fotogramas historicos muestreados uniformemente del prefijo del video (en grupos de hasta 4 fotogramas, sin ver la pregunta ni captions previos), una "vista actual" de hasta 4 fotogramas recientes a 1 fps, y un "reader" que responde la pregunta combinando memoria de captions y fotogramas recientes. La salida incluye la respuesta, los captions historicos y los indices de fotogramas muestreados.

El entrenamiento utiliza el dataset StreamDuo-56K con enrutamiento offline: un verificador Qwen3-VL-235B evalua cada pregunta usando solo captions, solo fotogramas recientes y la entrada combinada, reteniendo preguntas donde la combinacion y al menos una vista individual aciertan. Se asigna el profesor "History" cuando el verificador acierta con captions solos y el profesor "Realtime" cuando acierta con fotogramas recientes solos. La supervision "Duo" minimiza la divergencia KL inversa de vocabulario completo desde el estudiante hacia cada profesor seleccionado en la primera posicion de respuesta, promediando ambas perdidas cuando se seleccionan las dos vistas. Las respuestas de referencia solo guian el enrutamiento offline y nunca entran en los prompts de los profesores ni en la perdida de destilacion.

## Capacidades

- Comprension de video en streaming y respuesta a preguntas sobre eventos pasados y presentes.
- Memoria historica mediante captions generados automaticamente de fotogramas del prefijo del video.
- Razonamiento temporal: responde preguntas sobre acciones ocurridas en momentos anteriores del video.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Generacion de captions de fotogramas agrupados (hasta 4 fotogramas por caption).
- Salida estructurada en JSON con indices de fotogramas, captions historicos y respuesta final.
- Soporte de marca temporal opcional (`--at` en segundos) para fijar el instante de la pregunta.
- Capacidad conversacional (tag conversational).
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la informacion disponible.

## Casos de uso

- Videovigilancia y analisis de seguridad: el modelo puede responder preguntas sobre eventos ocurridos minutos antes en una grabacion (por ejemplo, "que llevaba el conductor en la cabeza") usando los captions historicos cuando los fotogramas recientes ya no muestran el objeto.
- Asistentes de accesibilidad para video: generar descripciones de eventos pasados en videos largos para usuarios con discapacidad visual, combinando memoria textual con vision actual.
- Analisis deportivo automatizado: responder preguntas sobre acciones concretas en retransmisiones (el ejemplo de la model card usa las Finales NBA 2022) con marca temporal precisa.
- Indexado y busqueda semantica de video: extraer captions historicos por segmentos que sirvan como indice textual consultable para recuperacion posterior.
- Moderacion de contenido en video en directo: detectar y recordar infracciones ocurridas en el prefijo del stream sin mantener todos los fotogramas en memoria visual.
- Investigacion en comprension de video: servir como checkpoint de referencia para evaluar tecnicas de memoria textual frente a contexto visual largo en benchmarks como OVO-Bench y StreamingBench.
- Automatizacion de resumenes de reuniones o clases grabadas: responder preguntas sobre lo tratado anteriormente en la sesion usando los captions como memoria comprimida.

## Benchmarks y rendimiento

Resultados publicados en el paper (tablas 1 y 2):

| Benchmark | Metrica | StreamDuo-4B | StreamDuo-8B |
|---|---|---|---|
| OVO-Bench | Overall (media de Backward Tracing y Real-Time Visual Perception) | 72,65 % | 74,51 % |
| StreamingBench | Accuracy sobre 2.498 preguntas (segun la model card, datos parciales) | no disponible | no disponible |

La model card indica que OVO-Bench Overall es la media de las puntuaciones de Backward Tracing y Real-Time Visual Perception, con igual peso por tarea dentro de cada track. Los resultados detallados por tarea de StreamingBench no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17,5 GB para los pesos mas overhead de activaciones y KV cache; se recomienda al menos 24 GB de VRAM para inferencia comoda.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) puede alojar el checkpoint BF16 con margen limitado.
- No cabe en GPUs consumer de 16 GB o menos en BF16 sin cuantizacion, y no se documentan cuantizaciones alternativas.
- Opciones de despliegue: transformers con `Qwen3VLForConditionalGeneration` y `AutoProcessor`; el repositorio incluye un demo de inferencia (`inference/demo.py`) con requirements propios. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StreamDuo-8B | 8,77 B | no disponible | Streaming video QA con memoria de captions | no disponible | Hugging Face (VCLab-PolyU/StreamDuo-8B) |
| Qwen3-VL-8B-Instruct | 8 B (aprox.) | no disponible | Vision-lenguaje general | no disponible | Hugging Face (Qwen/Qwen3-VL-8B-Instruct) |
| StreamDuo-4B | 4 B (aprox.) | no disponible | Streaming video QA (version reducida) | no disponible | Hugging Face (VCLab-PolyU/StreamDuo-4B) |

StreamDuo-8B es un ajuste fino de Qwen3-VL-8B-Instruct, por lo que hereda su arquitectura y capacidades generales, especializandose en memoria historica para video en streaming. Frente a StreamDuo-4B, la version 8B obtiene 74,51 % frente a 72,65 % en OVO-Bench Overall. No se dispone de datos comparativos con otros modelos de video streaming en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial; es imprescindible verificar los terminos antes de desplegar en produccion.
- Solo soporta ingles (`language: en`); no se documenta capacidad multilingue.
- La memoria historica depende de la calidad de los captions generados por el writer; errores en la descripcion de fotogramas pasados se propagan a la respuesta final.
- La ventana de memoria historica esta limitada a 16 fotogramas muestreados uniformemente, por lo que eventos breves entre muestras pueden perderse.
- La vista actual se limita a 4 fotogramas recientes a 1 fps, lo que puede ser insuficiente para acciones rapidas.
- Riesgo de alucinacion inherente a modelos de vision-lenguaje, especialmente cuando la memoria de captions no contiene la informacion preguntada.
- El pipeline de inferencia requiere ejecutar el writer de captions y el reader, lo que anade latencia frente a una inferencia multimodal directa.
- El modelo se distribuye en BF16 sin cuantizaciones documentadas, lo que limita su despliegue en hardware consumer de gama media.
- El campo `inference: false` en los metadatos de la model card indica que la inferencia no esta habilitada en el Hub; es necesario descargar el checkpoint y ejecutarlo localmente.

## Enlaces

- Hugging Face: https://huggingface.co/VCLab-PolyU/StreamDuo-8B
- Paper (arXiv): https://arxiv.org/abs/2612.26075
- Project page: https://polyu-vclab.github.io/StreamDuo-page/
- Resultados y ablaciones: https://polyu-vclab.github.io/StreamDuo-page/#results
- Demo (Finales NBA 2022): https://polyu-vclab.github.io/StreamDuo-page/?demo=finals#demo
- Demo (The Secret Life of Walter Mitty): https://polyu-vclab.github.io/StreamDuo-page/?demo=pilot#demo
- GitHub: https://github.com/PolyU-VCLab/StreamDuo
- Instrucciones de evaluacion: https://github.com/PolyU-VCLab/StreamDuo/blob/main/docs/EVALUATION.md
- Dataset StreamDuo-56K: https://huggingface.co/datasets/VCLab-PolyU/StreamDuo-56K
- Modelo StreamDuo-4B: https://huggingface.co/VCLab-PolyU/StreamDuo-4B
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
