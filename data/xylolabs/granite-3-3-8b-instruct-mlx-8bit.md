# Xylolabs/granite-3.3-8b-instruct-MLX-8bit

## Resumen

Xylolabs/granite-3.3-8b-instruct-MLX-8bit es una cuantizacion de 8 bits del modelo ibm-granite/granite-3.3-8b-instruct, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El modelo base es un transformer decoder-only de IBM Research con aproximadamente 8.170 millones de parametros, disenado para generacion de texto conversacional y tareas de instrucciones. Esta version concreta no introduce cambios arquitectonicos: su proposito es reducir el peso del modelo a 8,68 GB manteniendo una fidelidad alta respecto a la referencia BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8B en equipos Apple con memoria unificada de 16 GB o superior, algo inviable con los pesos originales en BF16. La cuantizacion emplea una escala afin de 8 bits con grupo de 64 y mantiene normas, escalas y sesgos en BF16, lo que se traduce en una divergencia KL media de 0,034347 en WikiText-2 y una coincidencia top-1 del 96,23 % frente a la referencia.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta pensado para desarrolladores que trabajan en entornos macOS y necesitan inferencia local sin GPU dedicada. La informacion disponible no incluye datos sobre el entrenamiento original de Granite 3.3, por lo que los detalles de composicion del dataset y del proceso de alineacion se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Granite 3.3) |
| Parametros totales | 8.170.864.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens segun la model card (8K en equipos de 16 GB) |
| Tipos de cuantizacion | 8 bits afin, grupo de 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

Esta publicacion es una cuantizacion, no un modelo entrenado desde cero. El modelo base, Granite 3.3 de IBM, es un transformer decoder-only de 8B parametros. La model card no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO), por lo que esos datos se consideran no disponibles en esta ficha.

La innovacion tecnica de esta version es el proceso de cuantizacion: se aplica una cuantizacion afin de 8 bits con tamano de grupo 64, manteniendo las normas, escalas y sesgos en BF16 para preservar la precision. Xylolabs evalua la fidelidad mediante divergencia KL media y coincidencia top-1 contra la referencia BF16 sobre WikiText-2 y prosa reservada. Los resultados son 0,034347 de KL y 96,23 % de top-1 en WikiText-2, y 0,001271 de KL y 98,14 % de top-1 en el conjunto reservado. La model card menciona ademas una variante de 4 bits calibrada con OBS (Hessian), con 5,99 GB y peor fidelidad (0,1232529 de KL y 88,51 % de top-1 en WikiText-2).

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base instruct.
- Razonamiento y respuesta a instrucciones en formato chat.
- Generacion de codigo y matematicas, segun las capacidades del modelo base (no verificadas en la informacion disponible).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidad especial de modo thinking: no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede gestionar conversaciones multi-turno en un MacBook con 16 GB de memoria unificada, usando hasta 8K de contexto, sin depender de servicios en la nube.
- Prototipado de aplicaciones de IA en Apple Silicon: permite validar prompts y flujos de generacion en local antes de desplegar en infraestructura mayor, gracias a la integracion con mlx_lm.
- Generacion de codigo en entornos de desarrollo macOS: un modelo de 8B instruct puede asistir en autocompletado y explicacion de fragmentos, con la ventaja de no enviar codigo a terceros.
- Procesamiento de documentos con contexto medio: con 32K tokens en equipos de 24 GB o mas, se pueden resumir o extraer informacion de articulos y contratos de extension moderada.
- Educacion y tutoria offline: al ejecutarse sin conexion, es adecuado para entornos con requisitos de privacidad o conectividad limitada.
- Evaluacion comparativa de cuantizaciones: sirve como referencia de 8 bits para medir el impacto de la cuantizacion frente a la variante de 4 bits del mismo autor en tareas de investigacion.
- Chatbot embebido en herramientas de escritorio: la licencia Apache 2.0 permite integrarlo en aplicaciones comerciales para macOS sin coste de licencia.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se presentan a continuacion los datos disponibles:

| Metrica | MLX 8-bit | MLX 4-bit (OBS) |
|---|---|---|
| Tamano | 8,68 GB | 5,99 GB |
| KL WikiText-2 | 0,034347 | 0,1232529 |
| Top-1 WikiText-2 | 96,23 % | 88,51 % |
| KL held-out | 0,001271 | 0,0251295 |
| Top-1 held-out | 98,14 % | 92,05 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,68 GB de pesos; con overhead de inferencia, se recomienda al menos 12 GB libres.
- Equipos Apple compatibles segun la model card: MacBook Air/Mac mini con 16 GB (contexto 8K), MacBook Pro/Mac mini con 24 GB o mas (contexto 32K), Mac Studio con 64-256 GB (contexto 32K).
- GPU dedicadas: no aplica; el formato MLX esta pensado para Apple Silicon.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 16 GB o superior; no esta pensado para GPU NVIDIA/AMD.
- Opciones de despliegue: mlx_lm (comando `mlx_lm.generate`), y potencialmente otras herramientas compatibles con MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs granite-3.3-8b-instruct-MLX-8bit | 8,17B | 32K | MLX safetensors 8-bit | Apache 2.0 | Cuantizacion 8-bit para Apple Silicon |
| Xylolabs granite-3.3-8b-instruct-MLX-4bit | 8,17B | 32K | MLX safetensors 4-bit | Apache 2.0 | Menor tamano (5,99 GB), mayor perdida de fidelidad |
| ibm-granite/granite-3.3-8b-instruct (base) | 8,17B | no disponible | safetensors BF16 | Apache 2.0 | Referencia de precision completa |
| Otros modelos 8B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision: la coincidencia top-1 frente a BF16 es del 96,23 % en WikiText-2, lo que implica un 3,77 % de discrepancias a nivel de token.
- El contexto se reduce a 8K en equipos de 16 GB de memoria unificada, frente a los 32K en configuraciones superiores.
- Solo es ejecutable en Apple Silicon mediante MLX; no es compatible con CUDA, ROCm ni llama.cpp sin conversion adicional.
- No se dispone de informacion sobre sesgos, alucinacion o comportamiento multilingue especifico del modelo base en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base de IBM antes de desplegar en produccion.
- Al ser una cuantizacion de 8 bits, el rendimiento en tareas de razonamiento complejo puede degradarse respecto al modelo original, aunque no se aportan benchmarks de tareas que lo cuantifiquen.
- La model card no documenta el proceso de alineacion ni los datos de entrenamiento, lo que limita la evaluacion de riesgos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Variante 4-bit: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-MLX-4bit
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-MLX-8bit/blob/main/BENCHMARKS.md
