# open-edge-platform/llava-v1.6-mistral-7b-hf-int4-ov-dls

## Resumen

LLaVA-v1.6-Mistral-7B INT4 (OpenVINO) es una distribucion pre-cuantizada del modelo vision-lenguaje LLaVA-NeXT basado en Mistral-7B, publicada por open-edge-platform (Intel) para su uso con OpenVINO GenAI y DLStreamer. El modelo original combina un codificador visual con un LLM Mistral-7B para tareas de comprension imagen-texto, y esta version lo empaqueta en formato OpenVINO IR con pesos comprimidos a INT4 mediante NNCF, de modo que puede descargarse y ejecutarse directamente sin pasos adicionales de exportacion o cuantizacion.

El caso de uso destacado en la model card es la descripcion automatica de video en entornos de ciudad inteligente: dada una secuencia de una camara de trafico y un prompt en lenguaje natural, el modelo genera subtitulos de texto continuos describiendo vehiculos, peatones y flujo de trafico. El paquete incluye scripts de ejemplo tanto para OpenVINO GenAI como para Intel DLStreamer, que procesan el mismo video de prueba y superponen los subtitulos sobre los fotogramas.

La relevancia de esta ficha radica en que ofrece una via de despliegue lista para produccion en CPU y GPU (sin soporte de NPU) con un modelo multimodal de 7B en apenas 3,93 GB de pesos INT4, lo que lo hace viable en hardware de borde y estaciones de trabajo sin GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (LLaVA-NeXT: codificador visual + LLM Mistral-7B) |
| Parametros totales | 7B (LLM base Mistral-7B; parametros del codificador visual no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos con NNCF) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (INT4), distribuido via OpenVINO GenAI |

## Arquitectura y entrenamiento

El modelo base es LLaVA-v1.6-Mistral-7B (LLaVA-NeXT), un vision-language model que acopla un codificador visual a un LLM Mistral-7B para tareas de comprension imagen-texto. Esta distribucion concreta no reentrena el modelo: parte del build pre-cuantizado `OpenVINO/llava-v1.6-mistral-7b-hf-int4-ov`, en el que los pesos se comprimen a INT4 mediante NNCF (Neural Network Compression Framework) y se serializan como OpenVINO Intermediate Representation. El resultado se carga directamente con `openvino_genai.VLMPipeline` sin exportacion ni cuantizacion local.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en la informacion proporcionada. La model card tampoco detalla innovaciones de decodificacion especulativa ni mecanismos de atencion alternativos; se limita a describir el pipeline de inferencia multimodal (imagen + prompt de texto) y el soporte de dispositivos CPU y GPU.

## Capacidades

- Generacion de descripciones en lenguaje natural de contenido visual (imagenes y fotogramas de video).
- Respuesta a prompts libres en lenguaje natural sobre la escena, incluyendo preguntas sobre vehiculos, peatones y actividad.
- Descripcion de video mediante muestreo de fotogramas (el ejemplo usa un stride de 15 fotogramas) y generacion periodica de subtitulos.
- Vision-lenguaje zero-shot: la model card lo describe como modelo multimodal con razonamiento zero-shot fuerte.
- Integracion con OpenVINO GenAI (`VLMPipeline`) y con Intel DLStreamer para pipelines de video.
- Soporte de prompt en ingles; no se declaran capacidades multilingues adicionales.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo thinking, audio ni matematicas/codigo especializados.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo procesa fotogramas de camaras de trafico y genera descripciones continuas de la escena, adecuado porque combina vision y lenguaje en un unico paso de inferencia sobre CPU/GPU.
- Triaje y monitorizacion de incidentes: ante escenas de calle anomalas, el modelo produce descripciones textuales que pueden registrarse o alertar a operadores, gracias a su capacidad de responder a prompts libres sobre el contenido visual.
- Analisis de trafico: genera registros multimodales de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra, integrable en pipelines de video con DLStreamer.
- Asistencia a operadores: permite pregunta-respuesta visual conversacional sobre feeds de camara en directo, usando el mismo pipeline de generacion con imagen y prompt.
- Anotacion automatica de video: los subtitulos generados pueden superponerse sobre los fotogramas (como hace el ejemplo) para revision humana o archivado.
- Prototipado en hardware de borde: al estar cuantizado a INT4 (3,93 GB) y soportar CPU y GPU, permite desplegar un VLM de 7B en estaciones sin aceleradores de datacenter.
- Integracion en pipelines de vision existentes: el paquete incluye scripts de descarga y ejemplos para OpenVINO GenAI y DLStreamer, lo que facilita incorporarlo a flujos de procesamiento de video ya establecidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dispositivos soportados: CPU y GPU. NPU no soportado.
- Pesos INT4: 3,93 GB para el IR de OpenVINO, lo que reduce el espacio en disco y la huella de memoria frente al modelo en precision completa.
- VRAM estimada para inferencia: no disponible de forma explicita; el tamano de pesos (3,93 GB) da una referencia de partida, pero la memoria total depende del contexto, del codificador visual y del runtime.
- GPU recomendadas: no especificadas en la informacion disponible; el ejemplo usa `DEVICE = "GPU"` con OpenVINO y cache de compilacion (`CACHE_DIR`), sin detallar modelos concretos.
- Cabe en GPU consumer: no confirmado en la informacion disponible, aunque el tamano INT4 lo hace plausible; verificar con el device support matrix del repositorio.
- Opciones de despliegue: OpenVINO GenAI (`VLMPipeline`) e Intel DLStreamer; requiere Python 3.11+ y FFmpeg para transcodificar el video de ejemplo.
- Latencia y throughput: no disponibles. El ejemplo limita `max_new_tokens` a 40 y procesa un fotograma cada 15 (`FRAME_STRIDE = 15`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LLaVA-v1.6-Mistral-7B INT4 (OpenVINO) | 7B (LLM) | no disponible | OpenVINO IR INT4 | MIT | Pre-cuantizado, CPU/GPU, sin NPU |
| llava-v1.6-mistral-7b-hf (original) | 7B (LLM) | no disponible | PyTorch/safetensors | no disponible en la informacion | Modelo base en precision original |
| OpenVINO/llava-v1.6-mistral-7b-hf-int4-ov | 7B (LLM) | no disponible | OpenVINO IR INT4 | no disponible en la informacion | Build INT4 del que deriva esta distribucion |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- No soporta NPU; el despliegue queda restringido a CPU y GPU.
- Modelo de 7B con riesgo inherente de alucinacion en descripciones visuales; las descripciones generadas deben validarse en contextos de vigilancia o seguridad.
- No se documentan sesgos conocidos en la informacion disponible; al ser un VLM entrenado sobre datos web, es esperable un sesgo no cuantificado.
- La licencia es MIT, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base y del build INT4 de origen.
- El ejemplo limita la generacion a 40 tokens nuevos, lo que produce descripciones breves; para descripciones mas ricas habria que ajustar la configuracion.
- El procesamiento se hace por fotogramas muestreados (stride), no sobre el video completo, por lo que puede perderse informacion entre muestras.
- Requiere Python 3.11+ y FFmpeg; el stack validado es el RC1 de desarrollo, segun la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-edge-platform/llava-v1.6-mistral-7b-hf-int4-ov-dls
- Modelo base: https://huggingface.co/llava-hf/llava-v1.6-mistral-7b-hf
- Build INT4 de OpenVINO: https://huggingface.co/OpenVINO/llava-v1.6-mistral-7b-hf-int4-ov
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
