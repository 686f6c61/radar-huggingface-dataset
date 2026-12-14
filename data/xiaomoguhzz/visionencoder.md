# xiaomoguhzz/VisionEncoder

## Resumen

VisionEncoder es un repositorio de artefactos de investigación publicado por el usuario xiaomoguhzz en Hugging Face. No se trata de un modelo único listo para usar, sino de un contenedor de datos derivados, checkpoints entrenados y activos históricos asociados al proyecto de investigación VisionEncoder, cuyo código y guía de reproducción están en GitHub. El proyecto se centra en la destilación de encoders de visión para modelos de lenguaje y visión (MLLM) y en tareas de video-lenguaje, combinando componentes SigLIP2 y DINOv3.

El repositorio incluye dos checkpoints de inferencia MLLM de 4B parámetros listos para evaluación: una línea base con el ViT original de Qwen3.5 y una variante V9.1 con autodestilación de vídeo basada en V-JEPA 2.1. También contiene datos de reproducción de la versión V9.x (en torno a 6,5 GB) y un directorio legacy de aproximadamente 368 GB con activos históricos de líneas anteriores del proyecto.

Es relevante para investigadores que trabajan en eficiencia de encoders visuales, destilación multimodal y reproducción de pipelines de entrenamiento MLLM, no tanto para desarrolladores que buscan un modelo de producción con API estable. La licencia es Apache 2.0 y el tamaño total del repositorio es de 615,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de visión para MLLM; componentes SigLIP2 y DINOv3; checkpoints MLLM de 4B basados en el ViT de Qwen3.5 con destilación (V-JEPA 2.1 en la variante V9.1) |
| Parametros totales | 4B en los checkpoints MLLM incluidos (`ckpts/4b_stock` y `ckpts/4b_v9_1`); el resto de artefactos son datos y checkpoints históricos sin especificar |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (según tags del repositorio); datos en formato Arrow (`cached_dataset`) y JSONL (sharegpt) |

## Arquitectura y entrenamiento

El proyecto se estructura en torno a un pipeline de destilación para encoders de visión dentro de modelos multimodales. La línea actual (V9.x) parte del ViT original de Qwen3.5 como línea base (`4b_stock`, checkpoint-505) y aplica una etapa de autodestilación de vídeo basada en V-JEPA 2.1 para producir la variante `4b_v9_1`, también en checkpoint-505. Los tags del repositorio mencionan SigLIP2 y DINOv3, que corresponden a componentes de las líneas de trabajo del proyecto, incluyendo el módulo `declip_siglip2/spatial_align` en el directorio legacy.

El repositorio organiza los datos de reproducción en `data/vmllm_cached/qwen3vit/` (dataset Arrow cacheado con imágenes y vídeo, en versiones al 10 % y completa), `data/ms-swift-data/` (JSONL en formato sharegpt muestreado) y `data/llava_video/` (manifiesto de vídeo validado para la ruta de vídeo de V9). No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generación multimodal de imagen y vídeo a texto a través de los checkpoints MLLM de 4B incluidos, orientados a evaluación.
- Procesamiento de entrada de vídeo, con una ruta específica validada mediante manifiesto (`llava_video/good_manifest`).
- Destilación de conocimiento desde un encoder de referencia hacia un encoder visual objetivo (el proyecto se centra en esta técnica).
- Autodestilación de vídeo mediante V-JEPA 2.1 en la variante V9.1.
- Alineamiento espacial con SigLIP2 en las líneas históricas del proyecto.
- Reproducción completa del pipeline de entrenamiento en dos etapas (S1 y S2) documentada en el repositorio de GitHub.
- No se documentan en la información disponible capacidades de tool calling, agentes, modo de razonamiento explícito ni soporte multilingüe declarado.

## Casos de uso

