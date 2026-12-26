# VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp es una cuantizacion MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por VeryBoringDataCo el 21 de diciembre de 2026. Se trata de una version de pesos cuantizados en formato oQ3.5e (nivel 3.5 en modo enhanced, con matriz de importancia) generada con oMLX v0.8.6rc2, manteniendo la cabeza de prediccion multi-token (MTP) y la torre de vision del modelo original.

El modelo base es una arquitectura mistral_large5 de tipo mezcla de expertos (MoE) con 95,192B parametros en el modelo de lenguaje, 1,670B en vision y 3,300B en la cabeza MTP, sumando 100,162B logicos. La cuantizacion reduce el checkpoint a 52,359 GB (48,763 GiB) en disco con una media efectiva de 4,182 bits/peso. El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas multimodales de imagen y texto.

Su relevancia ahora reside en que permite ejecutar un modelo MoE de casi 100B parametros logicos en hardware Apple Silicon con un tamano de checkpoint de 52,4 GB, conservando la cabeza MTP para decodificacion especulativa y una evaluacion publicada en LiveCodeBench v6 con un 72,6% de acierto. El repo tiene 117 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mistral_large5) con torre de vision y cabeza MTP |
| Parametros totales | 100,162B logicos (95,192B LM + 1,670B vision + 3,300B MTP) |
| Parametros activos | No disponible (el ID sugiere A7B, pero no se confirma en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ3.5e (3-bit afino grupo 64, 4-bit, MXFP4 grupo 32, 6-bit, 8-bit, BF16); media efectiva 4,182 bits/peso |
| Idiomas soportados | 48 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | MLX safetensors (para Apple silicon) |
| Tamano en disco | 52,4 GB (48.763 GiB) |
| Libreria | mlx (oMLX / omlx) |
| Fecha de creacion | 2026-12-21 |

## Arquitectura y entrenamiento

La ficha del cuantizador indica que el modelo base es mistral_large5, una arquitectura MoE con pesos de expertos enrutados almacenados en formato MXFP4 (4 bits) en la version original. La cuantizacion oQ3.5e aplica un esquema de precision mixta guiado por matriz de importancia: los tensores se reparten entre formatos de 3, 4, 6 y 8 bits, BF16 y MXFP4. La distribucion concreta es 47,708B pesos en 3-bit afino (19,439 GiB), 48,318B en MXFP4 grupo 32 (23,906 GiB), 1,549B en 8-bit, 805M en 6-bit, 1,750B en BF16 y 31M en 4-bit afino.

La calibracion se realiza con el conjunto oqe_code_multilingual de oMLX (128 muestras de 512 tokens). La cuantizacion es determinista: reconstruir el nivel oQ2.7e-mtp con los mismos ajustes en la misma version de oMLX produjo pesos identicos bit a bit. No se realizo fine-tuning ni otros cambios sobre los pesos del modelo base. La cabeza MTP se conserva intacta y la torre de vision esta incluida en el checkpoint.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (etiquetas think), segun los ajustes de evaluacion (thinking on, sampling deterministico, 32.768 tokens maximos de salida).
- Generacion de codigo verificable: evaluado en LiveCodeBench v6 (175 problemas, ejecucion contra tests publicos y ocultos).
- Capacidades multimodales: pipeline image-text-to-text, con torre de vision de 1,670B parametros.
- Decodificacion especulativa mediante cabeza MTP preservada (identificador -mtp).
- Soporte multilingue en 48 idiomas, incluidos es, fr, de, pt, it, en, ar, zh, ja, ko, hi, ru, entre otros.
- Conversacional multiturno (tag conversational).
- Cuantizacion compatible con Apple Silicon via MLX y servible con oMLX v0.8.6rc2.
- No se declara soporte de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Asistencia a la programacion en local en Apple Silicon: el modelo mantiene un 72,6% en LiveCodeBench v6 en el nivel oQ3.5e, por lo que puede usarse como asistente de generacion y revision de codigo en un equipo Mac Studio con 64 GB o mas de memoria unificada, sin depender de la nube.
- Evaluacion de modelos cuantizados: el repo publica resultados de LiveCodeBench v6 para seis niveles de cuantizacion (oQ2e a oQ4e) con tiempo y pico de memoria, lo que permite comparar compromisos de calidad frente a recursos para elegir el nivel adecuado en un despliegue.
- Investigacion sobre decodificacion especulativa con MTP: al conservar la cabeza MTP, el checkpoint sirve para medir ganancias de throughput frente a la generacion autoregresiva estandar en MLX.
- Aplicaciones multimodales: el pipeline image-text-to-text permite tareas de descripcion de imagenes, preguntas sobre imagenes o extraccion de informacion de documentos escaneados, con la torre de vision integrada.
- Atencion multilingue en 48 idiomas: util para pipelines que ya mezclen idiomas europeos, asiaticos y arabes, por ejemplo clasificacion o traduccion asistida de contenido.
- Servicio de inferencia local con concurrencia moderada: las mediciones en Mac Studio M5 Ultra con 2 peticiones paralelas muestran 126 tok/s de salida con prompts de 8K, suficiente para un servidor interno de un equipo pequeno.
- Seleccion de nivel de cuantizacion para portabilidad: el autor publica variantes desde 38,7 GB (oQ2e) hasta 58,5 GB (oQ4e), lo que permite ajustar el checkpoint al limite de memoria de cada estacion de trabajo.

## Benchmarks y rendimiento

| Nivel | Tamano | LiveCodeBench v6 | Cortados en limite | Pico de memoria | Tokens de salida |
|---|---|---|---|---|---|
| oQ2e-mtp | 38,7 GB | 69,1% | 46 de 175 | 45,0 GB | 2.603.539 |
| oQ2.5e-mtp | 42,4 GB | 72,6% | 35 de 175 | 48,0 GB | 2.278.574 |
| oQ2.7e-mtp | 44,0 GB | 72,0% | 35 de 175 | 49,4 GB | 2.209.259 |
| oQ3e-mtp | 50,0 GB | 73,7% | 35 de 175 | 55,2 GB | 2.222.377 |
| oQ3.5e-mtp (este repo) | 52,4 GB | 72,6% | 39 de 175 | 55,1 GB | 2.265.703 |
| oQ4e-mtp | 58,5 GB | 73,7% | 35 de 175 | 60,5 GB | 2.121.184 |

El propio autor advierte que las diferencias de pocos puntos entre niveles estan dentro de la variacion debida a las semillas de calibracion: reconstruir oQ2.7e-mtp con otras semillas dio 76,0%, 73,1%, 76,0% y 76,6%, frente al 72,0% del build con semilla por defecto. Los tres runs de este repo puntuaron 72,6%, 72,6% y 73,1%. Solo oQ2e-mtp es claramente inferior.

Velocidad y memoria en Mac Studio M5 Ultra (256 GB) con oMLX v0.8.6rc2:

| Prompt | Peticiones en paralelo | Prefill tok/s | Salida tok/s | Tiempo total | Pico de memoria |
|---|---|---|---|---|---|
| 8K | 1 | 4.494 | 114 | 9,0 s | 56,2 GB |
| 8K | 2 | 4.114 | 126 | 16,2 s | 58,5 GB |

## Requisitos de hardware

- El checkpoint ocupa 52,4 GB en disco; las mediciones de memoria reales muestran picos de 55,1 a 58,5 GB durante evaluacion y generacion de 1.024 tokens con prompts de 8K.
- Requiere Apple Silicon: el formato es MLX safetensors y se sirve con oMLX v0.8.6rc2 (no se menciona compatibilidad con GPUs NVIDIA ni con llama.cpp, vLLM u Ollama).
- Cabe en equipos Mac con memoria unificada de 64 GB o superior; la referencia del autor es un Mac Studio M5 Ultra con 256 GB.
- Con 2 peticiones en paralelo y prompts de 8K se observan 4.114 tok/s de prefill, 126 tok/s de salida y 16,2 s de tiempo total (incluye procesamiento de prompt).
- No se dispone de estimacion para GPUs de consumo tipo RTX 4090, A100 o H100: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp | 100,162B logicos | No disponible | LCB v6 72,6% | Mistral 5 Ecosystem Open-Weight | HF, MLX |
| NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp | mismos | No disponible | LCB v6 69,1% | Mistral 5 Ecosystem Open-Weight | HF, 38,7 GB |
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | mismos | No disponible | LCB v6 73,7% | Mistral 5 Ecosystem Open-Weight | HF, 58,5 GB |
| Modelo base (mistralai/NemoChonk-Nano-95B-A7B-Preview) | mismos | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight | HF |

No se dispone de informacion sobre modelos comparables de otros fabricantes con el mismo tamano o tarea; la comparativa se limita a los niveles de cuantizacion del mismo repo y al modelo base.

## Limitaciones y advertencias

- La licencia es mistral-5-ecosystem-open-weight-license, no una licencia permisiva estandar; es obligatorio revisar LICENSE.md antes de cualquier uso comercial.
- Formato exclusivo para Apple Silicon (MLX): no se indica soporte para CUDA, llama.cpp, vLLM ni Ollama.
- Los resultados de LiveCodeBench v6 proceden de una ejecucion local con arnes independiente y no de un leaderboard oficial.
- Las puntuaciones entre niveles oQ se ven afectadas por la semilla de calibracion en varios puntos, segun reconoce el propio autor; no deben interpretarse las diferencias pequenas como mejoras reales.
- El rendimiento cuantificado puede degradar tareas distintas de la evaluada (solo se publican resultados de LiveCodeBench v6; no hay MMLU, GSM8K ni HumanEval).
- El pico de memoria medido llega a 58,5 GB, por lo que un Mac de 64 GB con otros procesos abiertos puede quedar muy justo.
- No se documentan sesgos conocidos, limites de longitud de contexto ni riesgo de alucinacion especificos en la model card.
- La cuantizacion es determinista solo respecto a la version de oMLX (v0.8.6rc2); versiones distintas podrian producir pesos diferentes.
- Solo se ofrecen niveles de cuantizacion hasta 4 porque el modelo base ya almacena los expertos enrutados en MXFP4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp/blob/main/LICENSE.md
- oMLX (cuantizador y runtime): https://github.com/jundot/omlx
- Niveles alternativos: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp , https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.5e-mtp , https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp , https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp , https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
