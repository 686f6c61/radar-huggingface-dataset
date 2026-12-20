# tahamajs/qwen-2.5-0.5b-eat-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-eat-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (Mohammad Taha Majlesi / Hoosha AI) ha sustituido quirurgicamente los bloques de atencion del decodificador por el operador `EATBlock` (Efficient Attention Transformer with Progressive Token Pruning) del registro `ATTENTION_REGISTRY` de la libreria NeuralOps. El patron de sustitucion es `hybrid_3_1`: 18 de las 24 capas usan atencion subcuadratica `eat` y 6 capas conservan la atencion cuadratica original como anclas (indices 3, 7, 11, 15, 19 y 23).

Tras la cirugia, el modelo se reentrena mediante destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split `wikitext-2-raw-v1`), reduciendo la perplejidad de validacion de 139,81 (baseline post-cirugia) a 26,79 en 357 pasos de optimizacion (180,3 s). El checkpoint tiene 495.138.688 parametros y un tamano de repo de 1,1 GB.

Su relevancia es fundamentalmente metodologica: demuestra que es posible reemplazar mecanismos de atencion en un LLM ya entrenado y recuperar calidad de modelado del lenguaje con un presupuesto de destilacion muy reducido, lo que resulta util para investigar atencion subcuadratica, pruning progresivo de tokens y tecnicas de "attention surgery" sobre modelos pequenos de codigo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con atencion hibrida: 18/24 capas `EATBlock` (atencion subcuadratica con pruning progresivo de tokens) y 6/24 capas de atencion cuadratica original |
| Parametros totales | 495.138.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con `seq_len=512`; el modelo base Qwen2.5-0.5B soporta hasta 32K, pero no se declara en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` 944,44 MB + `attention_weights.safetensors` 86,24 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (hidden_size 896, 14 cabezas de query, 2 cabezas KV, head_dim 64) y aplica un `QwenAttentionAdapter` que expande las cabezas KV 7x cuando es necesario y respeta el contrato de proyeccion unica `o_proj`. Sobre esa base se implanta el operador `EATBlock`, que soporta atencion causal, bidireccional, cross-attention y GQA nativo; no usa RoPE nativo (`supports_rope: N/A`). El patron `hybrid_3_1` intercala capas `eat` con capas cuadraticas ancla para preservar estabilidad.

El entrenamiento es una destilacion de conocimiento en dos fases: la etapa 1 (alineamiento con backbone congelado, 108 pasos, 54,2 s) omite `lm_head` y usa MSE y coseno por capa con peso 0,25; la etapa 2 (destilacion multi-capa de representaciones, 249 pasos, 125,8 s) usa MSE y coseno con peso 0,50. En total, 357 pasos con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 18.712 MB en FP16 con parametros maestros en FP32. La perplejidad pasa de 139,81 a 26,79 (delta -113,01).

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline `text-generation`).
- Razonamiento y conversacion basica heredados del modelo base Qwen2.5-0.5B.
- Atencion causal, bidireccional y cross-attention a nivel de operador (utilidad para experimentacion, no necesariamente expuesta en la interfaz de generacion).
- Soporte nativo de GQA en el operador `eat`.
- Pruning progresivo de tokens como mecanismo interno de eficiencia.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Investigacion en atencion subcuadratica: sirve como banco de pruebas para comparar `EATBlock` frente a atencion cuadratica estandar en un LLM real de 0,5B, midiendo perplejidad en WikiText-2 y coste computacional.
- Validacion de tecnicas de "attention surgery": permite reproducir el pipeline de sustitucion de bloques de atencion (`hybrid_3_1`) y evaluar la recuperacion via destilacion en dos etapas con un presupuesto de ~180 s de entrenamiento.
- Prototipado de modelos ligeros en ingles: para tareas de generacion de texto de baja latencia en entornos con recursos limitados, aprovechando el tamano de 0,5B y la licencia MIT.
- Educacion y demos: ejemplo didactico de como se modifica la topologia de atencion de un transformer y se reentrena parcialmente sin perder calidad de modelado del lenguaje.
- Base para experimentos de pruning progresivo de tokens: el operador `eat` expone un mecanismo que puede estudiarse en tareas de eficiencia de inferencia.
- Integracion en pipelines de investigacion con la libreria NeuralOps: carga directa mediante `load_surgeried_model` para comparativas reproducibles dentro del ecosistema del autor.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validacion | WikiText-2 (`wikitext-2-raw-v1`, split validation) | 26,79 |

Telemetria de entrenamiento reportada por el autor:

| Etapa | Valor |
|---|---|
| PPL causal pre-KD (etapa 0) | 139,81 |
| PPL causal post-KD | 26,79 |
| Delta de perplejidad | -113,01 |
| Etapa 1 (alineamiento con backbone congelado) | 108 pasos, 54,2 s |
| Etapa 2 (KD multi-capa) | 249 pasos, 125,8 s |
| Pasos totales / tiempo | 357 pasos / 180,3 s |
| VRAM pico | 18.712 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB para los pesos (495M parametros) mas overhead de activaciones y cache KV; el autor reporta 18.712 MB de pico durante el entrenamiento (FP16 con maestros FP32), no durante inferencia.
- GPU recomendadas para entrenamiento: se observo un pico de ~18,7 GB, compatible con A100 40GB, H100 o RTX 4090 (24 GB) con margen ajustado.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas en FP16 (RTX 3060, RTX 4060, etc.) para inferencia.
- Opciones de despliegue: la model card documenta carga via `transformers` (`AutoModelForCausalLM`) aplicando `apply_qwen_attention_surgery`, y via la API de NeuralOps (`load_surgeried_model`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-eat-wikitext2` | 495M | no disponible | 26,79 (autor) | MIT | Hugging Face (65 descargas) |
| `Qwen/Qwen2.5-0.5B` (base) | ~494M | 32K (segun Qwen) | no disponible en esta ficha | Apache 2.0 (Qwen) | Hugging Face |
| Otros checkpoints con atencion subcuadratica | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa con alternativas de la misma categoria (modelos de 0,5B con atencion subcuadratica o pruning) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigacion: el checkpoint es un derivado quirurgico de Qwen2.5-0.5B, no un modelo optimizado para produccion.
- Idiomas: solo ingles declarado; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Sesgos: hereda los sesgos del modelo base Qwen2.5-0.5B; no se han publicado evaluaciones de sesgo especificas.
- Riesgo de alucinacion: propio de un modelo de 0,5B; no se han publicado evaluaciones de factualidad.
- Contexto: no se declara la longitud de contexto efectiva tras la cirugia; el entrenamiento se hizo con `seq_len=512`, por lo que el comportamiento mas alla de esa longitud no esta garantizado.
- Licencia: MIT para este checkpoint, pero conviene revisar la licencia del modelo base Qwen2.5-0.5B (Apache 2.0) para usos comerciales.
- Dependencia de la libreria NeuralOps: la carga requiere aplicar la cirugia de atencion (`apply_qwen_attention_surgery`) o usar `neuralops.hub`; no es un checkpoint estandar de `transformers` sin ese paso.
- El benchmark de perplejidad esta marcado como `verified: false` en el `model-index`; los datos son declarados por el autor.
- El `supports_rope` es `N/A` en el operador `eat`, lo que puede afectar a la extrapolacion de contexto respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-eat-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de benchmarks: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
