# tahamajs/qwen-2.5-0.5b-mqa-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-mqa-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (tahamajs, vinculado a Hoosha AI) ha sustituido quirurgicamente parte de los bloques de atencion del decoder por una implementacion de Multi-Query Attention (MQA) del registro `ATTENTION_REGISTRY` del proyecto NeuralOps. El modelo no se entrena desde cero: se parte de los pesos de Qwen2.5-0.5B, se reemplazan 18 de las 24 capas de atencion por MQA y se recupera la calidad perdida mediante destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split `wikitext-2-raw-v1`).

La motivacion es reducir el coste de la cache KV y acelerar la inferencia: MQA comparte una unica cabeza de clave/valor entre todas las cabezas de consulta (en este caso, 14 cabezas Q frente a 2 cabezas KV originales, con `head_dim=64` y `hidden_size=896`). El resultado es un modelo de 0,5B parametros con perplexity de validacion de 205,89 en WikiText-2, publicado bajo licencia MIT y con pesos de atencion en `safetensors` (82,27 MB).

Es relevante como pieza de investigacion reproducible sobre atencion subcuadratica y cirugia modular de modelos, no como modelo listo para produccion: la perplexity reportada es muy alta para un Qwen2.5-0.5B estandar y el repo solo distribuye los pesos de atencion, no el checkpoint completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atencion hibrida 3:1: 18/24 capas con MQA y 6/24 capas con atencion cuadratica completa (indices 3, 7, 11, 15, 19, 23) |
| Parametros totales | 0,5B (heredados de Qwen/Qwen2.5-0.5B; no se reporta recuento exacto tras la cirugia) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso `seq_len=512`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 82,27 MB) mas `config.json` y `tokenizer.json`; requiere cargar el modelo base Qwen2.5-0.5B y aplicar la cirugia |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) y aplica un patron de cirugia `hybrid_3_1`: se sustituyen 18 de las 24 capas de atencion por `MultiQueryAttention` mediante `QwenAttentionAdapter`, con expansion 14:2 de cabezas KV y contrato de `o_proj` unico, mientras se conservan 6 capas de atencion cuadratica completa como anclas en los indices 3, 7, 11, 15, 19 y 23. La implementacion MQA sigue el esquema de Shazeer (2019): una sola cabeza K/V compartida por todas las cabezas Q, lo que reduce la cache KV por un factor igual al numero de cabezas de consulta.

El entrenamiento es una destilacion de conocimiento en dos etapas sobre WikiText-2. La etapa 0 (post-cirugia, sin ajuste) arroja una perplexity causal de 541.890,55. La etapa 1 (alineamiento con backbone congelado, `lm_head` bypassado, MSE y coseno por capa con peso 0,25) ejecuta 157 pasos en 54,3 s. La etapa 2 (destilacion de representaciones multicapa, MSE y coseno con peso 0,50) ejecuta 360 pasos en 125,8 s. En total, 517 pasos y 180,3 s con `seq_len=512`, `grad_accum=4`, `topk=64`, autocast FP16 y parametros maestros del estudiante en FP32, con un pico de VRAM de 12.234 MB. La perplexity final de validacion es 205,89 (delta de -541.684,67 respecto al baseline post-cirugia).

## Capacidades

