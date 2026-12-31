# vanshnawander/LLaDA-8B-Base-SparseGPT-40

## Resumen

LLaDA-8B-Base-SparseGPT-40 es un checkpoint podado de forma estructurada del modelo de difusion para texto LLaDA-8B-Base de GSAI-ML (Grupo de Investigacion en Sistemas de IA, Universidad de Renmin). El autor es el usuario de Hugging Face vanshnawander, que aplica una poda estructurada con el metodo SparseGPT para eliminar el 40% de los pesos siguiendo un patron 4:10, obteniendo un modelo derivado con codigo personalizado y carga mediante `trust_remote_code=True`.

Se trata de un modelo de difusion de texto con aproximadamente 8.015 millones de parametros, orientado a tareas de generacion y evaluacion con maquinaria estandar del ecosistema Transformers. Su relevancia es practica para investigacion: permite validar la tolerancia de LLaDA-8B-Base a la poda estructurada SparseGPT sin reentrenar, y ofrece metricas de perplexidad y de tareasAcademicas de evaluacion (ARC, BoolQ, OpenBookQA, PIQA, Winogrande, tinyGSM8k) sobre el checkpoint podado, aunque no incluye comparativas con el modelo original.

No hay informacion sobre licencia, idiomas soportados, contexto, cuantizacion o despliegue en la ficha del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de texto LLaDA-8B (transformer de difusion, base GSAI-ML/LLaDA-8B-Base), poda estructurada 4:10 con SparseGPT |
| Parametros totales | 8.015.581.184 (metadatos del Hub, pesos completos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repo: 16.0 GB) |

## Arquitectura y entrenamiento

El modelo parte de GSAI-ML/LLaDA-8B-Base en la revision `0f2787f2d87eac5eed8a087d5ecd24277e6255b2`. LLaDA es un transformer de difusion para generacion de texto que genera secuencias de forma iterativa mediante un proceso de denoising (por ejemplo, 512 pasos de denoising para 512 tokens en tareas generativas, segun la model card). En esta version, el autor aplica SparseGPT con poda estructurada del 40% bajo patron 4:10 sobre los lineales del modelo base, sin reentrenamiento indicado ni ajuste posterior.

La model card indica que los pesos y el tokenizador se guardaron y verificaron con una pasada hacia delante tras recargar el modelo, y que las estadisticas medidas del proceso de poda estan en `pruning_statistics.json`. Los benchmarks presentados se han ejecutado en BF16, semilla 42, MC=128, batch size 32, zero-shot salvo GSM8K/tinyGSM8k (5-shot integrado), y generando 512 tokens con 512 pasos de denoising en HumanEval y tinyGSM8k (LLaDA: un bloque de 512 tokens). No hay detalle sobre datos de entrenamiento, tokens vistos, RLHF/DPO ni innovaciones tecnicas adicionales mas alla de la propia poda.

## Capacidades

- Generacion de texto mediante difusion iterativa (no autoregresiva), usando los pesos podados del checkpoint.
- Evaluacion zero-shot y few-shot en tareas de opcion multiple y razonamiento mediante los benchmarks incluidos en la model card: ARC-Challenge, ARC-Easy, BoolQ, OpenBookQA, PIQA, Winogrande y tinyGSM8k.
- Razonamiento matematico basico en modo 5-shot (tinyGSM8k con exact-match de 0,6095).
- Generacion de codigo mediante HumanEval queda pendiente de evaluacion (la model card indica que no se ha ejecutado la evaluacion de HumanEval en el checkpoint podado; no hay datos).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Modo `think` o vision/audio: no disponible.

## Casos de uso

- Investigacion experimental sobre poda estructurada en modelos de difusion de texto: reproducir la poda SparseGPT 4:10 al 40% sobre LLaDA-8B-Base y comparar perplexidad en C4 (18,102595) y WikiText-2 (9,807297) frente al modelo sin podar.
- Benchmarking academico ligero en entornos con restricciones de memoria: el checkpoint reducido en densidad permite evaluar tareas zero-shot (ARC, BoolQ, OpenBookQA, PIQA, Winogrande) en GPU de gama media sin requerir el modelo base completo.
- Validacion de pipelines de evaluacion (Harness) de modelos de difusion: util para comprobar settings concretos como MC=128, batch 32, 512 pasos de denoising y generacion de 512 tokens, caso de uso documentado en la propia model card.
- Pruebas de carga con `transformers` y `trust_remote_code`: servir como caso de prueba para integraciones que cargan checkpoints con codigo personalizado y pesos safetensors.
- Experimentos de razonamiento matematico a escala reducida: usar tinyGSM8k en modo 5-shot (exact-match 0,6095) como referencia para investigar sensibilidad a la poda en tareas aritmeticas.
- Base para experimentos de recuperacion post-poda (fine-tuning ligero o destilacion): el checkpoint y el tokenizador verificados por forward pass pueden usarse como punto de partida para investigaciones sobre recuperacion de capacidad tras la poda.

