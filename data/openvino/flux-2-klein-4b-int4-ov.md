# OpenVINO/FLUX.2-klein-4B-int4-ov

## Resumen

FLUX.2-klein-4B-int4-ov es la conversion al formato OpenVINO IR (Intermediate Representation) del modelo de generacion y edicion de imagenes FLUX.2-klein-4B, desarrollado originalmente por Black Forest Labs. La conversion la mantiene el equipo de OpenVINO (Intel) y comprime los pesos a INT4 mediante NNCF, con el objetivo de reducir el espacio en disco y acelerar la inferencia en hardware Intel (CPU, GPU integrada y NPU) sin requerir GPUs dedicadas de gran VRAM.

El modelo base pertenece a la familia FLUX.2 en su variante "klein" de 4.000 millones de parametros, orientada a generacion texto-a-imagen e imagen-a-imagen con un regimen de pocos pasos de inferencia (el ejemplo de la model card usa 4 pasos). Esta version cuantizada ocupa 4,4 GB en el repositorio y se distribuye bajo licencia Apache 2.0, lo que la hace atractiva para prototipado y despliegue en produccion sobre equipos de sobremesa con aceleracion Intel.

Su relevancia actual radica en que permite ejecutar un modelo de difusion de ultima generacion en portatiles y mini-PC con CPU/NPU Intel, sin depender de CUDA, usando las librerias Optimum Intel u OpenVINO GenAI. La model card esta en ingles y no incluye resultados de benchmarks ni detalles del entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (familia FLUX.2, variante klein); arquitectura interna exacta no disponible |
| Parametros totales | 4B (segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen); no disponible |
| Tipos de cuantizacion | Pesos INT4 asimetricos (INT4_ASYM), group_size 128, ratio 1.0, via NNCF `compress_weights` |
| Idiomas soportados | Ingles (prompts en ingles, segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF) |
| Tamano del repositorio | 4,4 GB |
| Compatibilidad | OpenVINO >= 2026.5.0, Optimum Intel >= 2.3.0 |
| Pipeline | image-to-image (y texto-a-imagen mediante `Text2ImagePipeline`) |
| Pasos de inferencia recomendados | 4 (segun los ejemplos de la model card) |

## Arquitectura y entrenamiento

El modelo base FLUX.2-klein-4B es un modelo generativo de imagenes de la familia FLUX.2 de Black Forest Labs. La model card de esta version cuantizada no detalla la arquitectura interna (tipo de backbone, mecanismo de atencion, uso de VAE o text encoder), por lo que esos datos deben consultarse en la model card del modelo original. El pipeline declarado es image-to-image, aunque tambien se expone la generacion texto-a-imagen a traves de `Text2ImagePipeline` de OpenVINO GenAI.

El proceso de esta version consiste en la conversion del checkpoint original a OpenVINO IR y la compresion de pesos a INT4 asimetrico con NNCF, con tamano de grupo 128 y ratio 1.0. No se ha realizado un entrenamiento adicional ni fine-tuning: es una cuantizacion post-entrenamiento. La model card no aporta informacion sobre el dataset de entrenamiento del modelo original, numero de tokens, ni si hubo RLHF/DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de imagenes a partir de prompts de texto en ingles (texto-a-imagen).
- Edicion de imagenes existentes mediante instrucciones en lenguaje natural (imagen-a-imagen), por ejemplo cambiar el color de un objeto manteniendo el resto de la escena.
- Inferencia en pocos pasos (4 pasos en los ejemplos oficiales), lo que reduce la latencia frente a modelos de difusion clasicos de 20-50 pasos.
- Ejecucion sobre CPU, GPU integrada y NPU Intel gracias al backend OpenVINO.
- Integracion con dos vias de despliegue: Optimum Intel (`OVFlux2KleinPipeline`) y OpenVINO GenAI (`Text2ImagePipeline` e `Image2ImagePipeline`).
- No se documentan capacidades de tool calling, agentes, vision de entrada para VQA, audio ni modo de razonamiento; es un modelo puramente generativo de imagen.

## Casos de uso

