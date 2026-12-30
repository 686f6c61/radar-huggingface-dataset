# phlasma/Moth-Qwen3-8B-drive

## Resumen

Moth-Qwen3-8B-drive es un adaptador LoRA publicado por phlasma (Alican Rowe LLC) sobre el modelo base Qwen/Qwen3-8B (Apache-2.0), entrenado especificamente para tareas de dimensionado de transmisiones por correa («drive sizing») dentro de la familia de modelos MOTHRON. El adaptador no modifica los pesos del modelo base: se carga con PEFT sobre Qwen3-8B y anade capacidad en un dominio tecnico muy acotado (ingenieria mecanica).

Su relevancia radica en la metodologia de evaluacion: todas las respuestas de entrenamiento y todas las puntuaciones se validan con un verificador deterministico de simulacion (`phlasma.assure.verify`), sin que ningun modelo de lenguaje actue como juez. El adaptador mejora el pass@1 en tareas de dimensionado retenidas de 45,0 % a 57,0 % frente al modelo base, con una ganancia pareada de 12,0 puntos (IC 95 % de +2,2 a +21,5).

El repo ocupa 0,2 GB, corresponde a una libreria PEFT y se publica bajo licencia Apache-2.0. Los resultados son exclusivamente de simulacion: ninguna pieza disenada por el modelo ha sido fabricada ni medida fisicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA (r=16, alpha=32, dropout 0,05 en proyecciones q, k, v, o, gate, up y down) |
| Parametros totales | No disponible (adaptador LoRA sobre un base de 8B; el repo pesa 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA montado sobre Qwen/Qwen3-8B con pesos sin modificar (no abliterado). El adaptador se aplica sobre las proyecciones q, k, v, o, gate, up y down con rango 16, alpha 32 y dropout 0,05. El entrenamiento se realizo durante 3 epocas y 270 pasos sobre una NVIDIA DGX Spark (GB10).

Los datos de entrenamiento son 720 ejemplos: 600 soluciones generadas por el solver propio de PHLASMA y 120 respuestas del propio modelo base que superaron el verificador, seleccionadas por rejection sampling a partir de 4.211 muestras sobre 600 tareas de entrenamiento (familias A y B). Toda la validacion se hizo con el verificador deterministico `phlasma.assure.verify` (phlasma-studio 08998f2), sin intervencion de un LLM juez.

## Capacidades

- Generacion de texto y razonamiento tecnico especializado en dimensionado de transmisiones por correa (drive sizing).
- Resolucion de tareas de ingenieria mecanica de las familias A, B y C definidas por PHLASMA.
- Mantiene las capacidades generales de Qwen3-8B fuera del dominio de entrenamiento (el autor indica que fuera de este dominio se comporta como el base).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Diseno preliminar de transmisiones por correa: el modelo genera propuestas de dimensionado (angulos, inercia, tiempo, friccion) que despues se filtran con el verificador deterministico de PHLASMA antes de pasar a un ingeniero.
- Generacion asistida de candidatos en un pipeline de optimizacion: se piden 4 muestras a temperatura 0,7 y se seleccionan las que pasan la simulacion, aprovechando que pass@4 alcanza el 81,0 %.
- Prototipado rapido de variantes de diseno: para una misma tarea se generan multiples soluciones y se comparan con la simulacion para explorar el espacio de diseno.
- Integracion como componente de un sistema mayor de ingenieria asistida: al cargarse como adaptador PEFT sobre Qwen3-8B, se puede desplegar junto al modelo base y conmutar adaptadores segun la tarea.
- Generacion de datos sinteticos etiquetados: las respuestas aceptadas por el verificador pueden usarse como ejemplos de entrenamiento para otros modelos o para ampliar el dataset del dominio.
- Evaluacion comparativa de modelos en dominios fisicos: sirve como referencia para medir cuanto mejora el ajuste fino de bajo coste (LoRA, 720 ejemplos) frente a un base generalista en tareas con verificador deterministico.
- Formacion y documentacion tecnica: el modelo puede explicar el proceso de dimensionado de transmisiones, aunque sus respuestas deben validarse con la simulacion.

## Benchmarks y rendimiento

Resultados en 100 tareas retenidas de dimensionado de transmisiones (familia C), 4 muestras por tarea a temperatura 0,7, evaluadas con la simulacion de PHLASMA:

| Modelo | pass@1 | IC 95 % | pass@4 | IC 95 % |
|---|---|---|---|---|
| Moth-Qwen3-8B-drive | 57,0 % | 47,2–66,3 | 81,0 % | 72,2–87,5 |
| Qwen3-8B (base) | 45,0 % | 35,6–54,8 | 48,0 % | 38,5–57,7 |

Resultados en el conjunto retenido anterior de 30 tareas y benchmarks publicados (lm-evaluation-harness 0.4.13, decodificacion greedy, 100 items por tarea, DGX Spark, 24 de diciembre de 2026):

| Modelo | Retenido pass@1 | pass@4 | GSM8K | IFEval | MMLU-Pro | MMLU-Pro ing. | MMLU-Pro fis. |
|---|---|---|---|---|---|---|---|
| Moth-Qwen3-8B-drive | 14/30 (47 %) | 18/30 | 85,0 | 83,0 | 61,4 | 53,0 | 72,0 |
| Qwen3-8B (base) | 9/30 (30 %) | 10/30 | 86,0 | 81,0 | 61,9 | 51,0 | 74,0 |

En el conjunto de 30 tareas los intervalos de confianza se solapan, motivo por el que se anadio el conjunto de 100 tareas. Los benchmarks publicados varian 2 puntos o menos en ambos sentidos, dentro del ruido con 100 items. GPQA no se ha ejecutado porque el dataset esta restringido. Los tokens por segundo no se han medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el base Qwen3-8B y el adaptador de 0,2 GB requieren, en terminos generales, alrededor de 16 GB en fp16/bf16, aunque el autor no publica cifras.
- GPU recomendadas: el autor solo menciona NVIDIA DGX Spark (GB10) para el entrenamiento y la evaluacion; no se indican recomendaciones de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante PEFT y Transformers (ejemplo publicado en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominio | Licencia | Formato |
|---|---|---|---|---|---|
| Moth-Qwen3-8B-drive | Base 8B + LoRA r=16 | No disponible | pass@1 57,0 % (100 tareas) | Apache-2.0 | safetensors (PEFT) |
| Qwen3-8B (base) | 8B | No disponible | pass@1 45,0 % (100 tareas) | Apache-2.0 | safetensors |
| Otros adaptadores LoRA especializados en ingenieria | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa disponible en la informacion proporcionada es frente a su modelo base Qwen3-8B, con una ganancia de 12,0 puntos en pass@1 (IC 95 % de +2,2 a +21,5) y una diferencia estadisticamente significativa en pass@4 (McNemar exacto p < 0,001).

## Limitaciones y advertencias

- Dominio muy estrecho: entrenado solo en dimensionado de transmisiones; fuera de ese ambito se comporta como Qwen3-8B.
- Las tareas retenidas pertenecen a una unica familia (drive sizing); el autor aconseja leer los intervalos de confianza y no las tasas absolutas.
- Evaluacion exclusivamente por simulacion: ninguna pieza disenada se ha fabricado ni medido fisicamente, y los jueces de simulacion no estan calibrados frente a piezas construidas.
- GPQA no se ha ejecutado por acceso restringido al dataset.
- La velocidad de inferencia (tokens por segundo) no se ha medido.
- El conjunto retenido inicial de 30 tareas presenta intervalos de confianza solapados con el base.
- Sesgos conocidos y riesgo de alucinacion: no disponible en la informacion proporcionada, aunque al tratarse de un modelo de dominio tecnico las respuestas deben validarse siempre con el verificador.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen3-8B.
- El autor advierte de que los datos de la model card no deben usarse fuera de su contexto de evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phlasma/Moth-Qwen3-8B-drive
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- PHLASMA: https://phlasma.com
- MOTHRON: https://mothron.com