- Generacion de texto autoregresiva causal en ingles (pipeline `text-generation`, tags `conversational`).
- Razonamiento y codigo: heredados potencialmente del modelo base Qwen2.5-0.5B, pero no verificados ni evaluados en esta ficha; la destilacion se limita a WikiText-2 y la perplexity resultante sugiere degradacion significativa respecto al base.
- Soporte de tool calling / function calling: no disponible (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado; el modelo base Qwen2.5 es multilingue, pero este checkpoint no lo declara.
- Capacidades especiales: la implementacion MQA soporta atencion causal, bidireccional y cross-attention, RoPE y GQA nativo segun el perfil del modulo; no se documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre atencion subcuadratica: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir atencion GQA por MQA en un modelo de 0,5B, comparando la perplexity post-cirugia (541.890,55) con la post-destilacion (205,89).
- Experimentos de cirugia modular de modelos: el patron `hybrid_3_1` y el `QwenAttentionAdapter` permiten estudiar como afecta el numero y la posicion de capas MQA a la calidad, reutilizando el codigo de NeuralOps.
- Benchmarking de eficiencia de cache KV: al reducir las cabezas KV de 2 a 1 por capa en 18 de 24 capas, el modelo es util para medir ahorro de memoria y latencia en inferencia comparado con el Qwen2.5-0.5B original.
- Docencia y formacion en tecnicas de destilacion: las dos etapas documentadas (alineamiento con backbone congelado y destilacion de representaciones multicapa) con hiperparametros y tiempos concretos sirven como ejemplo practico de recuperacion de calidad tras modificar la arquitectura.
- Prototipado de pipelines de atencion personalizada: el registro `ATTENTION_REGISTRY` y la API `load_surgeried_model` de NeuralOps permiten integrar variantes de atencion en un flujo de carga desde Hugging Face Hub.
- Evaluacion de la viabilidad de MQA en modelos pequenos: permite comprobar empiricamente si la perdida de calidad de MQA es recuperable por destilacion en un presupuesto de 517 pasos y 180 s de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Valor | Dataset / split | Notas |
|---|---:|---|---|
| Perplexity causal (Stage 0, post-cirugia) | 541890,55 | WikiText-2 (`wikitext-2-raw-v1`, validation) | Baseline zero-shot tras la cirugia |
| Perplexity causal (post-KD) | 205,89 | WikiText-2 (`wikitext-2-raw-v1`, validation) | Resultado final declarado por el autor, no verificado |
| Delta de perplexity | -541684,67 | WikiText-2 | Recuperacion tras destilacion |
| Pasos de optimizacion | 517 (180,3 s) | - | `seq_len=512`, `grad_accum=4`, `topk=64` |
| Pico de VRAM en entrenamiento | 12234 MB | - | FP16 autocast, maestro FP32 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano del modelo (0,5B, pesos de atencion de 82,27 MB mas el base Qwen2.5-0.5B en FP16, aproximadamente 1 GB de pesos), cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para entrenamiento o destilacion, el autor reporta un pico de 12.234 MB, compatible con GPUs de 16 GB o superiores (RTX 4080/4090, A10, A100).
- Cabe en consumer GPU: si, en practicamente todas las GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: la carga documentada usa `transformers` (`AutoModelForCausalLM`), `safetensors` y la funcion `apply_qwen_attention_surgery` del repo NeuralOps, o la API `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al requerir una cirugia de atencion previa a la carga, la integracion en servidores estandar no es directa.
- Latencia y throughput estimados: no disponible. El autor solo reporta tiempos de entrenamiento (180,3 s para 517 pasos) y un pico de VRAM de 12.234 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-mqa-wikitext2` | 0,5B | no disponible | 205,89 (validation) | MIT | Hugging Face, requiere cirugia + pesos de atencion |
| `Qwen/Qwen2.5-0.5B` (base) | 0,5B | no disponible en esta ficha | no disponible | Apache 2.0 (segun el modelo base) | Hugging Face, checkpoint completo |
| Alternativas MQA/GQA de 0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con el modelo base no es posible con los datos proporcionados, ya que no se incluye la perplexity de WikiText-2 de `Qwen/Qwen2.5-0.5B` original. La cifra de 205,89 corresponde a un checkpoint que solo distribuye pesos de atencion y que, por tanto, no es directamente sustituible por el base sin aplicar la cirugia.

## Limitaciones y advertencias

- Perplexity de validacion muy alta (205,89) para un modelo de 0,5B; es probable que la calidad de generacion sea notablemente inferior a la del Qwen2.5-0.5B original, aunque no se aportan metricas comparativas.
- El repositorio solo contiene los pesos de atencion (`attention_weights.safetensors`, 82,27 MB), no el checkpoint completo: es obligatorio cargar `Qwen/Qwen2.5-0.5B` y aplicar la cirugia con `apply_qwen_attention_surgery` antes de cargar los pesos.
- Entrenado exclusivamente sobre WikiText-2 en ingles; no hay evidencia de generalizacion a otros dominios ni a otros idiomas.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo thinking; no asumir capacidades del modelo base sin verificar.
- Riesgo de alucinacion: no evaluado; la destilacion sobre un corpus enciclopedico pequeno no garantiza fidelidad factual.
- Sesgos conocidos: no documentados; al derivar de Qwen2.5-0.5B y WikiText-2, puede heredar sesgos del corpus y del modelo base.
- Licencia MIT declarada para el checkpoint, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 segun la informacion publica del base); verificar compatibilidad antes de uso comercial.
- El codigo de carga depende del repositorio NeuralOps y de la API `neuralops.hub`; no se documenta compatibilidad con servidores de inferencia estandar (vLLM, TGI, llama.cpp, Ollama).
- La model card cita una organizacion (Hoosha AI) y una URL de Hugging Face distinta (`Hooshaai/qwen-2.5-0.5b-mqa-wikitext2`) en la seccion de citacion; verificar la procedencia antes de reutilizar el modelo.
- El resultado de perplexity esta marcado como `verified: false` en el model-index; no ha sido validado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-mqa-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
- Paper de referencia de MQA (Shazeer, 2019): no se incluye enlace en la informacion proporcionada.
