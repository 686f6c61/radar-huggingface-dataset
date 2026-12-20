# tahamajs/qwen-2.5-0.5b-svd-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-svd-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atencion del decoder por un mecanismo de atencion lineal de bajo rango denominado `svd_attention` (`SVDLinearAttention`), perteneciente al registro `ATTENTION_REGISTRY` del proyecto NeuralOps. El modelo se ha entrenado sobre WikiText-2 (`Salesforce/wikitext`, configuracion `wikitext-2-raw-v1`) mediante un proceso de destilacion de conocimiento en dos etapas.

El objetivo del autor no es ofrecer un modelo listo para produccion, sino validar la viabilidad de sustituir atencion cuadratica por atencion subcuadratica comprimida por SVD en un transformer ya entrenado, midiendo la recuperacion de perplejidad tras la cirugia. La perplejidad final en validacion de WikiText-2 es de 7538,02, un valor muy alto en terminos absolutos que refleja la agresividad de la modificacion y el limitado presupuesto de entrenamiento (458 pasos, 180,1 segundos).

Es relevante ahora porque forma parte de una linea de investigacion activa sobre atencion subcuadratica y cirugia modular de modelos, y porque publica de forma transparente la telemetria completa del proceso (perplejidad pre y post destilacion, pasos, tiempo y VRAM pico), lo que permite evaluar el coste real de este tipo de intervenciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atencion hibrida: 18/24 capas con `SVDLinearAttention` y 6/24 capas con atencion cuadratica completa (indices 3, 7, 11, 15, 19, 23) |
| Parametros totales | No disponible de forma explicita; el modelo base Qwen2.5-0.5B tiene aproximadamente 0,49B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso `seq_len=512` |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 88,25 MB); requiere cargar el modelo base `Qwen/Qwen2.5-0.5B` y aplicar la cirugia antes de cargar los pesos |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer decoder-only con 24 capas, `hidden_size=896`, 14 cabezas de query, 2 cabezas KV (GQA 14:2) y `head_dim=64`. Sobre esa base se aplica un patron de cirugia `hybrid_3_1`: se sustituyen 18 de las 24 capas por `svd_attention` y se preservan 6 capas de atencion cuadratica completa como anclas en los indices `[3, 7, 11, 15, 19, 23]`. El adaptador `QwenAttentionAdapter` gestiona las proyecciones de Qwen2, realiza una expansion automatica de cabezas KV de 7x cuando es necesario y aplica el contrato de bypass de `o_proj` unico.

El modulo `SVDLinearAttention` soporta atencion causal autorregresiva, bidireccional y cross-attention, asi como GQA nativo y operador de atencion personalizado; el soporte de RoPE figura como `N/A`. El entrenamiento consiste en una destilacion de conocimiento en dos etapas: la etapa 1 (alineamiento con backbone congelado) ejecuto 139 pasos en 54,2 segundos con `lm_head` omitido y perdida MSE por capa mas coseno con peso 0,25; la etapa 2 (destilacion de representaciones multicapa) ejecuto 319 pasos en 125,6 segundos con peso coseno 0,50. En total, 458 pasos en 180,1 segundos con `seq_len=512`, `grad_accum=4` y `topk=64`. La perplejidad causal paso de 7.751.147,47 en el estado post-cirugia sin destilar a 7538,02 tras la destilacion, con una VRAM pico de 12.969 MB en autocast FP16 con parametros maestros en FP32.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada de la arquitectura Qwen2.5-0.5B.
- Razonamiento basico y generacion de codigo limitados por el tamano del modelo base (0,5B) y por la degradacion introducida por la cirugia de atencion.
- Soporte de atencion causal, bidireccional y cross-attention a nivel de modulo, segun la model card.
- Soporte nativo de GQA, lo que reduce el coste de memoria de las cabezas KV.
- Capacidad experimental de atencion subcuadratica en 18 de las 24 capas, orientada a reducir el coste computacional de secuencias largas.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Investigacion en atencion subcuadratica: el checkpoint sirve como punto de partida reproducible para estudiar el impacto de sustituir atencion cuadratica por atencion lineal comprimida por SVD en un modelo ya entrenado, comparando la perplejidad antes y despues de la destilacion.
- Validacion de cirugia modular con NeuralOps: permite probar el flujo `apply_qwen_attention_surgery` con `attn_key="svd_attention"` y `pattern="hybrid_3_1"` sobre un modelo pequeno antes de escalar a modelos mayores.
- Experimentos de destilacion de conocimiento: la telemetria publicada (dos etapas, pasos, tiempo y VRAM) sirve como referencia para disenar pipelines de KD capa a capa con perdidas MSE y coseno.
- Benchmarking de eficiencia de atencion: util para medir latencia y consumo de memoria de `SVDLinearAttention` frente a atencion cuadratica en un entorno controlado con `seq_len=512`.
- Docencia y formacion: modelo pequeno (88,25 MB de pesos de atencion) adecuado para explicar en clase conceptos de GQA, atencion lineal y compresion por SVD con un ejemplo ejecutable en GPU de consumo.
- Prototipado de adaptadores de atencion: el contrato `QwenAttentionAdapter` y el bypass de `o_proj` unico pueden reutilizarse como plantilla para integrar otros mecanismos del `ATTENTION_REGISTRY` en arquitecturas Qwen2.

