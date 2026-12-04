# usenamehere/Ming-Image-0.2-Design-Layer

## Resumen

Ming-Image-0.2-Design-Layer es un modelo de descomposición de capas editable (editable layer decomposition) desarrollado por el equipo inclusionAI, orientado a convertir imágenes de diseño en capas RGBA semánticas y editables. Se trata de la evolución del modelo Ming-Image-0.1-Design-Layer y añade dos capacidades nuevas: descomposición para rigging de personajes 2D, que separa ilustraciones de personajes en partes corporales y prendas con orden de oclusión semántico, y descomposición guiada por cajas delimitadoras (bounding boxes), que permite extraer elementos de primer plano especificados mediante coordenadas normalizadas `xyxy` sin necesidad de reescribir el prompt.

El modelo se construye sobre una arquitectura DiT (Diffusion Transformer) de 6B parámetros y se distribuye con la librería `custom` y el pipeline `image-text-to-image`. Su relevancia actual reside en que resuelve un problema práctico del flujo de trabajo de diseño gráfico y animación: la separación automática de imágenes planas en capas editables con canal alfa, algo que tradicionalmente requiere trabajo manual en herramientas como Photoshop o Illustrator. La inclusión de rigging de personajes lo acerca también a flujos de animación 2D.

El modelo se publica bajo licencia MIT, con un tamaño de repositorio de 65,2 GB en formato safetensors, y está pensado para ejecutarse en una única GPU CUDA con 80 GiB de VRAM como configuración validada. No se han publicado datos de benchmarks ni información sobre idiomas soportados en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT), tag `bailingmm_moe_v2_lite` |
| Parametros totales | 6B (DiT) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo emplea una arquitectura DiT (Diffusion Transformer) de 6B parámetros, etiquetada internamente como `bailingmm_moe_v2_lite`, lo que sugiere un componente de mezcla de expertos (MoE) en la denominación, aunque no se detalla el número de parámetros activos ni la configuración de los expertos. El pipeline declarado es `image-text-to-image` y el modelo se integra en el ecosistema `diffusers` mediante una librería `custom`.

No se han publicado en la información proporcionada datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card únicamente describe el uso de decodificación con 12 pasos de muestreo, CFG scale de 2.0 y precisión BF16, además de la recomendación de usar `flash_attention_2` como implementación de atención. La innovación técnica destacable es la descomposición en capas RGBA con orden de oclusión semántico y la extracción guiada por cajas delimitadoras normalizadas en escala 0-999 sobre 1000x1000.

## Capacidades

- Descomposición general de diseño: separa una imagen de diseño en capas RGBA editables a partir de una especificación de capas en el prompt.
- Descomposición para rigging de personajes 2D: divide ilustraciones de personajes en partes corporales y prendas con orden de oclusión semántico, aptas para edición y animación posterior.
- Descomposición guiada por bounding boxes: extrae elementos de primer plano indicados mediante coordenadas normalizadas `xyxy` (escala 0-999 sobre 1000x1000) sin reescribir el prompt.
- Generación de capas con canal alfa (RGBA), preservando la relación de aspecto de la imagen de entrada.
- Control del número de capas de salida mediante `--num-layers` o mediante el recuento declarado en el prompt.
- Reescritura de prompt asistida (prompt enhancement) mediante modelos externos como `Ling-3.2-flash` o `qwen3.8-27B` para las tareas de diseño y rigging.
- Soporte de atención con `flash_attention_2` para acelerar la inferencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.

## Casos de uso