- Investigación en destilación de encoders visuales: el repositorio proporciona checkpoints de línea base y destilados junto con los datos cacheados, lo que permite comparar el efecto de la destilación sobre el rendimiento del MLLM sin reentrenar desde cero.
- Evaluación de MLLM de 4B en tareas de imagen: descargando `ckpts/4b_stock` o `ckpts/4b_v9_1` se puede alimentar directamente la sección de evaluación del README de GitHub y obtener métricas comparables entre ambas variantes.
- Reproducción de experimentos de video-lenguaje: el manifiesto `llava_video/good_manifest` y los datos cacheados de vídeo permiten reconstruir la ruta de vídeo de la versión V9 con las mismas muestras.
- Estudio de alineamiento espacial SigLIP2: el módulo legacy `declip_siglip2/spatial_align` sirve como referencia para investigar técnicas de alineamiento entre encoders visuales.
- Formación y docencia: el repositorio, junto con la guía de reproducción, constituye un material didáctico para entender un pipeline completo de destilación multimodal en dos etapas.
- Reutilización de datasets procesados: los datos en formato Arrow y JSONL (sharegpt) pueden emplearse en otros proyectos de entrenamiento MLLM que requieran muestras preprocesadas de imagen y vídeo.
- Auditoría de artefactos históricos: el directorio legacy permite analizar la evolución de las líneas SigLIP2 y de los checkpoints antiguos de imagen para estudios de ablación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los checkpoints MLLM de 4B ocupan 9,5 GB en disco cada uno; en precisión de 16 bits se estima un consumo de VRAM en torno a 8-10 GB para los pesos, más el coste del encoder visual y del contexto. No se dispone de cifras oficiales.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, un modelo de 4B en 16 bits es viable en GPUs de 16-24 GB como RTX 4090, A10G o L4; para el pipeline completo de entrenamiento y destilación se requerirían GPUs de mayor capacidad (A100/H100), aunque esto no está confirmado por el autor.
- Cabe en GPU de consumo: probablemente sí en el rango de 16-24 GB para inferencia de los checkpoints de 4B, sujeto a verificación empírica.
- Opciones de despliegue: la librería declarada es transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 615,2 GB; la descarga parcial de `data/*` ronda 6,5 GB y cada checkpoint de 4B ocupa 9,5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VisionEncoder (este repo) | 4B (checkpoints MLLM) | no disponible | Destilación de encoder visual, video-lenguaje | Apache 2.0 | Hugging Face + GitHub |
| Qwen2.5-VL-3B | 3B | 32k (aprox., según familia) | MLLM generalista de imagen y vídeo | Apache 2.0 | Hugging Face |
| SigLIP2 (encoder) | variable (base/large/so400m) | no aplica (encoder) | Encoder visión-lenguaje | Apache 2.0 | Hugging Face |
| DINOv3 (encoder) | variable | no aplica (encoder) | Encoder visual autosupervisado | no disponible | Hugging Face |

La comparación con Qwen2.5-VL-3B es aproximada: este repositorio no publica métricas propias, por lo que no puede establecerse una comparación de rendimiento. SigLIP2 y DINOv3 se incluyen como referencia de los componentes citados en el proyecto, no como alternativas funcionales equivalentes.

## Limitaciones y advertencias

- No es un modelo listo para producción: el repositorio es un contenedor de artefactos de investigación con datos, checkpoints y activos históricos mezclados.
- El tamaño total de 615,2 GB y la presencia de un directorio legacy de 368 GB hacen inviable una descarga indiscriminada en entornos con almacenamiento limitado; deben usarse los filtros `--include` documentados.
- El pipeline de reproducción depende del código externo de GitHub; sin él, los checkpoints no son directamente utilizables de forma estándar.
- No se documentan idiomas soportados, sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad.
- No se especifican la longitud de contexto ni los formatos de cuantización, lo que dificulta planificar el despliegue.
- Los checkpoints están anclados a un checkpoint-505 concreto; su comportamiento fuera de ese punto de entrenamiento no está garantizado.
- La licencia Apache 2.0 permite uso comercial de los artefactos, pero la ausencia de benchmarks y de documentación de sesgos traslada al usuario la responsabilidad de evaluar el modelo antes de cualquier uso en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xiaomoguhzz/VisionEncoder
- Código y guía de reproducción: https://github.com/xiaomoguhz/VisionEncoder
- Paper: no disponible
- Blog o demo: no disponible
