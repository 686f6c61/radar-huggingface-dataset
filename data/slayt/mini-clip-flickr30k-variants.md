# slayt/mini-clip-flickr30k-variants

## Resumen

`slayt/mini-clip-flickr30k-variants` es un repositorio de puntos de control intermedios de un modelo de vision-lenguaje de tipo CLIP a pequeña escala, desarrollado por el usuario slayt como proyecto de aprendizaje. El modelo emplea una arquitectura dual con un codificador visual ResNet-50 y un codificador textual DistilBERT, ambos proyectados a un espacio compartido de 256 dimensiones mediante entrenamiento contrastivo.

El entrenamiento se realizó sobre el conjunto de datos Flickr30k durante 30 épocas, con el objetivo declarado de estudiar la interpretabilidad del aprendizaje contrastivo y la evolución de las representaciones a lo largo del entrenamiento. El repositorio no contiene un modelo único final, sino carpetas por ejecución con ficheros de configuración, métricas registradas, resultados y instantáneas de pesos en formato safetensors en pasos concretos.

Es relevante para investigadores y desarrolladores interesados en análisis de dinámicas de entrenamiento, depuración de modelos multimodales y experimentación educativa con arquitecturas CLIP. Sin embargo, no está pensado para uso en producción: el propio autor lo restringe a fines de investigación y educativos, y no se publican datos sobre licencia, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP dual: ResNet-50 (vision) + DistilBERT (texto), espacio compartido de 256 dimensiones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor indica uso solo educativo e investigador y remite a los terminos de Flickr30k) |
| Formato de pesos | safetensors (instantaneas step_XXXXXX.safetensors) mas config.json, metrics.jsonl y result.json |

## Arquitectura y entrenamiento

El modelo sigue el esquema estándar de CLIP: dos torres independientes que procesan imágenes y texto y se alinean en un espacio latente compartido de 256 dimensiones mediante una función de pérdida contrastiva. La torre visual está basada en ResNet-50 y la torre textual en DistilBERT, una versión destilada de BERT con aproximadamente la mitad de parámetros que el modelo original.

El entrenamiento se llevó a cabo sobre Flickr30k durante 30 épocas. El repositorio almacena instantáneas intermedias de los pesos en pasos concretos (`snapshots/step_XXXXXX.safetensors`), junto con `config.json`, `metrics.jsonl` y `result.json` por ejecución, lo que permite reconstruir la curva de aprendizaje. No se especifican en la model card el número total de tokens, la composición detallada del dataset, ni si se aplicaron técnicas de ajuste fino como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del entrenamiento contrastivo estándar.

## Capacidades

- Codificación de imágenes a vectores de 256 dimensiones mediante la torre ResNet-50.
- Codificación de texto a vectores de 256 dimensiones mediante la torre DistilBERT.
- Similitud entre imagen y texto en un espacio compartido (recuperación y emparejamiento imagen-texto).
- Análisis de interpretabilidad y dinámicas de entrenamiento gracias a los checkpoints intermedios.
- No se documentan capacidades de generación de texto, tool calling, agentes, matemáticas ni razonamiento multi-paso.
- El único dataset de entrenamiento declarado es Flickr30k, orientado a descripciones de imágenes en inglés; no hay confirmación explícita de soporte multilingüe.

## Casos de uso

- Estudio de la evolución de representaciones contrastivas: analizar cómo cambian las métricas de recuperación imagen-texto a lo largo de los checkpoints intermedios para caracterizar el proceso de aprendizaje.
- Experimentación educativa en visión-lenguaje: usar las carpetas de ejecución para comparar configuraciones de entrenamiento y comprender el comportamiento de CLIP a pequeña escala.
- Investigación en interpretabilidad de modelos multimodales: aprovechar el espacio compartido de 256 dimensiones y los checkpoints para estudiar alineamiento semántico entre modalidades.
- Recuperación imagen-texto a pequeña escala: emplear el modelo para pruebas de concepto de búsqueda de imágenes mediante descripciones, siempre en entornos de investigación.
- Desarrollo de metodologías de depuración de entrenamientos contrastivos: los ficheros `metrics.jsonl` y `result.json` permiten validar pipelines de registro de métricas.
- Evaluación de arquitecturas compactas (ResNet-50 + DistilBERT): servir de línea base para comparar variantes más ligeras o más pesadas en experimentos académicos.
- Reproducción de experimentos docentes: las instantáneas safetensors permiten retomar el entrenamiento o inspeccionar pesos en pasos concretos sin ejecutar todo el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 52,2 GB, pero este tamaño corresponde a múltiples ejecuciones e instantáneas intermedias, no a un único conjunto de pesos desplegable.
- VRAM estimada para inferencia: no disponible; dependerá del checkpoint concreto seleccionado. Como referencia cualitativa, la combinación ResNet-50 + DistilBERT es de tamaño moderado y normalmente se ejecuta en GPU de gama media, pero no se aportan cifras.
- GPU recomendadas: no disponible (no se documenta hardware de entrenamiento ni inferencia).
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por el tamaño de las torres podría ser viable en tarjetas de gama media, pero sin datos oficiales.
- Opciones de despliegue: los pesos están en formato safetensors, por lo que serían necesarios scripts de carga propios; no se documenta integración con vLLM, llama.cpp, Ollama, TGI ni herramientas similares.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto/Espacio | Licencia | Disponibilidad |
|---|---|---|---|---|
| slayt/mini-clip-flickr30k-variants | ResNet-50 + DistilBERT, 256-d | 256-d compartido | no disponible | Hugging Face |
| CLIP (OpenAI) | ViT o ResNet + Transformer, 512-d o 768-d | 512-d o 768-d | MIT (familia CLIP) | Hugging Face / repos públicos |
| SigLIP | ViT + Transformer con pérdida sigmoide | variable | Apache-2.0 / otros según versión | Hugging Face |

Los modelos comparables están orientados a uso general; el repositorio analizado es un experimento educativo con un tamaño y alcance mucho más reducidos y sin métricas publicadas que permitan comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no especificada: no se aclara si se permite uso comercial, y el autor restringe explícitamente el modelo a investigación y educación.
- Entrenado únicamente sobre Flickr30k, un conjunto de 32.000 imágenes con descripciones en inglés, lo que limita la generalización a otros dominios e idiomas.
- Riesgo elevado de alucinación en tareas de recuperación fuera del dominio de Flickr30k (escenas cotidianas en inglés).
- Posibles sesgos heredados de Flickr30k (sesgo de género y geográfico en las descripciones) y de los encoders de base (DistilBERT preentrenado en textos web en inglés).
- No se publican métricas ni benchmarks que permitan validar su calidad; es un proyecto de aprendizaje sin validación formal.
- El repositorio contiene numerosos checkpoints intermedios (52,2 GB), lo que dificulta su descarga y despliegue en entornos con recursos limitados.
- No hay información sobre idiomas, cuantizaciones ni integración con frameworks estándar de inferencia.
- El autor remite a los términos de Flickr30k, por lo que su uso debería respetar las condiciones de ese dataset.

## Enlaces

- Hugging Face: https://huggingface.co/slayt/mini-clip-flickr30k-variants
