# open-edge-platform/llava-v1.6-mistral-7b-hf-int4-ov-dls-sample

## Resumen

LLaVA-v1.6-Mistral-7B INT4 (OpenVINO) es una distribucion pre-cuantizada del modelo vision-lenguaje LLaVA-v1.6-Mistral-7B, empaquetada por open-edge-platform (Intel) como Intermediate Representation (IR) de OpenVINO con pesos comprimidos a INT4 mediante NNCF. El modelo base combina un encoder visual (CLIP) con el LLM Mistral-7B y sigue la arquitectura LLaVA-NeXT, orientada a comprension imagen-texto y descripcion de video en lenguaje natural. Esta variante concreta esta pensada para ejecutarse directamente con OpenVINO GenAI y con el pipeline de Intel DLStreamer, sin necesidad de exportar ni cuantizar localmente.

El caso de uso declarado por el autor es la descripcion automatica de video en entornos de ciudad inteligente: dada una secuencia de una camara de trafico y un prompt en lenguaje natural, el modelo genera subtitulos continuos describiendo vehiculos, peatones y flujo de trafico. Los dispositivos soportados son CPU y GPU; la NPU no esta soportada. El repositorio es un sample de despliegue (tamano 0.0 GB, 49 descargas), no los pesos completos: el script de descarga obtiene el IR INT4 de 3.93 GB desde `OpenVINO/llava-v1.6-mistral-7b-hf-int4-ov`.

La relevancia actual radica en que ofrece un VLM de 7B en INT4 listo para inferencia en hardware Intel sin pasos de conversion, con licencia MIT y un ejemplo funcional de integracion con OpenVINO GenAI y DLStreamer. Esta orientado a despliegues edge y de servidor con aceleracion Intel, y su idioma declarado es unicamente el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje LLaVA-NeXT: encoder visual CLIP + LLM Mistral-7B (transformer decoder) |
| Parametros totales | 7B (LLM base Mistral-7B; total del VLM no detallado en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos con NNCF); solo se distribuye INT4 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (INT4, ~3.93 GB); no se distribuyen safetensors ni GGUF en este repo |
| Framework de inferencia | OpenVINO GenAI |
| Hardware soportado | CPU y GPU (NPU no soportada) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 0.0 GB (sample; los pesos se descargan aparte) |

## Arquitectura y entrenamiento

El modelo base es LLaVA-v1.6-Mistral-7B, un VLM de tipo LLaVA-NeXT que acopla un encoder visual CLIP a un decoder Mistral-7B para tareas de comprension imagen-texto. Esta distribucion no reentrena el modelo: parte del checkpoint `llava-hf/llava-v1.6-mistral-7b-hf` y aplica cuantizacion INT4 de pesos con NNCF para producir un IR de OpenVINO ejecutable directamente con OpenVINO GenAI. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica de esta variante es el empaquetado: pesos pre-cuantizados a INT4 en formato IR, descarga directa del artefacto de 3.93 GB y ejecucion sin exportacion ni cuantizacion local. El sample incluye integracion con OpenVINO GenAI (`VLMPipeline`) y con Intel DLStreamer para procesar video y superponer subtitulos sobre los fotogramas, con un `FRAME_STRIDE` configurable (15 en el ejemplo) y `max_new_tokens` de 40. No se mencionan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Descripcion de imagenes y video en lenguaje natural a partir de un prompt libre.
- Comprension visual de escenas urbanas: vehiculos, peatones, flujo de trafico y actividad en intersecciones.
- Generacion de subtitulos continuos sobre secuencias de video (captioning por fotogramas con stride configurable).
- Responder a prompts de pregunta visual sobre fotogramas individuales.
- Inferencia en CPU y GPU mediante OpenVINO GenAI.
- Integracion con Intel DLStreamer para pipelines de video.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking, vision, audio: vision si; thinking y audio no disponibles.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo describe en tiempo real el trafico y las intersecciones a partir del stream de una camara, generando texto natural que puede registrarse o mostrarse al operador.
- Triaje y monitorizacion de incidentes: ante escenas anormales en la calle, el modelo produce una descripcion automatica que ayuda a clasificar el evento antes de la revision humana.
- Analisis de trafico: registro multimodal de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra, con salida textual apta para agregacion y busqueda.
- Asistencia al operador: pregunta-respuesta visual conversacional sobre feeds de camara en directo, usando el prompt en lenguaje natural para consultar detalles de la escena.
- Procesamiento de video en edge con DLStreamer: el IR INT4 se integra en pipelines de Intel DLStreamer sobre CPU o GPU, sin pasos de conversion, adecuado para despliegues en infraestructura Intel existente.
- Generacion de subtitulos y metadatos para archivos de video: el sample recorre `test_video.mp4` con un stride de 15 fotogramas y superpone el subtitulo generado, util para indexar y anotar grabaciones.
- Prototipado rapido de VLM en OpenVINO: al descargarse ya cuantizado, sirve para validar pipelines de vision-lenguaje en hardware Intel con un coste de integracion minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos INT4 de aproximadamente 3.93 GB, lo que reduce el espacio en disco y la huella de memoria frente al checkpoint en precision completa.
- Dispositivos soportados: CPU y GPU. La NPU no esta soportada.
- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del artefacto INT4 (3.93 GB) da una referencia del orden de magnitud de los pesos, sin cifra oficial de memoria total en ejecucion.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; el sample usa `DEVICE = "GPU"` con OpenVINO.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: OpenVINO GenAI (`VLMPipeline`) e Intel DLStreamer. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El sample usa `max_new_tokens = 40` y `FRAME_STRIDE = 15` para limitar el coste por fotograma.
- Requisitos de software: Python 3.11+ y FFmpeg para transcodificar el video de ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaVA-v1.6-Mistral-7B INT4 (OpenVINO) | 7B (LLM) | no disponible | INT4 (NNCF) | MIT | OpenVINO IR en este repo / HF OpenVINO |
| llava-v1.6-mistral-7b-hf (base) | 7B (LLM) | no disponible | FP16/BF16 (PyTorch) | no disponible en la informacion proporcionada | Hugging Face (llava-hf) |
| OpenVINO/llava-v1.6-mistral-7b-hf-int4-ov | 7B (LLM) | no disponible | INT4 | no disponible en la informacion proporcionada | Hugging Face (OpenVINO) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para establecer una comparacion de rendimiento.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; no se declaran otros idiomas.
- No soporta NPU; unicamente CPU y GPU.
- Solo se distribuye en INT4, lo que puede implicar perdida de calidad frente al modelo en precision completa.
- Riesgo de alucinacion inherente a los modelos vision-lenguaje: las descripciones pueden incluir objetos o acciones no presentes en la escena.
- El repositorio es un sample de despliegue (0.0 GB), no los pesos: es necesario ejecutar el script de descarga para obtener el IR de 3.93 GB.
- El sample de OpenVINO GenAI limita la generacion a 40 tokens nuevos y procesa un fotograma cada 15, lo que condiciona la granularidad de las descripciones.
- La validacion se realizo con el stack de desarrollo RC1, segun la model card; conviene revisar la matriz de soporte de dispositivos antes de desplegar.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de copyright y licencia.
- No se detallan sesgos conocidos ni el dataset de entrenamiento del modelo base en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/open-edge-platform/llava-v1.6-mistral-7b-hf-int4-ov-dls-sample
- Modelo base: https://huggingface.co/llava-hf/llava-v1.6-mistral-7b-hf
- IR INT4 de OpenVINO: https://huggingface.co/OpenVINO/llava-v1.6-mistral-7b-hf-int4-ov
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
