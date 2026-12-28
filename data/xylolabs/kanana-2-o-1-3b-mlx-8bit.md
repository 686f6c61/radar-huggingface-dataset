# Xylolabs/kanana-2-o-1.3b-MLX-8bit

## Resumen

kanana-2-o-1.3b-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo multimodal kanana-2-o-1.3b, desarrollado originalmente por Kakao (kakaocorp) y adaptado por Xylolabs para ejecucion en Apple Silicon. El modelo base es un modelo omnimodal compacto de unos 1.53B parametros que entiende texto, imagen y audio, y responde en texto, con soporte para coreano e ingles.

La version cuantizada reduce el peso total a 1.58 GB (el repositorio ocupa 1.6 GB) manteniendo una alta fidelidad respecto al BF16 original. Se distribuye en formato safetensors con la libreria mlx-lm (>= 0.31.3) y esta pensada para caber en cualquier Mac con Apple Silicon de 8 GB o mas de memoria unificada, permitiendo contextos de 32K o superiores.

Su relevancia actual radica en que acerca un modelo multimodal con transcripcion de voz multihablante, comprension de documentos e imagenes y tool calling a hardware de consumo Apple, sin necesidad de GPU dedicadas ni despliegues en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM kanana-2-1.3b-instruct + encoder de vision tiny + encoder de audio tiny) |
| Parametros totales | ~1.53B (1.29B LLM + 98.7M vision encoder + 6.8M vision projector + 122M audio encoder + 11M audio projector) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K+ (segun la model card, soporta contextos de 32K o mas) |
| Tipos de cuantizacion | 8-bit (esta version); el autor publica tambien versiones de 6-bit, 4-bit y 3-bit |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License Agreement (licencia "other", con restricciones adicionales) |
| Formato de pesos | MLX safetensors (libreria mlx-lm >= 0.31.3) |

## Arquitectura y entrenamiento

El modelo base combina un LLM de 1.29B parametros (kanana-2-1.3b-instruct) con dos encoders ligeros: un encoder de vision tiny de 98.7M parametros con un projector MLP de fusion de parches 2x2 (6.8M), y un encoder de audio tiny de 122M parametros con un projector C-Abstractor 1-D (11M). El modelo resultante procesa texto, imagen y audio de forma conjunta en una sola peticion y genera respuestas en texto.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La cuantizacion realizada por Xylolabs aplica 8-bit con grupo de 64 (`g64`) a las proyecciones del decodificador de texto, a `embed_tokens` y a `lm_head`, mientras que las capas de normalizacion permanecen en BF16. Segun la model card, esta configuracion logra una divergencia KL de 0.001099 en WikiText-2 respecto al BF16 y un 97.51% de coincidencia top-1.

## Capacidades

- Generacion de texto conversacional en coreano e ingles, con soporte de chat multi-turno.
- Comprension de imagenes y documentos: descripcion de imagenes, respuesta a preguntas sobre fotos o documentos.
- Reconocimiento automatico de voz (ASR) con transcripcion en streaming, emitiendo bloques cortos de texto para baja latencia.
- Traduccion entre coreano e ingles en streaming a partir de audio.
- Transcripcion multihablante: hasta 7 hablantes y hasta 20 minutos de audio, con etiquetas de hablante y marcas de tiempo.
- Preguntas y respuestas habladas (spoken question answering): el usuario pregunta por voz sobre una imagen o documento y el modelo responde en texto.
- Tool calling (function calling) tanto desde peticiones escritas como habladas, mediante la interfaz estandar `tools` de OpenAI.
- Capacidad multimodal combinada: una sola peticion puede incluir texto, imagen y audio simultaneamente.

## Casos de uso

- Atencion al cliente automatizada en coreano e ingles: el modelo gestiona conversaciones multi-turno con hasta 32K tokens de contexto, manteniendo el hilo de la conversacion y consultando sistemas externos mediante tool calling.
- Transcripcion de reuniones y reuniones multihablante: con capacidad para hasta 7 hablantes y 20 minutos de audio, etiquetando hablantes y marcas de tiempo, util para generar actas automaticas.
- Subtitulado y traduccion en directo: la transcripcion y traduccion en streaming entre coreano e ingles permiten generar subtitulos de baja latencia en videos o retransmisiones.
- Asistentes de accesibilidad: preguntas habladas sobre imagenes o documentos (por ejemplo, leer un recibo o describir una foto) con respuesta en texto, apropiado para usuarios con dificultades visuales.
- Procesamiento de documentos en movil o portatil: extraccion de informacion de capturas o fotos de documentos gracias al encoder de vision y al contexto largo, ejecutandose localmente en un Mac.
- Automatizacion de voz en agentes: combinacion de ASR, tool calling y generacion de texto para invocar funciones desde peticiones habladas en asistentes de voz locales.
- Prototipado multimodal en desarrollo: al caber en Macs de 8 GB, sirve para probar flujos multimodal locales sin coste de API ni GPU dedicada.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion respecto al BF16 del modelo base (medidas en mlx-lm 0.31.3), no benchmarks academicos como MMLU o HumanEval.

