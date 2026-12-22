# SHIVLALjyotimylove/flux-schnell-4bit

## Resumen

`SHIVLALjyotimylove/flux-schnell-4bit` es una conversión a formato OpenVINO IR del modelo de generación y edición de imágenes FLUX.2-klein-4B de Black Forest Labs, con pesos comprimidos a INT8 mediante NNCF. El repositorio lo publica el usuario SHIVLALjyotimylove y se presenta bajo la etiqueta `pipeline_tag: image-to-image`, con soporte declarado para inglés y licencia Apache 2.0.

Aunque el nombre del repositorio menciona "flux-schnell-4bit", la model card describe explícitamente una conversión del modelo base `black-forest-labs/FLUX.2-klein-4B` a OpenVINO IR con cuantización INT8 asimétrica (`INT8_ASYM`, `group_size: -1`). El modelo resuelve tareas de text-to-image e image-to-image (edición de imágenes guiada por prompt) y resulta relevante porque permite ejecutar un modelo de difusión de 4B parámetros en hardware Intel (CPU, iGPU, NPU) sin necesidad de GPU dedicada, reduciendo la huella de memoria frente a los pesos originales en punto flotante.

El repositorio ocupa 19,9 GB y no registra descargas ni likes en el momento de la consulta. La model card incluye ejemplos de inferencia tanto con Optimum Intel como con OpenVINO GenAI, con `num_inference_steps=4`, lo que sugiere un modelo destilado para pocos pasos de muestreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (familia FLUX.2 Klein); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 4B (según el nombre del modelo base, FLUX.2-klein-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | INT8 asimétrica (`INT8_ASYM`, `group_size: -1`) mediante NNCF |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (Intermediate Representation) |
| Tamano del repositorio | 19,9 GB |
| Libreria | openvino |
| Pipeline | image-to-image |
| Compatibilidad | OpenVINO >= 2026.5.0, Optimum Intel >= 2.3.0 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original FLUX.2-klein-4B (composición de bloques, mecanismo de atención, codificador de texto, VAE, etc.). Se sabe que pertenece a la familia FLUX.2 de Black Forest Labs y que el sufijo "klein" corresponde a una variante compacta de 4B parámetros. El repositorio es una conversión de pesos, no un reentrenamiento: los pesos originales se transforman a OpenVINO IR y se comprimen a INT8 mediante `nncf.compress_weights` con modo `INT8_ASYM` y `group_size: -1` (compresión por canal sin agrupación).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste fino, RLHF o DPO. Los ejemplos de la model card emplean `num_inference_steps=4`, lo que indica que el modelo está diseñado para generar imágenes en muy pocos pasos de difusión, aunque no se documenta el método de destilación empleado.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) mediante `Text2ImagePipeline` de OpenVINO GenAI.
- Edición de imágenes guiada por prompt (image-to-image) mediante `Image2ImagePipeline`, permitiendo modificar atributos concretos (por ejemplo, cambiar el color de un objeto manteniendo la iluminación y el fondo).
- Inferencia en pocos pasos (`num_inference_steps=4` en los ejemplos oficiales).
- Ejecución en dispositivos Intel mediante OpenVINO (CPU en los ejemplos; la documentación de OpenVINO GenAI cubre también iGPU y NPU).
- Integración con Optimum Intel mediante `OVFlux2KleinPipeline`.
- Soporte de prompts en inglés.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio, por tratarse de un modelo de generación de imágenes.

## Casos de uso

