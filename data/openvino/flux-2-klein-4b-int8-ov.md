# OpenVINO/FLUX.2-klein-4B-int8-ov

## Resumen

FLUX.2-klein-4B-int8-ov es una version optimizada del modelo de generacion y edicion de imagenes FLUX.2-klein-4B, desarrollado originalmente por Black Forest Labs y convertido al formato OpenVINO IR por el equipo de OpenVINO (Intel). El modelo conserva la funcionalidad del original (generacion texto-a-imagen y edicion imagen-a-imagen) pero con los pesos comprimidos a INT8 mediante NNCF, lo que reduce el espacio en disco y acelera la inferencia en hardware Intel (CPU, GPU integrada y NPU).

El modelo base FLUX.2-klein-4B pertenece a la familia FLUX.2, orientada a generacion de imagenes de alta calidad con un tamano contenido (4B parametros) que permite su ejecucion en equipos de consumo. Esta version cuantizada ocupa 8.0 GB en el repositorio y esta pensada para despliegues en AI PCs, edge devices y entornos sin GPU dedicada de gran capacidad.

La relevancia de esta ficha radica en que permite ejecutar un modelo de difusion moderno en hardware Intel sin necesidad de GPUs NVIDIA, usando el stack OpenVINO 2026.5 o superior y Optimum Intel 2.3.0 o superior. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (FLUX.2-klein-4B), convertido a OpenVINO IR |
| Parametros totales | 4B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | INT8 asimetrica (INT8_ASYM), group_size -1, via NNCF `compress_weights` |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (comprimido a INT8) |

## Arquitectura y entrenamiento

El modelo base FLUX.2-klein-4B es un modelo de difusion para generacion y edicion de imagenes. La version aqui descrita no es un reentrenamiento, sino una conversion del modelo original al formato OpenVINO Intermediate Representation (IR) con compresion de pesos a INT8 asimetrica mediante NNCF (`nncf.compress_weights`, mode INT8_ASYM, group_size -1). No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni tecnicas de alineacion (RLHF/DPO) en la informacion proporcionada.

La innovacion tecnica principal de esta version es la optimizacion para inferencia en hardware Intel: el formato OpenVINO IR permite ejecutar el modelo en CPU, GPU integrada y NPU con aceleracion especifica. La compresion INT8 reduce el peso del modelo a 8.0 GB y disminuye los requisitos de memoria, manteniendo la fidelidad de generacion del original. El modelo soporta inferencia con 4 pasos (`num_inference_steps=4`), lo que indica un esquema de muestreo destilado o de pocos pasos.

## Capacidades

- Generacion de imagenes texto-a-imagen (text2image) mediante `Text2ImagePipeline`.
- Edicion de imagenes imagen-a-imagen (image2image) mediante `Image2ImagePipeline`, con instrucciones en lenguaje natural.
- Generacion con pocos pasos de inferencia (4 pasos en los ejemplos de la model card).
- Ejecucion en CPU, GPU y NPU de Intel a traves de OpenVINO GenAI y Optimum Intel.
- Soporte de prompts en ingles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni thinking mode (es un modelo de imagen, no de lenguaje).

## Casos de uso

