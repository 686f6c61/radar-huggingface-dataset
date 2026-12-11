# zviratko/Qwen4-35B-A3B-Uncensored-oQ4e-mtp

## Resumen

zviratko/Qwen4-35B-A3B-Uncensored-oQ4e-mtp es una cuantizacion en 4 bits del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un fine-tune sin censura de la familia Qwen4-35B-A3B. El trabajo lo firma el usuario zviratko y se distribuye exclusivamente en formato MLX, es decir, pensado para ejecutarse sobre el framework de Apple para silicio propio (chips M-series). El repositorio contiene 56.823.261.843 parametros en safetensors y ocupa 35,2 GB.

La particularidad tecnica del artefacto es doble. Por un lado, la cuantizacion se realizo con oMLX despues del arreglo introducido en el PR #6207, que corrige el proceso de cuantizacion. Por otro, el autor reemplazo la cabeza MTP (multi-token prediction) por la version actualizada del modelo stock Qwen/Qwen4-35B-A3B en el commit e45bb95, re-cuantizandola con los mismos bits por modulo, tamanos de grupo e imatrix oQe originales. Segun la model card, la cabeza del modelo fuente era identica byte a byte a la anterior, por lo que el intercambio es equivalente.

El modelo resulta relevante para quienes necesitan ejecutar localmente en Mac un MoE de gran tamano con capacidades sin censura y decodificacion especulativa via MTP, en un espacio de 35 GB. Ahora bien, la informacion publicada es muy escasa: no hay pipeline declarado, ni licencia, ni idiomas, ni benchmarks, y las descargas son 254 con 2 likes, lo que indica un artefacto de nicho y reciente (diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (tag qwen4_moe), con cabeza MTP para decodificacion multi-token |
| Parametros totales | 56.823.261.843 (~56,8 B) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, es decir, ~3 B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (oQ4e), cuantizacion por modulo con group sizes e imatrix oQe |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano del repositorio | 35,2 GB |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored |
| Descargas / likes | 254 / 2 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE), segun el tag qwen4_moe y la nomenclatura 35B-A3B del modelo base, que sugiere del orden de 3 mil millones de parametros activos por token sobre un total nominal de 35 B. El repositorio, sin embargo, declara 56,8 B de parametros reales en safetensors, una discrepancia que la informacion disponible no permite resolver (podria deberse a la inclusion de tensores adicionales, a la cabeza MTP o a diferencias de conteo entre el modelo original y el fine-tune). El modelo incorpora una cabeza MTP (multi-token prediction), utilizada para decodificacion especulativa y aceleracion de la generacion.

El proceso de entrenamiento del modelo base no esta documentado en la informacion proporcionada: no se especifican tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion. Lo unico documentado es el post-procesado de cuantizacion: oMLX tras el PR #6207, con re-cuantizacion de todos los tensores mtp.* desde la cabeza stock actualizada de Qwen/Qwen4-35B-A3B (commit e45bb95, "Update MTP weights (1207)"), manteniendo bits por modulo, group sizes e imatrix oQe originales. El tronco del modelo no se modifico.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque no se detallan en la informacion disponible.
- Generacion de codigo y matematicas: previsible por la familia Qwen, pero sin confirmacion documentada.
- Decodificacion especulativa mediante cabeza MTP, que permite generar varios tokens por paso y reducir latencia.
- Modo sin censura: el fine-tune OpenUncensored elimina total o parcialmente los filtros de rechazo del modelo original, segun la denominacion del modelo base.
- Tool calling / function calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Vision, audio u otras modalidades: no disponible en la informacion.

## Casos de uso

