# vanshnawander/LLaDA-8B-Instruct-SliceGPT-30-LoRA

## Resumen

LLaDA-8B-Instruct-SliceGPT-30-LoRA es un adaptador LoRA publicado por el usuario vanshnawander sobre el checkpoint podado vanshnawander/LLaDA-8B-Instruct-SliceGPT-30, que a su vez deriva del modelo de difusion para lenguaje LLaDA-8B-Instruct. El adaptador se ha entrenado de forma secuencial sobre los splits de WikiText-2, C4 y Alpaca, y el resultado final se ha fusionado dentro de la arquitectura SliceGPT ya recortada. El checkpoint combina dos tecnicas: poda estructurada de canales con SliceGPT (un 30 % segun el nombre del repo) y ajuste fino de bajo rango para recuperar capacidad tras el recorte.

El interes practico esta en la evaluacion reproducible: el autor publica metricas de perplejidad (13,54 en WikiText-2 y 27,12 en C4) y resultados zero-shot en ARC, BoolQ, PIQA, OpenBookQA, Winogrande, HumanEval y tinyGSM8k, junto con los JSON crudos y las revisiones exactas de pesos. El modelo es un caso de estudio de compresion de modelos de difusion para lenguaje, no un modelo listo para produccion: HumanEval queda en 0,00 y tinyGSM8k en 0,244, lo que indica que la poda del 30 % degrada severamente tareas generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para lenguaje (LLaDA) con poda estructurada SliceGPT y adaptador LoRA fusionado |
| Parametros totales | 8B en el modelo base LLaDA-8B-Instruct; numero exacto tras la poda del 30 % no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (evaluado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (requiere custom_code; incluye load_checkpoint.py) |

## Arquitectura y entrenamiento

El modelo base LLaDA-8B-Instruct es un transformer de difusion enmascarado para generacion de texto: en lugar de predecir token a token de forma autorregresiva, denoisa bloques de tokens en paralelo. Sobre ese base se aplico una poda estructurada SliceGPT que elimina canales de proyeccion (el 30 % indicado en el nombre del repo), reduciendo el coste computacional del checkpoint. Posteriormente se entreno un adaptador LoRA en tres fases secuenciales con los splits de entrenamiento de WikiText-2, C4 y Alpaca, y el adaptador final se fusiono en los pesos del modelo podado. Los adaptadores intermedios y el manifiesto de ajuste (finetune_manifest.json) se incluyen en el repositorio.

La evaluacion se realizo en BF16 con semilla 42, MC=128 y batch size 32, en modo zero-shot salvo GSM8K/tinyGSM8k, que usa 5-shot integrado. Para HumanEval y tinyGSM8k se generan 512 tokens con 512 pasos de denoising en un unico bloque de 512 tokens, lo que explica en parte el bajo rendimiento en tareas de generacion de codigo. El autor indica que paso la verificacion de recarga y forward pass, y proporciona un runner portable de evaluacion de difusion estructurada.

## Capacidades

- Generacion de texto mediante denoising paralelo de bloques (difusion enmascarada), no autoregresiva.
- Respuesta a preguntas y comprension lectora: BoolQ (0,688), ARC-Easy (0,662 acc) y ARC-Challenge (0,413 acc).
- Razonamiento de sentido comun basico: PIQA (0,708 acc) y Winogrande (0,631).
- Arimmetica elemental evaluada en tinyGSM8k con 5-shot (0,244 exact match).
- Generacion de codigo: capacidad muy limitada o nula en la configuracion evaluada (HumanEval pass@1 = 0,000).
- Instrucciones conversacionales: el ajuste con Alpaca sugiere formato instructivo, pero no se reportan evaluaciones de chat.
- Tool calling, agentes, razonamiento multi-paso, vision, audio y modo thinking: no disponibles en la informacion proporcionada.
- Multilingue: no disponible.

## Casos de uso

- Investigacion sobre compresion de modelos de difusion: punto de partida para comparar el efecto de la poda SliceGPT al 30 % frente al modelo LLaDA original en tareas de perplejidad y QA.
- Reproduccion de pipelines de evaluacion: el repositorio incluye JSON crudos por benchmark y un runner portable, util para validar metodologias de evaluacion de modelos de difusion.
- Estudio de recuperacion con LoRA tras poda: analizar si el ajuste secuencial WikiText-2 → C4 → Alpaca mitiga la perdida de capacidad de un checkpoint recortado.
- Benchmarking de clasificacion zero-shot: los resultados en ARC, BoolQ, PIQA y OpenBookQA sirven como referencia para experimentos academicos con modelos de difusion.
- Base para experimentos de cuantizacion y despliegue en entornos academicos: el requisito de memoria se reduce respecto al 8B completo gracias a la poda, aunque sigue siendo un modelo de investigacion.
- Entrenamiento de adaptadores LoRA adicionales: los adaptadores intermedios y el manifiesto permiten continuar el ajuste sobre el modelo podado para tareas concretas.
- Advertencia: no se recomienda su uso en produccion para generacion de codigo, matematicas ni atencion al cliente sin evaluacion adicional, dado el rendimiento observado en HumanEval y tinyGSM8k.

## Benchmarks y rendimiento

Evaluacion publicada por el autor en BF16, semilla 42, MC=128, batch 32 (zero-shot salvo tinyGSM8k en 5-shot; HumanEval y tinyGSM8k con 512 tokens y 512 pasos de denoising).

| Benchmark | Metrica | Valor |
|---|---|---:|
| ppl:c4 | perplejidad | 27,1227 |
| ppl:wikitext2 | perplejidad | 13,5350 |
| ARC-Challenge | acc | 0,4130 |
| ARC-Challenge | acc_norm | 0,4377 |
| ARC-Easy | acc | 0,6620 |
| ARC-Easy | acc_norm | 0,6242 |
| BoolQ | acc | 0,6878 |
| HumanEval | pass@1 (create_test) | 0,0000 |
| OpenBookQA | acc | 0,2700 |
| OpenBookQA | acc_norm | 0,4060 |
| PIQA | acc | 0,7078 |
| PIQA | acc_norm | 0,6997 |
| tinyGSM8k | exact_match strict | 0,2440 |
| tinyGSM8k | exact_match flexible | 0,2440 |
| Winogrande | acc | 0,6314 |

No hay en la informacion proporcionada resultados del modelo original LLaDA-8B-Instruct-SliceGPT-30 sin el adaptador LoRA para medir la ganancia del ajuste, ni comparaciones con otros modelos.

## Requisitos de hardware

- El repo ocupa 12,8 GB, coherente con pesos BF16 de un modelo de ~8B (posiblemente con la reduccion de poda del 30 %).
- VRAM estimada en BF16: del orden de 16 GB para pesos, mas activaciones; requiere GPU con al menos 24 GB para inferencia comoda.
- En int8/4-bit la ocupacion de peso caeria a ~8 GB y ~4-5 GB respectivamente, pero no se publican cuantizaciones oficiales del checkpoint.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) para BF16, RTX 3090 y, con cuantizacion, RTX 4080/4070 Ti.
- Opciones de despliegue: carga mediante el load_checkpoint.py incluido y el runner de evaluacion de difusion estructurada; no se confirma soporte para vLLM, llama.cpp, Ollama ni TGI (el modelo usa custom_code y generacion no autoregresiva).
- Latencia y throughput: no disponibles; ademas, la generacion con 512 pasos de denoising es intrinsecamente mas costosa que la decodificacion autoregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA-8B-Instruct-SliceGPT-30-LoRA (este) | ~8B, podado un 30 % | no disponible | ppl C4 27,12; HumanEval 0,00; tinyGSM8k 0,244 | no disponible | Hugging Face, 51 descargas |
| vanshnawander/LLaDA-8B-Instruct-SliceGPT-30 | ~8B podado | no disponible | no reportado en la informacion | no disponible | Hugging Face |
| LLaDA-8B-Instruct (base original) | 8B | no disponible | no reportado en la informacion | no disponible | Hugging Face (referencia del autor) |

