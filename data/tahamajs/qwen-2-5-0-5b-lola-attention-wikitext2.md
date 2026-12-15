# tahamajs/qwen-2.5-0.5b-lola-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-lola-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor, tahamajs, ha sustituido quirúrgicamente 18 de las 24 capas de atencion del decoder original por el operador `LoLAAttention` (Low-Rank Linear Attention with Sparse Caching) de su libreria NeuralOps. El resultado es una topologia hibrida 3:1 que combina atencion lineal subcuadratica en el 75 % de las capas con atencion GQA softmax nativa en el 25 % restante, pensada para reducir el coste computacional durante la decodificacion autoregresiva sin perder del todo la capacidad de recuperacion global del modelo base.

Tras la cirugia de atencion, el modelo fue sometido a una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split de validacion), lo que redujo la perplejidad de 342 001,00 (estado zero-shot inmediatamente posterior al transplante) a 78,79. El modelo base de referencia (`Qwen/Qwen2.5-0.5B`) obtiene 15,38 de perplejidad en el mismo conjunto, por lo que la brecha de calidad sigue siendo sustancial.

Se trata de una pieza de investigacion, no de un modelo listo para produccion: el checkpoint se publica bajo licencia MIT, con pesos en safetensors FP16 (918,81 MB) mas un adaptador, y requiere la libreria `neuralops` para cargarse correctamente. Su interes radica en ser un ejemplo reproducible de "attention surgery" y destilacion de representaciones sobre un modelo compacto de 0,5B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder hibrido (Qwen2) con atencion lineal subcuadratica LoLAAttention en 18/24 capas y GQA softmax nativa en 6/24 capas (ratio 3:1) |
| Parametros totales | 481 690 240 (metadatos del Hub); el modelo base Qwen2.5-0.5B declara 494M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-0.5B soporta hasta 32 768 tokens; la evaluacion se hizo a longitud 512) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | ingles (etiqueta `en` en la model card y en los tags) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16, 918,81 MB) mas adaptador |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimension oculta D=896, 14 cabezas de query, 2 cabezas KV, dimension de cabeza 64, RoPE con theta=1 000 000). Sobre esa base se aplica una "attention surgery" determinista con ratio `hybrid_3_1`: las capas con indices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] se sustituyen por `LoLAAttention` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atencion GQA softmax original como anclas de enrutamiento contextual global. Cada capa transplantada hereda los tensores pretrained `q_proj`, `k_proj`, `v_proj` y `o_proj` del teacher, con expansion de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas.

`LoLAAttention` implementa atencion lineal de bajo rango con cache dispersa: los subsistemas de cache (reciente, disperso y de bajo rango) solo se activan durante la decodificacion autoregresiva (N_q == 1); en prefill y entrenamiento se puentea para preservar el enmascaramiento causal. El operador ofrece despacho de kernels en tres niveles (CUDA / Triton / PyTorch) y soporta GQA y RoPE.

El entrenamiento consistio en una destilacion de representaciones ocultas en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con la arquitectura de cache offline de representaciones de NeuralOps (0 MB de VRAM del teacher en GPU). La etapa 1 (30 % del presupuesto, 123 pasos) congela embeddings, MLPs y `lm_head` y entrena solo modulos de atencion y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, grad clipping 1.0), pesos maestros FP32 con AMP FP16 GradScaler, minimizando MSE por capa mas 0.25 * (1 - coseno). La etapa 2 (70 % del presupuesto, 269 pasos) realiza destilacion end-to-end de representaciones con un termino coseno reforzado a 0.50. El checkpoint se serializa de forma determinista.

## Capacidades

