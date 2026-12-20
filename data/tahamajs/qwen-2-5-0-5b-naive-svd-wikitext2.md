# tahamajs/qwen-2.5-0.5b-naive-svd-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-naive-svd-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (tahamajs, dentro del proyecto NeuralOps / Hoosha AI) ha sustituido quirúrgicamente los bloques de atencion del decodificador por un modulo de atencion basado en SVD truncada ingenua (`NaiveSVDAttention`, clave de registro `naive_svd`). No es un modelo entrenado desde cero: es un experimento de investigacion sobre atencion subcuadratica que parte de los pesos de Qwen2.5-0.5B y aplica un patron hibrido `hybrid_3_1` en el que 18 de las 24 capas usan la atencion SVD y 6 capas conservan atencion cuadratica completa como anclas (indices 3, 7, 11, 15, 19 y 23).

Tras la cirugia, el modelo se recupera mediante destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split `wikitext-2-raw-v1`), pasando de una perplejidad de 205.383,89 en zero-shot a 279,98 tras 446 pasos de optimizacion (unos 180 segundos de entrenamiento). El resultado es un artefacto pequeno (unos 57,16 MB de pesos de atencion en safetensors) pensado como banco de pruebas reproducible para comparar variantes de atencion subcuadratica dentro de la "Attention Zoo" de NeuralOps.

Su relevancia es metodologica mas que de producto: permite evaluar el coste real (en perplejidad) de reemplazar atencion cuadratica por aproximaciones SVD truncadas en un transformer pequeno, con telemetria de entrenamiento publicada y licencia MIT. No obstante, la perplejidad final de 279,98 es muy superior a la del modelo base, por lo que no es un sustituto directo de Qwen2.5-0.5B para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atencion hibrida: 18/24 capas con `NaiveSVDAttention` (SVD truncada) y 6/24 capas con atencion cuadratica completa (patron `hybrid_3_1`) |
| Parametros totales | No disponible de forma explicita; el modelo base Qwen2.5-0.5B tiene aproximadamente 0,49 mil millones de parametros. Los pesos de atencion publicados suman 57,16 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso `seq_len=512`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, 57,16 MB); requiere cargar el modelo base Qwen/Qwen2.5-0.5B y aplicar la cirugia antes de cargar los pesos |

Otros datos tecnicos relevantes: `hidden_size=896`, 14 cabezas de consulta, 2 cabezas KV (`head_dim=64`), GQA nativo soportado, soporte causal, bidireccional y cross-attention en el modulo, y operador de atencion personalizado (`is_custom_attention: Yes`). El repo ocupa 0,1 GB e incluye `config.json` (2,2 KB), `tokenizer.json` (10,89 MB) y `training_metrics.json` (368 B).

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer decoder-only con atencion causal, RoPE y GQA (14 cabezas Q, 2 cabezas KV). Sobre esa base se aplica una "cirugia" de atencion mediante `QwenAttentionAdapter`: se reemplazan 18 de las 24 capas con el modulo `NaiveSVDAttention`, que implementa una atencion aproximada mediante SVD truncada sin calibracion y sin adaptadores de recuperacion. Las 6 capas restantes (3, 7, 11, 15, 19, 23) mantienen atencion cuadratica completa, formando un patron intercalado 3:1. El adaptador gestiona automaticamente la expansion 7x de cabezas KV cuando es necesario y aplica un contrato de "Single-`o_proj` bypass".

El entrenamiento consiste en una destilacion de conocimiento en dos etapas con el backbone congelado y solo los modulos de atencion entrenables. La etapa 1 (alineamiento con backbone congelado) duro 135 pasos (54,1 s) y uso una perdida combinada de MSE y coseno a nivel de capa con peso 0,25, saltando `lm_head`. La etapa 2 (destilacion de representaciones multicapa) duro 311 pasos (126,0 s) con la misma perdida y peso 0,50. En total: 446 pasos en 180,3 segundos con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 15.111 MB en FP16 con parametros maestros en FP32. El resultado es una recuperacion de perplejidad de 205.383,89 (zero-shot tras la cirugia) a 279,98 tras la destilacion.

## Capacidades

