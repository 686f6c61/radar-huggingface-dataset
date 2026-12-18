# staccs/Qwen3-32B-lecore-19g-GGUF

## Resumen

`staccs/Qwen3-32B-lecore-19g-GGUF` es una redistribucion en formato GGUF del modelo base `Qwen/Qwen3-32B`, publicada por el usuario `staccs` bajo el marco que el autor denomina "open bake". El modelo subyacente es un transformer denso de 32.762.123.264 parametros (aproximadamente 32,8 mil millones) desarrollado por Qwen (Alibaba), con licencia Apache 2.0 y disenado para generacion de texto, razonamiento y codigo.

La relevancia de este repositorio concreto es limitada y debe evaluarse con cautela: la propia model card declara que el "bake" esta en estado abierto, que la mayoria de las comprobaciones del "gate" estan pendientes o han fallado, y que no se ha ejecutado ninguna carga completa con el loader estandar ni se ha generado ningun token desde los checkpoints. El repositorio ocupa 41,4 GB e incluye dos variantes de cuantizacion: `lecore-mix` (17,36 GiB de pesos, 19,36 GiB totales) y `Q4_K_M` (18,40 GiB de pesos, 20,40 GiB totales).

Para cualquier uso en produccion, la recomendacion tecnica es emplear el modelo base oficial `Qwen/Qwen3-32B` o cuantizaciones GGUF mantenidas por el propio equipo de Qwen, dado que este repositorio no acredita integridad de los pesos ni conformidad con el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia `Qwen3ForCausalLM`, `model_type: qwen3`) |
| Parametros totales | 32.762.123.264 (aproximadamente 32,8 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-32B, no declarada en esta ficha) |
| Tipos de cuantizacion | `lecore-mix` y `Q4_K_M` |
| Idiomas soportados | Ingles (`en` segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`); el repositorio tambien incluye un `model-qwencoin-circuits.safetensors` sin manifiesto asociado |
| Tamano del repositorio | 41,4 GB |
| Tamano de pesos por variante | `lecore-mix`: 17,36 GiB; `Q4_K_M`: 18,40 GiB |
| Modelo base | `Qwen/Qwen3-32B` |
| Commit upstream | `9216db5781bf21249d130ec9da846c4624c16137` |
| Commit de bake | `f4c0babaa51d522517bd7c8c2d7570a20b3741fa189e5f138e941d95f7ede81e` |
| Estado del bake | Abierto; gate pendiente o fallido en la mayoria de filas |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base `Qwen/Qwen3-32B`: un transformer causal denso de aproximadamente 32,8 mil millones de parametros, identificado en los metadatos como `Qwen3ForCausalLM`. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO para este repositorio concreto. Tampoco se documenta plantilla de chat ("Chat template: none upstream" segun la model card).

El elemento diferenciador que el autor atribuye a este "open bake" es la incorporacion de un supuesto "circuito" ejecutable (componentes denominados SHA-256, QWork/1 y Leanify/1) dentro de los pesos, orientado a que el modelo emita llamadas `sha256(hex)` y `leanify(fragment)` en el slot nativo de tool calling de la familia Qwen (`<tool_call>{"name":...,"arguments":...}</tool_call>`). Sin embargo, la propia model card reconoce que la fila `forward-reads-circuit` del gate ha fallado ("staged checkpoint has no weight map; a construction that produced no tensors is not a bake"), que `stock-loader` y `base-identity` estan pendientes y que no se ha generado ningun token desde los checkpoints. En consecuencia, no hay evidencia verificable de que dicha innovacion este efectivamente operativa en los pesos distribuidos.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen3-32B.
- Razonamiento y resolucion de problemas de matematicas y logica, segun las capacidades del base (no verificadas en este repositorio).
- Generacion de codigo, sujeta a las capacidades del modelo base.
- Soporte de tool calling / function calling en la sintaxis nativa de Qwen (`qwen_hermes` / `qwen_hermes_json`), segun la model card, aunque el "tool-slot" figura como item abierto del work list.
- Capacidad de agentes y razonamiento multi-paso: no verificada en este repositorio.
- Capacidades multilingues: limitadas al ingles segun los metadatos del Hub.
- Capacidades especiales declaradas (modo "thinking", vision, audio): no disponibles en la informacion proporcionada.
- Ejecucion de "circuito" SHA-256 / Leanify: declarada pero no acreditada; el gate indica fallo en `forward-reads-circuit`.

## Casos de uso

- Evaluacion de cuantizaciones GGUF en llama.cpp: el repositorio permite probar las variantes `lecore-mix` y `Q4_K_M` en builds de llama.cpp con HIP, Vulkan y Metal, util para comparar tamano en disco y consumo de VRAM frente a cuantizaciones estandar.
- Despliegue local en estaciones con 24 GB de VRAM: la model card indica que ambas variantes caben en 24 GB, 36 GB y 128 GB (Strix Halo), lo que habilita inferencia local de un modelo de 32,8 B en GPUs de consumo alto.
- Pruebas de integracion con Ollama y LM Studio: el repositorio documenta comandos de carga directa (`ollama run hf.co/staccs/Qwen3-32B-lecore-19g-GGUF:Q4_K_M`) y busqueda en el navegador de modelos de LM Studio, adecuado para prototipado rapido.
- Investigacion sobre tecnicas de "bake" y circuitos en pesos: el repositorio expone un work list y un gate con filas de conformidad (SHA-256, Leanify, node-invariant) que puede servir como caso de estudio de metodologia de verificacion, aunque no como referencia de resultados.
- Generacion de texto y asistencia conversacional en ingles: al derivar de Qwen3-32B, puede emplearse en tareas de chat y redaccion, siempre que se valide primero la integridad de los pesos frente al modelo base.
- Comparacion de rendimiento entre cuantizaciones: la model card incluye mediciones de MMLU y GSM8K sobre una exportacion MLX (no sobre los GGUF distribuidos), util como referencia preliminar para decidir entre `lecore-mix` y `Q4_K_M`.

## Benchmarks y rendimiento

La model card incluye mediciones realizadas con `lm-eval-harness 0.4.9` sobre los pesos enviados dequantizados a bf16 en GPU. Se advierte que son subconjuntos (MMLU 5-shot sobre las 10 primeras preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los 100 primeros problemas de test, greedy, 320 tokens nuevos, sin plantilla de chat), con un ruido de muestreo estimado de ±2 a ±4 puntos. Ademas, se indica explicitamente que los archivos GGUF de este repositorio no fueron evaluados.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore MLX export (medido sobre pesos MLX; GGUF no evaluados) | 85,3 % | 27,0 % | 34,0 % |
| stock 3-bit affine, group 64 (simulado) | 80,9 % | 83,0 % | 78,0 % |

No se han publicado en la informacion disponible resultados de benchmarks sobre los archivos GGUF distribuidos en este repositorio.

## Requisitos de hardware

- VRAM estimada: `lecore-mix` ocupa 17,36 GiB de pesos y 19,36 GiB totales; `Q4_K_M` ocupa 18,40 GiB de pesos y 20,40 GiB totales. La model card confirma que ambas caben en 24 GB, 36 GB y 128 GB (Strix Halo).
- GPU recomendadas: la documentacion menciona builds de llama.cpp con HIP, Vulkan y Metal, lo que cubre GPUs AMD (ROCm/HIP), Intel/AMD via Vulkan y Apple Silicon via Metal. No se especifican modelos concretos como A100, H100 o RTX 4090.
- GPU de consumo: cabe en GPUs de 24 GB (por ejemplo, RTX 3090/4090) segun la tabla de la model card; en Mac de 36 GB se recomienda el archivo `lecore-mix`.
- Opciones de despliegue: llama.cpp (builds HIP, Vulkan y Metal), Ollama (via `hf.co/staccs/Qwen3-32B-lecore-19g-GGUF:Q4_K_M`), LM Studio. TensorFold (ROCm, MLX, MPS) figura como "coming" con PRs abiertos y sin tokens generados desde ningun checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `staccs/Qwen3-32B-lecore-19g-GGUF` | 32,8 B | No disponible | MMLU 85,3 % (MLX export, no GGUF) | Apache 2.0 | GGUF en Hub; gate abierto |
| `Qwen/Qwen3-32B` (base oficial) | 32,8 B | No disponible en la informacion | No disponible en la informacion | Apache 2.0 | Pesos oficiales en Hub |
| Cuantizaciones GGUF de Qwen3-32B mantenidas por terceros | 32,8 B | No disponible | No disponible | Apache 2.0 | GGUF en Hub |

No se dispone en la informacion proporcionada de datos de benchmarks ni de contexto de modelos comparables alternativos, por lo que la comparativa se limita a la relacion con el modelo base oficial.

## Limitaciones y advertencias

- Integridad no acreditada: la fila `base-identity` del gate esta pendiente y no hay bytes locales del checkpoint upstream para comparar; no se puede verificar que los pesos coincidan con `Qwen/Qwen3-32B`.
- Carga estandar no verificada: `stock-loader` figura como pendiente y no existe `STOCK-LOAD.json`; no se ha ejecutado una carga completa con `from_pretrained`.
- Circuito no operativo: `forward-reads-circuit` ha fallado; el checkpoint preparado no tiene mapa de pesos y no se ha generado ningun token desde ningun checkpoint.
- Conformidad pendiente: `sha256-trace`, `leanify-trace` y `node-invariant` estan pendientes por ausencia de los ficheros de conformidad correspondientes.
- Afirmaciones retiradas: la model card retira explicitamente las afirmaciones de la version anterior sobre circuitos SHA-256, QWork/1 y Leanify/1 presentes en los pesos.
- Fichero huerfano: el repositorio incluye `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra.
- Idiomas: solo ingles segun los metadatos; no se declara soporte multilingue.
- Plantilla de chat: "none upstream"; el uso conversacional requiere aportar plantilla propia.
- Riesgo de alucinacion: no evaluado en este repositorio; debe asumirse el del modelo base.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero la falta de verificacion de integridad de los pesos supone un riesgo relevante en produccion.
- Recomendacion: para produccion, utilizar el modelo base oficial o cuantizaciones GGUF mantenidas por el equipo de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3-32B-lecore-19g-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Sitio del autor (FullStacc Radio): https://fullstacc.fun
- Resultados de busqueda web sin relacion tecnica con el modelo (juego de cartas STACCS): https://boardgamegeek.com/boardgame/449465/staccs , https://sticcy.cc/
