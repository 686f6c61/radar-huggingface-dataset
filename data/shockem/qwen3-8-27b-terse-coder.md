# Shockem/Qwen3.8-27b-Terse-Coder

## Resumen

Qwen3.8-27b-Terse-Coder es un ajuste fino completo (full fine-tune) del modelo denso Qwen/Qwen3.8-27B, publicado por el usuario Shockem bajo licencia Apache 2.0. Su objetivo es reducir de forma drástica la verbosidad del razonamiento en tareas de programación: según la model card, el modelo consume aproximadamente una décima parte de los tokens de cadena de pensamiento del modelo base en tareas de código, manteniendo la corrección. El autor reporta una reducción del 95 % de tokens de razonamiento frente a la cuantización NVFP4 de NVIDIA y del 52 % frente a Signal-3.8-27B.

El modelo se construye a partir de un adaptador DPO (ronda 8, "checkpoint-salvage") fusionado en los pesos del modelo base, de modo que no requiere cargar ningún adaptador en tiempo de ejecución. Los pesos completos en fp16 ocupan aproximadamente 52 GB y el repositorio de Hugging Face suma 110,3 GB. Con 27.781.427.952 parámetros, está pensado para despliegue local en hardware de consumo o semiprofesional, donde la latencia del razonamiento verboso es el principal cuello de botella.

La relevancia actual del modelo radica en que ataca un problema práctico de los modelos con modo de razonamiento: en hardware modesto, miles de tokens de deliberación por petición se traducen en esperas de minutos u horas antes de obtener una edición de código. Este ajuste demuestra que es posible recortar el presupuesto de deliberación sin degradar la capacidad, con resultados publicados en GSM8K, GPQA-Diamond, HumanEval+ y MBPP+.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen 3.8; etiqueta `qwen3_5` en el Hub) |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (pesos completos, ~52 GB); NVFP4 W4A16 con atención FP8 y pila de borrador MTP (variante separada) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27,78 mil millones de parámetros derivado de Qwen/Qwen3.8-27B. El ajuste se realizó mediante DPO (Direct Preference Optimization) sobre trazas de razonamiento, en un proceso iterativo de ocho rondas. Según la model card, el entrenamiento usó trazas procedentes de Signal-3.8-27B, de la cuantización NVFP4 oficial de NVIDIA y de una variante "abliterated" del propio autor, evaluadas sobre HumanEval con 600 preguntas por ronda.

El resultado se distribuye en dos formas: un adaptador LoRA (repo separado) y este modelo fusionado, donde la preferencia por razonamiento conciso queda incorporada en los pesos. La model card advierte explícitamente de que no se debe apilar el adaptador sobre este modelo fusionado, porque la preferencia ya está aplicada y la doble aplicación acorta en exceso el razonamiento (63 % de acierto con fallos de tipo `no_code` en sus pruebas). El autor documenta también una "tasa de atenuación por fusión" en la forma fusionada de 4 bits: la sonda interna de 40 problemas de código da 61 % en el modelo fusionado frente al 70 % del adaptador servido en tiempo de ejecución.

La cuantización NVFP4 mantiene la velocidad de pared del modelo base: la reducción de razonamiento es gratuita de extremo a extremo porque se preservan la aceptación de la decodificación especulativa MTP (0,41 medida) y el rendimiento de decodificación.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), con presupuesto de deliberación reducido en tareas de código.
- Generación de código en múltiples lenguajes, evaluada con HumanEval+, MBPP+ y CRUXEval.
- Razonamiento matemático (GSM8K) y científico de nivel avanzado (GPQA-Diamond).
- Modulación adaptativa del esfuerzo: en problemas difíciles el modelo aumenta los tokens de razonamiento (mediana de 884 y máximo de 16k en GPQA-Diamond) en lugar de responder siempre de forma rápida.
- Capacidades agénticas de múltiples pasos: el arnés interno de 30 pruebas agénticas (fácil/medio/difícil) obtiene 4/4, 9/9 y 14/14 en dos de tres ejecuciones.
- Compatibilidad con decodificación especulativa MTP (multi-token prediction).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación en local: el modelo reduce el tiempo hasta la primera edición de código al recortar el razonamiento a una media de 37 tokens en HumanEval+, lo que lo hace viable en equipos de consumo donde el modelo base tardaría minutos u horas.
- Integración en pipelines de CI/CD para revisión y generación de parches: con 91,5 % en HumanEval+ y 79,4 % en MBPP+ en modo greedy, puede automatizar propuestas de corrección con un coste de tokens de razonamiento muy bajo.
- Agentes de múltiples pasos sobre repositorios: el arnés agéntico interno (14/14 en la categoría difícil) indica que el recorte de deliberación no rompe la planificación de tareas encadenadas.
- Servicio de inferencia con vLLM en una sola GPU: la variante NVFP4 W4A16 con atención FP8 y pila MTP permite servir el modelo a velocidad de modelo base sin penalización de latencia por el razonamiento.
- Evaluación comparativa de técnicas de ajuste: el par modelo fusionado + adaptador LoRA sirve como referencia reproducible para estudiar la atenuación por fusión y el efecto del DPO sobre trazas de razonamiento.
- Razonamiento científico asistido: con 79,8 % en GPQA-Diamond gastando unos 1,7k tokens de razonamiento por pregunta (frente a los 10k-20k habituales en modelos de pensamiento), es adecuado para consultas técnicas donde el presupuesto de cómputo es limitado.
- Ajuste posterior sobre el modelo: al ser un full fine-tune con licencia Apache 2.0 y pesos safetensors, puede servir de base para nuevos ajustes (el autor indica que el adaptador se puede apilar sobre otras bases como Signal o heretic-ara).

