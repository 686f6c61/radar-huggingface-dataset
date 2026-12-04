# Pentium95/Inkling-2-Mini-Unbound-W4A16-g128-gptq

## Resumen

Inkling-2-Mini-Unbound-W4A16-g128-gptq es una cuantizacion INT4 GPTQ del modelo nokeepai/Inkling-2-Mini-Unbound (etiqueta v3.1), publicado por el usuario Pentium95. Se trata de una requantizacion de un derivado multimodal de Inkling 2 Mini (Thinking Machines Lab), al que se le han eliminado los rechazos y se ha entrenado para responder de forma completa, con un complemento de nokeep contra el sobre-razonamiento y los bucles. El checkpoint pesa 17 GB en disco frente a los aproximadamente 20 GB del origen y esta pensado para caber en una unica GPU Ampere de 24 GB (RTX 3090 o 3090 Ti).

El modelo conserva la arquitectura del original: un transformer con mezcla de expertos (MoE), torre de vision, un drafter DSpark para decodificacion especulativa y controladores de bucle, con 26.770.847.232 parametros totales segun los safetensors. La intervencion del autor se limita a los expertos enrutados: las capas 0-19 pasan de NVFP4 a INT4 GPTQ (grupo 128, asimetrico, empaquetado AWQ para Marlin) y las capas 20-23 pasan de MXFP8 al mismo INT4 GPTQ; atencion, LM head y embeddings se mantienen en bf16.