- Edición de imágenes en local sin GPU dedicada: el modelo en formato OpenVINO IR INT8 puede ejecutarse en CPU Intel con OpenVINO GenAI, lo que permite ofrecer edición de imágenes por prompt en equipos de sobremesa o portátiles sin tarjeta gráfica.
- Prototipado rápido de pipelines de difusión: la integración con `OVFlux2KleinPipeline` de Optimum Intel facilita sustituir un pipeline de Diffusers por uno acelerado en OpenVINO sin reescribir la lógica de la aplicación.
- Generación de ilustraciones en 4 pasos: el bajo número de pasos de muestreo reduce la latencia, lo que resulta adecuado para aplicaciones interactivas donde el usuario espera la imagen en segundos.
- Edición iterativa de assets gráficos: el pipeline image-to-image permite refinar una imagen generada (cambiar color, estilo o elementos) manteniendo la composición, útil en flujos de diseño donde se parte de un borrador.
- Despliegue en entornos con restricciones de memoria: la cuantización INT8 reduce el espacio de pesos respecto al modelo original en punto flotante, lo que facilita empaquetar el modelo en contenedores o dispositivos con RAM limitada.
- Evaluación de modelos de difusión compactos: investigadores que comparan variantes de 4B parámetros pueden usar esta conversión para medir calidad y latencia en hardware Intel frente a otras alternativas.
- Generación de imágenes en entornos de borde (edge): al soportar OpenVINO en CPU, iGPU y NPU, el modelo puede integrarse en dispositivos Intel con aceleración integrada para aplicaciones de creación de contenido sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 19,9 GB en disco con pesos INT8; la memoria en tiempo de ejecución dependerá de la resolución de salida y del dispositivo, pero no se proporcionan cifras exactas en la información disponible.
- GPU recomendadas: no se especifican GPU dedicadas; los ejemplos oficiales usan `device = "CPU"` con OpenVINO GenAI.
- Compatibilidad con GPU de consumo: no disponible. El formato OpenVINO IR está orientado a hardware Intel (CPU, iGPU, NPU) más que a GPU NVIDIA/AMD.
- Opciones de despliegue: OpenVINO GenAI (`Text2ImagePipeline`, `Image2ImagePipeline`), Optimum Intel (`OVFlux2KleinPipeline`), y los notebooks de OpenVINO.
- Requisitos de software: OpenVINO >= 2026.5.0, Optimum Intel >= 2.3.0, `openvino-tokenizers`, `transformers==4.57.6`, `diffusers==0.37.1` (según los ejemplos de la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| SHIVLALjyotimylove/flux-schnell-4bit (este) | 4B | OpenVINO IR INT8 | Apache 2.0 | Conversión de FLUX.2-klein-4B; 0 descargas, 0 likes |
| black-forest-labs/FLUX.2-klein-4B | 4B | Pesos originales (no especificado) | Apache 2.0 | Modelo base original de Black Forest Labs |
| OpenVINO/FLUX.2-klein-4B-int8-ov | 4B | OpenVINO IR INT8 | Apache 2.0 | Conversión oficial de OpenVINO referenciada en la model card |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (21 de diciembre de 2026): no hay evidencia de uso ni validación por parte de la comunidad.
- El nombre del repositorio ("flux-schnell-4bit") no coincide con el modelo base declarado (FLUX.2-klein-4B), lo que puede generar confusión sobre qué modelo se está descargando realmente.
- La model card remite a la del modelo original para las limitaciones; no se detallan sesgos, tasas de alucinación visual ni restricciones de contenido específicas.
- Solo se declara soporte para inglés en los prompts.
- El formato OpenVINO IR limita el despliegue a hardware y software Intel/OpenVINO; no es directamente utilizable en pipelines estándar de PyTorch/Diffusers sin conversión.
- Aunque la licencia es Apache 2.0, conviene verificar los términos del modelo base FLUX.2-klein-4B antes de uso comercial, ya que la model card enlaza a la licencia del modelo original.
- No se proporcionan datos de calidad de imagen, fidelidad al prompt ni comportamiento en resoluciones altas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SHIVLALjyotimylove/flux-schnell-4bit
- Modelo base FLUX.2-klein-4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Licencia del modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/blob/main/LICENSE.md
- Conversión oficial OpenVINO: https://huggingface.co/OpenVINO/FLUX.2-klein-4B-int8-ov
- Documentación de Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- Documentación de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Repositorio OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Notebook de FLUX.2 Klein en OpenVINO Notebooks: https://github.com/openvinotoolkit/openvino_notebooks/tree/latest/notebooks/flux.2-klein
- Guía de compresión de pesos de OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- NNCF: https://github.com/openvinotoolkit/nncf
