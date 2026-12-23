# vanshnawander/Dream-v0-Base-7B-SliceGPT-30-LoRA

## Resumen

Dream-v0-Base-7B-SliceGPT-30-LoRA es un adaptador LoRA publicado por el usuario vanshnawander sobre un checkpoint del modelo de difusion de texto Dream-v0-Base-7B al que se le ha aplicado una poda estructurada del 30 % mediante SliceGPT. El adaptador se entrena sobre las particiones de entrenamiento de WikiText-2 y C4 y se fusiona posteriormente en la arquitectura SliceGPT guardada. El repositorio ocupa 11,9 GB e incluye el checkpoint podado junto con los adaptadores intermedios y finales.

El modelo pertenece a la familia de modelos de difusion para generacion de texto (structured diffusion), una alternativa a los transformers autorregresivos clasicos en la que la generacion se realiza mediante un proceso de denoising iterativo sobre tokens. La relevancia de esta publicacion es metodologica: documenta un pipeline reproducible de poda (SliceGPT al 30 %) seguido de ajuste con LoRA, con evaluacion zero-shot y few-shot sobre un conjunto amplio de benchmarks (ARC, BoolQ, OpenBookQA, PIQA, WinoGrande, HumanEval, tinyGSM8k y perplejidad en C4 y WikiText-2).

Se trata de un artefacto de investigacion con muy baja adopcion (48 descargas, 0 likes) y sin licencia ni idiomas declarados en la model card, por lo que su uso en produccion no esta respaldado por garantias del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de texto (structured diffusion) con poda estructurada SliceGPT al 30 % y adaptador LoRA fusionado |
| Parametros totales | 7B nominales en el modelo base; el checkpoint podado al 30 % reduce el computo efectivo (cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; la evaluacion se realizo en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 11,9 GB) con codigo personalizado (custom_code) |
| Modelo base | vanshnawander/Dream-v0-Base-7B-SliceGPT-30 |
| Tamano del repositorio | 11,9 GB |

## Arquitectura y entrenamiento

El modelo parte de Dream-v0-Base-7B, un modelo de difusion de texto de 7.000 millones de parametros que genera secuencias mediante denoising iterativo en lugar de decodificacion autorregresiva token a token. Sobre ese checkpoint se aplica SliceGPT, una tecnica de poda estructurada que elimina el 30 % de las dimensiones de las matrices de pesos mediante rotaciones ortogonales, reduciendo el coste de inferencia sin necesidad de reentrenamiento completo. El resultado es el checkpoint intermedio Dream-v0-Base-7B-SliceGPT-30.

Sobre ese checkpoint podado se entrena un adaptador LoRA en dos fases secuenciales: primero sobre WikiText-2 y despues sobre C4, segun indica la model card ("WikiText-2 → C4"). El adaptador final se fusiona en la arquitectura SliceGPT guardada, y los adaptadores intermedios y finales se conservan en el directorio `adapters/`. Los hiperparametros y las revisiones del codigo fuente quedan registrados en `finetune_manifest.json`. La carga se realiza con `snapshot_download` y el script `load_checkpoint.py` incluido en el repositorio, o mediante el runner portable `structured-diffusion-eval`. La verificacion de recarga y forward pass paso correctamente segun el autor.

La evaluacion se ejecuto en BF16 con semilla 42, MC=128 (numero de muestras Monte Carlo por paso de denoising), batch size 32 y configuracion zero-shot salvo en GSM8K/tinyGSM8k, que usa 5-shot integrado. HumanEval y tinyGSM8k generan 512 tokens con 512 pasos de denoising (en LLaDA se usa un unico bloque de 512 tokens).

## Capacidades

