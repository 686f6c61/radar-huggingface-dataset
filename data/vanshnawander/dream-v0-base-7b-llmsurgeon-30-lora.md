# vanshnawander/Dream-v0-Base-7B-LLMSurgeon-30-LoRA

## Resumen

Dream-v0-Base-7B-LLMSurgeon-30-LoRA es un adaptador LoRA (modelo de difusion enmascarada de texto, familia Dream) que se ha entrenado de forma secuencial sobre los splits de entrenamiento de WikiText-2 y C4, y posteriormente se ha fusionado en el checkpoint podado con LLM Surgeon `vanshnawander/Dream-v0-Base-7B-LLMSurgeon-30`. Lo publica el usuario `vanshnawander` y su interes tecnico radica en que demuestra un flujo completo de compresion (pruning estructurado con LLM Surgeon) seguido de recuperacion de capacidades mediante LoRA con enmascarado de filas y columnas podadas para que permanezcan exactamente a cero.

El modelo base pertenece a la familia Dream-v0-Base-7B, un modelo de difusion para generacion de texto de aproximadamente 7.000 millones de parametros, del que este repositorio hereda la arquitectura de transformer con proceso de denoising iterativo. El repo ocupa 15,4 GB en formato safetensors e incluye tanto el adaptador fusionado como los adaptadores intermedios en el directorio `adapters/`, junto con un `finetune_manifest.json` que documenta los hiperparametros y las revisiones de codigo fuente.

