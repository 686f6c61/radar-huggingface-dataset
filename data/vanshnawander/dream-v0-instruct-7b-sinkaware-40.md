# vanshnawander/Dream-v0-Instruct-7B-SinkAware-40

## Resumen

Dream-v0-Instruct-7B-SinkAware-40 es un checkpoint derivado de Dream-org/Dream-v0-Instruct-7B (revision 05334cb9faaf763692dcf9d8737c642be2b2a6ae) al que se ha aplicado una poda estructurada del 40 % con patron 4:10. Dream es un modelo de difusion para generacion de texto (no autorregresivo) desarrollado por Dream-org, pensado para decodificacion por difusion en lugar de la generacion token a token clasica. Este checkpoint concreto lo publica el usuario vanshnawander como parte de una coleccion de evaluacion de poda estructurada junto con checkpoints de LLaDA y Dream Base.

La relevancia de esta ficha es acotada: se trata de un experimento de compresion reproducible (calibracion WikiText-2, 128 x 2048 tokens, semilla 42) con evaluacion completa publicada en JSON, mas que de un modelo listo para produccion. El repositorio ocupa 15,3 GB y declara 7.615.616.512 parametros en los metadatos del Hub, aunque la reduccion efectiva por poda estructurada no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para texto (Dream), con codigo personalizado (`trust_remote_code=True`) |
| Parametros totales | 7.615.616.512 (metadatos del Hub; poda estructurada objetivo del 40 %, patron 4:10) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; evaluacion realizada en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base, Dream-v0-Instruct-7B, emplea una arquitectura de difusion para generacion de texto: en lugar de predecir el siguiente token de forma autorregresiva, genera secuencias mediante un proceso de denoising iterativo. La evaluacion publicada confirma este regimen: HumanEval y tinyGSM8k se generan con 512 tokens y 512 pasos de denoising (en LLaDA, un unico bloque de 512 tokens), con decodificacion no autorregresiva.

Sobre ese modelo base, este checkpoint aplica una poda estructurada del 40 % con patron 4:10, calibrada con WikiText-2 (128 secuencias de 2048 tokens, semilla 42), la misma configuracion que los checkpoints LLaDA y Dream Base de la coleccion. El autor indica que los pesos y el tokenizer se guardaron y verificaron con un forward pass tras la recarga, y que las estadisticas medidas de poda estan en `pruning_statistics.json`. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto mediante difusion iterativa (decodificacion por denoising, no autorregresiva).
- Razonamiento de sentido comun y conocimiento general: evaluado en ARC-Challenge, ARC-Easy, BoolQ, OpenBookQA, PIQA y Winogrande.
- Matematicas basicas: evaluado en tinyGSM8k con 5-shot integrado.
- Generacion de codigo: evaluado en HumanEval con 512 tokens y 512 pasos de denoising.
- Modelado de lenguaje: perplejidad medida en C4 y WikiText-2.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion de tecnicas de compresion: el checkpoint sirve como referencia reproducible para medir el impacto de una poda estructurada 4:10 al 40 % sobre un modelo de difusion de texto, comparando perplejidad en C4 y WikiText-2 frente al modelo base sin podar.
- Investigacion en decodificacion por difusion: permite estudiar el comportamiento de la generacion con 512 pasos de denoising en tareas de codigo y matematicas, y comparar con modelos autorregresivos del mismo tamano.
- Linea base en estudios de pruning: al compartir configuracion de calibracion (WikiText-2, 128 x 2048, semilla 42) con los checkpoints LLaDA y Dream Base de la coleccion, facilita comparaciones cruzadas entre arquitecturas de difusion.
- Prototipado de inferencia con codigo personalizado: se carga con `transformers.AutoModel.from_pretrained(repo_id, trust_remote_code=True)`, util para validar pipelines de evaluacion en BF16 con batch 32 y MC=128.
- Analisis de degradacion por tarea: los JSON de evaluacion permiten aislar que tareas sufren mas con la poda (por ejemplo, tinyGSM8k con exact_match estricto del 0,245 frente a BoolQ con 0,857).
- Docencia y divulgacion sobre modelos de difusion: ejemplo practico de un modelo de lenguaje no autorregresivo de 7B con pesos abiertos y evaluacion detallada, adecuado para explicar diferencias frente a transformers clasicos.

## Benchmarks y rendimiento

