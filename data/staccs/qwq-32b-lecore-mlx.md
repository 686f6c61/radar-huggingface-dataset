# staccs/QwQ-32B-lecore-mlx

## Resumen

staccs/QwQ-32B-lecore-mlx es una cuantizacion experimental de Qwen/QwQ-32B, el modelo de razonamiento de 32 000 millones de parametros desarrollado por Alibaba Qwen. El autor del repositorio, staccs, aplica una mezcla de cuantizacion por capas (2, 3 y 4 bits) sobre los tensores lineales del decoder, con embeddings a 4 bits y lm_head a 6 bits, empaquetada en formato MLX safetensors para su ejecucion en Apple Silicon mediante mlx-lm. El resultado pesa unos 12,99 GB y esta pensado para caber en equipos con 24-36 GB de memoria unificada.

El modelo base QwQ-32B es un transformer denso de tipo Qwen2ForCausalLM orientado a razonamiento explicito, con una ventana de contexto nativa de 32 768 tokens y licencia Apache 2.0. Esta version mantiene esa licencia y la familia arquitectonica, pero sustituye los pesos originales por una mezcla cuantizada optimizada con una heuristica de asignacion de bits guiada por divergencia KL sobre un conjunto de calibracion propio.

La relevancia de esta ficha es doble. Por un lado, demuestra una tecnica de cuantizacion mixta con mediciones reproducibles de perplexity y un subconjunto de MMLU. Por otro, la model card del autor incluye un aviso explicito de que el repositorio es un "open bake" incompleto: varias comprobaciones de integridad (carga con el loader estandar, identidad respecto al checkpoint base, traza SHA-256) figuran como pendientes o fallidas, por lo que debe tratarse como material de evaluacion, no como un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen2ForCausalLM (model_type: qwen2) |
| Parametros totales | 32 763 876 352 (32,76 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32 768 tokens (contexto nativo de Qwen/QwQ-32B; la model card no lo redefine) |
| Tipos de cuantizacion | MLX affine 3-bit "lecore", con mezcla por capas: 157 tensores a 2 bits, 218 a 3 bits, 73 a 4 bits; embeddings 4 bits, lm_head 6 bits, group size 64 |
| Idiomas soportados | en (segun la model card; el modelo base QwQ-32B soporta varios idiomas, pero este repo solo declara ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 3 archivos, ~12,99 GB de pesos (14,10 GB totales) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/QwQ-32B: un transformer decoder-only denso de 64 capas, con atencion de causal estandar, RoPE y normalizacion RMSNorm, sin mezcla de expertos. Sobre esa base, el autor de este repositorio no reentrena ni hace fine-tuning; unicamente cuantiza. La innovacion tecnica de esta ficha esta en el procedimiento de cuantizacion: cada tensor lineal del decoder se cuantiza de forma aislada a 2, 3 y 4 bits con grupo 64, y se mide el dano como divergencia KL entre la distribucion fp16 y la cuantizada sobre una mezcla de calibracion de 3066 tokens de WikiText-2 train, 1022 tokens de codigo Python y un conjunto de sondas estructuradas (prosa, codigo, SQL, markdown). Despues se asigna el numero de bits de forma greedy: se parte de 4 bits en todos los tensores y se aplica repetidamente la degradacion con menor dano medido por byte ahorrado hasta encajar en el presupuesto de tamano. La conversion se realiza con `mlx_lm.convert` y un `quant_predicate` por capa.

No se dispone de informacion sobre el dataset de entrenamiento original de QwQ-32B en la documentacion proporcionada, ni sobre si hubo RLHF, DPO u otras etapas de alineamiento. La model card de este repositorio no las detalla y se limita a describir el proceso de cuantizacion. Tampoco se documenta ninguna innovacion de decodificacion especulativa, atencion lineal o modos hibridos en esta variante.

## Capacidades

- Generacion de texto conversacional y de un solo turno, heredada de QwQ-32B.
- Razonamiento explicito con cadenas de pensamiento largas (el modelo base usa etiquetas think; esta variante conserva la plantilla de chat original en `chat_template.jinja`).
- Resolucion de problemas matematicos de varios pasos, segun el rendimiento medido en GSM8K del modelo base (no reproducido en esta ficha).
- Generacion y comprension de codigo en Python, con perplexity medida sobre un slice de codigo Python (4,70 frente a 3,42 del bf16 de referencia).
- Soporte de tool calling y function calling: no confirmado en la model card de este repositorio; el modelo base QwQ-32B lo soporta, pero la cuantizacion agresiva puede degradarlo y no se ha verificado.
- Capacidades de agente y razonamiento multi-paso: teoricamente heredadas del base, sin validacion publicada en este repo.
- Capacidades multilingues: la model card solo declara ingles; el base soporta mas idiomas, pero no hay medicion en esta variante.
- No se declaran capacidades de vision, audio ni thinking mode adicionales mas alla del razonamiento nativo del base.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion mixta: el repositorio sirve como referencia reproducible para investigadores que quieran comparar la asignacion greedy por capas (2/3/4 bits) frente a la cuantizacion uniforme a 3 bits, usando las perplexities publicadas sobre WikiText-2 test y codigo Python.
- Prototipado de razonamiento en Apple Silicon: con 12,99 GB de pesos, el modelo cabe en un Mac de 24-36 GB de memoria unificada y permite probar prompts de razonamiento largo sin depender de GPUs dedicadas, usando `mlx_lm.generate` con `--max-kv-size 8192`.
- Generacion de codigo en local para tareas de un solo desarrollador: la perplexity de codigo (4,70) es aceptable para autocompletado y generacion de scripts, aunque el autor advierte que la perplexity de contexto corto no predice la calidad en tareas largas.
- Educacion y demostraciones de modelos de razonamiento: util para talleres o cursos en los que se quiera mostrar el comportamiento de un modelo de 32B con etiquetas think en hardware de consumo, sin infraestructura de servidor.
- Investigacion sobre degradacion por cuantizacion: el histograma de bits por capa (157 tensores a 2 bits, 218 a 3, 73 a 4) y las metricas KL permiten estudiar que capas toleran mas compresion y cuales conviene mantener en precision alta.
- Base para experimentos de "bake" y verificacion de integridad: la seccion Gate de la model card documenta un protocolo de comprobaciones (stock-loader, base-identity, forward-reads-circuit, sha256-trace) que puede reutilizarse como plantilla para auditar otros checkpoints cuantizados.
- Despliegue en entornos con memoria muy limitada: con 14,10 GB totales y 12,10 GB de pesos, es una opcion para portatiles Apple con 24 GB si se reduce el contexto KV y se acepta la perdida de calidad documentada.

## Benchmarks y rendimiento

Datos publicados en la model card del autor, medidos sobre los pesos enviados desquantizados a bf16 en GPU. MMLU 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). El autor advierte de un ruido de muestreo de ±2-4 puntos por usar subconjuntos.

| Modelo | Tamano pesos (GB) | bpw | WikiText-2 ppl (32704 tok) | Python-code ppl (8176 tok) | MMLU 5-shot | GSM8K strict | GSM8K flexible |
|---|---|---|---|---|---|---|---|
| bf16 referencia | – | 16 | 7,6332 | 3,4185 | no disponible | no disponible | no disponible |
| leCore mix (este repo) | 12,99 | 3,172 | 12,9810 | 4,7021 | 77,2 % | – | – |
| MLX 3-bit stock, group 64 | 14,34 | 3,500 | 11,3413 | 4,3705 | no disponible | no disponible | no disponible |

Observacion: la mezcla leCore obtiene peor perplexity que la cuantizacion stock a 3 bits uniforme (12,98 frente a 11,34 en WikiText-2; 4,70 frente a 4,37 en codigo) a pesar de ocupar menos espacio (12,99 GB frente a 14,34 GB). El autor no ofrece una explicacion en la informacion disponible. No se han publicado resultados de GSM8K en esta variante.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 12,99 GB de pesos mas overhead de KV cache; con contexto de 8192 tokens el consumo total ronda los 14-16 GB. La model card indica que cabe en 24 GB, 36 GB y 128 GB (Strix Halo).
- GPU recomendadas: Apple Silicon con 24 GB o mas de memoria unificada (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max). En GPUs NVIDIA no es directamente ejecutable sin conversion previa, ya que el formato es MLX safetensors.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 24 GB o superior. En GPUs dedicadas de consumo (RTX 4090, 24 GB) requeriria conversion a otro formato (GGUF o transformers) no incluida en el repo.
- Opciones de despliegue: `mlx-lm` en Apple Silicon (comando documentado: `mlx_lm.generate --model staccs/QwQ-32B-lecore-mlx --prompt "Hello" --max-tokens 256 --max-kv-size 8192`). El autor menciona loaders para ROCm, MLX y MPS en pull requests abiertos del proyecto TensorFold (PR #4, #5, #6), pero indica que ningun checkpoint ha generado tokens con ellos todavia. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Ajuste en macOS: en un Mac de 36 GB puede ser necesario elevar el limite de memoria cableada de la GPU con `sudo sysctl iogpu.wired_limit_mb=30000`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| staccs/QwQ-32B-lecore-mlx | 32,76 B | 32 768 (heredado del base) | MLX mixta 2/3/4 bits | 12,99 GB | Apache 2.0 | Hugging Face, solo MLX |
| Qwen/QwQ-32B (bf16) | 32,76 B | 32 768 | bf16 | ~65 GB | Apache 2.0 | Hugging Face, transformers |
| Qwen/QwQ-32B (MLX 3-bit stock) | 32,76 B | 32 768 | MLX 3-bit uniforme, group 64 | 14,34 GB | Apache 2.0 | Referencia citada por el autor, no enlazada |
| Qwen2.5-32B-Instruct | 32,5 B | 32 768 | bf16 | ~65 GB | Apache 2.0 | Hugging Face, transformers |

La comparativa se limita a variantes del mismo modelo base y a su hermano Qwen2.5-32B-Instruct, porque no se dispone de datos de benchmarks de esta cuantizacion frente a otros modelos de la misma categoria en la informacion proporcionada. El rendimiento medido (MMLU 77,2 % sobre subconjunto) no es directamente comparable con cifras publicadas de terceros al usar subconjuntos reducidos.

## Limitaciones y advertencias

- El repositorio se declara explicitamente como "open bake" incompleto: la comprobacion `forward-reads-circuit` figura como fallida y `stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` como pendientes. No hay evidencia de que los pesos carguen correctamente con el loader estandar de transformers.
- La model card retira afirmaciones de versiones anteriores (circuitos generados, trazas SHA-256, QWork/1, Leanify/1) y advierte de que "una tarjeta no hace un bake; el forward pass lo hace". Tratar el checkpoint como experimental.
- Perplexity peor que la cuantizacion stock a 3 bits uniforme (12,98 frente a 11,34 en WikiText-2), lo que sugiere que la heuristica greedy no ha superado a la linea base en calidad por bit.
- La cuantizacion mixta incluye 157 tensores a 2 bits, un nivel agresivo que puede degradar tareas de razonamiento y tool calling no medidas en la model card.
- Solo se declara idioma ingles; el comportamiento multilingue del base no esta validado en esta variante.
- Los benchmarks publicados usan subconjuntos (10 preguntas por materia en MMLU, 100 problemas en GSM8K) con ruido de ±2-4 puntos; no hay resultados de HumanEval, GSM8K ni tareas de agente.
- No hay resultados de tool calling, function calling ni razonamiento multi-paso medidos sobre esta cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero el estado de integridad del checkpoint hace desaconsejable su uso en produccion sin verificacion previa.
- El repositorio incluye un archivo `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre, segun la propia model card; su proposito no esta documentado.
- El modelo base QwQ-32B puede generar contenido con sesgos y alucinaciones; la cuantizacion agresiva puede amplificar estos efectos, aunque no se han publicado evaluaciones especificas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/QwQ-32B-lecore-mlx
- Modelo base Qwen/QwQ-32B: https://huggingface.co/Qwen/QwQ-32B
- Pull request TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- Pull request TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- Pull request TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Commit upstream citado en la model card: `976055f8c83f394f35dbd3ab09a285a984907bd0`
- Commit de bake citado en la model card: `d2dc69f73360e54b38a2a459d6e2397aa02b2e60e31497d52711978112441dcb`
