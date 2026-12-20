# tahamajs/qwen-2.5-0.5b-minimal-svd-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-minimal-svd-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (tahamajs, vinculado a Hoosha AI) ha sustituido quirúrgicamente los bloques de atencion del decodificador por el modulo `minimal_svd` de la libreria NeuralOps. El modulo `MinimalSVDAttention` implementa una proyeccion de baja rangometida a factorizacion SVD, dentro de la linea de trabajo de atencion subcuadratica del proyecto "Qwen Attention Zoo". El modelo conserva la arquitectura base Qwen2.5 de 0,5B parametros y una ventana de contexto heredada del modelo original, pero con 18 de sus 24 capas de atencion reemplazadas.

El interes del checkpoint es metodologico mas que de producto: documenta un proceso de destilacion de conocimiento en dos etapas tras la cirugia de atencion, con telemetria detallada (perplejidad antes y despues, pasos, tiempos y VRAM pico). La perplejidad final en WikiText-2 es 242,01, un valor muy alto en terminos absolutos que refleja el coste de la sustitucion agresiva de atencion en un modelo tan pequeno. Es, por tanto, una pieza de investigacion reproducible para estudiar atencion eficiente y destilacion, no un modelo listo para produccion.

La relevancia actual radica en que permite inspeccionar un patron hibrido concreto (3:1 intercalado, con 6 capas de atencion cuadratica completa como anclas) y evaluar como de degradada queda la generacion tras reemplazar la atencion estandar por una variante de bajo rango.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con atencion `MinimalSVDAttention` (SVD-factorized low-rank projection attention) en 18/24 capas; patron hibrido 3:1 con 6 capas cuadraticas ancla en indices [3, 7, 11, 15, 19, 23] |
| Parametros totales | 0,5B (heredados de Qwen/Qwen2.5-0.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` 917,45 MB; `attention_weights.safetensors` 59,24 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer decoder-only con 24 capas, `hidden_size=896`, 14 cabezas de consulta y 2 cabezas KV (`head_dim=64`, GQA 14:2). Sobre esa base se aplica una "cirugia" de atencion mediante `QwenAttentionAdapter`, que sustituye 18 de las 24 capas por `MinimalSVDAttention` y conserva 6 capas con atencion cuadratica completa como anclas (patron `hybrid_3_1`). El adaptador gestiona la expansion 7x de cabezas KV cuando es necesario y respeta el contrato de un unico `o_proj`.

El modulo `MinimalSVDAttention` declara soporte para causal autoregresivo, bidireccional, cross-attention y GQA nativo, y es un operador de atencion personalizado; no declara soporte de RoPE (`supports_rope: N/A`). El entrenamiento posterior es una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`): la etapa 1 (alineacion con backbone congelado, 130 pasos, 54,4 s) omite `lm_head` y usa MSE de estados ocultos por capa mas coseno con peso 0,25; la etapa 2 (destilacion de representaciones multicapa, 298 pasos, 125,8 s) usa MSE por capa mas coseno con peso 0,50. En total, 428 pasos en 180,5 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con una VRAM pico de 15.507 MB en autocast FP16 y parametros maestros del estudiante en FP32. La perplejidad causal pasa de 510.683,39 antes de la destilacion a 242,01 despues.

## Capacidades

- Generacion de texto autoregresiva en ingles, con soporte de pipeline `text-generation` y modo conversacional declarado en los tags.
- Atencion causal, bidireccional y cross-attention a nivel de modulo (`MinimalSVDAttention`), aunque el checkpoint se publica para generacion causal.
- Soporte nativo de GQA en el modulo de atencion.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multietapa, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles segun el campo `language`.
- La generacion resultante esta severamente degradada por la perplejidad de 242,01 en WikiText-2.

## Casos de uso

