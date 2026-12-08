# open-edge-platform/qwen3.5-2B-int4-ov-dls-sample

## Resumen

Qwen3.5-2B INT4 (OpenVINO) es una distribucion optimizada del modelo vision-lenguaje Qwen3.5-2B de Alibaba, publicada por open-edge-platform (Intel) para su uso en analitica de video en el borde. El paquete incluye los pesos ya comprimidos a INT4 mediante NNCF y convertidos a representacion intermedia (IR) de OpenVINO, de modo que puede ejecutarse directamente con OpenVINO GenAI sin pasos adicionales de exportacion o cuantizacion. El objetivo declarado es la descripcion automatica en lenguaje natural de escenas de trafico urbano en entornos de ciudad inteligente.

El modelo base es un VLM compacto de 2B parametros que equilibra razonamiento visual y generacion rapida de tokens, pensado para analitica de video de alto rendimiento en hardware de borde. Esta distribucion concreta esta orientada a su integracion en Intel DLStreamer y OpenVINO GenAI, con soporte para CPU y GPU (la NPU no esta soportada). El repositorio incluye scripts de descarga, un ejemplo de inferencia en Python y un video de prueba de 10 segundos.

La relevancia actual radica en la combinacion de un modelo multimodal pequeno con un runtime de inferencia optimizado para hardware Intel, lo que permite desplegar capacidades de vision-lenguaje en infraestructura de videovigilancia existente sin GPUs de datacenter. La licencia MIT facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (transformer multimodal); detalles internos no disponibles |
| Parametros totales | 2B (segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos con NNCF) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (INT4), con tokenizer y detokenizer OpenVINO |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Qwen3.5-2B en la informacion proporcionada. Se trata de un modelo vision-lenguaje que procesa imagenes (frames de video) junto con un prompt en lenguaje natural y genera texto descriptivo. La distribucion de open-edge-platform no modifica la arquitectura: aplica cuantizacion INT4 sobre los pesos mediante NNCF y los convierte a IR de OpenVINO para inferencia con OpenVINO GenAI.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card tampoco detalla innovaciones tecnicas especificas mas alla de la propia optimizacion de inferencia (cuantizacion INT4 y runtime OpenVINO). El paquete incluye la re-conversion del tokenizer si la version incluida es mas reciente que el runtime activo, un detalle operativo relevante para el despliegue.

## Capacidades

- Descripcion de video en lenguaje natural: genera subtitulos continuos sobre vehiculos, peatones y flujo de trafico a partir de frames de video y un prompt de texto.
- Comprension de imagenes: al ser un modelo image-text-to-text, responde a prompts sobre el contenido visual de una imagen.
- Generacion de texto libre: produce descripciones abiertas, no limitadas a un conjunto cerrado de etiquetas.
- Procesamiento por frames: el ejemplo oficial muestrea frames con un stride configurable (15 en el ejemplo) y ejecuta inferencia sobre cada uno.
- Integracion con DLStreamer: soporte para el elemento `gvagenai` en pipelines de analitica de video de Intel.
- Capacidades multilingues: limitadas a ingles segun los metadatos del modelo.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo thinking, audio ni matematicas avanzadas.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo describe en tiempo real intersecciones y trafico urbano a partir de camaras de videovigilancia, generando subtitulos superpuestos en los frames que un operador puede leer directamente.
- Triaje de incidentes: ante escenas anormales en la calle, el modelo produce descripciones automaticas que permiten priorizar la revision humana sin que un operador observe todas las camaras.
- Analisis de trafico: registro multimodal de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra, util para informes agregados de movilidad.
- Asistencia a operadores: preguntas y respuestas visuales conversacionales sobre feeds de camara en directo, permitiendo consultar el estado de una escena mediante lenguaje natural.
- Despliegue en borde con CPU/GPU Intel: al ejecutarse con OpenVINO GenAI en CPU y GPU, puede integrarse en equipos de campo sin GPU dedicada de datacenter.
- Pipelines de analitica de video con DLStreamer: integracion del elemento `gvagenai` en cadenas de procesamiento GStreamer para enriquecer detecciones existentes con descripciones textuales.
- Prototipado rapido de aplicaciones VLM: el paquete incluye script de descarga, video de prueba y ejemplo en Python, lo que reduce el tiempo hasta la primera inferencia funcional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos INT4 ocupan aproximadamente 1,99 GB, por lo que se requiere al menos esa cantidad de memoria mas overhead del runtime y de las activaciones.
- GPU recomendadas: no se especifican modelos concretos; la model card indica soporte para GPU y CPU de Intel. La NPU no esta soportada.
- GPU de consumo: es plausible que quepa en GPUs de consumo con 4 GB o mas de memoria, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: OpenVINO GenAI (`VLMPipeline`) y DLStreamer (elemento `gvagenai`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo usa `max_new_tokens = 40` y un `FRAME_STRIDE` de 15, lo que sugiere procesamiento muestreado mas que frame a frame.
- Requisitos de software: Python 3.11+, FFmpeg y el stack de runtime OpenVINO indicado en la documentacion del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B INT4 (OpenVINO) | 2B | no disponible | OpenVINO IR INT4 | MIT | Distribucion optimizada para CPU/GPU Intel |
| Qwen3.5-2B (base, Alibaba) | 2B | no disponible | PyTorch/Transformers | no disponible en la informacion | Modelo original sin cuantizar |
| OpenVINO/Qwen3.5-2B-int4-ov | 2B | no disponible | OpenVINO IR INT4 | no disponible en la informacion | Build INT4 de referencia usado por esta distribucion |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte para ingles; las descripciones en castellano no estan garantizadas.
- Ambito restringido: la distribucion esta orientada a descripcion de video de ciudad inteligente; su comportamiento fuera de ese dominio no esta validado.
- NPU no soportada: solo CPU y GPU, lo que limita el despliegue en algunos aceleradores Intel de borde.
- Riesgo de alucinacion: como todo VLM generativo, puede describir objetos o eventos inexistentes en la escena; no debe usarse como unica fuente para decisiones criticas de seguridad.
- Sesgos: no se documentan en la informacion disponible; al ser un modelo entrenado con datos de internet, es probable que herede sesgos de esos datos.
- Dependencia del runtime: el tokenizer incluido puede requerir re-conversion si el runtime OpenVINO activo es mas antiguo, y el elemento `gvagenai` puede fallar al cargarlo sin ese paso.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base de Alibaba, no detalladas en la informacion proporcionada.
- Fecha de publicacion: el repositorio figura creado en noviembre de 2026, lo que puede indicar una version preliminar o de muestra.

## Enlaces

- Hugging Face: https://huggingface.co/open-edge-platform/qwen3.5-2B-int4-ov-dls-sample
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Build INT4 de referencia: https://huggingface.co/OpenVINO/Qwen3.5-2B-int4-ov
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