- Preparación de assets para animación 2D: el modelo separa un personaje ilustrado en partes corporales y prendas con orden de oclusión, lo que permite articular cada pieza en un pipeline de rigging sin recortes manuales.
- Edición de carteles y material promocional: a partir de una imagen de póster, se generan capas RGBA independientes (texto, fondos, elementos gráficos) que un diseñador puede recolorear, mover o sustituir en su herramienta de edición.
- Extracción de elementos concretos por coordenadas: usando la descomposición guiada por bounding boxes, un flujo automatizado puede aislar logotipos o productos situados en regiones conocidas de una imagen sin redactar prompts específicos.
- Generación de plantillas editables para presentaciones: el modelo convierte una diapositiva o diseño plano en capas separadas que alimentan herramientas de creación de PPT editables, tal como referencia el repositorio ling-cookbook.
- Automatización de flujos de diseño gráfico en producción: integrado mediante el repositorio Ming-Image y servido con vLLM-Omni, permite procesar lotes de imágenes de entrada y producir capas normalizadas para su posterior ensamblaje.
- Prototipado rápido de interfaces y UI: la descomposición de mockups en capas facilita la iteración sobre componentes de interfaz sin rehacer la imagen completa.
- Investigación en descomposición de imágenes: el modelo sirve como base para experimentos sobre separación semántica de capas, orden de oclusión y generación condicionada por cajas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la configuración validada por el autor es una única GPU CUDA con 80 GiB de VRAM en BF16. No se documentan requisitos para cuantizaciones inferiores.
- GPU recomendadas: A100 80 GB o H100 80 GB, al ser las opciones que cumplen el requisito de 80 GiB validado.
- Cabe en GPU de consumo: no disponible; el requisito de 80 GiB supera la VRAM de las GPU de consumo actuales (RTX 4090 con 24 GB, por ejemplo).
- Opciones de despliegue: vLLM-Omni (recetas oficiales para inclusionAI/Ming-Image) y el repositorio Ming-Image con `infer.py`. No se mencionan llama.cpp, Ollama ni TGI.
- Resolución de trabajo: buckets de 512 o 1024, preservando la relación de aspecto de la entrada.
- Ajustes de muestreo: 12 pasos, CFG scale 2.0, precisión BF16, atención `flash_attention_2`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros (DiT) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ming-Image-0.2-Design-Layer | Descomposición de capas editable | 6B | MIT | Hugging Face, ModelScope |
| Ming-Image-0.2-Design | Generación de diseño visual | 6B | no disponible | Hugging Face, ModelScope |
| Ming-Image-0.1-Design-Layer | Descomposición de capas editable (versión previa) | 6B | no disponible | Hugging Face, ModelScope, demo en Spaces |
| Ming-Image-0.1-Design | Generación de diseño visual | 6B | no disponible | Hugging Face, ModelScope, demo en Spaces |

La comparativa se limita a la propia familia Ming-Image, ya que la información proporcionada no incluye otros modelos de descomposición de capas comparables. La versión 0.2-Design-Layer se diferencia de la 0.1-Design-Layer por añadir rigging de personajes 2D y descomposición guiada por bounding boxes, manteniendo el mismo código de inferencia y ajustes de muestreo.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo; se desconoce su comportamiento en demografías, estilos o tipos de personaje poco representados.
- Riesgo de alucinación inherente a los modelos de difusión: la descomposición puede generar capas inexistentes o fusionar elementos cuando la especificación del prompt es ambigua.
- El modelo requiere una GPU de 80 GiB de VRAM en la configuración validada, lo que excluye su uso en hardware de consumo sin cuantización adicional no documentada.
- La descomposición guiada por bounding boxes exige coordenadas normalizadas en escala 0-999 sobre 1000x1000; errores en la especificación de cajas producen extracciones incorrectas.
- El rendimiento del rigging de personajes depende de un reescritor de prompt externo (Ling-3.2-flash o qwen3.8-27B), lo que añade una dependencia y un coste adicional en el pipeline.
- No se documentan los idiomas soportados ni el comportamiento multilingüe de los prompts.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card está marcada con `inference: false`, por lo que la validación comunitaria es inexistente.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre los derechos de las imágenes de entrada.
- El tag `bailingmm_moe_v2_lite` sugiere un componente MoE cuyo número de parámetros activos no se detalla, lo que dificulta estimar el coste real de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/usenamehere/Ming-Image-0.2-Design-Layer
- Modelo original en Hugging Face: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Modelo en ModelScope: https://www.modelscope.cn/models/inclusionAI/Ming-Image-0.2-Design-Layer
- Repositorio Ming-Image: https://github.com/inclusionAI/Ming-Image
- Blog del autor: https://mp.weixin.qq.com/s/fOt8GVj06-r3Srjf3-2fTg
- Recetas de vLLM-Omni: https://github.com/vllm-project/vllm-omni/blob/main/recipes/inclusionAI/Ming-Image.md
- Guía de instalación de vLLM-Omni: https://docs.vllm.ai/projects/vllm-omni/en/latest/getting_started/quickstart/
- Skill de diseño en ling-cookbook: https://github.com/inclusionAI/ling-cookbook/tree/main/resources/recommended-skills/ling-ui-design
- Skill de imagen a PPT editable: https://github.com/inclusionAI/ling-cookbook/tree/main/resources/recommended-skills/image-to-editable-ppt
- Demo de Ming-Image-0.1-Design-Layer: https://huggingface.co/spaces/Xiaolong-Wang/Ming-Image-0.1-Design-Layer
- Demo de Ming-Image-0.1-Design: https://huggingface.co/spaces/hugging-apps/ming-image-0-1-design-demo
