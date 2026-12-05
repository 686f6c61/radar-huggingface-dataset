# renshengjihe/streaming_model_dev

## Resumen

`renshengjihe/streaming_model_dev` es un archivo de investigación publicado en Hugging Face que contiene 36 checkpoints de modelos de generación de vídeo para conducción autónoma, organizados según su árbol de herencia de entrenamiento. No se trata de un modelo único, sino de una colección de pesos intermedios y finales derivados de la familia Wan 1.3B (y de un teacher NeoVerse 14B), con variantes de entrenamiento bidireccional, causal, control-only y destilación DMD (Distribution Matching Distillation). El repositorio ocupa 238,5 GB y está pensado para trazabilidad y reproducción de experimentos, no para uso directo en producción.

El autor (renshengjihe) documenta en la model card la relación entre los distintos checkpoints: desde el Wan 1.3B original se ramifican entrenamientos a 336p y 720p con dos esquemas de condición RGB (old_rgb y new_rgb), y sobre ellos se aplican técnicas de destilación (DMD, PDD, teacher distillation) para reducir el número de pasos de inferencia. La nomenclatura de los ficheros refleja el número de actualizaciones del student en el proceso DMD (por ejemplo, DMD615, DMD935, DMD2000 en entrenamiento).

La relevancia de este repositorio es acotada: es un artefacto de investigación interno, sin pipeline declarado, sin licencia especificada y sin métricas publicadas. Resulta útil para investigadores que quieran reproducir o auditar el linaje de entrenamiento de modelos de vídeo condicionados por control para conducción autónoma, pero no constituye un modelo listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Wan 1.3B, generación de vídeo; se infiere transformer de difusión, no confirmado en la model card) |
| Parametros totales | No disponible de forma explícita; los checkpoints de student pesan ~4,69 GB y los de Wan 1.3B ~25,55 GB (720p joint) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `.pt` y `.safetensors` sin cuantizar) |
| Idiomas soportados | zh (chino) según los tags de Hugging Face |
| Licencia | No disponible |
| Formato de pesos | `.pt` (checkpoints con backbone, optimizer, EMA y RNG en algunos casos) y `.safetensors` (teachers NeoVerse14B) |

## Arquitectura y entrenamiento

La model card describe un árbol de herencia de entrenamiento en lugar de una arquitectura concreta. El punto de partida es Wan 1.3B, sobre el que se realizan entrenamientos bidireccionales a 720p y 336p, y entrenamientos control-only. A partir de ahí se generan variantes causales (TF, teacher forcing), destilaciones DMD (Distribution Matching Distillation) con distintos teachers (NeoVerse14B epoch11 y epoch24, Wan 1.3B joint22750), y variantes PDD (probablemente progressive distillation o similar, no especificado). Los checkpoints DMD incluyen un `student.pt` para generación y un `fake.pt` para continuar el entrenamiento.

El cambio de esquema de condición RGB (de `old_rgb` a `new_rgb`, con `registered_lidar_overlap_color_dynamic_gs_promptclean`) marca una bifurcación importante: el modelo 336p bidireccional 50000 es el punto de fork, y de él derivan las ramas nuevas a 336p y 720p. La model card aclara que el teacher 720p Teacher9500 no es descendiente del TF50000, sino que ambos provienen del bidireccional 86750. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; tampoco se detallan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de vídeo condicionada por control para escenarios de conducción autónoma (el tag principal es `autonomous-driving`).
- Entrenamiento y destilación para reducir pasos de inferencia (variantes DMD, PDD y two-step).
- Soporte de condición RGB en dos esquemas: `old_rgb` y `new_rgb` (este último con LiDAR registrado, tratamiento de objetos dinámicos y promptclean de profundidad).
- Variantes causales (teacher forcing) y bidireccionales para distintos regímenes de generación.
- Checkpoints con estado completo de entrenamiento (backbone, optimizer, EMA, RNG) para reanudar experimentos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo más allá del tag `zh`.

## Casos de uso