| Modelo | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1.58 GB | 0.001099 | 97.51% | 0.000655 | 98.43% | 0.000917 | 97.64% | 6/7 |
| Xylolabs MLX 6-bit | 1.27 GB | 0.003622 | 96.49% | 0.003245 | 97.61% | 0.003524 | 96.69% | 6/7 |
| Xylolabs MLX 4-bit | 0.98 GB | 0.033129 | 90.06% | 0.038114 | 90.79% | 0.036385 | 90.10% | 6/7 |
| Xylolabs MLX 3-bit | 0.84 GB | 0.152931 | 79.49% | 0.192692 | 80.83% | 0.160870 | 79.85% | 6/7 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el autor indica que cabe en cualquier Mac con Apple Silicon de 8 GB o mas de memoria unificada, con contextos de 32K+.
- GPU recomendadas: Apple Silicon unicamente (formato MLX); no esta pensado para GPU NVIDIA. Las GPU recomendadas son "no disponibles" en la informacion proporcionada.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon (M1 en adelante) con 8 GB o mas. No cabe en el ecosistema CUDA.
- Opciones de despliegue: mlx-lm (>= 0.31.3) mediante `mlx_lm.generate`; el Model Zoo de Xylolabs dispone de guia de ejecucion propia. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no son compatibles con el formato MLX.
- Latencia y throughput estimados: no disponible. Los datos de la ficha no incluyen mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / plataforma |
|---|---:|---:|---|---|---|
| Xylolabs kanana-2-o-1.3b MLX 8-bit | ~1.53B | 32K+ | ko, en | Kanana Open License | MLX safetensors (Apple Silicon) |
| Xylolabs kanana-2-o-1.3b MLX 6-bit | ~1.53B | 32K+ | ko, en | Kanana Open License | MLX safetensors (1.27 GB) |
| Xylolabs kanana-2-o-1.3b MLX 4-bit | ~1.53B | 32K+ | ko, en | Kanana Open License | MLX safetensors (0.98 GB) |
| kakaocorp/kanana-2-o-1.3b (base) | ~1.53B | 32K+ | ko, en | Kanana Open License | Safetensors BF16 (no MLX) |

Alternativas de otros autores de tamano o tarea comparable: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar centrado en coreano e ingles, el rendimiento fuera de esos idiomas no esta garantizado.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir respuestas incorrectas o inventadas, especialmente en tareas de comprension de imagenes o audio con entradas de baja calidad.
- Limitaciones de contexto o idioma: solo coreano e ingles; la longitud de contexto de 32K+ se menciona pero no se especifica el maximo exacto.
- Transcripcion multihablante acotada a un maximo de 7 hablantes y 20 minutos por audio.
- Restricciones de licencia: la Kanana Open License Agreement impone restricciones adicionales al uso; el uso debe cumplir las leyes aplicables y las Guidelines for Responsible AI de Kakao. Las obligaciones se extienden a terceros que reciban los archivos.
- Plataforma: la cuantizacion MLX solo es ejecutable en Apple Silicon con mlx-lm >= 0.31.3; no funciona en entornos CUDA ni con la mayoria de runtimes de inferencia habituales.
- La cifra de parametros ~1.53B incluye encoders de vision y audio; la cuantizacion a 8-bit afecta solo al decodificador de texto, mientras que los encoders pueden mantener mayor precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Encoder de vision: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Encoder de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/kanana-2-o-1.3b-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Version MLX 6-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit
- Version MLX 4-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Version MLX 3-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- Blog de Kakao sobre kanana-2-o-1.3b: https://tech.kakao.com/posts/853
- Guidelines for Responsible AI de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- Papers referenciados: arXiv:2605.27984 y arXiv:2604.19782 (enlazados en los tags del repositorio)
