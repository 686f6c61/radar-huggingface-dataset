# OpenVINO/FLUX.2-klein-4B-fp16-ov

## Resumen

OpenVINO/FLUX.2-klein-4B-fp16-ov es la conversion al formato OpenVINO IR (Intermediate Representation) del modelo de generacion y edicion de imagenes FLUX.2-klein-4B, desarrollado originalmente por Black Forest Labs. Esta version, publicada por el equipo de OpenVINO (Intel), mantiene los pesos en precision fp16 y esta pensada para su despliegue optimizado sobre hardware Intel (CPU, GPU integrada y NPU) mediante el toolkit OpenVINO 2026.5.0 o superior.

El modelo resuelve tareas de image-to-image (edicion de imagenes guiada por prompt textual) y, segun los ejemplos de la model card, tambien text-to-image. Con solo 4B parametros y un regimen de inferencia de 4 pasos, FLUX.2-klein esta disenado para generacion rapida en entornos con recursos limitados, lo que lo hace relevante para despliegues en AI PCs y dispositivos edge sin GPU dedicada de gran tamano.

La ficha tecnica disponible es escasa: la model card se limita a describir la conversion de formato, la compatibilidad de versiones y ejemplos de inferencia con Optimum Intel y OpenVINO GenAI. Los detalles arquitectonicos, de entrenamiento y de rendimiento deben consultarse en la model card del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para generacion/edicion de imagenes; detalles en la model card original) |
| Parametros totales | 4B (segun nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (version publicada); no se documentan otras variantes en este repo |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | OpenVINO IR (compatible con OpenVINO >= 2026.5.0, Optimum Intel >= 2.3.0) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion (RLHF/DPO) en la informacion proporcionada. El modelo base es black-forest-labs/FLUX.2-klein-4B, un modelo de la familia FLUX.2 de Black Forest Labs orientado a generacion y edicion de imagenes; los detalles arquitectonicos deben consultarse en su model card original.

La innovacion principal de esta publicacion es la conversion a OpenVINO IR, que permite ejecutar la inferencia sobre CPU, GPU y NPU de Intel con el runtime OpenVINO. La model card demuestra inferencia con solo 4 pasos (`num_inference_steps=4`), lo que sugiere un modelo destilado o disenado para pocos pasos, aunque este extremo no se confirma explicitamente en la informacion disponible.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image), segun el ejemplo con `ov_genai.Text2ImagePipeline`.
- Edicion de imagenes guiada por prompt (image-to-image), modificando atributos concretos (por ejemplo, cambiar el color de un objeto manteniendo la mesa y la iluminacion).
- Inferencia en pocos pasos (4 pasos en los ejemplos de la model card).
- Ejecucion sobre CPU, GPU y NPU de Intel mediante OpenVINO GenAI.
- Integracion con Optimum Intel y Diffusers (`OVFlux2KleinPipeline`).
- Soporte de prompt en ingles.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision de entrada para razonamiento, audio ni modo thinking.

## Casos de uso

- Edicion de imagenes en local sobre AI PCs: el modelo puede ejecutarse en CPU o NPU de equipos Intel sin GPU dedicada, permitiendo retocar imagenes (cambiar colores, estilos) con un prompt en ingles y 4 pasos de inferencia.
- Generacion de ilustraciones para prototipado de producto: crear bocetos rapidos (por ejemplo, "A ceramic teapot on a wooden table, morning light, watercolor illustration") en pipelines de diseno iterativo.
- Preprocesado de datasets de vision: generar o modificar imagenes sinteticas para aumentar la diversidad de datasets de entrenamiento antes de entrenar clasificadores o detectores.
- Despliegue en dispositivos edge: al estar en formato OpenVINO IR y con 4B parametros en fp16, puede integrarse en aplicaciones de retail o industria que requieran generacion de imagenes sin conexion a la nube.
- Automatizacion de variaciones de creatividades: producir variantes de una imagen base cambiando atributos (color, iluminacion) mediante el pipeline image-to-image para campanas de marketing.
- Integracion en aplicaciones de escritorio con OpenVINO GenAI: usar la API de `openvino_genai` para incorporar generacion y edicion de imagenes en herramientas nativas de Windows o Linux sobre hardware Intel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 16.0 GB en fp16; se requiere espacio y memoria suficiente para cargar los pesos completos (el consumo real de memoria en inferencia no se documenta).
- GPU recomendadas: no se especifican en la model card; el modelo esta optimizado para CPU, GPU integrada y NPU de Intel mediante OpenVINO.
- Cabe en GPU consumer: no confirmado en la informacion disponible; el enfoque principal es ejecucion en hardware Intel (CPU/GPU integrada/NPU) mas que en GPU dedicadas.
- Opciones de despliegue: OpenVINO GenAI (`ov_genai.Text2ImagePipeline`, `ov_genai.Image2ImagePipeline`) y Optimum Intel (`OVFlux2KleinPipeline`), con OpenVINO >= 2026.5.0, Optimum Intel >= 2.3.0, transformers 4.57.6 y diffusers 0.37.1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Enfoque |
|---|---|---|---|---|
| OpenVINO/FLUX.2-klein-4B-fp16-ov | 4B | OpenVINO IR (fp16) | apache-2.0 | Generacion/edicion de imagenes optimizada para hardware Intel |
| black-forest-labs/FLUX.2-klein-4B | 4B | pesos originales (no especificado) | apache-2.0 | Modelo base original |
| Otros modelos de generacion de imagenes | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta prompts en ingles segun el campo `language` de la model card.
- La model card remite a la del modelo original para las limitaciones; no se detallan sesgos, riesgo de alucinacion visual ni restricciones de contenido en esta publicacion.
- La licencia es apache-2.0, lo que permite uso comercial, pero se recomienda revisar el archivo LICENSE.md del modelo original para condiciones adicionales.
- Requiere versiones concretas de software (OpenVINO >= 2026.5.0, Optimum Intel >= 2.3.0, transformers 4.57.6, diffusers 0.37.1); incompatibilidades de version pueden impedir la carga.
- El rendimiento en GPU dedicadas no esta documentado; el modelo esta orientado a hardware Intel.
- No se documentan variantes cuantizadas (int8/int4) en este repositorio, lo que limita reducir el footprint de 16 GB en fp16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/FLUX.2-klein-4B-fp16-ov
- Modelo original: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Licencia del modelo original: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/blob/main/LICENSE.md
- Documentacion de OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- Inferencia con Optimum Intel: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-optimum-intel.html
- OpenVINO GenAI (repositorio): https://github.com/openvinotoolkit/openvino.genai
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Notebook de FLUX.2 Klein: https://github.com/openvinotoolkit/openvino_notebooks/tree/latest/notebooks/flux.2-klein
- Documentacion de OpenVINO: https://docs.openvino.ai/
- Repositorio de OpenVINO en GitHub: https://github.com/openvinotoolkit/openvino
- Instalacion de OpenVINO 2026.5: https://docs.openvino.ai/install
- OpenVINO Toolkit en Intel: https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html
- OpenVINO en Wikipedia: https://en.wikipedia.org/wiki/OpenVINO
- Principios de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
