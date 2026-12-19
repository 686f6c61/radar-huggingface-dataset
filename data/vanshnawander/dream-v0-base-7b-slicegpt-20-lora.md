# vanshnawander/Dream-v0-Base-7B-SliceGPT-20-LoRA

## Resumen

Dream-v0-Base-7B-SliceGPT-20-LoRA es un checkpoint derivado de Dream-v0-Base-7B, un modelo de difusion para generacion de texto desarrollado originalmente por Dream (proyecto de modelado por difusion discreta). El autor del repositorio, vanshnawander, aplica sobre el modelo base una poda estructurada del 20 % de los canales mediante SliceGPT y entrena un adaptador LoRA sobre las particiones de entrenamiento en el orden WikiText-2 → C4, fusionando finalmente el adaptador en la arquitectura podada guardada.

El resultado es un checkpoint de aproximadamente 13,5 GB en formato safetensors que conserva el paradigma de difusion discreta (denoising no autoregresivo) del modelo original, pero con menor huella de parametros gracias a la poda. Es relevante para investigacion sobre compresion de modelos de difusion de texto, ya que combina dos tecnicas de reduccion de coste (poda SliceGPT y ajuste fino con LoRA) y publica evaluaciones de perplejidad y tareas zero-shot con configuracion reproducible.

