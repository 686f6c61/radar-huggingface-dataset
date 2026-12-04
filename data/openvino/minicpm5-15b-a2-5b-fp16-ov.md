# OpenVINO/MiniCPM5-15B-A2.5B-fp16-ov

## Resumen

MiniCPM5-15B-A2.5B-fp16-ov es la conversión al formato OpenVINO IR (Intermediate Representation) del modelo MiniCPM5-15B-A2.5B, desarrollado originalmente por OpenBMB. Esta versión la publica OpenVINO, el equipo de Intel detrás del toolkit de inferencia homónimo, y su objetivo es permitir la ejecución del modelo en hardware Intel (CPU y GPU integradas o dedicadas) sin necesidad de GPUs NVIDIA. El modelo es un transformer de tipo mixture-of-experts (MoE) con 15.000 millones de parámetros totales y aproximadamente 2.500 millones activos por token, lo que lo sitúa en la categoría de modelos eficientes en cómputo.

La relevancia de esta ficha radica en que se trata de una conversión experimental: la propia model card advierte que no ha sido validada completamente con OpenVINO y que requiere versiones de desarrollo (nightly) de OpenVINO, Optimum Intel y OpenVINO GenAI. Está pensada para entornos de evaluación y prototipado sobre hardware Intel, no para producción estable. El modelo base está entrenado principalmente para inglés y chino, y se distribuye bajo licencia Apache 2.0.

El repositorio ocupa 30 GB en precisión fp16, lo que refleja el peso de los 15B parámetros en coma flotante de 16 bits. La arquitectura MoE permite que, pese al tamaño total, el coste de inferencia por token sea el de un modelo de ~2.5B, lo que facilita su despliegue en equipos con recursos moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts (MoE), etiqueta `minicpm5_moe` |
| Parametros totales | 15.000 millones (15B) |
| Parametros activos | 2.500 millones (2.5B) aproximadamente |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (esta version); el modelo base puede admitir otras, no disponible en la informacion |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF en este repo) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B emplea una arquitectura transformer con mezcla de expertos (MoE), en la que solo se activan aproximadamente 2.500 millones de parámetros por token de los 15.000 millones totales. Esta configuración busca mantener la calidad de un modelo de mayor tamaño reduciendo el coste computacional por paso de decodificación. La model card de esta conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información correspondería a la model card original de OpenBMB, que no se ha incluido en la información proporcionada.

La innovación principal de esta ficha no está en el entrenamiento, sino en el formato de despliegue: la conversión a OpenVINO IR permite ejecutar el modelo con el runtime de Intel, con soporte para caché KV cuantizada (i8 en GPU, con modo `BY_TOKEN`) y ejecución en CPU o GPU. La model card advierte que en GPU el uso de caché KV por defecto en u4 puede degradar la fiabilidad del tool calling, por lo que recomienda i8. No se dispone de información sobre decodificación especulativa ni mecanismos de atención lineal en esta conversión.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a preguntas en inglés y chino.
- Soporte de tool calling / function calling, con la advertencia de que en GPU conviene usar caché KV i8 para mayor fiabilidad.
- Capacidades de agente y razonamiento multi-paso, evidenciadas por el notebook oficial "Local tool calling with MiniCPM5 and OpenVINO".
- Ejecución en CPU y GPU mediante OpenVINO GenAI y Optimum Intel.
- No se documentan en la información disponible capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Asistente conversacional local en equipos Intel: el modelo puede gestionar diálogos multi-turno mediante `ChatHistory` en OpenVINO GenAI, ejecutándose en CPU sin GPU dedicada, lo que lo hace adecuado para portátiles y estaciones de trabajo con hardware Intel.
- Tool calling en local para agentes: el notebook oficial demuestra la integración de MiniCPM5 con OpenVINO para llamadas a herramientas; es adecuado para prototipos de agentes que consultan APIs o ejecutan funciones sin depender de la nube.
- Prototipado de aplicaciones en chino e inglés: al soportar ambos idiomas, sirve para asistentes bilingües en entornos empresariales con presencia en mercados asiáticos y anglosajones.
- Evaluación de hardware Intel para despliegue de LLM: sirve para medir latencia y throughput de un MoE de 15B/2.5B activos en CPU o GPU integrada antes de decidir una arquitectura de despliegue.
- Generación de texto en pipelines de CI/CD: la API de Optimum Intel permite integrar el modelo en scripts de Python para tareas de generación, resumen o clasificación en procesos automatizados.
- Investigación sobre eficiencia de MoE: al ser una conversión experimental, es útil para estudiar el comportamiento de modelos MoE bajo el runtime de OpenVINO y comparar con otras precisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 30 GB en fp16, por lo que la inferencia requiere al menos ~30 GB de memoria (RAM o VRAM) para cargar los pesos completos; no se dispone de cifras de cuantización alternativa.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona ejecución en GPU (device "GPU") y CPU (device "CPU") mediante OpenVINO, sin detallar modelos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: OpenVINO GenAI (`openvino_genai.LLMPipeline`) y Optimum Intel (`OVModelForCausalLM`); requiere OpenVINO nightly 2027.0.0.dev20261202 o superior, Optimum Intel desde `main` y `transformers==5.25.1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de la misma categoría (MoE de ~15B con ~2.5B activos), por lo que no es posible establecer una comparativa rigurosa sin inventar cifras.

## Limitaciones y advertencias

- Modelo experimental: la model card advierte que no ha sido validado completamente con OpenVINO y que usa versiones de desarrollo de Optimum Intel y OpenVINO GenAI; no es recomendable para producción estable.
- Requiere versiones nightly: OpenVINO 2027.0.0.dev20261202 o superior, Optimum Intel desde `main` y `transformers==5.25.1`, lo que implica dependencias frágiles y posible rotura entre versiones.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- En GPU, la caché KV por defecto en u4 puede hacer el tool calling poco fiable; se recomienda i8 con modo `BY_TOKEN`. La CPU no soporta i8.
- Riesgo de alucinación y sesgos: no se detallan en esta conversión; la model card remite a la del modelo original de OpenBMB.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental del artefacto OpenVINO traslada el riesgo de estabilidad al usuario.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenVINO/MiniCPM5-15B-A2.5B-fp16-ov
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Creador original (OpenBMB): https://huggingface.co/openbmb
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- Inferencia con Optimum Intel: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-optimum-intel.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentación de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Notebook de tool calling local con MiniCPM5: https://github.com/openvinotoolkit/openvino_notebooks/tree/latest/notebooks/minicpm5-agent
- OpenVINO Notebooks: https://github.com/openvinotoolkit/openvino_notebooks
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