Evaluacion del checkpoint podado (BF16, semilla 42, MC=128, batch 32, zero-shot salvo GSM8K/tinyGSM8k con 5-shot integrado; HumanEval y tinyGSM8k con 512 tokens y 512 pasos de denoising):

| Benchmark | Metrica | Valor |
|---|---|---:|
| ppl:c4 | perplexity | 24,609467 |
| ppl:wikitext2 | perplexity | 17,857087 |
| arc_challenge | acc | 0,507679 |
| arc_challenge | acc_norm | 0,552901 |
| arc_easy | acc | 0,806397 |
| arc_easy | acc_norm | 0,815236 |
| boolq | acc | 0,857187 |
| openbookqa | acc | 0,278000 |
| openbookqa | acc_norm | 0,392000 |
| piqa | acc | 0,718172 |
| piqa | acc_norm | 0,733950 |
| tinyGSM8k | exact_match (strict-match) | 0,245019 |
| tinyGSM8k | exact_match (flexible-extract) | 0,249085 |
| winogrande | acc | 0,666140 |

No se han publicado en la informacion disponible resultados de HumanEval ni del modelo base sin podar, por lo que no es posible cuantificar la perdida exacta atribuible a la poda.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa para un modelo de ~7,6B parametros, en BF16 se situaria en torno a 15-16 GB de pesos mas overhead de activaciones; en cuantizacion de 8 bits, alrededor de 8 GB, y en 4 bits, alrededor de 4-5 GB. Estos valores son estimaciones generales, no datos publicados para este checkpoint.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, una GPU profesional tipo A100 40 GB o H100 permitiria inferencia en BF16 con holgura; una RTX 4090 de 24 GB seria suficiente en BF16 con batch pequeno.
- Cabe en GPU de consumo: previsiblemente si en tarjetas de 24 GB (RTX 3090/4090) en BF16 con batch reducido, y en tarjetas de 8-12 GB solo con cuantizacion, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: carga via `transformers` con `trust_remote_code=True` (requisito del autor). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de difusion con codigo personalizado, el soporte en esos motores no esta garantizado.
- Latencia y throughput: no disponible. La evaluacion usa 512 pasos de denoising para 512 tokens en HumanEval y tinyGSM8k, lo que implica un coste computacional elevado por secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Instruct-7B-SinkAware-40 (este) | 7.615.616.512 (poda 40 %, 4:10) | no disponible | ppl C4 24,61; ppl WikiText-2 17,86; ARC-C acc_norm 0,553; tinyGSM8k 0,245 | no disponible | Hugging Face, 29 descargas |
| Dream-org/Dream-v0-Instruct-7B (base) | ~7B | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face (modelo base referenciado) |
| Checkpoints LLaDA y Dream Base de la coleccion | no disponible | no disponible | no disponible | no disponible | Misma coleccion del autor, misma configuracion de poda |

No se dispone de datos suficientes para comparar con modelos autorregresivos de 7B equivalentes; la informacion proporcionada no incluye sus resultados.

## Limitaciones y advertencias

- Modelo experimental de poda: es un checkpoint de investigacion con 29 descargas y 0 likes, sin licencia declarada ni idiomas declarados; no debe asumirse apto para produccion.
- Poda estructurada del 40 % con patron 4:10: implica degradacion esperable respecto al modelo base, aunque no se publican las cifras del base para cuantificarla.
- Requiere `trust_remote_code=True`: ejecuta codigo personalizado del repositorio, lo que anade riesgo de seguridad y dependencia de la version de `transformers`.
- Riesgo de alucinacion: como todo modelo de lenguaje, y potencialmente mayor tras la poda; no hay evaluaciones de factualidad ni de calibracion.
- Limitaciones de contexto e idioma: no se documentan ni la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; debe verificarse en el modelo base antes de cualquier despliegue.
- Coste de inferencia: la decodificacion por difusion con cientos de pasos de denoising es mas lenta que la generacion autorregresiva equivalente.
- Resultados parciales: el autor indica que un benchmark ausente esta pendiente, no que sea cero; HumanEval no aparece en la tabla publicada.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SinkAware-40
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B
- Evaluaciones y JSON brutos: rutas relativas dentro del repositorio (`eval/9827723c8e25f11c66655afcc6bd535f05ea0ec6/fcd7a3a2c0cc/`)
- Estadisticas de poda: `pruning_statistics.json` en el repositorio