- Investigacion en atencion eficiente: el checkpoint sirve como punto de partida reproducible para medir el impacto de sustituir atencion cuadratica por una proyeccion de bajo rango SVD en un transformer pequeno, comparando la perplejidad antes y despues de la destilacion.
- Estudio de destilacion de conocimiento en dos etapas: la telemetria publicada (130 pasos de alineacion con backbone congelado y 298 pasos de destilacion multicapa) permite replicar y variar hiperparametros como los pesos de MSE y coseno.
- Analisis de patrones hibridos de atencion: el patron `hybrid_3_1` con 6 capas ancla permite estudiar cuantas capas cuadraticas completas son necesarias para mantener la coherencia de la generacion.
- Pruebas de adaptadores de atencion: `QwenAttentionAdapter` y el contrato de un unico `o_proj` son utiles para validar integraciones de modulos de atencion personalizados en modelos Qwen2.5.
- Benchmarking de perplejidad en WikiText-2: el valor 242,01 sirve como referencia para comparar variantes del registro `ATTENTION_REGISTRY` de NeuralOps.
- Docencia y divulgacion tecnica: el repositorio documenta de forma explicita el coste de una cirugia de atencion agresiva, lo que lo hace util como ejemplo practico de degradacion y recuperacion parcial mediante destilacion.

## Benchmarks y rendimiento

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| qwen-2.5-0.5b-minimal-svd-wikitext2 | Causal Language Modeling | wikitext-2-raw-v1 (validation) | Perplejidad | 242,01 (no verificado) |

Telemetria interna del proceso de destilacion declarada por el autor:

| Metrica / etapa | Valor | Notas |
|---|---|---|
| Perplejidad causal pre-KD (etapa 0) | 510.683,39 | Baseline zero-shot tras la cirugia sobre `wikitext-2-raw-v1` |
| Perplejidad causal post-KD | 242,01 | Perplejidad final de validacion |
| Delta de perplejidad | -510.441,38 | Delta negativo indica recuperacion |
| Etapa 1 (alineacion con backbone congelado) | 130 pasos (54,4 s) | `lm_head` omitido; MSE de estados ocultos por capa + coseno (0,25) |
| Etapa 2 (destilacion de representaciones multicapa) | 298 pasos (125,8 s) | MSE de estados ocultos por capa + coseno (0,50) |
| Pasos y tiempo totales | 428 pasos / 180,5 s | `seq_len=512`, `grad_accum=4`, `topk=64` |
| VRAM pico de GPU | 15.507 MB | Autocast FP16 con parametros maestros del estudiante en FP32 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos en safetensors suman aproximadamente 976,69 MB (`model.safetensors` 917,45 MB + `attention_weights.safetensors` 59,24 MB), por lo que en FP16 el modelo ocupa del orden de 1 GB de pesos mas overhead de activaciones y cache KV.
- VRAM pico documentada durante el entrenamiento/destilacion: 15.507 MB en FP16 con parametros maestros en FP32, `seq_len=512` y `grad_accum=4`.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo cabe en GPU de consumo, pero no se especifican modelos concretos.
- Cabe en GPU consumer: si, por el tamano de pesos (aproximadamente 1 GB en FP16), aunque no se documentan pruebas en tarjetas concretas.
- Opciones de despliegue: la model card documenta carga via `neuralops.hub.load_surgeried_model` y via `transformers` con `apply_qwen_attention_surgery`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-minimal-svd-wikitext2 | 0,5B | No disponible | PPL 242,01 en WikiText-2 | MIT | Hugging Face (69 descargas) |
| Qwen/Qwen2.5-0.5B (modelo base) | 0,5B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| Otras variantes del Qwen Attention Zoo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- Perplejidad muy elevada (242,01 en WikiText-2), lo que indica una calidad de generacion pobre en terminos absolutos; no es apto para produccion.
- La sustitucion de atencion en 18 de 24 capas degrada severamente el modelo antes de la destilacion (perplejidad inicial de 510.683,39) y la recuperacion es solo parcial.
- Idioma limitado al ingles (`en`); no se documenta soporte multilingue.
- El modulo `MinimalSVDAttention` declara `supports_rope: N/A`, lo que puede afectar al manejo de posiciones en secuencias largas.
- El resultado de perplejidad esta marcado como no verificado (`verified: false`) en el model-index.
- La licencia MIT permite uso comercial, pero el estado experimental y la calidad del checkpoint desaconsejan cualquier despliegue real.
- No se documentan cuantizaciones ni integracion con servidores de inferencia habituales (vLLM, TGI, llama.cpp), lo que limita su uso fuera del ecosistema NeuralOps.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- La carga requiere el paquete `neuralops` y aplicar la cirugia de atencion (`apply_qwen_attention_surgery`) o usar `load_surgeried_model`; no es un checkpoint estandar de `transformers` sin ese paso.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-minimal-svd-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