El modelo no dispone de model card detallada sobre arquitectura interna, licencia ni idiomas; la informacion disponible se limita a los metadatos del repositorio, la descripcion del proceso de poda y ajuste, y una tabla de benchmarks evaluados con BF16, semilla 42 y MC=128.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion discreta (denoising no autoregresivo), podado con SliceGPT al 20 % y ajustado con LoRA |
| Parametros totales | No disponible (modelo base de 7B podado al 20 %; el repo ocupa 13,5 GB en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (evaluado en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (con custom_code y load_checkpoint.py incluido) |

## Arquitectura y entrenamiento

El modelo parte de Dream-v0-Base-7B, un modelo de difusion para texto que genera secuencias mediante un proceso de denoising iterativo en lugar de decodificacion autoregresiva token a token. Sobre ese modelo base se aplica una poda estructurada SliceGPT del 20 %, que elimina canales de las matrices de pesos manteniendo la estructura del transformer, y a continuacion se entrena un adaptador LoRA sobre las particiones de entrenamiento en el orden WikiText-2 → C4. El adaptador final se fusiona en la arquitectura SliceGPT guardada; los adaptadores intermedios y finales se conservan en el directorio `adapters/`, y la configuracion y revisiones de codigo fuente se registran en `finetune_manifest.json`.

La evaluacion publicada se realizo en BF16 con semilla 42, MC=128 y tamano de lote 32, en modo zero-shot salvo GSM8K/tinyGSM8k (5-shot integrado). HumanEval y tinyGSM8k generan 512 tokens con 512 pasos de denoising (en LLaDA se usa un unico bloque de 512 tokens). El autor indica que la verificacion de recarga y forward pass fue superada, y que los pesos evaluados estan fijados por revision (hash `01465255e8f8`).

## Capacidades

- Generacion de texto mediante difusion discreta no autoregresiva (denoising iterativo).
- Razonamiento y respuesta a preguntas zero-shot en tareas de sentido comun (ARC, BoolQ, OpenBookQA, PIQA, WinoGrande).
- Generacion de codigo en formato de evaluacion HumanEval (pass@1 reportado: 0,0 en la configuracion publicada).
- Aritmetica basica y problemas de matematicas de primaria en tinyGSM8k (5-shot, 512 tokens, 512 pasos de denoising).
- Capacidad de ajuste fino adicional mediante LoRA sobre la arquitectura ya podada.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre compresion de modelos de difusion de texto: el checkpoint permite medir el impacto de una poda SliceGPT del 20 % combinada con LoRA sobre perplejidad (WikiText-2: 15,11; C4: 23,25) y tareas zero-shot, sirviendo como referencia reproducible para estudiar el compromiso entre tamano y calidad en modelos de difusion.
- Evaluacion comparativa de metodos de poda: al incluir adaptadores intermedios en `adapters/` y un manifiesto de ajuste, se puede reproducir el pipeline WikiText-2 → C4 y comparar variantes de poda o de ajuste con el mismo protocolo de evaluacion.
- Estudio de generacion no autoregresiva: el modelo permite experimentar con decodificacion por difusion (pasos de denoising, numero de bloques, MC) en tareas de generacion de codigo y matematicas, donde la configuracion publicada usa 512 tokens y 512 pasos.
- Benchmarking de perplejidad en dominios especificos: util para validar si la poda al 20 % preserva la modelizacion del lenguaje en corpus como WikiText-2 y C4 antes de desplegar variantes comprimidas.
- Base para ajuste fino con LoRA en tareas concretas: al estar ya podado, reduce el coste de entrenamiento y de inferencia frente al modelo de 7B original, lo que lo hace adecuado para experimentos academicos con presupuesto limitado de GPU.
- Analisis de robustez de modelos de difusion podados: las metricas publicadas (ARC-Challenge acc_norm 0,510; ARC-Easy acc_norm 0,753; BoolQ acc 0,733; PIQA acc_norm 0,725; WinoGrande acc 0,624; OpenBookQA acc_norm 0,394) permiten estudiar donde se degrada mas la poda.

## Benchmarks y rendimiento

Evaluacion publicada en BF16, semilla 42, MC=128, batch 32, zero-shot salvo tinyGSM8k (5-shot). Pesos con revision `01465255e8f8`.

| Benchmark | Metrica | Valor |
|---|---|---:|
| ppl:c4 | perplexity | 23,247129 |
| ppl:wikitext2 | perplexity | 15,109507 |
| arc_challenge | acc | 0,457338 |
| arc_challenge | acc_norm | 0,510239 |
| arc_easy | acc | 0,741162 |
| arc_easy | acc_norm | 0,752946 |
| boolq | acc | 0,732722 |
| humaneval | pass@1 (create_test) | 0,000000 |
| openbookqa | acc | 0,290000 |
| openbookqa | acc_norm | 0,394000 |
| piqa | acc | 0,712731 |
| piqa | acc_norm | 0,725245 |
| tinyGSM8k | exact_match (strict-match) | 0,210841 |
| tinyGSM8k | exact_match (flexible-extract) | 0,253863 |
| winogrande | acc | 0,623520 |

No se han publicado resultados de benchmarks comparativos con el modelo base sin podar en la informacion disponible; el autor indica que las puntuaciones se publican por separado y que un benchmark ausente esta pendiente, no es cero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 13,5 GB en safetensors, por lo que en BF16 se necesita aproximadamente esa cantidad mas overhead de activaciones y KV cache (estimacion orientativa superior a 16 GB en GPU).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, GPUs de 24 GB o mas (RTX 4090, A100 40/80 GB, H100) serian las candidatas razonables, pero no hay datos oficiales.
- Cabe en consumer GPU: no confirmado; un checkpoint de 13,5 GB en BF16 no cabe en GPUs de 16 GB sin cuantizacion, y no se documentan versiones cuantizadas.
- Opciones de despliegue: el autor indica cargar con `snapshot_download` y el `load_checkpoint.py` incluido, o mediante el runner portable `structured-diffusion-eval`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el uso de `custom_code` sugiere que no es compatible directamente con runners estandar.
- Latencia y throughput: no disponibles; la evaluacion usa 512 pasos de denoising para 512 tokens en HumanEval y tinyGSM8k, lo que implica un coste de inferencia elevado frente a decodificacion autoregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Base-7B-SliceGPT-20-LoRA (este) | 7B podado al 20 % (no confirmado) | No disponible | Ver tabla de benchmarks | No disponible | Hugging Face (17 descargas) |
| Dream-v0-Base-7B (modelo base) | 7B | No disponible | No disponible en esta ficha | No disponible | Referenciado como base |
| LLaDA (mencionado en la model card) | No disponible | No disponible | No disponible | No disponible | Mencionado en configuracion de evaluacion |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la unica referencia cruzada en la model card es LLaDA, usada como comparacion en la configuracion de generacion (un bloque de 512 tokens frente a 512 pasos de denoising).

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse antes de cualquier despliegue en produccion.
- Idiomas no disponibles: no hay informacion sobre cobertura multilingue; los benchmarks publicados son en ingles.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los modelos de difusion de texto pueden generar contenido plausible pero incorrecto, y la poda del 20 % puede agravarlo.
- Rendimiento en codigo muy bajo: HumanEval pass@1 = 0,0 en la configuracion publicada (512 tokens, 512 pasos de denoising), lo que desaconseja su uso para generacion de codigo en produccion.
- Matematicas limitadas: tinyGSM8k exact_match 0,21-0,25 en 5-shot, insuficiente para tareas aritmeticas fiables.
- Contexto no documentado: se desconoce la longitud maxima de secuencia soportada.
- Requiere codigo personalizado (`custom_code`, `load_checkpoint.py`): no es un checkpoint plug-and-play en runners estandar.
- Repositorio con muy poca traccion (17 descargas, 0 likes) y sin model card completa: menor garantia de mantenimiento y soporte.
- Evaluacion con un unico hash de pesos y configuracion fija (BF16, seed 42, MC=128): no hay evidencia de robustez frente a otras configuraciones de decodificacion.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Base-7B-SliceGPT-20-LoRA
- Modelo base: https://huggingface.co/vanshnawander/Dream-v0-Base-7B-SliceGPT-20
- JSON de evaluacion ppl:c4: eval/01465255e8f8ec1091d1764bd6496bf2cbd5861d/fcd7a3a2c0cc/ppl_c4.json
- JSON de evaluacion ppl:wikitext2: eval/01465255e8f8ec1091d1764bd6496bf2cbd5861d/fcd7a3a2c0cc/ppl_wikitext2.json
- JSON de evaluacion arc_challenge: eval/01465255e8f8ec1091d1764bd6496bf2cbd5861d/fcd7a3a2c0cc/task_arc_challenge.json
- JSON de evaluacion arc_easy: eval/01465255e8f8ec1091d1764bd6496bf2cbd5861d/fcd7a3a2c0cc/task_arc_easy.json
- JSON de evaluacion boolq: eval/01465255e8f8ec1091d1764bd6496bf2cbd5861d/fcd7a3a2c0cc/task_boolq.json
- JSON de evaluacion humaneval: eval/01465255e8f8ec1091d1764bd6496bf2cbd5861d/fcd7a3a2c0cc/task_humaneval.json
- JSON de evaluacion openbookqa: eval/01465255e8f8ec1091d1764bd6496bf2cbd5861d/fcd7a3a2c0cc/task_openbookqa.json
- JSON de evaluacion piqa: eval/01465255e8f8ec1091d1764bd6496bf2cbd5861d/fcd7a3a2c0cc/task_piqa.json
- JSON de evaluacion tinyGSM8k: eval/01465255e8f8ec1091d1764bd6496bf2cbd5861d/fcd7a3a2c0cc/task_tinyGSM8k.json
- JSON de evaluacion winogrande: eval/01465255e8f8ec1091d1764bd6496bf2cbd5861d/fcd7a3a2c0cc/task_winogrande.json
