# tahamajs/qwen-2.5-0.5b-padre-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-padre-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del decoder por el módulo `padre_attention` (Polynomial Attention with Dropout Regularization), un mecanismo de atención subcuadrática basado en un kernel polinómico centrado y numéricamente estable `(1 + S/order)^order` en lugar de softmax. El modelo lo publica el autor `tahamajs` dentro del proyecto NeuralOps (Attention Zoo), una iniciativa de investigación que compara operadores de atención alternativos sobre arquitecturas transformer estándar.

El interés de este checkpoint no es su calidad como modelo de propósito general, sino su valor como evidencia empírica: demuestra que es posible reemplazar la atención softmax por un kernel polinómico en un modelo preentrenado de 0,5B parámetros y recuperar la perplejidad mediante destilación de conocimiento en dos etapas. El autor reporta una perplejidad de 26,89 en WikiText-2 tras la cirugía y el proceso de destilación, frente a una línea base post-cirugía de 194,98 sin ajuste.

El repositorio solo contiene los pesos de atención (`attention_weights.safetensors`, 123,89 MB) y el tokenizador; no es un checkpoint autocontenido y requiere descargar el modelo base Qwen2.5-0.5B y aplicar la cirugía de atención con la librería `neuralops` antes de cargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atencion hibrida: 18/24 capas con `padre_attention` y 6/24 capas con atencion cuadratica completa |
| Parametros totales | 0,5B (heredados de Qwen/Qwen2.5-0.5B; no se detalla el recuento exacto tras la cirugia) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso `seq_len=512`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, 123,89 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer decoder-only con 24 capas, `hidden_size=896`, 14 cabezas de consulta, 2 cabezas KV (`head_dim=64`) y GQA nativo. La cirugia aplicada sigue el patron `hybrid_3_1`: se sustituyen 18 de las 24 capas por `padre_attention` mediante el `QwenAttentionAdapter`, que expande las cabezas KV 7x cuando es necesario (14:2) y respeta el contrato de proyeccion de salida unica (`o_proj`). Las 6 capas restantes, en los indices `[3, 7, 11, 15, 19, 23]`, conservan la atencion cuadratica original como anclas. El modulo `PADReAttention` no soporta GQA nativo ni RoPE de forma nativa segun la tabla de capacidades del autor.

