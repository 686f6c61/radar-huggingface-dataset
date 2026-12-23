# vanshnawander/Dream-v0-Instruct-7B-SliceGPT-30-LoRA

## Resumen

Dream-v0-Instruct-7B-SliceGPT-30-LoRA es un checkpoint derivado de Dream-v0-Instruct-7B, un modelo de difusion para generacion de texto de aproximadamente 7.000 millones de parametros. Lo publica el usuario vanshnawander y aplica una cadena de poda estructurada con SliceGPT (reduccion del 30 % de los canales) seguida de un ajuste fino secuencial mediante LoRA sobre los splits de WikiText-2, C4 y Alpaca. El resultado es un modelo mas pequeno en computo que el original, con el adaptador final fusionado en la arquitectura SliceGPT guardada.

El interes practico esta en que permite evaluar el impacto real de la poda SliceGPT sobre un modelo de difusion de texto: el repositorio incluye manifiestos de entrenamiento (`finetune_manifest.json`), adaptadores intermedios y finales en `adapters/`, un script de carga (`load_checkpoint.py`) y resultados completos de evaluacion por benchmark con JSON sin procesar y revisiones de pesos fijadas por hash.

Se trata de un artefacto de investigacion con 37 descargas y sin likes en el momento de la consulta, orientado a experimentacion con tecnicas de compresion y a la replicacion de evaluaciones, no a un despliegue de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para texto (capa de ruido y paso de denoising), podada con SliceGPT al 30 % y ajustada con LoRA |
| Parametros totales | No disponible de forma explicita; el modelo base es de ~7B y el checkpoint esta podado al 30 % |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en BF16) |
| Idiomas soportados | No disponibles (el ajuste LoRA usa WikiText-2, C4 y Alpaca, predominantemente en ingles) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (con `custom_code`; tamano del repo 11,9 GB) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Dream, un paradigma de generacion de texto por difusion: en lugar de predecir el siguiente token de forma autorregresiva, el modelo parte de una secuencia enmascarada o ruidosa y aplica un proceso iterativo de denoising. La evaluacion registrada en la model card confirma este funcionamiento: HumanEval y tinyGSM8k se generan con 512 pasos de denoising para 512 tokens, frente al enfoque de bloque unico de 512 tokens que usa LLaDA.

Sobre ese modelo se aplica SliceGPT, una tecnica de poda estructurada que reduce la dimension de los canales internos eliminando filas y columnas de las matrices de pesos tras una transformacion ortogonal, en este caso con una reduccion del 30 %. Despues se ejecuta un ajuste fino secuencial con LoRA sobre tres splits en orden: WikiText-2, C4 y Alpaca. El adaptador final se fusiona en la arquitectura SliceGPT guardada, mientras que los adaptadores intermedios y finales permanecen en `adapters/`. Las configuraciones y revisiones de codigo fuente quedan registradas en `finetune_manifest.json`, y segun el autor la verificacion de recarga y forward pass fue superada.

## Capacidades

- Generacion de texto no autorregresiva mediante difusion iterativa (denoising).
- Razonamiento y conocimiento general evaluados en tareas de opcion multiple (ARC, OpenBookQA, PIQA, BoolQ, WinoGrande).
- Generacion de codigo evaluada en HumanEval con 512 pasos de denoising.
- Aritmetica basica y problemas de matematicas evaluados en tinyGSM8k con 5 ejemplos en contexto.
- Ajuste de instrucciones (Alpaca) mediante LoRA, orientado a seguir instrucciones en ingles.
- Soporte de `custom_code`: la carga requiere el codigo personalizado incluido en el repositorio.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de pensamiento.

## Casos de uso

- Investigacion en compresion de modelos: reproducir la poda SliceGPT al 30 % sobre Dream-v0-Instruct-7B y comparar la perplexidad en C4 (31,95) y WikiText-2 (19,02) frente al modelo sin podar.
- Evaluacion de difusion de texto: usar el runner portable de evaluacion de difusion estructurada para medir el efecto de los pasos de denoising (512 pasos en HumanEval y tinyGSM8k) sobre la calidad de generacion.
- Estudio de ajuste secuencial con LoRA: analizar los adaptadores intermedios en `adapters/` para medir como cambia el modelo tras cada split (WikiText-2, C4, Alpaca).
- Reproducibilidad de benchmarks: los JSON sin procesar y las revisiones de pesos fijadas por hash permiten auditar resultados de ARC, BoolQ, PIQA, WinoGrande y tinyGSM8k en entornos de investigacion.
- Prototipado de generacion de codigo en entornos academicos: HumanEval con 512 tokens y 512 pasos de denoising sirve para estudiar el coste computacional de la difusion frente a modelos autorregresivos.
- Experimentos de destilacion o recuperacion tras poda: el checkpoint podado y ajustado puede usarse como punto de partida para estudiar tecnicas de recuperacion de capacidad en modelos de difusion.
- Docencia sobre arquitecturas de difusion: el repositorio incluye `load_checkpoint.py` y manifiestos que facilitan explicar el flujo completo de poda, ajuste y evaluacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (BF16, semilla 42, MC=128, batch 32, zero-shot salvo GSM8K/tinyGSM8k con 5-shot):

