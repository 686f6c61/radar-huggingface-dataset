# zoloziak/Gemma-4-26B-A4B-it-mlx-m2pro32

## Resumen

Gemma-4-26B-A4B-it-mlx-m2pro32 es una cuantizacion mixta de precisión del modelo google/gemma-4-26B-A4B-it, publicada por el usuario zoloziak el 26 de diciembre de 2026. Se trata de un modelo de arquitectura Mixture of Experts (MoE) de 26.000 millones de parametros totales con 4.000 millones activos, adaptado en formato MLX para ejecutarse en Apple Silicon, concretamente en un Apple M2 Pro con 32 GB de memoria unificada.

El problema que resuelve es el de la carga de un modelo MoE de este tamano en memoria unificada de 32 GB sin recurrir a paginacion desde SSD. En lugar de aplicar una cuantizacion uniforme de 4 bits, el autor aplica una receta de bits mixtos por tensor (8 bits en atencion, embeddings y lm_head; 6 bits con grupo 32 en down-projections del MLP; 6 bits con grupo 64 en gate/up; y proteccion de expertos compartidos y cabezas MTP), reduciendo el peso en disco a 21,9 GB y permitiendo que el modelo permanezca residente en RAM junto con una cache KV funcional.

Su relevancia radica en que demuestra una estrategia de cuantizacion calibrada y especifica por hardware, en lugar de una cuantizacion generica. Es relevante ahora porque el ecosistema MLX de Apple ha madurado lo suficiente como para ejecutar modelos MoE de decenas de miles de millones de parametros en portatiles Apple Silicon con 32 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; modelo base google/gemma-4-26B-A4B-it |
| Parametros totales | 26.000 millones (segun el nombre del modelo) |
| Parametros activos | 4.000 millones (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX mixed-bit affine (8-bit en atencion, embeddings y lm_head; 6-bit grupo 32 en down-projections; 6-bit grupo 64 en gate/up; minimo 4-bit grupo 32 en tablas de embeddings N-gram en modelos de la familia Qwen) |
| Idiomas soportados | no disponible |
| Licencia | other (hereda la licencia del modelo base google/gemma-4-26B-A4B-it) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base, google/gemma-4-26B-A4B-it, es una arquitectura Mixture of Experts con 26.000 millones de parametros totales y 4.000 millones activos. La model card del autor no detalla la arquitectura interna del modelo base ni su proceso de entrenamiento, por lo que los detalles sobre tokens de entrenamiento, composicion del dataset, RLHF o DPO no estan disponibles en la informacion proporcionada.

La innovacion destacable de esta publicacion es la receta de cuantizacion mixta calibrada por tipo de tensor: las capas de atencion, los embeddings y el lm_head se mantienen a 8 bits (casi sin perdida); las proyecciones down del MLP a 6 bits con grupo 32; las proyecciones gate/up a 6 bits con grupo 64; y se protegen los expertos compartidos y las cabezas MTP (multi-token prediction) alli donde la arquitectura las incluya. La conversion se realizo con un predicado afino mixto sobre mlx-lm y mlx-vlm, verificando el numero de tensores antes de escribir pesos. La receta completa, por tensor, esta en `recipe-m2pro32.json` del repositorio.

## Capacidades

- Generacion de texto de forma general (modelo base de Gemma 4).
- Capacidades de razonamiento y matemáticas derivadas del modelo base (no se detallan resultados concretos).
- Codigo y generacion asistida (no se detalla rendimiento concreto en la informacion proporcionada).
- Capacidades de vision posibles si el modelo base las soporta y el entorno es mlx-vlm; no confirmado en la informacion disponible.
- Modo instruction-tuned (`-it`) heredado del modelo base.
- Soporte de MLX para Apple Silicon (ejecucion en memoria unificada).
- Multi-token prediction (cabezas MTP) donde la arquitectura del modelo base las incluya.
- No se documenta soporte explicitado de tool calling, uso agentico o capacidades multilingues en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatiles Apple Silicon con 32 GB de memoria unificada: el modelo cabe en RAM con margen para una cache KV razonable y longitud de contexto, evitando paginacion desde SSD. Adecuado para desarrolladores que quieren ejecutar localmente un MoE de esta escala sin GPU dedicada.
- Prototipado offline de asistentes conversacionales: el modelo (instruction-tuned) puede emplearse en aplicaciones de chat y generacion de texto fuera de linea, aprovechando la cuantizacion mixta para mantener calidad en capas criticas.
- Evaluacion y experimentacion con estrategias de cuantizacion: sirve como referencia reproducible gracias a la receta por tensor publicada (`recipe-m2pro32.json`), util para investigadores que estudian cuantizacion calibrada de MoE.
- Pipelines de mlx-lm y mlx-vlm: se puede integrar directamente mediante `mlx_lm.generate` o en flujos multiplataforma soportados por esas librerias para pruebas y generacion.
- Comparativa de eficiencia en memoria unificada: util para ingenieros que necesitan decidir entre cuantizaciones uniformes de 4 bits y cuantizaciones mixtas sobre hardware Apple.
- Educacion y formacion: modelo de referencia didactica para mostrar por que la cuantizacion uniforme trata tensores con sensibilidad distinta y como se asigna el presupuesto de bits por tensor.
- (No se documentan aplicaciones de deteccion de herramientas ni de agentes en la informacion disponible.)

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del autor indica explicitamente que "Evaluation is pending - no benchmark claims until measured on the target hardware", es decir, no existen afirmaciones verificables sobre rendimiento del modelo hasta que se mida en el hardware objetivo (Apple M2 Pro, 32 GB).

## Requisitos de hardware

- Tamano del repositorio en disco: 21,9 GB (safetensors MLX), segun la model card.
- Memoria objetivo: Apple M2 Pro con 32 GB de memoria unificada; el autor indica que el modelo queda completamente residente en RAM con margen para cache KV, sin paginacion desde SSD.
- GPU recomendadas: Apple Silicon (M2 Pro con 32 GB como referencia); no hay datos para GPU NVIDIA o AMD en la informacion disponible.
- Cabe en GPU consumer: Apple M2 Pro de 32 GB (hardware objetivo). No se dispone de datos para GPUs NVIDIA consumer.
- Opciones de despliegue: mlx-lm y mlx-vlm (`mlx_lm.generate --model zoloziak/Gemma-4-26B-A4B-it-mlx-m2pro32 --prompt "Hello"`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-it-mlx-m2pro32 (este) | 26B totales, 4B activos (MoE) | no disponible | Benchmarks pendientes | other (base: google/gemma-4-26B-A4B-it) | MLX, Apple Silicon |
| google/gemma-4-26B-A4B-it | 26B totales, 4B activos (MoE) | no disponible | no disponible en la informacion | other | Hugging Face, modelo base |
| Cuantizaciones uniformes 4-bit de la familia Gemma 4 | no disponible | no disponible | no disponible | otras | no disponible en la informacion |

No se dispone de datos suficientes para comparar con modelos de otros proveedores en cuanto a benchmarks, contexto o rendimiento. La comparativa se limita al modelo base y a cuantizaciones alternativas de la misma familia, todas sin metricas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento sin verificar: la model card indica que la evaluacion esta pendiente y que no se hacen afirmaciones de benchmark hasta que se mida en el hardware objetivo. No se debe asumir calidad equiparable al modelo base.
- Cuantizacion especifica para un hardware: la receta m2pro32 esta calibrada para Apple M2 Pro con 32 GB; su comportamiento en otras configuraciones (mas o menos memoria unificada, otros chips) no esta documentado.
- Licencia "other": hereda la licencia del modelo base google/gemma-4-26B-A4B-it. Las condiciones exactas de uso comercial no aparecen en la informacion proporcionada y deben consultarse en la licencia del modelo base.
- Idiomas y contexto no documentados: la ficha no proporciona informacion sobre idiomas soportados ni longitud de contexto, lo que limita la planificacion de aplicaciones multilingues o de contexto largo.
- Riesgo de alucinacion: no se documenta; aplica el comportamiento habitual de modelos de lenguaje de gran escala.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; los heredados del modelo base y del proceso de entrenamiento no se especifican.
- Despliegue restringido: solo se documenta compatibilidad con mlx-lm y mlx-vlm; no se garantiza funcionamiento en otros motores de inferencia.
- Repositorio sin validacion comunitaria: 45 descargas y 0 "likes" en el momento de redactar la ficha; no hay validacion independiente de la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zoloziak/Gemma-4-26B-A4B-it-mlx-m2pro32
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Receta de cuantizacion: `recipe-m2pro32.json` dentro del repositorio Hugging Face
- Model card original: seccion README del repositorio en Hugging Face
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