No se dispone en la informacion proporcionada de datos de rendimiento del base original ni del checkpoint podado sin LoRA, por lo que la comparativa cuantitativa entre variantes no es posible.

## Limitaciones y advertencias

- Rendimiento muy debil en tareas generativas: HumanEval 0,00 y tinyGSM8k 0,244; no es apto para codigo ni matematicas sin reevaluacion.
- La poda del 30 % con SliceGPT introduce degradacion frente al original; el adaptador LoRA solo parece recuperar parte de la capacidad.
- La generacion por difusion con 512 pasos de denoising en un bloque de 512 tokens es lenta frente a modelos autoregresivos.
- Requiere custom_code y una funcion de carga propia; no se garantiza compatibilidad con ecosistemas estandar de inferencia.
- Licencia no disponible: no se puede confirmar el uso comercial, especialmente porque deriva de LLaDA y de datos Alpaca/C4/WikiText-2.
- Modelo con pocas descargas (51) y sin likes; sin mantener garantizado ni validacion externa.
- Riesgo de alucinacion y sesgos no evaluado en la informacion proporcionada.
- Idiomas soportados y longitud de contexto no disponibles, lo que impide planificar su uso en aplicaciones multilingues o de contexto largo.
- Benchmark marcado como ausente debe interpretarse como pendiente, no como cero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-SliceGPT-30-LoRA
- Modelo base (checkpoint podado): https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-SliceGPT-30
- JSON de perplexidad C4: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-SliceGPT-30-LoRA/blob/main/eval/d298bd31b7548278e5567869e9fd5ed84be3e867/fcd7a3a2c0cc/ppl_c4.json
- JSON de perplexidad WikiText-2: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-SliceGPT-30-LoRA/blob/main/eval/d298bd31b7548278e5567869e9fd5ed84be3e867/fcd7a3a2c0cc/ppl_wikitext2.json
- JSON de ARC-Challenge: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-SliceGPT-30-LoRA/blob/main/eval/d298bd31b7548278e5567869e9fd5ed84be3e867/fcd7a3a2c0cc/task_arc_challenge.json
- JSON de ARC-Easy: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-SliceGPT-30-LoRA/blob/main/eval/d298bd31b7548278e5567869e9fd5ed84be3e867/fcd7a3a2c0cc/task_arc_easy.json
- JSON de BoolQ: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-SliceGPT-30-LoRA/blob/main/eval/d298bd31b7548278e5567869e9fd5ed84be3e867/fcd7a3a2c0cc/task_boolq.json
- JSON de HumanEval: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-SliceGPT-30-LoRA/blob/main/eval/d298bd31b7548278e5567869e9fd5ed84be3e867/fcd7a3a2c0cc/task_humaneval.json
- JSON de OpenBookQA: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-SliceGPT-30-LoRA/blob/main/eval/d298bd31b7548278e5567869e9fd5ed84be3e867/fcd7a3a2c0cc/task_openbookqa.json
- JSON de PIQA: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-SliceGPT-30-LoRA/blob/main/eval/d298bd31b7548278e5567869e9fd5ed84be3e867/fcd7a3a2c0cc/task_piqa.json
- JSON de tinyGSM8k: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-SliceGPT-30-LoRA/blob/main/eval/d298bd31b7548278e5567869e9fd5ed84be3e867/fcd7a3a2c0cc/task_tinyGSM8k.json
- JSON de Winogrande: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-SliceGPT-30-LoRA/blob/main/eval/d298bd31b7548278e5567869e9fd5ed84be3e867/fcd7a3a2c0cc/task_winogrande.json
- Script de carga y manifiesto: incluidos en el repositorio (load_checkpoint.py, finetune_manifest.json)