- Generacion de texto mediante difusion estructurada (denoising iterativo sobre tokens), no autorregresiva.
- Razonamiento y respuesta a preguntas de sentido comun y conocimiento general, evaluado en ARC-Challenge, ARC-Easy, BoolQ, OpenBookQA, PIQA y WinoGrande.
- Generacion de codigo: evaluado en HumanEval con pass@1 (resultado 0.000000 en la configuracion publicada).
- Razonamiento matematico basico: evaluado en tinyGSM8k en modo 5-shot.
- Modelado de lenguaje: perplejidad medida en C4 y WikiText-2.
- Capacidad de ejecucion con checkpoint podado al 30 %, lo que reduce el coste de inferencia respecto al modelo base.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en poda y compresion de modelos de difusion: el repositorio permite reproducir el pipeline SliceGPT al 30 % + LoRA sobre Dream-v0-Base-7B, comparar perplejidad en C4 y WikiText-2 antes y despues de la poda y validar tecnicas de recuperacion de calidad tras compresion.
- Evaluacion de modelos de difusion de texto en benchmarks estandar: el runner `structured-diffusion-eval` y los JSON crudos de evaluacion permiten reproducir las metricas publicadas (ARC, BoolQ, PIQA, WinoGrande, HumanEval, tinyGSM8k) con configuracion fija de seed, MC y pasos de denoising.
- Despliegue en entornos con VRAM limitada: al reducir el 30 % de las dimensiones de las matrices, el checkpoint podado ocupa menos memoria que el Dream-v0-Base-7B original, lo que facilita su ejecucion en GPUs de gama alta de consumo o en nodos con memoria restringida.
- Estudio de la degradacion de capacidades tras poda agresiva: los resultados publicados (HumanEval pass@1 = 0.0, tinyGSM8k exact-match 0.1236) sirven como referencia para analizar que tareas se degradan mas con un 30 % de poda estructurada.
- Base para ajuste fino adicional con LoRA: el repositorio incluye los adaptadores intermedios y el manifiesto de entrenamiento, lo que permite continuar el ajuste sobre dominios especificos partiendo del checkpoint podado.
- Experimentacion con decodificacion por difusion: los parametros de evaluacion (512 pasos de denoising, MC=128, batch 32) documentan una configuracion reproducible para comparar estrategias de muestreo en modelos de difusion de texto.

## Benchmarks y rendimiento

Resultados publicados en la model card (BF16, seed 42, MC=128, batch 32, zero-shot salvo tinyGSM8k en 5-shot; pesos con revision ab732f52c09e):

| Benchmark | Metrica | Valor |
|---|---|---:|
| ppl:c4 | perplexity | 27.309424 |
| ppl:wikitext2 | perplexity | 17.317845 |
| task:arc_challenge | acc | 0.342150 |
| task:arc_challenge | acc_norm | 0.384812 |
| task:arc_easy | acc | 0.635522 |
| task:arc_easy | acc_norm | 0.610690 |
| task:boolq | acc | 0.698777 |
| task:humaneval | pass@1 (create_test) | 0.000000 |
| task:openbookqa | acc | 0.252000 |
| task:openbookqa | acc_norm | 0.354000 |
| task:piqa | acc | 0.665397 |
| task:piqa | acc_norm | 0.673558 |
| task:tinyGSM8k | exact_match (strict-match) | 0.123618 |
| task:tinyGSM8k | exact_match (flexible-extract) | 0.131951 |
| task:winogrande | acc | 0.589582 |

No se han publicado en la informacion disponible resultados comparativos frente a modelos similares (por ejemplo, el Dream-v0-Base-7B sin podar o LLaDA). Los benchmarks ausentes estan pendientes, no son cero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, un modelo de 7B en BF16 requiere del orden de 14-16 GB de VRAM para los pesos; con la poda SliceGPT al 30 % la huella se reduce proporcionalmente, aunque el autor no publica la cifra exacta.
- GPU recomendadas: no especificadas por el autor. Por tamano, el checkpoint podado de 7B en BF16 es compatible con GPUs de 24 GB (RTX 4090, A10G, L4) y, con cuantizacion o en precision reducida, con GPUs de 16 GB.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 (24 GB) y en GPUs de 16 GB con cuantizacion; no hay datos publicados que lo confirmen.
- Opciones de despliegue: carga mediante `snapshot_download` y `load_checkpoint.py` incluido en el repo, o el runner portable `structured-diffusion-eval`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el modelo requiere `custom_code` y no es un transformer autorregresivo estandar).
- Latencia y throughput estimados: no disponibles. La evaluacion usa 512 pasos de denoising para generar 512 tokens en HumanEval y tinyGSM8k, lo que implica un coste de generacion elevado frente a decodificacion autorregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Base-7B-SliceGPT-30-LoRA (este) | 7B nominales, podado 30 % | No disponible | Ver tabla de benchmarks | No disponible | Hugging Face, 48 descargas |
| Dream-v0-Base-7B-SliceGPT-30 (modelo base) | 7B nominales, podado 30 % | No disponible | No disponible en esta informacion | No disponible | Hugging Face (referenciado como base_model) |
| Dream-v0-Base-7B (sin podar) | 7B | No disponible | No disponible en esta informacion | No disponible | No verificado en esta informacion |
| LLaDA | No disponible en esta informacion | No disponible | No disponible en esta informacion | No disponible | Mencionado en la configuracion de evaluacion (bloque de 512 tokens) |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa fiable frente a alternativas. La unica referencia cruzada es LLaDA, citada en la configuracion de evaluacion de HumanEval y tinyGSM8k.