Su relevancia es practica: permite servir un modelo multimodal con tool calling y razonamiento en hardware de consumo de gama alta, algo que el checkpoint original en NVFP4/MXFP8 no permite en Ampere. Requiere el parche de HyperInkling para cargarse, ya que vLLM estandar no reconoce el formato de expertos. Es un proyecto personal sin promesa de soporte y el propio autor advierte que el modelo sigue instrucciones daninas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), torre de vision, drafter DSpark |
| Parametros totales | 26.770.847.232 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 GPTQ grupo 128 asimetrico (expertos enrutados); bf16 en atencion, LM head y embeddings (INT8 g128 en carga via HyperInkling); FP8 KV opcional |
| Idiomas soportados | no disponible (la calibracion incluye italiano e ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (GPTQ, empaquetado AWQ para Marlin) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos que incorpora una torre de vision para entrada image-text-to-text, un drafter DSpark para decodificacion especulativa y controladores de bucle que mitigan el sobre-razonamiento. Sobre esa base, nokeep elimino los rechazos y entreno al modelo para responder de forma completa, anadiendo una capa contra el sobre-razonamiento y los bucles. El checkpoint aqui descrito no reentrena el modelo: solo recuantiza los expertos enrutados.

La cuantizacion se realizo con GPTQ sobre los pesos ya dequantizados de NVFP4/MXFP8, de modo que la referencia es el propio modelo fuente. La calibracion uso 302.000 tokens en dos rondas a partir de datasets publicos (NousResearch/hermes-function-calling-v1, pixparse/docvqa-single-page-questions, ise-uiuc/Magicoder-Evol-Instruct-110K, wikimedia/wikipedia 20231101.it y HuggingFaceH4/ultrachat_200k), con respuestas generadas por el propio Unbound y captura de entradas y enrutamiento del MoE, aplicando GPTQ por experto mediante el flujo `prepare/` de HyperInkling.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de esfuerzo configurable (reasoning effort, incluido el nivel bajo).
- Tool calling y function calling en formato Hermes, con parser dedicado en HyperInkling.
- Comprension de imagenes y documentos (image-text-to-text), incluida extraccion de DocVQA.
- Generacion de codigo (el dataset de calibracion incluye Magicoder).
- Matematicas y resolucion de problemas (evaluado en GSM8K).
- Respuestas en formato JSON estricto bajo demanda.
- Capacidades multilingues parciales: la calibracion incluye italiano; el conjunto completo de idiomas no esta documentado.
- Decodificacion especulativa mediante el drafter DSpark.
- Modo sin rechazos (uncensored), que sigue instrucciones daninas por diseno.

## Casos de uso

- Extraccion estructurada de documentos: con prompts de unos 5.800 tokens y 1-3 paginas de DocVQA, el modelo produce JSON estricto o resumenes en italiano; en la prueba del autor completo 235 peticiones en 10 minutos con 6 en vuelo, frente a 196 del original.
- Atencion al cliente automatizada: soporta conversaciones multi-turno con tool calling para consultar sistemas internos, con un consumo de tokens por respuesta mas bajo (658 tokens en herramientas frente a 876 del original).
- Asistente de codigo en pipelines: integrable mediante API compatible con OpenAI en flujos de CI/CD para generar o revisar parches, con soporte de function calling.
- Analisis de imagenes y capturas: al ser image-text-to-text, puede procesar paginas escaneadas, graficos o capturas y devolver texto o JSON.
- Agente con razonamiento multi-paso: el modo de razonamiento configurable y el drafter permiten cadenas de pasos con latencia reducida en una sola RTX 3090.
- Prototipado e investigacion en hardware de consumo: permite experimentar con un MoE multimodal de 26.800 millones de parametros en una GPU de 24 GB sin infraestructura de datacenter.
- Procesamiento de documentacion tecnica en italiano e ingles: la calibracion con Wikipedia en italiano respalda tareas de resumen y extraccion en ese idioma.

## Benchmarks y rendimiento

Calidad frente al modelo fuente (KL con teacher forcing sobre 22 transcripciones reservadas, una peticion a la vez):

| Configuracion | KL mediana | KL media | Concordancia top-1 |
|---|---|---|---|
| Expertos INT4 GPTQ (este checkpoint) | 0,0004 | 0,155 | 92,4% |
| + atencion, head y embeddings INT8, KV FP8 | 0,0004 | 0,170 | 91,9% |

Comparativa funcional (todos cuantizados y servidos con HyperInkling, esfuerzo de razonamiento bajo, greedy, 200 elementos por prueba; ruido de aproximadamente +-1 a 3,5 puntos):

| Modelo | GSM8K | Tool calls Hermes (exacto) | DocVQA JSON estricto (ANLS) | Tokens de salida (GSM8K / tools / DocVQA) |
|---|---|---|---|---|
| Inkling 2 Mini | 98,5% | 52,5% | 94,4% | 240 / 876 / 149 |
| OpenUncensored | 98,0% | 48,0% | 94,1% | 254 / 931 / 151 |
| Unbound v3.1 (este checkpoint) | 97,0% | 55,0% | 95,9% | 191 / 658 / 122 |

## Requisitos de hardware

- VRAM estimada: 17 GB de pesos en disco; encaja en 24 GB con atencion, head y embeddings en bf16 (o INT8 g128 en carga) y margen para KV cache.
- GPU soportadas: exclusivamente RTX 3090 o RTX 3090 Ti (Ampere). El autor indica que no hay soporte para otras generaciones ni multi-GPU.
- No cabe en GPUs de consumo de 16 GB o menos; en 24 GB es el objetivo de diseno.
- Despliegue: HyperInkling (clonar el repositorio, ejecutar `scripts/wizard.py` y `docker compose up -d`), que expone un servidor compatible con OpenAI en `/v1` con modelo `inkling-2-mini`, parser de tool calls `--tool-call-parser inkling` y parser de razonamiento `--reasoning-parser inkling`. vLLM estandar no carga el formato de expertos sin el parche.
- Throughput observado: 235 peticiones de extraccion completadas en 10 minutos con 6 en vuelo (prompts de unos 5.800 tokens).
- Latencia: no disponible de forma explicita; el autor remite a la model card del checkpoint W4A16 original y al README de HyperInkling.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Tool calls | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Unbound v3.1 INT4 GPTQ (este) | 26,8 B | no disponible | 97,0% | 55,0% | Apache-2.0 | Hugging Face, requiere HyperInkling |
| Inkling 2 Mini (original) | 26,8 B | no disponible | 98,5% | 52,5% | Apache-2.0 | Hugging Face, servicio con HyperInkling |
| OpenUncensored (abliteration) | no disponible | no disponible | 98,0% | 48,0% | no disponible | Hugging Face |
| Inkling-2-Mini-W4A16-g128-gptq | 26,8 B | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face, misma receta |

## Limitaciones y advertencias

- El modelo sigue instrucciones daninas de forma deliberada; no debe desplegarse a usuarios finales sin salvaguardas propias.
- Riesgo de bucles de razonamiento: el 0,5% de las respuestas en extraccion JSON estricta a temperatura 0,2 alcanzo los 8.192 tokens (el original, 0,6%), la mayoria copiando lineas de puntos de un documento. Es obligatorio fijar `max_tokens`.
- La KL media (0,155) es superior a la de otros checkpoints (aproximadamente 0,11), lo que indica mayor desviacion en tokens donde el modelo fuente no es seguro de si mismo.
- Requiere el parche de HyperInkling; no funciona en vLLM estandar ni en otras herramientas sin adaptacion.
- Soporte limitado a una unica RTX 3090 o 3090 Ti; sin soporte multi-GPU ni de otras generaciones.
- Proyecto personal sin promesa de soporte ni mantenimiento.
- Idiomas soportados no documentados; la calibracion solo cubre italiano e ingles ademas de datos en ingles.
- Longitud de contexto no disponible en la informacion proporcionada.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Pentium95/Inkling-2-Mini-Unbound-W4A16-g128-gptq
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint hermano W4A16: https://huggingface.co/Pentium95/Inkling-2-Mini-W4A16-g128-gptq
- Repositorio HyperInkling: https://github.com/Pento95/HyperInkling
- Proyecto HyperQwen: https://github.com/syv-ai/HyperQwen
- nokeep: https://nokeep.ai
- PR de vLLM #69028: https://github.com/vllm-project/vllm/pull/69028
- PR de vLLM #69165: https://github.com/vllm-project/vllm/pull/69165
- PR de vLLM #70581: https://github.com/vllm-project/vllm/pull/70581
