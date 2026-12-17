# vanshnawander/LLaDA-8B-Base-SliceGPT-20-LoRA

## Resumen

LLaDA-8B-Base-SliceGPT-20-LoRA es un adaptador LoRA publicado por el usuario vanshnawander sobre un checkpoint de LLaDA-8B-Base al que se ha aplicado una poda estructurada del 20 % mediante SliceGPT. LLaDA es una familia de modelos de difusion para lenguaje (no autorregresivos) de 8.000 millones de parametros; en esta variante se combina la poda de canales de SliceGPT con un ajuste fino mediante LoRA para recuperar calidad tras el recorte.

El adaptador se entrena secuencialmente sobre los splits de entrenamiento de WikiText-2 y C4, y el resultado final se fusiona en la arquitectura SliceGPT guardada. El repositorio incluye los adaptadores intermedios y finales en `adapters/`, un `finetune_manifest.json` con la configuracion y las revisiones de origen, y scripts de carga (`load_checkpoint.py`) y evaluacion (`structured-diffusion-eval`).

Su relevancia es experimental: sirve como referencia reproducible de compresion de un modelo de difusion de 8B con perdida moderada de perplejidad (9,90 en WikiText-2 y 19,74 en C4) y resultados zero-shot en tareas de sentido comun, lo que permite estudiar el compromiso entre reduccion de parametros y rendimiento en modelos de difusion para texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para lenguaje (LLaDA) con poda estructurada SliceGPT al 20 % y adaptador LoRA fusionado |
| Parametros totales | 8B en el modelo base LLaDA-8B-Base; tras la poda del 20 % no se indica el recuento exacto (no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor evalua en BF16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (con `custom_code` y script `load_checkpoint.py` incluido) |

## Arquitectura y entrenamiento

El modelo parte de LLaDA-8B-Base, un transformer de difusion para generacion de texto que produce tokens mediante un proceso de denoising iterativo en lugar de decodificacion autorregresiva. Sobre ese checkpoint se aplica SliceGPT, una tecnica de poda estructurada que elimina un 20 % de los canales internos mediante rotaciones ortogonales, reduciendo el coste computacional y de memoria de forma uniforme en las capas.

Para compensar la perdida de calidad introducida por la poda, se entrena un adaptador LoRA de forma secuencial sobre los splits de entrenamiento en el orden WikiText-2 y luego C4. El adaptador final se fusiona en la arquitectura SliceGPT guardada; los adaptadores intermedios y finales quedan en `adapters/`. La configuracion de entrenamiento y las revisiones de los pesos de origen se documentan en `finetune_manifest.json`. La evaluacion se realiza en BF16 con semilla 42, MC=128 y tamano de lote 32, en modo zero-shot salvo GSM8K/tinyGSM8k (5-shot integrado), generando 512 tokens con 512 pasos de denoising para HumanEval y tinyGSM8k.

## Capacidades

- Generacion de texto mediante difusion no autorregresiva (denoising iterativo).
- Razonamiento y conocimiento de sentido comun evaluado en tareas zero-shot (ARC, BoolQ, OpenBookQA, PIQA, WinoGrande).
- Generacion de codigo evaluada en HumanEval (512 tokens, 512 pasos de denoising).
- Razonamiento matematico evaluado en GSM8K/tinyGSM8k en modo 5-shot.
- Modelo base sin ajuste instructivo: no se documenta soporte de tool calling, function calling ni modo de razonamiento explicito.
- Capacidades multilingues no documentadas; los benchmarks reportados son en ingles.
- No se documentan capacidades de vision, audio ni agentes multi-paso.

## Casos de uso

- Investigacion en compresion de modelos de difusion: permite reproducir el efecto de SliceGPT al 20 % sobre LLaDA-8B con perplejidad medida (9,90 en WikiText-2, 19,74 en C4) y comparar con el checkpoint sin podar.
- Evaluacion de tecnicas de recuperacion tras poda: el adaptador LoRA fusionado sirve para estudiar cuanto rendimiento se recupera frente a la poda pura, usando los adaptadores intermedios en `adapters/`.
- Benchmarking reproducible de modelos de difusion para texto: el runner `structured-diffusion-eval` y los JSON crudos de evaluacion permiten replicar las metricas en ARC, BoolQ, PIQA y WinoGrande.
- Base para experimentos de ajuste fino posterior: al ser un checkpoint base podado, puede usarse como punto de partida para LoRA o SFT en tareas especificas con menor huella de memoria que el modelo original.
- Estudio de decodificacion por denoising: los parametros de generacion (512 tokens, 512 pasos) documentados permiten analizar el compromiso entre pasos de difusion y calidad en HumanEval y GSM8K.
- Prototipado de pipelines de evaluacion de modelos podados en entornos de investigacion con GPU de gama alta, aprovechando la reduccion del 20 % en canales internos.

## Benchmarks y rendimiento

Resultados publicados en la model card (BF16, semilla 42, MC=128, lote 32, zero-shot salvo GSM8K/tinyGSM8k en 5-shot):

| Benchmark | Metrica | Valor |
|---|---|---|
| ppl:c4 | perplexity | 19,738818 |
| ppl:wikitext2 | perplexity | 9,895894 |
| arc_challenge | acc | 0,438567 |
| arc_challenge | acc_norm | 0,469283 |
| arc_easy | acc | 0,742845 |
| arc_easy | acc_norm | 0,718434 |
| boolq | acc | 0,639755 |
| openbookqa | acc | 0,288000 |
| openbookqa | acc_norm | 0,388000 |
| piqa | acc | 0,730141 |
| piqa | acc_norm | 0,736126 |
| winogrande | acc | 0,662194 |

Los benchmarks ausentes estan pendientes, no son cero. Los ficheros JSON crudos de cada evaluacion estan enlazados en la model card con la revision de pesos evaluada (`952143fb85df`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con pesos en BF16 y un modelo base de 8B podado al 20 %, se situa en torno a 16-20 GB en BF16 (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no indicadas por el autor; por tamano, GPUs de 24 GB o mas (RTX 4090, A100 40/80 GB, H100) son las candidatas razonables.
- Cabe en GPU consumer: previsiblemente en RTX 4090 (24 GB) en BF16; en GPUs de 16 GB requeriria cuantizacion, no documentada.
- Opciones de despliegue: el autor proporciona `load_checkpoint.py` y el runner `structured-diffusion-eval`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la generacion por difusion con 512 pasos de denoising para 512 tokens implica un coste computacional elevado frente a decodificacion autorregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA-8B-Base-SliceGPT-20-LoRA | 8B base, podado 20 % | No disponible | ppl WikiText-2 9,90; ARC-easy 74,3 % | No disponible | Hugging Face |
| LLaDA-8B-Base (original) | 8B | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| LLaDA-8B-Base-SliceGPT-20 (sin LoRA) | 8B podado 20 % | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| Modelos autorregresivos de 8B (p. ej. Llama 3 8B) | 8B | 8192 | No comparable directamente (arquitectura distinta) | Llama 3 Community License | Hugging Face |

No se dispone de datos de benchmarks del modelo base LLaDA-8B-Base ni del checkpoint podado sin LoRA en la informacion proporcionada, por lo que la comparacion cuantitativa con alternativas no esta disponible.

## Limitaciones y advertencias

- Modelo base sin ajuste instructivo: no esta alineado para seguir instrucciones ni para conversacion; su uso en produccion como asistente no es adecuado sin SFT/RLHF adicional.
- La poda del 20 % introduce degradacion de calidad respecto al modelo original; no se publica la comparacion directa con LLaDA-8B-Base sin podar.
- Riesgo de alucinacion propio de un modelo base de 8B sin alineacion; los resultados en OpenBookQA (28,8 % acc) y ARC-Challenge (43,9 % acc) indican capacidad limitada en razonamiento complejo.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse en el repositorio del modelo base LLaDA antes de cualquier despliegue.
- Idiomas soportados no documentados; la evaluacion es exclusivamente en ingles.
- Longitud de contexto no documentada.
- Requiere `custom_code` y scripts especificos (`load_checkpoint.py`) para cargar; no es compatible de forma directa con runners estandar sin adaptacion.
- La generacion por difusion con 512 pasos de denoising es costosa en latencia frente a modelos autorregresivos equivalentes.
- Repositorio con muy baja adopcion (11 descargas, 0 likes) y sin pipeline declarado; no hay garantia de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-20-LoRA
- Modelo base (checkpoint podado): https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-20
- Repositorio de evaluacion referenciado en la model card: `structured-diffusion-eval` (no se proporciona URL en la informacion disponible)
- Ficheros de evaluacion crudos: rutas `eval/952143fb85dfc207feae6cf2cccd8f38c87d9b82/fcd7a3a2c0cc/` dentro del repositorio de Hugging Face