## Limitaciones y advertencias

- Riesgo de alucinacion: al ser un modelo de difusion de texto sin ajuste de alineacion documentado (no se menciona RLHF ni DPO en la model card), la probabilidad de generar contenido incorrecto o inventado es alta, especialmente en tareas de conocimiento factual.
- Rendimiento muy bajo en generacion de codigo: HumanEval pass@1 = 0.000000 en la configuracion publicada, lo que desaconseja su uso para tareas de programacion.
- Razonamiento matematico limitado: tinyGSM8k exact-match de 0.1236 (strict) y 0.1320 (flexible), muy por debajo de modelos autorregresivos comparables.
- Perplejidad elevada tras la poda: 27.31 en C4 y 17.32 en WikiText-2, coherente con una poda estructurada agresiva del 30 % y un ajuste LoRA limitado a WikiText-2 y C4.
- Licencia no disponible: no se declara licencia en la model card ni en los metadatos, por lo que el uso comercial no esta autorizado de forma explicita y requiere contactar con el autor.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue; se asume entrenamiento predominantemente en ingles por los datasets (WikiText-2, C4).
- Longitud de contexto no documentada: no se especifica la ventana maxima soportada.
- Requiere codigo personalizado (`custom_code`) y un script de carga especifico (`load_checkpoint.py`); no es compatible con runners estandar de transformers sin adaptacion.
- Adopcion muy baja (48 descargas, 0 likes) y sin revision por pares: no hay garantia de mantenimiento ni de soporte.
- La evaluacion usa 512 pasos de denoising para generar 512 tokens, lo que implica latencias muy superiores a las de un modelo autorregresivo equivalente; no apto para aplicaciones interactivas en tiempo real sin optimizaciones adicionales.
- Los benchmarks ausentes en la tabla estan pendientes, no son cero; no deben interpretarse como resultados negativos confirmados.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Base-7B-SliceGPT-30-LoRA
- Modelo base: https://huggingface.co/vanshnawander/Dream-v0-Base-7B-SliceGPT-30
- JSON de evaluacion (perplejidad C4): eval/ab732f52c09e05f3425f417ee9a17d9610e95f0c/fcd7a3a2c0cc/ppl_c4.json
- JSON de evaluacion (perplejidad WikiText-2): eval/ab732f52c09e05f3425f417ee9a17d9610e95f0c/fcd7a3a2c0cc/ppl_wikitext2.json
- JSON de evaluacion (ARC-Challenge): eval/ab732f52c09e05f3425f417ee9a17d9610e95f0c/fcd7a3a2c0cc/task_arc_challenge.json
- JSON de evaluacion (ARC-Easy): eval/ab732f52c09e05f3425f417ee9a17d9610e95f0c/fcd7a3a2c0cc/task_arc_easy.json
- JSON de evaluacion (BoolQ): eval/ab732f52c09e05f3425f417ee9a17d9610e95f0c/fcd7a3a2c0cc/task_boolq.json
- JSON de evaluacion (HumanEval): eval/ab732f52c09e05f3425f417ee9a17d9610e95f0c/fcd7a3a2c0cc/task_humaneval.json
- JSON de evaluacion (OpenBookQA): eval/ab732f52c09e05f3425f417ee9a17d9610e95f0c/fcd7a3a2c0cc/task_openbookqa.json
- JSON de evaluacion (PIQA): eval/ab732f52c09e05f3425f417ee9a17d9610e95f0c/fcd7a3a2c0cc/task_piqa.json
- JSON de evaluacion (tinyGSM8k): eval/ab732f52c09e05f3425f417ee9a17d9610e95f0c/fcd7a3a2c0cc/task_tinyGSM8k.json
- JSON de evaluacion (WinoGrande): eval/ab732f52c09e05f3425f417ee9a17d9610e95f0c/fcd7a3a2c0cc/task_winogrande.json
- Script de carga incluido en el repo: load_checkpoint.py
- Manifiesto de ajuste fino: finetune_manifest.json
- Adaptadores intermedios y finales: directorio adapters/
