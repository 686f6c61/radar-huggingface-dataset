# open-edge-platform/internvl2-2B-int4-ov-dls

## Resumen

InternVL2-2B INT4 (OpenVINO) es una distribucion pre-cuantizada del modelo vision-lenguaje InternVL2-2B de OpenGVLab, empaquetada por open-edge-platform (Intel) como representacion intermedia (IR) de OpenVINO con pesos comprimidos en INT4 mediante NNCF. Su proposito es ejecutar inferencia multimodal de imagen-texto en hardware de borde (CPU y GPU Intel) sin necesidad de exportar ni cuantizar localmente, usando OpenVINO GenAI o Intel DLStreamer.

El caso de uso principal documentado es la descripcion de video en entornos de ciudad inteligente: a partir de un flujo de camara de trafico y un prompt en lenguaje natural, el modelo genera subtitulos continuos sobre vehiculos, peatones y flujo circulatorio. El modelo base es un transformer multimodal de 2.000 millones de parametros con codificador visual y LLM de decodificacion; la version INT4 reduce el peso a aproximadamente 1,44 GB, lo que permite desplegarlo en equipos de borde.

Es relevante porque demuestra un flujo completo de VLM de borde listo para produccion: pesos ya cuantizados, ejemplos funcionales con OpenVINO GenAI y DLStreamer, y licencia MIT, lo que facilita su evaluacion y reutilizacion en proyectos de analitica visual en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador visual + LLM decoder), modelo base InternVL2-2B |
| Parametros totales | 2.000 millones (modelo base InternVL2-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos con NNCF, IR de OpenVINO) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (INT4), libreria openvino |

## Arquitectura y entrenamiento

El modelo es una adaptacion del InternVL2-2B de OpenGVLab, un VLM de arquitectura transformer que combina un codificador de vision con un modelo de lenguaje de decodificacion para tareas de comprension imagen-texto. La version distribuida aqui no se reentrena: se parte del checkpoint PyTorch original y se convierte a OpenVINO Intermediate Representation, comprimiendo los pesos a INT4 con NNCF (Neural Network Compression Framework) para reducir el tamano y acelerar la inferencia en CPU y GPU.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF o DPO. La innovacion tecnica destacable de esta distribucion es el pipeline de cuantizacion y empaquetado: el modelo se descarga ya listo para OpenVINO GenAI y DLStreamer, sin pasos adicionales de exportacion o cuantizacion local. La inferencia se realiza sobre frames de video muestreados (el ejemplo usa un stride de 15 frames) y el modelo genera descripciones de texto libre condicionadas por un prompt.

## Capacidades

- Generacion de descripciones de texto libre a partir de imagenes y frames de video.
- Respuesta a prompts en lenguaje natural sobre el contenido visual (preguntas visuales abiertas).
- Descripcion de escenas urbanas: vehiculos, peatones, flujo de trafico y actividad en calles.
- Procesamiento de video mediante muestreo de frames y generacion periodica de subtitulos.
- Integracion con OpenVINO GenAI (API `VLMPipeline`) y con Intel DLStreamer para pipelines de video.
- Ejecucion en CPU y GPU Intel (NPU no soportado).
- Soporte de tool calling, agentes, razonamiento multi-paso, modo thinking, audio y vision avanzada: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Vigilancia urbana en tiempo real: el modelo procesa frames de camaras de trafico y genera subtitulos continuos sobre vehiculos y peatones, adecuado para despliegue en equipos de borde con GPU o CPU Intel gracias a su peso INT4 de 1,44 GB.
- Triaje de incidentes: ante una escena anomala en la calle, el modelo produce una descripcion textual automatica que puede alimentar sistemas de alerta y monitorizacion de eventos.
- Analisis de trafico: registro multimodal de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra, integrable en pipelines de DLStreamer.
- Asistencia a operadores: preguntas visuales en lenguaje natural sobre feeds de camara en directo, con respuestas generadas por el VLM.
- Pipelines de video con DLStreamer: superposicion de subtitulos generados por el modelo sobre los frames del video, como muestra el ejemplo incluido.
- Prototipado de VLM en borde: evaluacion rapida de un modelo vision-lenguaje pre-cuantizado sin necesidad de exportar pesos ni configurar cuantizacion, util para validar casos de uso antes de escalar.
- Documentacion automatica de escenas: generacion de descripciones textuales de clips de video para indexacion o archivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el IR INT4 ocupa aproximadamente 1,44 GB, por lo que la huella de memoria es reducida y apta para equipos de borde.
- Dispositivos soportados: CPU y GPU Intel; NPU no soportado.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; el ejemplo usa `DEVICE = "GPU"` con OpenVINO, lo que apunta a GPU integradas o discretas Intel compatibles con OpenVINO.
- Cabe en GPU consumer: si, en GPU Intel compatibles con OpenVINO; no hay datos sobre GPU NVIDIA en esta distribucion.
- Opciones de despliegue: OpenVINO GenAI (`VLMPipeline`) e Intel DLStreamer; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el ejemplo configura `max_new_tokens = 40` y muestrea frames con stride de 15, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternVL2-2B INT4 (OpenVINO) | 2B | no disponible | OpenVINO IR INT4 | MIT | Hugging Face (open-edge-platform) |
| InternVL2-2B (OpenGVLab) | 2B | no disponible | PyTorch (Transformers) | no disponible en la informacion | Hugging Face (OpenGVLab) |
| OpenVINO/InternVL2-2B-int4-ov | 2B | no disponible | OpenVINO IR INT4 | no disponible en la informacion | Hugging Face (OpenVINO) |

La diferencia principal de esta distribucion frente al modelo base es el formato pre-cuantizado para OpenVINO y los ejemplos de integracion con DLStreamer y OpenVINO GenAI; frente a la version de OpenVINO, anade el flujo de muestra para descripcion de video en ciudad inteligente.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La cuantizacion INT4 puede degradar la calidad de las descripciones frente al modelo en precision completa; no se publican evaluaciones comparativas.
- NPU no soportado: solo CPU y GPU Intel.
- Riesgo de alucinacion inherente a los VLM al describir escenas visuales; las descripciones deben validarse en aplicaciones criticas.
- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento.
- La licencia MIT permite uso comercial, pero se recomienda revisar la licencia del modelo base InternVL2-2B de OpenGVLab.
- El ejemplo procesa frames con stride de 15 y `max_new_tokens = 40`, lo que limita la granularidad temporal y la longitud de las descripciones; para otros casos habra que ajustar estos parametros.
- La validacion se realizo con un stack de desarrollo RC1; conviene verificar compatibilidad con versiones estables de OpenVINO GenAI y DLStreamer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-edge-platform/internvl2-2B-int4-ov-dls
- Repositorio de muestra: https://huggingface.co/open-edge-platform/internvl2-2B-int4-ov-dls-sample
- Modelo base InternVL2-2B: https://huggingface.co/OpenGVLab/InternVL2-2B
- Version INT4 de OpenVINO: https://huggingface.co/OpenVINO/InternVL2-2B-int4-ov
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Documentacion de inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