- Generacion de ilustraciones y assets graficos en AI PCs: el modelo puede ejecutarse en CPU o GPU integrada Intel con OpenVINO, permitiendo generar imagenes a partir de prompts sin GPU dedicada, util para disenadores que trabajan en portatiles.
- Edicion de imagenes por instruccion en lenguaje natural: usando `Image2ImagePipeline`, se puede modificar una imagen existente (por ejemplo, cambiar el color de un objeto manteniendo la iluminacion y el fondo), adecuado para flujos de retoque rapido.
- Prototipado de pipelines de difusion en entornos Intel: investigadores pueden validar modelos FLUX.2 en hardware Intel antes de escalar a produccion, gracias a la compatibilidad con Optimum Intel y OpenVINO GenAI.
- Despliegue en edge devices y entornos embebidos: la compresion INT8 y el soporte de NPU permiten ejecutar el modelo en dispositivos con recursos limitados, como kioscos interactivos o sistemas de generacion de imagenes en tiempo real.
- Generacion de material visual para marketing y contenidos: creacion de imagenes de producto, escenas y composiciones a partir de descripciones textuales, con la ventaja de ejecucion local y licencia Apache 2.0 para uso comercial.
- Integracion en aplicaciones de escritorio con backend OpenVINO: desarrolladores pueden incorporar generacion de imagenes en apps nativas para Windows, Linux o macOS usando la API de OpenVINO GenAI, sin depender de servicios en la nube.
- Educacion y demos de difusion: el modelo sirve para ensenar el funcionamiento de modelos de difusion y su optimizacion, ya que los notebooks de OpenVINO incluyen ejemplos especificos para FLUX.2 Klein.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 8.0 GB en INT8; se requiere al menos esa cantidad de memoria disponible para cargar los pesos, mas overhead de inferencia.
- GPU recomendadas: no se especifican modelos concretos; el modelo esta optimizado para hardware Intel (CPU, GPU integrada, NPU) via OpenVINO. No se documenta soporte para A100, H100 o RTX 4090 en esta version.
- Cabe en consumer GPU: si, en GPUs con al menos 8-10 GB de memoria, aunque la via principal documentada es hardware Intel con OpenVINO.
- Opciones de despliegue: OpenVINO GenAI (`openvino-genai>=2026.5.0.0`), Optimum Intel (`optimum-intel[openvino,diffusers]>=2.3.0`), OpenVINO runtime `>=2026.5.0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo de imagen).
- Latencia y throughput: no disponibles en la informacion proporcionada. Se documenta inferencia con 4 pasos, lo que reduce el coste computacional frente a esquemas de 20-50 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Hardware objetivo | Contexto |
|---|---|---|---|---|---|
| FLUX.2-klein-4B-int8-ov | 4B | OpenVINO IR INT8 | Apache 2.0 | CPU/GPU/NPU Intel | no aplica (imagen) |
| FLUX.2-klein-4B (original) | 4B | safetensors/diffusers | Apache 2.0 | GPU NVIDIA/AMD | no aplica (imagen) |
| Otros modelos de difusion de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo original y su version optimizada, ya que no se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en imagenes: no es un modelo de lenguaje, por lo que no soporta generacion de texto, codigo, razonamiento ni tool calling.
- Idiomas: solo se declara soporte de ingles (`en`); los prompts en otros idiomas pueden degradar la calidad.
- Sesgos: no se documentan sesgos especificos, pero al ser un modelo de difusion entrenado con datos web, puede heredar sesgos del dataset original; se remite a la model card del modelo base.
- Riesgo de alucinacion visual: como todo modelo generativo de imagenes, puede producir contenido inexacto o no fiel al prompt.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base en el enlace indicado.
- Restricciones de hardware: la version esta optimizada para OpenVINO 2026.5.0+ y Optimum Intel 2.3.0+; no es directamente compatible con otros runtimes sin conversion.
- Dependencias de version: requiere versiones especificas de `transformers==4.57.6` y `diffusers==0.37.1` en el ejemplo de Optimum Intel, lo que puede generar conflictos en entornos existentes.
- Sin benchmarks publicados: no hay datos de calidad objetiva (FID, CLIP score, etc.) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/FLUX.2-klein-4B-int8-ov
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Licencia del modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/blob/main/LICENSE.md
- Documentacion OpenVINO: https://docs.openvino.ai/
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Guia de compresion de pesos: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- Inferencia con Optimum Intel: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-optimum-intel.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentacion OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Notebook FLUX.2 Klein: https://github.com/openvinotoolkit/openvino_notebooks/tree/latest/notebooks/flux.2-klein
- Repositorio NNCF: https://github.com/openvinotoolkit/nncf
- Repositorio OpenVINO: https://github.com/openvinotoolkit/openvino
- Instalacion OpenVINO 2026.5: https://docs.openvino.ai/install
- Intel Distribution of OpenVINO Toolkit: https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html
- Principios de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