- Generacion de texto causal autoregresiva en ingles.
- Razonamiento y generacion de codigo heredados del modelo base Qwen2.5-0.5B, aunque degradados por la destilacion (perplejidad 78,79 frente a 15,38 del teacher).
- Soporte de atencion causal con GQA y RoPE, con despacho de kernels CUDA / Triton / PyTorch.
- Cache dispersa de bajo rango activa solo en decodificacion autoregresiva (N_q == 1).
- Capacidades conversacionales declaradas en los tags del Hub (`conversational`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion sobre atencion subcuadratica: el checkpoint sirve como banco de pruebas reproducible para medir el impacto de sustituir capas softmax por atencion lineal en modelos de 0,5B, comparando directamente contra `Qwen/Qwen2.5-0.5B` en WikiText-2.
- Estudio de "attention surgery" y transplante de operadores: permite validar tecnicas de herencia de pesos (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y expansion de cabezas KV en capas transplantadas.
- Destilacion de representaciones ocultas: ejemplo funcional de pipeline de destilacion en dos etapas con cache offline de representaciones del teacher en una unica GPU consumer de 24 GB.
- Prototipado de inferencia con atencion lineal: util para medir latencia y throughput de `LoLAAttention` en decodificacion autoregresiva frente a GQA softmax en un modelo pequeno.
- Docencia y divulgacion: caso practico para explicar topologias hibridas 3:1 y el compromiso entre complejidad lineal y capacidad de recuperacion de cabezas de induccion.
- Evaluacion de kernels CUDA / Triton / PyTorch: el despacho de tres niveles del operador permite comparar rendimiento entre backends en hardware consumer.
- No es adecuado como modelo de produccion para atencion al cliente, generacion de codigo en CI/CD ni agentes, dada la brecha de perplejidad frente al modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por el Hub, `verified: false`):

| Metrica | Valor | Notas |
|---|---:|---|
| Teacher baseline (`Qwen/Qwen2.5-0.5B`) | 15,38 | Perplejidad causal GQA softmax de referencia |
| Student zero-shot tras cirugia (pre-KD) | 342 001,00 | Inmediatamente despues del transplante de 18/24 capas |
| Student destilado (post-KD) | 78,79 | Tras destilacion de representaciones en dos etapas |
| Delta absoluto de perplejidad | -341 922,20 | Cambio logrado mediante destilacion |
| Reduccion relativa de perplejidad | 99,98 % | Recuperacion desde el pico zero-shot |

Evaluacion realizada sobre WikiText-2 (`wikitext-2-raw-v1`, split de validacion), longitud de secuencia 512, `batch_size=8`, `grad_accum=4`, en NVIDIA GeForce RTX 3090 de 24 GB. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,0 GB y los pesos FP16 pesan 918,81 MB, por lo que la inferencia en FP16 requiere aproximadamente 1,2-1,5 GB de VRAM contando overhead de activaciones y cache KV a contexto corto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor uso una NVIDIA GeForce RTX 3090 (24 GB) para la destilacion, pero la inferencia cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 2 GB o mas de VRAM.
- Opciones de despliegue: la model card declara `library_name: neuralops` y el operador `LoLAAttention` requiere la libreria NeuralOps (con kernels CUDA / Triton / PyTorch). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al no haber pesos GGUF publicados, la cuantizacion no esta soportada de forma nativa.
- Latencia y throughput estimados: no disponible. El modelo declara ventajas de complejidad lineal en decodificacion, pero no se publican mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-lola-attention-wikitext2` | 481,7M | no disponible (base: 32 768) | 78,79 (post-KD) | MIT | Hugging Face, requiere NeuralOps |
| `Qwen/Qwen2.5-0.5B` (teacher) | 494M | 32 768 | 15,38 | Apache 2.0 (segun modelo base) | Hugging Face, transformers |
| Otros modelos de ~0,5B con atencion lineal | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa relevante es contra el propio teacher `Qwen/Qwen2.5-0.5B`: el modelo destilado sacrifica calidad (perplejidad 5,1 veces mayor) a cambio de una topologia de atencion mayoritariamente lineal. No se dispone de datos de perplejidad de otros modelos de 0,5B con atencion subcuadratica en la informacion proporcionada.

## Limitaciones y advertencias

- Brecha de calidad significativa frente al modelo base: perplejidad 78,79 frente a 15,38 del teacher, lo que implica mayor riesgo de alucinacion y menor coherencia en generacion larga.
- Entrenado y destilado exclusivamente sobre WikiText-2 en ingles; no hay evidencia de capacidades multilingues ni de generalizacion fuera del dominio de Wikipedia.
- La model card solo declara ingles como idioma soportado; no se documenta comportamiento en castellano.
- Requiere la libreria `neuralops` para cargar el modelo; no es compatible de forma directa con `transformers`, vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ) ni instrucciones de cuantizacion.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento; no debe asumirse.
- La cache dispersa de `LoLAAttention` solo se activa en decodificacion autoregresiva (N_q == 1); en prefill se puentea, por lo que las ventajas de complejidad lineal no aplican al procesamiento inicial del prompt.
- Los resultados de benchmarks estan declarados por el autor y marcados como `verified: false` en el model-index del Hub.
- Uso comercial permitido por la licencia MIT, pero el modelo no esta pensado ni validado para produccion.
- El checkpoint se publica como pieza de investigacion en el "Attention Surgery Zoo" de NeuralOps; no hay garantia de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-lola-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion de `LoLAAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/lola_attention.py
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
