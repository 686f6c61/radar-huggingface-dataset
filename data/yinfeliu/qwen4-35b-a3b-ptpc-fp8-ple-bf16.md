# yinfeliu/Qwen4-35B-A3B-PTPC-FP8-PLE-BF16

## Resumen

Qwen4-35B-A3B-PTPC-FP8-PLE-BF16 es un checkpoint derivado de la familia Qwen4, publicado por el usuario yinfeliu en Hugging Face. El nombre indica una variante MoE (Mixture of Experts) con 35B de parametros totales y 3B activos por token, sometida a un proceso de cuantizacion mixta: pesos FP8 en algunas capas, BF16 en otras y un posible tratamiento especial de los embeddings (PLE, presumiblemente "Per-Layer Embeddings" o similar). El tag `compressed-tensors` confirma que se ha usado la libreria de compresion de Neural Magic/vLLM para el empaquetado.

La relevancia de este checkpoint es practica: ofrece una version cuantizada de un modelo MoE de gran tamano pensada para servir con vLLM u otros runtimes que entiendan `compressed-tensors`, reduciendo el espacio en disco y la VRAM necesaria frente a un BF16 completo. No obstante, se trata de una publicacion sin model card, sin licencia declarada y sin datos de evaluacion, por lo que su uso en produccion requiere verificacion previa.

El dato de parametros reales en safetensors (56.823.261.843, es decir, unos 56,8B) no coincide con el "35B" del nombre del repositorio, lo que sugiere que el identificador puede referirse a una variante concreta o que el checkpoint incluye pesos adicionales (por ejemplo, multiples tensores por capa o embeddings extendidos). Esta discrepancia debe tenerse en cuenta al planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (tag `qwen4_moe`); detalles de capas no disponibles |
| Parametros totales | 56.823.261.843 segun safetensors (el nombre indica 35B) |
| Parametros activos | 3B segun el nombre del repositorio (no verificado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 y BF16 mixtos, formato `compressed-tensors` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (con metadatos `compressed-tensors`) |

## Arquitectura y entrenamiento

El tag `qwen4_moe` y la nomenclatura "A3B" apuntan a una arquitectura de mezcla de expertos con aproximadamente 3B de parametros activos por token sobre un total nominal de 35B. El checkpoint incorpora una estrategia de cuantizacion mixta: parte de los pesos en FP8 (8 bits) y parte en BF16, empaquetados mediante la libreria `compressed-tensors`, que permite a vLLM cargar y ejecutar el modelo con kernels especificos para cada precision. El sufijo "PLE" sugiere un tratamiento diferenciado de los embeddings de capa (posiblemente mantenidos en BF16 para preservar calidad), aunque no hay documentacion que lo confirme.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion de datos ni si hubo fases de RLHF, DPO o ajuste por preferencias. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda la informacion disponible proviene de los metadatos del repositorio y de los tensores de safetensors, no de una model card.

## Capacidades

- Generacion de texto y razonamiento general, asumiendo el comportamiento base de la familia Qwen4 (no verificado en este checkpoint).
- Capacidad de codigo y matematicas, esperable en modelos Qwen, pero sin evaluacion publicada para esta variante.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Ejecucion eficiente en vLLM gracias al formato `compressed-tensors`, con mezcla FP8/BF16.

## Casos de uso

- Servicio de inferencia en vLLM: el checkpoint esta empaquetado con `compressed-tensors`, lo que permite cargarlo directamente en vLLM con cuantizacion FP8 y aprovechar los kernels optimizados para reducir VRAM y aumentar throughput en comparacion con un BF16 completo.
- Despliegue en GPUs de gama alta con memoria limitada: al combinar FP8 y BF16, el modelo ocupa menos que una version BF16 pura, lo que facilita servirlo en una sola GPU de 80 GB (A100/H100) segun la configuracion de tensor parallelism.
- Experimentacion con tecnicas de cuantizacion: util para investigadores que quieran comparar la calidad de una mezcla FP8/BF16 frente al modelo original en tareas de generacion y razonamiento.
- Prototipado de asistentes conversacionales: si el modelo base conserva las capacidades de Qwen4, podria usarse para chats multi-turno, aunque la falta de datos de contexto y evaluacion obliga a validarlo antes.
- Generacion de codigo en pipelines internos: como variante MoE con 3B activos, el coste por token es bajo, lo que lo hace atractivo para autocompletado o generacion de tests en entornos con GPU dedicada.
- Base para fine-tuning ligero: al estar en safetensors y con pesos mixtos, puede servir como punto de partida para LoRA o adaptaciones, aunque la cuantizacion FP8 complica el entrenamiento directo y probablemente requiera de-cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 80,1 GB en disco; en inferencia con FP8/BF16 mixto se necesita al menos esa cantidad de memoria, por lo que no cabe en GPUs consumer de 24 GB (RTX 4090) ni en 48 GB sin offloading.
- GPU recomendadas: H100 80 GB o A100 80 GB, posiblemente con tensor parallelism de 2 GPUs para margen de contexto y cache KV.
- Consumer GPU: no cabe en RTX 4090, 4080 ni similares; requeriria offloading a RAM/CPU con llama.cpp, pero el formato `compressed-tensors` no es directamente compatible con llama.cpp.
- Opciones de despliegue: vLLM (soporte nativo de `compressed-tensors`), TGI con soporte limitado, y potencialmente SGLang. Ollama y llama.cpp no soportan este formato sin conversion.
- Latencia y throughput: no disponibles; dependeran del hardware y del numero de expertos activos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-PTPC-FP8-PLE-BF16 | 56,8B (safetensors) | 3B (segun nombre) | no disponible | no disponible | safetensors + compressed-tensors |
| Qwen3-30B-A3B | 30B | 3B | 128K (segun Qwen3) | Apache 2.0 (Qwen3) | safetensors, GGUF |
| Mixtral 8x7B | 46,7B | 12,9B | 32K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-V2-Lite | 15,7B | 2,4B | 32K | MIT (codigo) / modelo abierto | safetensors |

La comparativa es orientativa: no hay datos de rendimiento de este checkpoint, y la licencia del modelo no esta declarada, lo que lo situa en desventaja frente a alternativas con licencia clara como Qwen3 o Mixtral.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones.
- Licencia no declarada: no se puede asumir uso comercial permitido; contactar con el autor antes de cualquier despliegue en produccion.
- Discrepancia entre el nombre (35B) y los parametros reales (56,8B): verificar la arquitectura antes de planificar memoria.
- Riesgo de alucinacion: inherente a los modelos generativos y no cuantificado para esta variante.
- La cuantizacion FP8 puede degradar la calidad frente al modelo BF16 original; no hay evaluacion comparativa publicada.
- Formato `compressed-tensors` limita las opciones de despliegue (no compatible con llama.cpp/Ollama sin conversion).
- Repositorio con 0 descargas y 1 like: sin validacion por parte de la comunidad.
- Idiomas soportados no documentados; no asumir multilingue sin pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/yinfeliu/Qwen4-35B-A3B-PTPC-FP8-PLE-BF16
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
