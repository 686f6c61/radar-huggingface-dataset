# tahamajs/qwen-2.5-0.5b-orion-wikitext2

## Resumen

`qwen-2.5-0.5b-orion-wikitext2` es un checkpoint experimental publicado por `tahamajs` (Hoosha AI) sobre el modelo base `Qwen/Qwen2.5-0.5B`. Su particularidad es que sustituye los bloques de atencion del decoder por el operador `ORIONAttention` ("Optimized Rectified Input-aware Orthogonal Network") de la libreria NeuralOps, dentro de su catalogo `ATTENTION_REGISTRY`. Es, por tanto, una pieza de investigacion sobre atencion subcuadratica, no un modelo generalista listo para produccion.

El checkpoint se ha entrenado con destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), partiendo de una perplexity causal de 497411.42 tras la cirugia y recuperando hasta 209.62 en validacion. El modelo base tiene 0.5B parametros, arquitectura Qwen2 con GQA (14 cabezas de consulta y 2 de clave/valor, `head_dim=64`, `hidden_size=896`) y 24 capas, de las cuales 18 han sido transplantadas a `orion` y 6 se mantienen como anclas cuadraticas.

Su relevancia es metodologica: demuestra un flujo de "cirugia de atencion" reproducible con un adaptador (`QwenAttentionAdapter`) y pesos de atencion de solo 59.29 MB, lo que permite evaluar operadores de atencion alternativos sobre un backbone conocido sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen2 con atencion hibrida 3:1 (`hybrid_3_1`): 18/24 capas con `ORIONAttention` y 6/24 capas con atencion cuadratica completa |
| Parametros totales | 0.5B (heredados de Qwen2.5-0.5B; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con `seq_len=512`; no se declara ventana de inferencia) |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, 59.29 MB) + `config.json` + `tokenizer.json` |
| Libreria | `neuralops` |
| Modelo base | `Qwen/Qwen2.5-0.5B` |
| Tamano del repo | 0.1 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` y aplica una cirugia de atencion con patron `hybrid_3_1`: se reemplazan 18 de las 24 capas por el operador `orion` mediante `QwenAttentionAdapter`, preservando capas cuadraticas completas en los indices `[3, 7, 11, 15, 19, 23]` como anclas. El adaptador mapea las proyecciones de `Qwen2Attention` (14 cabezas de query, 2 de KV, `head_dim=64`, `hidden_size=896`) con expansion automatica de cabezas KV de 7x cuando es necesario y aplica el contrato de bypass de `o_proj` unico.

`ORIONAttention` declara soporte causal autorregresivo, bidireccional y de atencion cruzada, soporte nativo de GQA y atencion personalizada; el soporte de RoPE figura como `N/A`. El entrenamiento es una destilacion de conocimiento en dos etapas con `seq_len=512`, `grad_accum=4` y `topk=64`: la etapa 1 (alineamiento con backbone congelado, 78 pasos, 54.5 s) omite `lm_head` y usa MSE y coseno por capa con peso 0.25; la etapa 2 (destilacion de representacion multicapa, 179 pasos, 125.3 s) usa MSE y coseno por capa con peso 0.50. En total, 257 pasos en 180.1 s con un pico de VRAM de 17404 MB en autocast FP16 con parametros maestros del estudiante en FP32.

## Capacidades

- Generacion de texto causal autorregresiva en ingles, heredada del backbone Qwen2.5-0.5B.
- Modo conversacional segun el pipeline declarado (`text-generation`, `conversational`).
- Atencion hibrida con operador subcuadratico `orion` en 18 de 24 capas, con soporte nativo de GQA.
- Soporte de atencion causal, bidireccional y cruzada a nivel de modulo (segun la tabla de capacidades del operador).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento; el modelo se presenta como un experimento de atencion y destilacion, no como un asistente completo.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Investigacion sobre atencion subcuadratica: sustituir la atencion de un backbone conocido por un operador alternativo y medir la recuperacion de perplexity con destilacion, usando este checkpoint como referencia reproducible de 257 pasos y 180 s.
- Evaluacion comparativa de operadores de atencion: servir como punto de partida para comparar `orion` frente a otros operadores del `ATTENTION_REGISTRY` de NeuralOps bajo el mismo adaptador y el mismo dataset.
- Prototipado de adaptadores de atencion: validar el contrato de `QwenAttentionAdapter` (expansion 7x de cabezas KV, bypass de `o_proj` unico) antes de trasladarlo a modelos Qwen2 de mayor tamano.
- Experimentos de destilacion de conocimiento: reproducir el esquema de dos etapas (alineamiento con `lm_head` omitido y destilacion de representacion multicapa con pesos 0.25 y 0.50) sobre WikiText-2.
- Banco de pruebas de perplexity en WikiText-2: usar el valor de 209.62 como referencia para calibrar pipelines de evaluacion de modelos quirurgicos.
- Docencia y formacion: ilustrar de forma practica como se reemplaza un bloque de atencion en un transformer decoder y como se mide el dano y la recuperacion con una metrica objetiva.

## Benchmarks y rendimiento

| Modelo | Dataset / split | Metrica | Valor | Verificado |
|---|---|---|---|---|
| `qwen-2.5-0.5b-orion-wikitext2` | `Salesforce/wikitext` (`wikitext-2-raw-v1`), validation | Perplexity | 209.62 | No (`verified: false`) |

Telemetria de entrenamiento declarada por el autor:

| Metrica / etapa | Valor |
|---|---|
| Perplexity causal pre-KD (etapa 0) | 497411.42 |
| Perplexity causal post-KD | 209.62 |
| Delta de perplexity | -497201.80 |
| Etapa 1 (alineamiento con backbone congelado) | 78 pasos (54.5 s) |
| Etapa 2 (KD de representacion multicapa) | 179 pasos (125.3 s) |
| Pasos y tiempo totales | 257 pasos / 180.1 s |
| VRAM pico en entrenamiento | 17404 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0.5B parametros en FP16 el peso del modelo ronda 1 GB, mas el estado de activaciones segun la longitud de secuencia.
- VRAM pico documentada en entrenamiento: 17404 MB (autocast FP16 con parametros maestros FP32).
- GPU recomendadas: no disponible. El entrenamiento se ejecuto en una GPU con al menos 17.4 GB de VRAM disponibles (clase RTX 4090 o superior).
- Cabe en GPU de consumo: si, por tamano de parametros (0.5B), aunque no se documentan pruebas en GPU concretas.
- Opciones de despliegue: la model card solo documenta carga via `neuralops.hub.load_surgeried_model` o mediante `transformers` mas `apply_qwen_attention_surgery` y carga manual de `attention_weights.safetensors`. No se declara soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen-2.5-0.5b-orion-wikitext2` | 0.5B | No disponible | PPL 209.62 en WikiText-2 validation (no verificado) | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (base) | 0.5B | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| Otros operadores del `ATTENTION_REGISTRY` de NeuralOps | No disponible | No disponible | No disponible | MIT (repositorio NeuralOps) | GitHub `tahamajs/NeuralOps` |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint contiene unicamente pesos de atencion (`attention_weights.safetensors`, 59.29 MB); requiere descargar el backbone `Qwen/Qwen2.5-0.5B` y aplicar la cirugia antes de cargarlo.
- La perplexity de 209.62 esta marcada como no verificada (`verified: false`) y procede del propio autor.
- El entrenamiento se limita a WikiText-2 con `seq_len=512`; no hay evidencia de generalizacion fuera de ese dominio ni de comportamiento en contextos largos.
- Solo se declara ingles; no hay evaluacion multilingue.
- No se documentan capacidades de tool calling, agentes, vision ni audio, por lo que no es adecuado como modelo de proposito general en produccion.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un modelo de 0.5B entrenado en un corpus enciclopedico, cabe esperar el comportamiento tipico de modelos pequenos, pero no hay datos que lo cuantifiquen.
- Licencia MIT, permisiva para uso comercial, aunque el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse por separado.
- La dependencia de `neuralops` y de scripts del repositorio (`scripts.benchmarks.qwen_zoo_train_mix`) implica acoplamiento a una libreria externa y a rutas de codigo no empaquetadas en el repositorio de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-orion-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/wikitext