- Edicion de imagenes por prompt en aplicaciones de escritorio: el pipeline `Image2ImagePipeline` permite modificar una imagen existente con una instruccion de texto (por ejemplo, recolorear un objeto) manteniendo la composicion, lo que encaja en herramientas de retoque asistido.
- Generacion de ilustraciones y mockups en equipos sin GPU NVIDIA: al ejecutarse sobre CPU/NPU Intel con OpenVINO, permite crear imagenes de referencia en portatiles de desarrollo sin CUDA.
- Prototipado rapido de features de imagen en producto: la licencia Apache 2.0 y el formato IR facilitan integrar el modelo en demos y pruebas de concepto sin friccion legal.
- Generacion de variaciones de producto para catalogos de e-commerce: a partir de una imagen base y un prompt de edicion se pueden producir variantes de color o estilo para fichas de producto.
- Creacion de assets para videojuegos y contenidos creativos: generacion de conceptos visuales en pocos pasos (4) para iteracion rapida de ideas.
- Despliegue en edge y AI PCs: el formato OpenVINO IR y la cuantizacion INT4 permiten empaquetar el modelo en aplicaciones locales con aceleracion por NPU en equipos Intel Core Ultra.
- Automatizacion de pipelines de imagen en CI: la API de OpenVINO GenAI permite invocar el modelo desde scripts Python en entornos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad (FID, CLIP score, etc.), ni latencias o throughput medidos, ni comparaciones con el modelo original sin cuantizar.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio pesa 4,4 GB en INT4, por lo que se necesita al menos ese espacio en memoria para cargar los pesos, mas el overhead de activaciones y del pipeline (VAE, text encoder). Una estimacion conservadora es 6-8 GB de memoria disponible, aunque no se ha publicado una cifra oficial.
- GPU recomendadas: al ser un modelo OpenVINO, esta pensado para CPU, GPU integrada Intel y NPU Intel. No se documenta soporte para A100, H100 ni RTX 4090 en esta version (esas GPUs requeririan la version original en PyTorch/diffusers).
- Cabe en consumer GPU: si, en el sentido de que cabe en equipos de consumo con aceleracion Intel (AI PCs con NPU); para GPUs NVIDIA habria que usar el modelo base original.
- Opciones de despliegue: Optimum Intel (`OVFlux2KleinPipeline`), OpenVINO GenAI (`Text2ImagePipeline`, `Image2ImagePipeline`) y los notebooks de OpenVINO. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion en este formato).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa. Como referencia estructural, el candidato natural de comparacion seria el propio FLUX.2-klein-4B original (misma arquitectura, pesos sin cuantizar, formato PyTorch/diffusers), pero no se dispone de sus metricas en esta ficha.

## Limitaciones y advertencias

- La model card remite a la del modelo original para las limitaciones; no se detallan sesgos conocidos ni tasas de alucinacion visual en esta version.
- Idiomas: solo se declara soporte de ingles para los prompts; el rendimiento con otros idiomas no esta documentado.
- La cuantizacion INT4 puede degradar la calidad de imagen respecto al modelo original en FP16/BF16; no se han publicado comparativas de fidelidad.
- Requiere versiones concretas de software (OpenVINO >= 2026.5.0, Optimum Intel >= 2.3.0, transformers 4.57.6, diffusers 0.37.1), lo que puede generar conflictos de dependencias en entornos existentes.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base enlazada en la model card para confirmar condiciones adicionales.
- Al ser un modelo de difusion, no soporta tool calling, agentes ni razonamiento multi-paso; no debe evaluarse como un LLM.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/FLUX.2-klein-4B-int4-ov
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Licencia del modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/blob/main/LICENSE.md
- Documentacion de OpenVINO: https://docs.openvino.ai/
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Guia de compresion de pesos: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- Inferencia con Optimum Intel: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-optimum-intel.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Notebook de FLUX.2 Klein: https://github.com/openvinotoolkit/openvino_notebooks/tree/latest/notebooks/flux.2-klein
- Repositorio NNCF: https://github.com/openvinotoolkit/nncf
- Repositorio OpenVINO: https://github.com/openvinotoolkit/openvino