## Benchmarks y rendimiento

| Metrica | Dataset | Split | Valor | Verificado |
|---|---|---|---|---|
| Perplejidad (Causal Language Modeling) | `Salesforce/wikitext` (`wikitext-2-raw-v1`) | validation | 7538,02 | No |

La model card reporta tambien la perplejidad pre-destilacion (estado posterior a la cirugia, sin KD) de 7.751.147,47 sobre el mismo split, lo que supone un delta de -7.743.609,45 tras la destilacion. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento uso una VRAM pico de 12.969 MB en FP16 con parametros maestros en FP32, por lo que la inferencia en FP16 deberia situarse muy por debajo de esa cifra (el modelo base de 0,5B ocupa del orden de 1 GB en FP16).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo cabe en cualquier GPU de consumo moderna con al menos 2-4 GB de VRAM.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4090 o similares, aunque el autor no publica mediciones especificas.
- Opciones de despliegue: el flujo documentado requiere `transformers` junto con el codigo de NeuralOps (`apply_qwen_attention_surgery`) o la API `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos en GGUF no es directamente desplegable en esas herramientas sin conversion previa.
- Latencia y throughput estimados: no disponibles; el unico dato temporal publicado es el del entrenamiento (180,1 segundos para 458 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-svd-attention-wikitext2` | ~0,49B (base Qwen2.5-0.5B) | No disponible | 7538,02 (validation) | MIT | Hugging Face, pesos de atencion en safetensors |
| `Qwen/Qwen2.5-0.5B` (base) | ~0,49B | 32.768 tokens (segun documentacion de Qwen2.5) | No disponible en la informacion proporcionada | Apache 2.0 (segun documentacion de Qwen2.5) | Hugging Face |
| Otros modelos del Attention Zoo de NeuralOps | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye resultados de perplejidad del Qwen2.5-0.5B original ni de otros checkpoints del mismo proyecto. La perplejidad de 7538,02 es ordenes de magnitud superior a la que cabria esperar de un modelo de 0,5B bien entrenado en WikiText-2, lo que sugiere que la cirugia degrada sustancialmente la calidad del lenguaje.

## Limitaciones y advertencias

- Perplejidad muy elevada (7538,02 en WikiText-2 validation), indicativa de una calidad de generacion pobre en terminos absolutos; no es adecuado para tareas de produccion que requieran texto coherente.
- El modelo solo declara soporte de ingles; no hay evidencia de capacidades multilingues.
- La longitud de contexto efectiva no esta documentada y el entrenamiento se realizo con `seq_len=512`.
- Los pesos publicados son unicamente de atencion (`attention_weights.safetensors`); es obligatorio descargar el modelo base `Qwen/Qwen2.5-0.5B` y aplicar la cirugia antes de cargarlos, lo que anade dependencia del codigo de NeuralOps.
- La carga requiere `strict=False` en `load_state_dict`, lo que puede enmascarar claves no cargadas o incompatibilidades.
- El modulo declara soporte de RoPE como `N/A`, lo que puede afectar a la extrapolacion de posiciones mas alla de la longitud vista en entrenamiento.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; dado el estado del checkpoint, cualquier uso generativo debe tratarse como experimental.
- La licencia MIT aplica al checkpoint publicado, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 segun la documentacion de Qwen), que debe respetarse en uso comercial.
- El resultado de perplejidad figura como no verificado (`verified: false`) en el model-index.
- No hay soporte documentado para cuantizacion, GGUF ni despliegue en servidores de inferencia estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-svd-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia en GitHub: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