- Inferencia local en Mac con silicio Apple: el formato MLX y el tamano de 35,2 GB permiten cargar el modelo en equipos con memoria unificada de 48 GB o superior, usando mlx-lm para generacion de texto sin GPU dedicada.
- Prototipado de investigación sin restricciones de contenido: el caracter uncensored del fine-tune lo hace util para estudiar comportamientos del modelo en dominios donde los filtros de seguridad interfieren, siempre con revision etica y legal previa.
- Evaluacion de decodificacion especulativa: la cabeza MTP actualizada permite medir la ganancia de throughput frente a decodificacion autoregresiva estandar en un MoE cuantizado a 4 bits.
- Generacion de texto creativo y role-play: el modelo sin censura evita rechazos en narrativa adulta o temas sensibles, un nicho habitual de los fine-tunes uncensored.
- Experimentacion con cuantizacion oQ4e: sirve como referencia para comparar la calidad de oMLX con imatrix frente a otras recetas de 4 bits (GGUF Q4_K_M, AWQ, etc.) sobre el mismo modelo base.
- Despliegue de bajo coste en estaciones de trabajo Apple: al no requerir GPU NVIDIA, permite montar un servicio de generacion interno en un Mac Studio con memoria unificada grande.
- Analisis de sesgos y seguridad: util para auditar como un fine-tune sin censura modifica las respuestas del modelo original en prompts sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 40 GB libres para cargar los 35,2 GB de pesos en 4 bits, mas overhead de KV cache y activaciones; se recomienda 48 GB o mas.
- GPU recomendadas: exclusivamente Apple Silicon (M1/M2/M3/M4 Pro, Max y Ultra). El formato MLX no es compatible con CUDA.
- Cabe en consumer GPU: si, en equipos Apple con memoria unificada de 48 GB o superior (Mac Studio, MacBook Pro M-Max de gama alta). No es ejecutable en GPUs NVIDIA consumer sin conversion previa a otro formato.
- Opciones de despliegue: mlx-lm (libreria nativa), mlx-community y herramientas derivadas de MLX. No es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion.
- Latencia y throughput: no disponibles en la informacion. La presencia de MTP sugiere mejoras de velocidad, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zviratko/Qwen4-35B-A3B-Uncensored-oQ4e-mtp | ~56,8 B (MoE, ~3 B activos segun nombre) | no disponible | MLX safetensors 4 bits | no disponible | Este modelo; incluye MTP actualizado |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | safetensors (full precision) | no disponible | Modelo base sin cuantizar |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | safetensors | no disponible | Modelo stock original, con censura |
| Otras cuantizaciones GGUF del mismo base | no disponible | no disponible | GGUF | no disponible | Ejecutables en llama.cpp/Ollama, no en MLX |

La comparacion cuantitativa de rendimiento no es posible con la informacion disponible.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar la licencia del modelo base antes de cualquier despliegue en produccion.
- Modelo sin censura: puede generar contenido ofensivo, ilegal o danino; requiere moderacion externa y revision legal antes de exponerlo a usuarios finales.
- Solo compatible con MLX y Apple Silicon: no se puede ejecutar en infraestructura NVIDIA sin conversion a otro formato, lo que limita su uso en servidores convencionales.
- Discrepancia de parametros: el nombre indica 35B pero safetensors declara 56,8 B; conviene verificar el conteo real antes de planificar memoria.
- Sin datos de benchmarks, contexto, idiomas ni pipeline: imposible evaluar calidad, cobertura linguistica o idoneidad para tareas concretas sin pruebas propias.
- Riesgo de alucinacion y sesgos: no documentados, pero inherentes a cualquier LLM; el fine-tune sin censura puede amplificar sesgos al eliminar filtros.
- Repositorio de nicho: 254 descargas y 2 likes, sin garantia de mantenimiento ni soporte por parte del autor.
- La cabeza MTP fue re-cuantizada por el autor; aunque la model card afirma que el intercambio es equivalente, conviene validar la calidad de generacion frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/zviratko/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo stock Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de actualizacion de pesos MTP (1207): https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- PR #6207 de oMLX (mencionado en la model card, sin URL directa en la informacion): no disponible
- Framework MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
