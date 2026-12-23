# VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ2.5e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ2.5e-mtp es una cuantizacion en formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por VeryBoringDataCo. Se trata de una variante de pesos mixtos a nivel oQ2.5 en modo enhanced (con matriz de importancia) generada con el cuantizador oMLX v0.8.6rc2, que conserva la cabeza de prediccion multi-token (MTP) y el tower de vision del modelo base.

El checkpoint ocupa 42,4 GB en disco (39,423 GiB de almacenamiento real) y tiene un promedio efectivo de 3,381 bits por peso sobre 100,162B de pesos logicos: 95,192B corresponden al modelo de lenguaje, 1,670B al modulo de vision y 3,300B a la cabeza MTP. Es un modelo multimodal image-text-to-text orientado a Apple silicon, con soporte para 49 idiomas, incluidos el castellano, el catalan y el euskera.

Su relevancia radica en que permite ejecutar un modelo de ~95B de parametros totales con ~7B activos (segun la nomenclatura A7B del nombre) en equipos Apple con memoria unificada, manteniendo la cabeza MTP para decodificacion especulativa y una evaluacion publicada en LiveCodeBench v6 del 72,6% (mediana de tres ejecuciones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con mezcla de expertos (MoE) segun la nomenclatura A7B; detalles internos no disponibles |
| Parametros totales | 100,162B logicos en el checkpoint cuantizado (95,192B LM + 1,670B vision + 3,300B MTP); el recuento del modelo base no esta verificado |
| Parametros activos | No disponible (la nomenclatura A7B sugiere ~7B, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ2.5e (niveles oQ2e, oQ2.5e, oQ2.7e, oQ3e, oQ3.5e y oQ4e disponibles); mezcla de affine 2-bit, affine 3-bit, MXFP4, affine 8-bit y BF16 con grupo 64 (MXFP4 grupo 32) |
| Idiomas soportados | 49: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | MLX safetensors (Apple silicon) |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, del que esta ficha solo documenta la cuantizacion. La arquitectura es un transformer multimodal de tipo image-text-to-text con mezcla de expertos: el checkpoint almacena 95,192B de pesos en el modelo de lenguaje, 1,670B en el tower de vision y 3,300B en una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa. Los pesos de los expertos enrutados del modelo base ya venian almacenados en formato MXFP4 de 4 bits, lo que limita los niveles de cuantizacion disponibles (oQ no ofrece niveles superiores a 4).

La cuantizacion se realizo con oMLX v0.8.6rc2 en nivel oQ2.5e (modo enhanced con matriz de importancia), grupo 64, usando el conjunto de calibracion `oqe_code_multilingual` (128 muestras de 512 tokens, semilla por defecto). La asignacion de bits por tensor queda registrada en `config.json`. La distribucion resultante es: 61,203B en affine 2-bit (2,50 bits/peso efectivos), 28,991B en affine 3-bit (3,50), 3,221B en MXFP4 (4,25), 4,997B en affine 8-bit (8,50) y 1,750B en BF16 (16,00). El proceso es determinista: reconstruir el nivel oQ2.7e con la misma configuracion y version de oMLX produjo pesos identicos bit a bit. No se indica si el modelo base recibio RLHF, DPO ni datos de entrenamiento concretos.

## Capacidades

- Generacion de texto conversacional y multimodal: el pipeline es image-text-to-text e incluye tower de vision, por lo que acepta imagenes junto con texto.
- Razonamiento con modo thinking activable (etiquetas think), usado en la evaluacion de LiveCodeBench v6.
- Generacion de codigo: evaluado en LiveCodeBench v6 con ejecucion contra tests publicos y ocultos.
- Decodificacion especulativa mediante la cabeza MTP conservada en el checkpoint.
- Multilingue: 49 idiomas declarados en la model card, con cobertura amplia de lenguas europeas, asiaticas y de la India.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local en Apple silicon: el checkpoint esta en MLX safetensors y se sirve con oMLX, por lo que encaja en flujos de trabajo sobre Mac con memoria unificada, incluido un Mac Studio M5 Ultra de 256 GB donde el modelo consume entre 45 y 60,5 GB de pico segun el nivel de cuantizacion.
- Asistente de programacion con razonamiento: en LiveCodeBench v6 obtiene 72,6% en modo thinking con 32.768 tokens de salida maxima, lo que lo hace util para generar y validar funciones completas contra tests.
- Analisis de documentos con imagenes: al ser image-text-to-text con tower de vision incluido, puede procesar capturas, diagramas o paginas escaneadas junto a instrucciones en texto.
- Atencion al cliente multilingue: cubre 49 idiomas, incluidos castellano, catalan y euskera, lo que permite atender consultas en lenguas regionales sin modelos adicionales.
- Despliegue con decodificacion especulativa: la cabeza MTP conservada acelera la generacion de secuencias largas, util en tareas de resumen o traduccion con salidas extensas.
- Evaluacion comparativa de cuantizaciones: el autor publica seis niveles oQ con la misma configuracion, lo que permite medir el compromiso entre tamano (38,7 GB en oQ2e frente a 58,5 GB en oQ4e) y calidad (69,1% frente a 73,7% en LiveCodeBench v6).
- Prototipado en entornos con memoria limitada: con 42,4 GB en disco y un pico medido de 48,0 GB en la evaluacion, es viable en estaciones con 64 GB o mas de memoria unificada.

## Benchmarks y rendimiento

LiveCodeBench v6 (175 problemas, ejecucion contra tests publicos y ocultos, harness local independiente, thinking activado, muestreo determinista, 32.768 tokens de salida maxima, 4 peticiones en paralelo, servido con oMLX). Mediana de tres ejecuciones:

| Nivel | Tamano | LiveCodeBench v6 | Cortados por limite | Minutos por ejecucion | Memoria pico | Tokens de salida |
|---|---|---|---|---|---|---|
| oQ2e-mtp | 38,7 GB | 69,1% | 46 de 175 | 184 | 45,0 GB | 2.603.539 |
| oQ2.5e-mtp (este repo) | 42,4 GB | 72,6% | 35 de 175 | 162 | 48,0 GB | 2.278.574 |
| oQ2.7e-mtp | 44,0 GB | 72,0% | 35 de 175 | 159 | 49,4 GB | 2.209.259 |
| oQ3e-mtp | 50,0 GB | 73,7% | 35 de 175 | 152 | 55,2 GB | 2.222.377 |
| oQ3.5e-mtp | 52,4 GB | 72,6% | 39 de 175 | 151 | 55,1 GB | 2.265.703 |
| oQ4e-mtp | 58,5 GB | 73,7% | 35 de 175 | 152 | 60,5 GB | 2.121.184 |

Las tres ejecuciones de este repositorio dieron 73,1%, 72,6% y 72,6%. El autor advierte que diferencias de pocos puntos entre niveles estan dentro de la variacion entre builds: reconstruir oQ2.7e con otras semillas de calibracion dio 76,0% y 73,1% frente al 72,0% publicado. Solo oQ2e-mtp es claramente inferior.

Rendimiento medido en un Mac Studio (M5 Ultra, 256 GB) con oMLX v0.8.6rc2, prompt de 8K y generacion de 1.024 tokens por peticion:

| Prompt | Peticiones en paralelo | Prefill tok/s | Salida tok/s | Tiempo total | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 4.440 | 104 | 9,9 s | 47,7 GB |
| 8K | 2 | 4.040 | 118 | 17,4 s | 48,8 GB |
| 8K | 4 | 4.035 | 171 | 23,9 s | 53,4 GB |
| 8K | 8 | 3.952 | 221 | no disponible | no disponible |

## Requisitos de hardware

- Memoria: el checkpoint ocupa 42,4 GB en disco; en pruebas reales el pico de memoria fue de 47,7 GB con una peticion y de 53,4 GB con cuatro peticiones en paralelo. En la evaluacion de LiveCodeBench el pico fue de 48,0 GB.
- GPU recomendadas: el formato es MLX safetensors para Apple silicon; el autor ha medido sobre un Mac Studio con M5 Ultra y 256 GB de memoria unificada.
- GPU consumer: no es un checkpoint GGUF ni CUDA, por lo que no se puede ejecutar directamente en GPUs NVIDIA consumer con llama.cpp o vLLM segun la informacion disponible. En Apple silicon requiere equipos con al menos ~64 GB de memoria unificada para cubrir el pico medido.
- Opciones de despliegue: oMLX v0.8.6rc2 es el runtime usado en las mediciones; no se documentan otros backends.
- Latencia y throughput: 104 tok/s de salida con una peticion a 8K de prompt, 118 tok/s con dos, 171 tok/s con cuatro y 221 tok/s con ocho; el prefill se mantiene entre 3.952 y 4.440 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LiveCodeBench v6 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ2.5e-mtp | 100,162B logicos (3,381 bits/peso) | No disponible | 72,6% | mistral-5-ecosystem-open-weight-license | MLX safetensors, 42,4 GB |
| NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp | 100,162B logicos | No disponible | 69,1% | mistral-5-ecosystem-open-weight-license | MLX safetensors, 38,7 GB |
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 100,162B logicos | No disponible | 73,7% | mistral-5-ecosystem-open-weight-license | MLX safetensors, 58,5 GB |
| NemoChonk-Nano-95B-A7B-Preview (base) | No disponible | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | Repositorio mistralai en Hugging Face |

No se dispone de datos de modelos de otros fabricantes para una comparativa cruzada.

## Limitaciones y advertencias

- La cuantizacion es agresiva: 61,1% de los pesos logicos estan en affine 2-bit y el promedio efectivo es de 3,381 bits/peso, lo que puede degradar tareas sensibles a precision numerica no cubiertas por LiveCodeBench.
- Las diferencias de pocos puntos entre niveles oQ no son concluyentes: el propio autor documenta variacion de hasta 4 puntos al cambiar la semilla de calibracion.
- El checkpoint solo es utilizable en Apple silicon con MLX; no hay versiones GGUF, AWQ ni GPTQ publicadas en la informacion disponible.
- El recuento de parametros del modelo base no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la model card.
- La licencia es la Mistral 5 Ecosystem Open-Weight License, no una licencia open source estandar; las condiciones de uso comercial deben revisarse en LICENSE.md.
- Longitud de contexto no disponible, lo que impide garantizar plazos de atencion en tareas de contexto largo.
- El modelo base es un preview, por lo que su comportamiento puede cambiar en versiones posteriores.
- En la evaluacion se cortaron 35 de 175 respuestas por alcanzar el limite de 32.768 tokens de salida; en produccion conviene prever ese caso como fallo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ2.5e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizador oMLX: https://github.com/jundot/omlx
- Licencia (LICENSE.md): https://huggingface.co/VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ2.5e-mtp/blob/main/LICENSE.md
- Otros niveles de cuantizacion enlazados en la model card: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp, https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp, https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp, https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp, https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
