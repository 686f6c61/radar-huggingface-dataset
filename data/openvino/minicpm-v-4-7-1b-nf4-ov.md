# OpenVINO/MiniCPM-V-4.7-1B-nf4-ov

## Resumen

MiniCPM-V-4.7-1B-nf4-ov es la conversion al formato OpenVINO IR del modelo multimodal MiniCPM-V-4.7-1B, desarrollado originalmente por OpenBMB y publicado en este repositorio por el equipo de OpenVINO. Se trata de un modelo de vision-lenguaje de aproximadamente 1.000 millones de parametros, disenado para tareas de image-text-to-text (comprension de imagenes y generacion de texto a partir de ellas) en entornos conversacionales.

La relevancia de esta variante concreta reside en su optimizacion para inferencia en NPU de Intel: los pesos han sido comprimidos a NF4 mediante NNCF (Neural Network Compression Framework) con ratio 1.0 y group_size -1, lo que reduce el tamano del repositorio a 1,3 GB y permite ejecutar el modelo en plataformas Intel Core Ultra Series 3 y Core Series 3 con OpenVINO 2026.5.1 como requisito base.

Frente al modelo original en formato estandar, esta version ofrece un despliegue listo para produccion en hardware cliente con aceleracion NPU, manteniendo la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), segun el modelo base MiniCPM-V-4.7-1B; detalles de arquitectura interna no disponibles en la informacion proporcionada |
| Parametros totales | Aproximadamente 1.000 millones (1B), segun el nombre del modelo |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 (compresion de pesos con NNCF, ratio 1.0, group_size -1); formato OpenVINO IR |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (Intermediate Representation) con pesos comprimidos a NF4 |

## Arquitectura y entrenamiento

El modelo base MiniCPM-V-4.7-1B es un modelo multimodal de tipo vision-lenguaje de aproximadamente 1B de parametros, orientado a la comprension de imagenes y la generacion de respuestas textuales en contexto conversacional. La informacion proporcionada no detalla la arquitectura interna del modelo original (tipo de encoder visual, numero de capas, mecanismo de atencion ni datos de entrenamiento como numero de tokens o composicion del dataset).

La innovacion tecnica de esta variante es la conversion a OpenVINO IR con compresion de pesos NF4 mediante `nncf.compress_weights`, optimizada para ejecucion en NPU. La cuantizacion NF4 con group_size -1 (canal a canal) reduce la huella de memoria del modelo a aproximadamente 1,3 GB, lo que facilita su despliegue en dispositivos con NPU de Intel. No se ha publicado informacion sobre procesos de RLHF, DPO ni tecnicas de decodificacion especulativa en la documentacion disponible.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y conversaciones sobre contenido visual.
- Modo conversacional multi-turno segun el pipeline declarado (`conversational`).
- Inferencia optimizada para NPU de Intel en plataformas Core Ultra Series 3 y Core Series 3.
- Ejecucion mediante OpenVINO GenAI con el pipeline `VLMPipeline`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision: si (procesamiento de imagenes en formato RGB mediante tensores OpenVINO).

## Casos de uso

- Asistentes visuales en PC cliente con NPU: integracion del modelo en aplicaciones de escritorio que responden preguntas sobre imagenes capturadas por el usuario, aprovechando la aceleracion NPU de Intel Core Ultra Series 3 para inferencia local sin dependencia de la nube.
- Accesibilidad para personas con discapacidad visual: descripcion de imagenes en tiempo real desde la camara o el portapapeles, con un modelo de 1B parametros que cabe en 1,3 GB de almacenamiento y se ejecuta en hardware de consumo.
- Clasificacion y etiquetado de imagenes en pipelines de datos: uso del modelo para generar descripciones y etiquetas textuales de imagenes en procesos de curacion de datasets, aprovechando su naturaleza image-text-to-text.
- Analisis de capturas de pantalla en herramientas de soporte tecnico: el modelo puede interpretar capturas de pantalla y generar explicaciones o diagnosticos preliminares en entornos de atencion al usuario.
- Prototipado de aplicaciones multimodales en notebooks: el repositorio incluye un notebook de OpenVINO Notebooks para MiniCPM-V 4.7, lo que facilita la experimentacion y evaluacion rapida del modelo en entornos de desarrollo.
- Inferencia local en dispositivos con restricciones de privacidad: al ejecutarse en NPU local con OpenVINO, el modelo permite procesar imagenes sensibles sin enviar datos a servicios externos, cumpliendo requisitos de privacidad en sectores como salud o documentacion.
- Educacion y demostraciones de IA en el borde: uso del modelo en talleres y demos de IA multimodal sobre hardware Intel, gracias a su despliegue sencillo con `openvino-genai` y `huggingface_hub`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 1,3 GB con pesos NF4, por lo que la huella de memoria del modelo es de aproximadamente 1,3 GB mas las activaciones y el encoder visual.
- GPU recomendadas: no se especifican GPU; el modelo esta optimizado para NPU de Intel.
- Plataformas NPU soportadas: Intel Core Ultra Series 3 e Intel Core Series 3.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada; el modelo esta orientado a NPU, no a GPU.
- Runtime: OpenVINO 2026.5.1 (requisito base).
- Sistema operativo y drivers: Microsoft Windows con Intel NPU Driver 32.0.100.4023 (requisito base).
- Opciones de despliegue: OpenVINO GenAI (`ov_genai.VLMPipeline` con dispositivo "NPU"), descarga via `huggingface_hub.snapshot_download`, y notebook de OpenVINO Notebooks para MiniCPM-V 4.7.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-1B-nf4-ov (este) | ~1B | No disponible | OpenVINO IR (NF4) | Apache 2.0 | Hugging Face (OpenVINO) |
| MiniCPM-V-4.7-1B (original) | ~1B | No disponible | No disponible | Apache 2.0 | Hugging Face (OpenBMB) |
| Otros modelos vision-lenguaje de ~1B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo original y su variante cuantizada; no se dispone de datos de benchmarks ni de especificaciones de contexto para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card remite a la model card original de MiniCPM-V-4.7-1B para las limitaciones; no se detallan sesgos conocidos ni tasas de alucinacion en la informacion proporcionada.
- El modelo esta optimizado especificamente para NPU de Intel Core Ultra Series 3 y Core Series 3; su funcionamiento en otras plataformas no esta garantizado y puede variar segun runtime, plataforma y configuracion de drivers.
- Requiere OpenVINO 2026.5.1 como version base y, en Windows, el driver NPU 32.0.100.4023; versiones anteriores pueden presentar problemas de compatibilidad.
- La cuantizacion NF4 puede degradar la calidad de las respuestas respecto al modelo original en precision completa; no se han publicado evaluaciones comparativas.
- No se dispone de informacion sobre idiomas soportados, longitud de contexto ni capacidades de tool calling, lo que limita la evaluacion para casos de uso avanzados.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de los terminos de la licencia; no obstante, el modelo base puede tener condiciones adicionales que deben verificarse en su model card.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo recien publicado y sin validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenVINO/MiniCPM-V-4.7-1B-nf4-ov
- Modelo original: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- OpenVINO IR format: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- NNCF: https://github.com/openvinotoolkit/nncf
- Guia de optimizacion de OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia con GenAI en NPU: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Notebook MiniCPM-V 4.7: https://github.com/openvinotoolkit/openvino_notebooks/blob/latest/notebooks/minicpm-v-4.7/minicpm-v-4.7.ipynb
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