| Benchmark | Metrica | Valor |
|---|---|---|
| ppl:c4 | perplexity | 31,951120 |
| ppl:wikitext2 | perplexity | 19,021923 |
| arc_challenge | acc | 0,438567 |
| arc_challenge | acc_norm | 0,476962 |
| arc_easy | acc | 0,726431 |
| arc_easy | acc_norm | 0,718013 |
| boolq | acc | 0,770642 |
| openbookqa | acc | 0,336000 |
| openbookqa | acc_norm | 0,404000 |
| piqa | acc | 0,688248 |
| piqa | acc_norm | 0,687160 |
| tinyGSM8k | exact_match (strict) | 0,126798 |
| tinyGSM8k | exact_match (flexible) | 0,149044 |
| winogrande | acc | 0,623520 |

No se han publicado resultados de HumanEval en la informacion disponible, aunque la configuracion de generacion (512 tokens, 512 pasos de denoising) esta documentada. Los benchmarks ausentes estan pendientes, no son cero.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo pesa 11,9 GB, lo que sugiere pesos en BF16 de un modelo de ~7B podado al 30 %; en BF16 se necesitarian aproximadamente 14-16 GB de VRAM para inferencia, y en cuantizacion de 8 bits o 4 bits se reduciria a unos 7-9 GB y 4-6 GB respectivamente (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles en la documentacion. Por tamano, cabria en GPUs de 24 GB como RTX 4090 o A10G en BF16, y en GPUs de 40-80 GB (A100, H100) con margen amplio.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en BF16 y en GPUs de 8-12 GB con cuantizacion, aunque no hay confirmacion.
- Opciones de despliegue: carga mediante `snapshot_download` y el `load_checkpoint.py` incluido, o el runner portable de evaluacion de difusion estructurada. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; el requisito de `custom_code` complica el uso con motores estandar.
- Latencia y throughput: no disponibles. La generacion por difusion con 512 pasos de denoising para 512 tokens implica un coste computacional elevado frente a decodificacion autorregresiva.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros modelos podados ni con el Dream-v0-Instruct-7B original sin podar.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial; hay que consultar la licencia del modelo base Dream-v0-Instruct-7B antes de cualquier despliegue.
- Modelo de investigacion con 37 descargas y sin likes: no hay evidencia de validacion comunitaria ni de uso en produccion.
- La poda SliceGPT al 30 % degrada la calidad respecto al modelo original; la perplexidad en C4 (31,95) y el rendimiento en tinyGSM8k (0,127 strict-match) indican capacidad limitada en tareas de razonamiento matematico.
- El ajuste LoRA se realizo sobre WikiText-2, C4 y Alpaca, predominantemente en ingles; no hay datos sobre rendimiento multilingue.
- Requiere `custom_code` para cargar el modelo, lo que reduce la compatibilidad con herramientas estandar y aumenta el riesgo de problemas de seguridad al ejecutar codigo del repositorio.
- La generacion por difusion con 512 pasos de denoising es lenta; no es adecuada para aplicaciones con requisitos de baja latencia.
- Riesgo de alucinacion inherente a modelos de lenguaje de 7B; no hay evaluaciones de fidelidad factual en la informacion disponible.
- Los benchmarks ausentes estan pendientes, no son cero; no deben interpretarse como resultados negativos.
- El checkpoint esta fijado a revisiones de pesos por hash; actualizar la model card no cambia los pesos evaluados, pero cualquier modificacion local invalida la comparabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SliceGPT-30-LoRA
- Modelo base (podado): https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SliceGPT-30
- Resultados de evaluacion (JSON sin procesar): rutas relativas dentro del repositorio, por ejemplo `eval/1d229a81f6a6f938067900f537663c764e1ab9e3/fcd7a3a2c0cc/ppl_c4.json`
- Script de carga: `load_checkpoint.py` (incluido en el repositorio)
- Manifiesto de ajuste: `finetune_manifest.json` (incluido en el repositorio)
- Adaptadores intermedios y finales: directorio `adapters/` del repositorio