- Reproducción de experimentos de destilación DMD: los pares `student.pt`/`fake.pt` permiten reanudar el entrenamiento del student y comparar la evolución entre actualizaciones (615, 935, 2000).
- Auditoría del linaje de entrenamiento: el árbol de herencia documentado permite rastrear qué checkpoint deriva de cuál y con qué esquema RGB, útil para depurar regresiones en generación de vídeo.
- Investigación en generación de vídeo condicionada por control para conducción autónoma: los checkpoints control-only a 336p y 720p sirven como base para experimentos de condicionalidad.
- Estudio de cambio de esquema de condición (old_rgb vs new_rgb): el fork en 336p bidireccional 50000 permite comparar el impacto del nuevo pipeline de renderizado RGB con LiDAR registrado.
- Destilación con distintos teachers: la presencia de teachers NeoVerse14B epoch11/epoch24 y Wan 1.3B joint22750 permite comparar estrategias de destilación sobre el mismo student.
- Formación de modelos base para pipelines de simulación: los checkpoints 720p joint22750 y 27299 pueden servir como punto de partida para entrenar generadores de vídeo sintético de escenas de conducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa por tamaño de fichero, los checkpoints student de ~4,69 GB requerirían al menos ~5-6 GB en FP16 para carga en memoria, y los checkpoints Wan 1.3B de ~25,55 GB (720p joint) requerirían ~26 GB o más, sin contar overhead de inferencia.
- GPU recomendadas: no disponible. Por tamaño, los checkpoints de 25 GB no caben en GPUs consumer de 24 GB (RTX 4090) sin cuantización u offloading; los checkpoints de ~4,7 GB sí podrían caber en GPUs consumer.
- Cabe en GPU consumer: los checkpoints pequeños (~4,7 GB) probablemente sí; los grandes (~25 GB) no sin técnicas de offloading.
- Opciones de despliegue: no disponible. Los formatos `.pt` y `.safetensors` no son directamente compatibles con vLLM, llama.cpp u Ollama; requerirían un runtime específico para modelos de difusión de vídeo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La model card no proporciona comparaciones con otros modelos, y las alternativas de la misma categoría (generación de vídeo para conducción autónoma) no se identifican en la información proporcionada.

## Limitaciones y advertencias

- Repositorio de investigación sin licencia declarada: no se puede asumir permiso para uso comercial.
- Sin pipeline declarado ni instrucciones de inferencia: no es un modelo listo para usar.
- Pesos en `.pt` con estado de optimizer y RNG: no son directamente cargables en runtimes estándar de inferencia.
- Idiomas: solo se declara `zh`; no hay evidencia de soporte multilingüe.
- Sin benchmarks publicados: imposible evaluar calidad o comparar con alternativas.
- Riesgo de alucinación y sesgos: no documentado; al ser un modelo de generación de vídeo, el riesgo se traslada a artefactos visuales y coherencia temporal, no evaluados.
- Varios checkpoints están marcados como "en训练, no incluido en esta subida" (DMD2000, four-step distillation), por lo que el archivo está incompleto respecto al estado actual del entrenamiento.
- El repositorio incluye teachers privados (NeoVerse14B epoch11/epoch24) que son dependencias de experimentos antiguos, lo que complica la reproducibilidad sin acceso a esos pesos.
- Tamaño del repo (238,5 GB) y 36 checkpoints: requiere almacenamiento considerable y gestión cuidadosa de versiones.

## Enlaces

- Hugging Face: https://huggingface.co/renshengjihe/streaming_model_dev
- Manifest de subida: https://huggingface.co/renshengjihe/streaming_model_dev/blob/main/manifest.json
- Estado de subida: https://huggingface.co/renshengjihe/streaming_model_dev/blob/main/UPLOAD_STATUS.json
- NeoVerse teacher56 (Corner Factory / NeoPose56): https://huggingface.co/renshengjihe/cornerfactory_model_dev/tree/main/NeoPose/720p/epoch56_iter63