- Generacion de texto autoregresiva causal en ingles.
- Soporte de atencion bidireccional y cross-attention a nivel de modulo (utilidad para experimentos, no para generacion estandar).
- Soporte nativo de GQA en el modulo de atencion.
- Hereda las capacidades conversacionales basicas del modelo base Qwen2.5-0.5B, aunque degradadas por la sustitucion de atencion.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Investigacion sobre atencion subcuadratica: el checkpoint sirve como punto de comparacion reproducible frente a otras variantes del registro `ATTENTION_REGISTRY` de NeuralOps (por ejemplo, `minimal_svd`), midiendo perplejidad en WikiText-2 con la misma topologia de cirugia.
- Estudio de recuperacion tras cirugia de atencion: permite analizar cuanto se degrada un transformer de 24 capas al reemplazar 18 de ellas por una aproximacion SVD sin calibracion, y cuanto se recupera con destilacion de dos etapas.
- Benchmarking de pipelines de destilacion: los datos de telemetria (perdida de etapa 1 y 2, pasos, tiempo, VRAM) permiten reproducir y ajustar hiperparametros de destilacion con backbone congelado.
- Prototipado de arquitecturas hibridas: el patron `hybrid_3_1` con capas ancla cuadraticas es un diseno aplicable a modelos mayores; este checkpoint permite validar la idea a bajo coste antes de escalar.
- Docencia y divulgacion: ejemplo practico de como se sustituye un bloque de atencion en un modelo Hugging Face usando adaptadores y pesos parciales en safetensors.
- Pruebas de integracion de la libreria `neuralops`: el modelo se carga en una linea con `load_surgeried_model` desde el Hub, por lo que sirve como caso de prueba end-to-end de esa API.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad (validacion) | WikiText-2 (`wikitext-2-raw-v1`, split validation) | 279,98 |
| Perplejidad pre-destilacion (Stage 0) | WikiText-2 (validacion) | 205.383,89 |
| Delta de perplejidad tras destilacion | WikiText-2 (validacion) | -205.103,91 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparaciones oficiales con el modelo base Qwen2.5-0.5B en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento uso un pico de 15.111 MB en FP16 con parametros maestros en FP32. Para inferencia en FP16 de un modelo de ~0,5B se espera un consumo del orden de 1-2 GB, aunque no esta documentado.
- GPU recomendadas: no disponible. El entrenamiento cabe en una GPU de 16 GB o superior.
- Cabe en GPU de consumo: si, por tamano del modelo base (~0,5B), aunque no se documentan pruebas en RTX 4090, 3090 u otras.
- Opciones de despliegue: la model card solo documenta carga via `transformers` + `safetensors` con `apply_qwen_attention_surgery`, y via la API `neuralops.hub.load_surgeried_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; la atencion personalizada probablemente impida su uso directo con esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-naive-svd-wikitext2` | ~0,5B (base) | No disponible | 279,98 (validacion, autor) | MIT | Hugging Face |
| `Qwen/Qwen2.5-0.5B` | ~0,49B | 32.768 tokens (segun documentacion publica del modelo base) | No disponible en la informacion proporcionada | Apache 2.0 (modelo base) | Hugging Face |
| Otras variantes de NeuralOps Attention Zoo | No disponible | No disponible | No disponible | MIT (proyecto NeuralOps) | Hugging Face / GitHub |

No se dispone de datos de perplejidad del modelo base en WikiText-2 dentro de la informacion proporcionada para cuantificar la brecha exacta, aunque la magnitud de 279,98 frente a los valores tipicos de un modelo de 0,5B sugiere una degradacion considerable.

## Limitaciones y advertencias

- La perplejidad de 279,98 en WikiText-2 es muy alta para un modelo de 0,5B; es un checkpoint de investigacion, no un sustituto del modelo base en produccion.
- La atencion SVD truncada es "ingenua", sin calibracion y sin adaptadores de recuperacion, lo que explica la degradacion.
- Solo se ha entrenado y evaluado en ingles; no hay evidencia de comportamiento multilingue.
- El checkpoint no contiene pesos completos: son pesos de atencion parciales que requieren cargar Qwen/Qwen2.5-0.5B y aplicar la cirugia con el script del proyecto NeuralOps. Sin ese paso, el modelo no es utilizable.
- La atencion personalizada puede no ser compatible con motores de inferencia optimizados (vLLM, llama.cpp, TGI) ni con tecnicas de cuantizacion estandar.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- La licencia MIT del checkpoint no exime de cumplir las condiciones de la licencia del modelo base (Apache 2.0) al redistribuir derivados.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados en el `model-index`.
- El modelo no documenta soporte de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-naive-svd-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados de benchmarks: https://huggingface.co/Hooshaai/neuralops-results
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