La relevancia practica es limitada pero metodologica: sirve como referencia reproducible de como recuperar calidad tras podar un modelo de difusion de texto y publica una evaluacion completa de benchmarks (perplejidad en C4 y WikiText-2, ARC, BoolQ, OpenBookQA, PIQA, Winogrande, tinyGSM8k) con configuracion de decodificacion documentada archivo por archivo. Con solo 119 descargas y sin likes, es un experimento de investigacion mas que un checkpoint listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion enmascarada (familia Dream), con custom_code |
| Parametros totales | No disponible (el alcance del recuento de parametros no esta verificado; el nombre indica 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el protocolo de evaluacion usa BF16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors, con custom_code (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA sobre el checkpoint podado `Dream-v0-Base-7B-LLMSurgeon-30`, que a su vez deriva de Dream-v0-Base-7B (modelo de difusion para texto con denoising iterativo en lugar de decodificacion autoregresiva). El adaptador se entreno de forma secuencial sobre los splits de entrenamiento en el orden WikiText-2 y luego C4. Una vez entrenado, se fusiono en el checkpoint de LLM Surgeon, enmascarando los factores LoRA para que las filas y columnas eliminadas durante el pruning permanezcan exactamente a cero, el mismo criterio que emplea LLM Surgeon en su propio LoRA.

Los adaptadores intermedios y el final se conservan en el directorio `adapters/`, y los ajustes de entrenamiento y las revisiones de codigo fuente quedan registrados en `finetune_manifest.json`. Se verifico la carga y el forward del modelo tras la fusion. El protocolo de evaluacion fija BF16, semilla 42, MC=128, batch size 32, zero-shot salvo GSM8K/tinyGSM8k (5-shot integrado) y, para HumanEval y tinyGSM8k, generacion de 512 tokens con 512 pasos de denoising (LLaDA usa un unico bloque de 512 tokens). No hay informacion sobre RLHF, DPO ni sobre el volumen total de tokens de entrenamiento.

## Capacidades

- Generacion de texto mediante difusion enmascarada con denoising iterativo; el numero de pasos de denoising es configurable (se evalua con 512 pasos para generacion de 512 tokens).
- Evaluacion en tareas de comprension de sentido comun: ARC-Challenge, ARC-Easy, OpenBookQA, PIQA y Winogrande.
- Razonamiento aritmetico basico en el protocolo de tinyGSM8k, con resultados bajos (ver benchmarks).
- Capacidades de codigo: el repositorio mentiona evaluacion de HumanEval, aunque no hay resultados publicados de esa tarea en la model card.
- No se documenta soporte de tool calling, function calling, uso de agentes ni modo "thinking" con etiquetas think.
- No se documenta soporte de vision, audio ni multimodalidad.
- Idiomas soportados: no disponibles. El entrenamiento citado (WikiText-2 y C4) es predominantemente en ingles.

## Casos de uso

- Investigacion sobre pruning y recuperacion con LoRA: el modelo permite reproducir el flujo LLM Surgeon + LoRA secuencial sobre un modelo de difusion de texto en lugar de un autoregresivo, comparando la perdida de calidad con y sin el adaptador fusionado.
- Estudio de modelos de difusion para generacion de texto: sirve para analizar el impacto de la compresion en tareas de comprension de sentido comun (ARC, PIQA, OpenBookQA) y en perplejidad de lenguaje (C4, WikiText-2) en una familia de difusion enmascarada.
- Comparacion de paradigmas autoregresivo vs. difusion: con la configuracion de decodificacion documentada (512 pasos, bloque unico en LLaDA), permite benchmarks reproducibles frente a modelos como LLaDA o Dream sin podar.
- Base para fine-tuning experimental: el manifiesto y los adaptadores intermedios permiten continuar el entrenamiento desde distintos puntos del pipeline de WikiText-2 y C4.
- Estudio de tecnicas de enmascarado de LoRA: la garantia de que las filas y columnas podadas quedan exactamente a cero ofrece un caso concreto para validar implementaciones de LoRA compatible con pruning.
- Evaluacion diferencial de poda: comparando este checkpoint con el Dream-v0-Base-7B original se puede medir la degradacion atribuible al pruning frente a la recuperacion del adaptador en cada benchmark.

## Benchmarks y rendimiento

Resultados publicados en la model card para el checkpoint podado (revision de pesos `8c6530c983c2`), en BF16, semilla 42, MC=128, batch 32:

| Benchmark | Metrica | Valor |
|---|---|---:|
| ppl C4 | perplexity | 25.632273 |
| ppl WikiText-2 | perplexity | 15.226884 |
| ARC-Challenge | acc / acc_norm | 0.430034 / 0.476109 |
| ARC-Easy | acc / acc_norm | 0.706650 / 0.718434 |
| BoolQ | acc | 0.379205 |
| OpenBookQA | acc / acc_norm | 0.282000 / 0.354000 |
| PIQA | acc / acc_norm | 0.674102 / 0.673558 |
| tinyGSM8k | exact_match strict / flexible | 0.109810 / 0.118107 |
| Winogrande | acc | 0.602210 |

Los resultados de HumanEval y otros benchmarks no estan publicados en la informacion disponible. La model card aclara que un benchmark ausente esta pendiente, no es una puntuacion cero. No se publica una tabla comparativa frente al modelo sin podar ni frente a otros modelos.

## Requisitos de hardware

- Tamaño nominal de 7B parametros (segun el nombre del modelo); el tamaño exacto tras el pruning no esta verificado y no se debe inferir del recuento de parametros de Hugging Face ni del tamaño del repo (15,4 GB).
- Los pesos se publican en safetensors y la evaluacion del autor se hace en BF16, lo que implica dos bytes por parametro: aproximadamente 14 GB de VRAM para weight-only en BF16 mas memoria para activaciones y KV cache (no cuantificado en la informacion disponible).
- No se publican cifras especificas de VRAM, GPU recomendadas, latencia ni throughput.
- Con cuantizacion no documentada en el repositorio (no se distribuyen GGUF ni versiones cuantizadas), no se puede confirmar el encaje en GPU de consumo; en principio, un 7B en BF16 no cabe en una RTX 4090 de 24 GB junto con activaciones amplias, pero el dato no esta publicado.
- Carga: `transformers.AutoModel.from_pretrained(repo_id, trust_remote_code=True)` con el codigo personalizado incluido en el repo. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- El protocolo de evaluacion con 512 pasos de denoising para 512 tokens implica una carga computacional alta por muestra, sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vanshnawander/Dream-v0-Base-7B-LLMSurgeon-30-LoRA (este) | 7B nominales, podado | no disponible | Ver tabla de benchmarks | no disponible | Hugging Face |
| vanshnawander/Dream-v0-Base-7B-LLMSurgeon-30 | 7B nominales, podado | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face (modelo base) |
| Dream-v0-Base-7B (familia base) | ~7B | no disponible | no disponible en la informacion proporcionada | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de comparativas publicadas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si el uso comercial esta permitido; no debe desplegarse en produccion sin verificarlo con el autor y con la licencia del modelo Dream original.
- El checkpoint es un modelo podado y luego recuperado con LoRA sobre un recorte de datos (WikiText-2 y C4); los benchmarks muestran calidad baja en razonamiento, con BoolQ en 0.3792, OpenBookQA en 0.2820 de accuracy y tinyGSM8k en 0.1098 de exact match estricto.
- No hay resultados publicados de HumanEval ni de muchos otros benchmarks; los ausentes estan pendientes, no son cero.
- La model card no documenta idiomas soportados ni sesgos conocidos; el entrenamiento citado es en ingles y los datos no cubren idiomas distintos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; hay que auditar el repositorio antes de cargarlo.
- No se documenta el contexto maximo, el soporte de tool calling, agentes ni cuantizacion; las estimaciones de VRAM deben hacerse con cautela por el tamaño no verificado tras el pruning.
- Es un experimento de investigacion con 119 descargas y 0 likes; no hay evidencia de uso en produccion ni de soporte mantenido.
- La generacion basada en difusion con centenares de pasos de denoising tiene un coste de inferencia significativo y puede ser lenta en despliegues interactivos, aunque no se publican cifras de latencia.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Base-7B-LLMSurgeon-30-LoRA
- Modelo base: https://huggingface.co/vanshnawander/Dream-v0-Base-7B-LLMSurgeon-30
- Evaluacion publicada: archivos JSON en `eval/8c6530c983c247c06b6effb0af94cb4757f6a990/fcd7a3a2c0cc/` dentro del repositorio (ppl_c4.json, ppl_wikitext2.json, task_arc_challenge.json, task_arc_easy.json, task_boolq.json, task_openbookqa.json, task_piqa.json, task_tinyGSM8k.json, task_winogrande.json)
- Adaptadores intermedios y finales: directorio `adapters/` del repositorio
- Manifiesto de entrenamiento: `finetune_manifest.json` en el repositorio
- Papers, blogs, repositorios de codigo y demos adicionales: no disponibles en la informacion proporcionada