## Benchmarks y rendimiento

Resultados publicados en la model card del checkpoint podado (BF16, semilla 42, MC=128, batch 32; zero-shot salvo GSM8K/tinyGSM8k con 5-shot integrado; pesos de la revision `4f63215a6558`):

| Benchmark | Metrica | Valor |
|---|---|---:|
| ppl:c4 | perplexity | 18,102595 |
| ppl:wikitext2 | perplexity | 9,807297 |
| arc_challenge | acc / acc_norm | 0,430034 / 0,469283 |
| arc_easy | acc / acc_norm | 0,732323 / 0,735690 |
| boolq | acc | 0,639450 |
| openbookqa | acc / acc_norm | 0,284000 / 0,402000 |
| piqa | acc / acc_norm | 0,747552 / 0,745919 |
| tinyGSM8k | exact_match strict / flexible | 0,609502 / 0,609502 |
| winogrande | acc | 0,668508 |

No se han publicado resultados de comparacion directa con el modelo base sin podar ni con otros modelos similares en la informacion disponible. Los benchmarks ausentes (por ejemplo, HumanEval) indican evaluacion pendiente, no puntuacion cero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 16,0 GB en BF16, lo que implica un piso memoria en torno a 16 GB solo para los pesos (mas activaciones y cache, no cuantificado).
- GPU recomendadas: no disponibles en la informacion del modelo; por tamano de pesos, una GPU con 24 GB o mas (RTX 4090, A100/H100) resultaria necesaria para BF16, aunque no hay datos confirmados.
- Cabe en consumer GPU: no confirmado; el modelo base en BF16 es de ~8B parametros y 16 GB en safetensors, por lo que una GPU de 16 GB estaria al limite o no cabria con overhead.
- Opciones de despliegue: carga via `transformers.AutoModel.from_pretrained(repo_id, trust_remote_code=True)`; no hay informacion sobre vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Poda / formato | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| LLaDA-8B-Base-SparseGPT-40 | 8.015.581.184 | no disponible | Podado 40% (4:10), safetensors | no disponible | Hugging Face (9 descargas, 0 likes) |
| GSAI-ML/LLaDA-8B-Base | 8B (base) | no disponible | Sin poda | no disponible en esta ficha | Modelo base en el Hub |
| Otros modelos podados SparseGPT (no especificados en la informacion) | no disponible | no disponible | 4:10 | no disponible | no disponible |

La informacion disponible no permite comparar rendimiento cuantitativo con el modelo base ni con alternativas de la misma categoria, salvo confirmar que este checkpoint deriva de GSAI-ML/LLaDA-8B-Base con una reduccion estructural del 40% en mango de pesos.

## Limitaciones y advertencias

- La poda estructurada 4:10 al 40% degrada la capacidad del modelo base; no hay curva de comparacion publicada para cuantificar el impacto.
- No se han ejecutado benchmarks como HumanEval; la model card indica que la evaluacion del checkpoint podado esta incompleta.
- Riesgo de alucinacion y sesgos: no existen datos publicados sobre sesgos ni tasas de alucinacion de este checkpoint en la informacion proporcionada.
- Licencia no disponible: antes de uso comercial o en produccion es imprescindible verificar la licencia del modelo base (GSAI-ML/LLaDA-8B-Base), ya que la ficha no la declara.
- Requiere `trust_remote_code=True` para cargar, con el riesgo implicito de ejecutar codigo remoto.
- Al ser un modelo de difusion, la generacion es iterativa (por pasos de denoising), lo que afecta a la latencia respecto a modelos autoregresivos; la model card emplea 512 pasos de denoising para 512 tokens en tareas generativas.
- El modelo es un checkpoint de investigacion con 9 descargas y 0 likes; no hay evidencia de despliegue en produccion ni de mantenimiento activo.
- Idiomas, contexto y cuantizacion no disponibles: no se puede garantizar cobertura multilingue ni otra que la del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SparseGPT-40
- Modelo base: https://huggingface.co/GSAI-ML/LLaDA-8B-Base
- Repositorio de evaluacion en el Hub: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SparseGPT-40/tree/main/eval/4f63215a6558d9ec3da32ce3d7552cc37e545d67/fcd7a3a2c0cc
- Estadisticas de poda: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SparseGPT-40/blob/main/pruning_statistics.json
- Revision del modelo base citada: `GSAI-ML/LLaDA-8B-Base` commit `0f2787f2d87eac5eed8a087d5ecd24277e6255b2`
- No se han localizado papers, blogs o demos adicionales en la informacion disponible.