El ajuste se realizo mediante destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`). La etapa 1 (alineamiento con backbone congelado) duro 105 pasos (54,1 s) con `lm_head` desactivado y perdida de MSE y coseno por capa (peso 0,25). La etapa 2 (destilacion de representaciones multicapa) duro 244 pasos (126,1 s) con peso 0,50. En total, 349 pasos y 180,5 s con `seq_len=512`, `grad_accum=4` y `topk=64`. El pico de VRAM durante el entrenamiento fue de 18.723 MB en FP16 con autocast y parametros maestros en FP32.

## Capacidades

- Generacion de texto autoregresiva causal en ingles.
- Soporte de atencion bidireccional y cross-attention a nivel de modulo, segun la tabla de capacidades del autor (aunque el checkpoint se distribuye para uso causal).
- Razonamiento basico y generacion de codigo heredados del modelo base Qwen2.5-0.5B, aunque degradados por el proceso de cirugia y el ajuste limitado a WikiText-2.
- Capacidad de ejecucion con el ecosistema `neuralops` mediante `load_surgeried_model` o aplicando manualmente `apply_qwen_attention_surgery`.
- No se documenta soporte de tool calling, function calling, modo agente ni capacidades multimodales en la informacion disponible.

## Casos de uso

- Investigacion de operadores de atencion subcuadratica: el checkpoint sirve como referencia reproducible para comparar `padre_attention` frente a softmax en un modelo de 0,5B, con metricas de perplejidad y telemetria de entrenamiento publicadas.
- Validacion de tecnicas de destilacion de conocimiento: el par de etapas (alineamiento con backbone congelado y destilacion multicapa) y sus hiperparametros documentados permiten reproducir el experimento y medir la recuperacion de perplejidad.
- Pruebas de cirugia modular de atencion: util para desarrolladores que quieran integrar el `QwenAttentionAdapter` en otros modelos Qwen y verificar el contrato de proyeccion de salida unica.
- Experimentos de eficiencia computacional: permite medir el impacto de sustituir 18 de 24 capas de atencion cuadratica por un kernel polinomico en terminos de memoria y latencia, aunque no se publican cifras de throughput.
- Generacion de texto en ingles para prototipos academicos: el modelo produce texto coherente tras la destilacion, adecuado para demos de laboratorio, no para produccion.
- Estudio de hibridacion de capas de atencion: el patron `hybrid_3_1` con 6 capas ancla permite analizar el equilibrio entre capas subcuadraticas y cuadraticas en modelos pequenos.
- Benchmark de perplejidad en WikiText-2: util como punto de comparacion para otros checkpoints del Attention Zoo del mismo proyecto.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| Perplejidad WikiText-2 (validacion, post-destilacion) | 26,89 |
| Perplejidad WikiText-2 (validacion, post-cirugia sin KD) | 194,98 |
| Delta de perplejidad | -168,09 |
| Pasos totales de optimizacion | 349 |
| Tiempo total de optimizacion | 180,5 s |
| Pico de VRAM en entrenamiento | 18.723 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-0.5B en FP16 ocupa aproximadamente 1 GB de pesos; el checkpoint de atencion anade 123,89 MB. La inferencia completa requiere cargar el modelo base y aplicar la cirugia, por lo que el consumo real es el del modelo base mas el overhead de la libreria `neuralops`.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en FP16; el entrenamiento documentado requirio 18.723 MB, compatible con una RTX 4090 (24 GB), A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con 8 GB o mas.
- Opciones de despliegue: la model card solo documenta carga via `neuralops` (`load_surgeried_model`) o via `transformers` con `apply_qwen_attention_surgery`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el hecho de que los pesos sean solo de atencion dificulta el despliegue estandar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-padre-attention-wikitext2` | 0,5B | No disponible | 26,89 (declarada) | MIT | Hugging Face, requiere `neuralops` |
| `Qwen/Qwen2.5-0.5B` (base) | 0,5B | 32.768 tokens (segun documentacion de Qwen) | No disponible en esta ficha | Apache 2.0 (segun Qwen) | Hugging Face, `transformers` |
| Otros checkpoints del Attention Zoo de `tahamajs` | 0,5B | No disponible | No disponible | MIT | Hugging Face |

La comparativa directa con el modelo base no es posible con los datos proporcionados, ya que no se incluye la perplejidad de `Qwen/Qwen2.5-0.5B` sin cirugia en WikiText-2. El unico punto de referencia interno es la perplejidad post-cirugia sin destilacion (194,98), que indica la magnitud de la degradacion inicial y la recuperacion lograda.

## Limitaciones y advertencias

- El checkpoint no es autocontenido: solo contiene pesos de atencion y tokenizador, y requiere descargar `Qwen/Qwen2.5-0.5B`, la libreria `neuralops` y aplicar la cirugia antes de cargar los pesos. Sin ese flujo, el modelo no funciona.
- El ajuste se realizo exclusivamente sobre WikiText-2 con `seq_len=512`; el rendimiento fuera de ese dominio y con contextos mas largos no esta evaluado.
- La perplejidad de 26,89 es un resultado declarado por el autor y marcado como no verificado (`verified: false`).
- El modulo `PADReAttention` no soporta GQA nativo ni RoPE de forma nativa, lo que puede afectar la calidad en tareas de contexto largo respecto al modelo base.
- El modelo esta orientado a investigacion; no se recomienda su uso en produccion sin una evaluacion exhaustiva en las tareas objetivo.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos; al derivar de Qwen2.5-0.5B y ajustarse solo en WikiText-2, es previsible que herede los sesgos del modelo base y presente degradacion en tareas de razonamiento o codigo.
- Solo soporta ingles (`en`).
- La licencia MIT del checkpoint aplica a los pesos de atencion; el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 segun la documentacion de Qwen), que debe respetarse al combinar ambos.
- La model card incluye enlaces a una organizacion `Hooshaai` distinta del autor `tahamajs`, lo que puede generar confusion sobre la procedencia y el mantenimiento del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-padre-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de benchmarks: https://huggingface.co/Hooshaai/neuralops-results
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