## Benchmarks y rendimiento

Resultados publicados por el autor sobre la cuantización NVFP4, vLLM 0.28, modo de pensamiento activado y muestreo propio del autor. Los tokens de razonamiento corresponden a `completion_tokens_details.reasoning_tokens`.

| Benchmark | Puntuación | Tokens de razonamiento (media / mediana) | Base |
|---|---|---|---|
| GSM8K (n=200) | 98,5 % | 93 / 77 | No disponible |
| GPQA-Diamond (198 completo) | 79,8 % | 1.685 / 884 | No disponible |
| HumanEval+ (164, EvalPlus oficial, greedy) | 91,5 % | 37 / 28 | 93,9 % |
| MBPP+ (378, EvalPlus oficial, greedy) | 79,4 % | 88 / 25 | 92,9 % |
| CRUXEval (800 completo, ronda 7) | 92,1 % I / 92,9 % O | No disponible | No disponible |

Sonda interna de 40 problemas de código reservados (20 HumanEval + 20 MBPP sanitizado, temperatura 0,6, ejecución automática de tests): 61 % en el modelo fusionado (media de ~38 tokens de razonamiento), 70 % con el adaptador en tiempo de ejecución y 67,5 % en la fusión de la ronda 7.

Arnés agéntico interno de 30 pruebas (fácil/medio/difícil), tres ejecuciones: 4/4, 9/9 y 14/14 en dos ejecuciones más 13/14 en una; el único fallo es un problema conocido de generación de código LRU que también aparece en la ronda 7.

## Requisitos de hardware

- VRAM para inferencia en fp16: aproximadamente 55-60 GB (27,78 mil millones de parámetros a 2 bytes más overhead de activaciones y KV cache); el autor indica ~52 GB solo para los pesos.
- VRAM para la variante NVFP4 W4A16: no disponible de forma explícita, pero al ser 4 bits de peso con atención FP8 se sitúa aproximadamente en la mitad o menos del requisito fp16.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, la fp16 requiere una A100 80 GB, H100 o dos GPU de 48 GB.
- GPU de consumo: la fp16 no cabe en una RTX 4090 (24 GB); la variante NVFP4 es la ruta indicada por el autor para despliegue con hardware más ajustado, aunque no se especifica el mínimo exacto.
- Opciones de despliegue: vLLM 0.28 es la ruta probada por el autor; la variante NVFP4 usa modelopt W4A16 con atención FP8 y pila de borrador MTP. No se mencionan llama.cpp, Ollama ni TGI.
- Plantilla de chat: el autor recomienda Shockem/froggeric-terse-coder (basada en froggeric/Qwen-Fixed-Chat-Templates).
- Latencia y throughput: no se publican valores absolutos; se indica que la cuantización NVFP4 corre a velocidad de pared del modelo base y que la aceptación de la decodificación especulativa MTP medida es 0,41.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27b-Terse-Coder (este) | 27,78 mil millones (denso) | No disponible | HumanEval+ 91,5 %, MBPP+ 79,4 %, GPQA-Diamond 79,8 %, GSM8K 98,5 % | Apache 2.0 | Hugging Face, fusionado fp16 + variante NVFP4 + adaptador LoRA |
| Qwen/Qwen3.8-27B (base) | 27 mil millones (denso) | No disponible | HumanEval+ 93,9 %, MBPP+ 92,9 % | Apache 2.0 | Hugging Face |
| Signal-3.8-27B (agentionai) | 27B (derivado de Qwen3.8-27B) | No disponible | Reducción de razonamiento frente al base; el autor reporta 52 % menos tokens que Signal | No disponible | Hugging Face |
| Qwen3.8-27b-Terse-Coder-LoRA | Adaptador sobre Qwen3.8-27B | No disponible | Sonda interna 70 % frente a 61 % del fusionado | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Caída de rendimiento en código: MBPP+ baja de 92,9 % (base) a 79,4 %, y HumanEval+ de 93,9 % a 91,5 %. El recorte de razonamiento tiene un coste medible en generación de código.
- Atenuación por fusión: el modelo fusionado en 4 bits rinde peor que el adaptador en tiempo de ejecución en la sonda interna (61 % frente a 70 %); el autor lo documenta como una tasa específica de la forma fusionada.
- No apilar el adaptador sobre este modelo: la preferencia DPO ya está en los pesos; aplicarla de nuevo acorta en exceso el razonamiento (63 % de acierto con fallos `no_code`).
- Riesgo de alucinación: no se documenta de forma específica; el autor señala que el razonamiento del base puede ser verboso pero le permite "salir de alucinaciones", capacidad que el recorte podría reducir en casos límite.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe.
- Longitud de contexto: no disponible; no se puede asumir la del modelo base sin verificación.
- Licencia Apache 2.0: permite uso comercial, pero el modelo deriva de Qwen3.8-27B y conviene verificar las condiciones del modelo base y de las trazas de entrenamiento procedentes de terceros (Signal, cuantización de NVIDIA).
- Estado del proyecto: el autor lo marca como "final release" de la ronda 8; no se garantizan actualizaciones posteriores.
- Despliegue: la ruta probada es vLLM 0.28 con la variante NVFP4 y una plantilla de chat concreta; otras combinaciones no están validadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador LoRA: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-LoRA
- Variante NVFP4: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-NVFP4
- Plantilla de chat recomendada: https://huggingface.co/Shockem/froggeric-terse-coder
- Plantillas base de chat: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
