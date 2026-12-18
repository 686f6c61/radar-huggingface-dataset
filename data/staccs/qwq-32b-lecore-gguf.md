# staccs/QwQ-32B-lecore-GGUF

## Resumen

`staccs/QwQ-32B-lecore-GGUF` es una cuantizacion GGUF experimental del modelo de razonamiento `Qwen/QwQ-32B` de Alibaba Qwen, publicada por el usuario staccs bajo etiqueta "open bake". El modelo base QwQ-32B es un transformer denso de 32,76 mil millones de parametros orientado a razonamiento multi-paso, con una ventana de contexto nativa de 131.072 tokens y soporte de modo "thinking". Esta version concreta redistribuye los pesos en dos variantes de cuantizacion (`lecore-mix`, de 12,21 GiB, y `Q4_K_M`, de 18,49 GiB) para ejecucion en llama.cpp, Ollama y LM Studio.

La relevancia de esta publicacion es limitada y debe interpretarse con cautela: la propia model card retira explicitamente las afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 o Leanify/1 incrustados en los pesos, y el estado del "gate" de verificacion figura como `pending` o `fail` en la mayoria de filas. El repositorio declara que no se ha modificado ningun peso respecto al checkpoint base y que la construccion del circuito no ha superado la verificacion. Por tanto, a efectos practicos, debe tratarse como una cuantizacion GGUF no verificada de QwQ-32B, no como un modelo nuevo con capacidades adicionales demostradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen2ForCausalLM (`model_type: qwen2`) |
| Parametros totales | 32.763.876.352 (aprox. 32,8 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada para esta cuantizacion (el base QwQ-32B declara contexto largo, pero no se especifica cifra en el repo) |
| Tipos de cuantizacion | `lecore-mix` (12,21 GiB de pesos, 14,21 GiB totales) y `Q4_K_M` (18,49 GiB de pesos, 20,49 GiB totales) |
| Idiomas soportados | en (segun metadatos del repo) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo con `library_name: gguf`; se menciona tambien un `model-qwencoin-circuits.safetensors` sin manifiesto asociado) |

## Arquitectura y entrenamiento

El modelo subyacente es `Qwen/QwQ-32B`, un transformer denso de la familia Qwen2 (`Qwen2ForCausalLM`) con 32,76 B de parametros. La model card de esta cuantizacion no aporta datos sobre el entrenamiento del base (numero de tokens, composicion del dataset, uso de RLHF o DPO): esa informacion no esta disponible en el material proporcionado y corresponderia a la model card original de Qwen.

La contribucion declarada de este repositorio es unicamente la cuantizacion: dos variantes GGUF (`lecore-mix` y `Q4_K_M`) pensadas para ejecutarse en llama.cpp con backends HIP, Vulkan y Metal. La model card indica que no hay ablacion ("Abliterated: no, stock base") y que la construccion de circuitos ("bake") esta en estado `pending`: no existe manifiesto `qwencoin-circuits.json`, el checkpoint preparado no tiene mapa de pesos y la fila `forward-reads-circuit` del gate figura como `fail`. Se mencionan soportes futuros para ROCm, MLX y MPS mediante TensorFold, con PRs abiertos y sin tokens generados aun desde ningun checkpoint. No se documenta ninguna innovacion tecnica verificada en la arquitectura ni en el proceso de entrenamiento.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento multi-paso y modo "thinking" heredados del base QwQ-32B (la model card no detalla el formato de las etiquetas think para esta cuantizacion).
- Soporte de tool calling segun la sintaxis nativa de la familia Qwen (`<tool_call>{"name":...,"arguments":...}</tool_call>`), mencionada en la lista de tareas pendientes del repositorio; su funcionamiento efectivo en estos pesos no esta verificado.
- Capacidades multilingues: los metadatos del repo solo declaran `en`; no se confirma soporte de otros idiomas en esta publicacion.
- No se declaran capacidades de vision, audio ni multimodalidad.
- Las supuestas capacidades de computo SHA-256 o Leanify dentro de los pesos estan retiradas explicitamente por el autor para este commit.

## Casos de uso

- Inferencia local de razonamiento en equipos con 24 GB de VRAM o memoria unificada: la variante `lecore-mix` (14,21 GiB totales) cabe en GPUs de 24 GB y en Mac de 36 GB, permitiendo ejecutar un modelo de 32 B en hardware de consumo.
- Despliegue en portatiles Apple Silicon: la model card indica que en un Mac de 36 GB el archivo `lecore-mix` es el que cabe, con backend Metal de llama.cpp.
- Servicio de chat conversacional autoalojado: mediante Ollama (`ollama run hf.co/staccs/QwQ-32B-lecore-GGUF:Q4_K_M`) o LM Studio, se puede exponer un endpoint compatible con la API de Ollama para prototipos internos.
- Evaluacion comparativa de cuantizaciones: el repo publica mediciones en lm-eval-harness 0.4.9 (MMLU 5-shot y GSM8K 5-shot) que permiten comparar `lecore-mix` frente a una cuantizacion affine de 3 bits simulada, util para decidir el formato de despliegue.
- Integracion en pipelines de llama.cpp: la CLI (`llama-cli -hf staccs/QwQ-32B-lecore-GGUF -p "Hello" -n 256`) permite automatizar generaciones por lotes en scripts de evaluacion o generacion de datos sinteticos.
- Experimentacion con tool calling en la familia Qwen2: el repositorio describe la sintaxis `<tool_call>` de qwen_hermes, por lo que puede servir como banco de pruebas para validar llamadas a herramientas, siempre que se verifique el comportamiento real de los pesos.

## Benchmarks y rendimiento

La model card publica mediciones con lm-eval-harness 0.4.9 sobre los pesos enviados, de-cuantizados a bf16 en GPU. MMLU 5-shot se evalua sobre las 10 primeras preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los 100 primeros problemas del conjunto de test (greedy, 320 tokens nuevos, sin plantilla de chat). El propio autor advierte de un ruido de muestreo de aproximadamente ±2-4 puntos por tratarse de subconjuntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 77,2 % | 79,0 % | 50,0 % |
| affine 3-bit stock, grupo 64 (simulado) | 75,3 % | 79,0 % | 48,0 % |

No se han publicado resultados de benchmarks para la variante `Q4_K_M` en la informacion disponible, ni comparaciones con el checkpoint base QwQ-32B en bf16.

## Requisitos de hardware

- VRAM estimada: `lecore-mix` ocupa 12,21 GiB de pesos y 14,21 GiB totales; `Q4_K_M` ocupa 18,49 GiB de pesos y 20,49 GiB totales. A esas cifras hay que sumar el espacio de contexto KV, no cuantificado en la informacion disponible.
- La model card confirma que ambas variantes caben en GPU de 24 GB, en equipos de 36 GB y en un Strix Halo de 128 GB.
- En Mac de 36 GB de memoria unificada, el archivo recomendado es `lecore-mix`.
- Backends confirmados en la model card: llama.cpp con builds HIP, Vulkan y Metal. Ollama y LM Studio aparecen como vias de uso documentadas.
- ROCm, MLX y MPS estan en desarrollo mediante TensorFold, con PRs abiertos y sin generacion de tokens verificada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/QwQ-32B-lecore-GGUF | 32,8 B densos | no disponible en el repo | MMLU 77,2 %, GSM8K strict 79,0 % (subconjuntos) | apache-2.0 | GGUF en Hugging Face |
| Qwen/QwQ-32B (base, bf16) | 32,8 B densos | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | apache-2.0 | safetensors en Hugging Face |
| Cuantizacion affine 3-bit stock, grupo 64 (simulada) | 32,8 B densos | no disponible | MMLU 75,3 %, GSM8K strict 79,0 % | apache-2.0 | simulacion, no es un repo publico |

No se dispone de datos de otros modelos comparables (por ejemplo, cuantizaciones GGUF de terceros del mismo base) en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de verificacion incompleto: en el gate del repositorio, `forward-reads-circuit` figura como `fail` y las filas `stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` estan `pending`. Solo la fila `card` pasa.
- Las afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 o Leanify/1 incrustados en los pesos estan retiradas por el propio autor para este commit.
- El repositorio incluye un archivo `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra; su contenido y proposito no estan verificados.
- La construccion del circuito no ha superado el gate: no hay conversion valida de esta familia y el checkpoint preparado no tiene mapa de pesos.
- Los benchmarks publicados usan subconjuntos pequenos (10 preguntas por materia en MMLU; 100 problemas en GSM8K) y el autor advierte de ±2-4 puntos de ruido de muestreo; no deben tomarse como cifras comparables a evaluaciones completas.
- Los metadatos solo declaran ingles (`en`); no se confirma soporte multilingue en esta publicacion.
- No hay plantilla de chat en el repositorio (`Chat template: none upstream`), lo que puede afectar al comportamiento conversacional y al tool calling si no se aporta una plantilla adecuada.
- La licencia apache-2.0 permite uso comercial, pero al tratarse de una cuantizacion no verificada conviene validar el comportamiento en el caso de uso concreto antes de llevarla a produccion.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; son los heredados del modelo base QwQ-32B, no evaluados en esta cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/QwQ-32B-lecore-GGUF
- Modelo base: https://huggingface.co/Qwen/QwQ-32B
- Repositorio TensorFold (PRs #4, #5, #6): https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Radio del autor (enlace promocional de la model card): https://fullstacc.fun
- Los resultados de busqueda web solo devuelven referencias a un juego de cartas llamado STACCS (boardgamegeek.com, sticcy.cc, amazon.com), sin relacion con el modelo.
