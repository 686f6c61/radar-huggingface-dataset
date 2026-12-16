# Saucee/ruby-1.5b

## Resumen

Ruby-1.5B es un modelo de lenguaje de 1.500 millones de parametros (1,78B reales, con `lm_head` sin atar) desarrollado por Saucee dentro del programa *neural-surgery*. Se trata de un ajuste fino mediante LoRA sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` (arquitectura Qwen2), especializado en tareas de *judgment*: preguntas cotidianas de decision como autoverificacion, tasas base, costes hundidos, senales de negociacion o conflictos de valores.

La propuesta es relevante porque demuestra que un modelo pequeno (1,5B) puede mejorar de forma medible en una habilidad concreta mediante un curriculum curado a mano y evaluacion ciega iterativa, sin necesidad de reentrenar desde cero. El modelo se distribuye cuantizado en GGUF Q4_K_M (aproximadamente 1,1 GB) y esta pensado para inferencia en CPU con Ollama, lo que lo hace accesible en equipos sin GPU dedicada.

La version actual es la v0.8, que segun la model card alcanza un 75% de acierto en un pool de 72 preguntas y un 52% en un holdout de 48 preguntas, frente al 18% de la primera version. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only con GQA y SwiGLU) |
| Parametros totales | 1,78B (1,5B nominales, `lm_head` sin atar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos base en fp32 tras fusionar LoRA |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M); LoRA fusionada a fp32 en el proceso de conversion |

Detalles adicionales de arquitectura: 28 capas, dimension oculta 1536, 12 cabezas de atencion de consulta y 2 de clave/valor (GQA), intermedio SwiGLU de 8960 y vocabulario de 151936 tokens.

## Arquitectura y entrenamiento

El modelo parte de `DeepSeek-R1-Distill-Qwen-1.5B`, un transformer decoder-only de la familia Qwen2 con atencion por grupos (GQA) y activacion SwiGLU. Sobre esa base se aplico un ajuste fino LoRA con rango 16 y alpha 32 sobre las proyecciones `q`, `k`, `v`, `o`, `gate`, `up` y `down`, lo que supone 18,46 millones de parametros entrenables. La LoRA se fusiono posteriormente a fp32 y se convirtio a GGUF Q4_K_M.

El entrenamiento sigue un proceso iterativo denominado *neural-surgery*: un profesor frontera (GLM-5.3 y DeepSeek-V4.1-Flash via OpenRouter) actua como "cirujano" y genera o corrige trazas de un curriculum de judgment escrito a mano. Cada version se evalua de forma ciega sobre un pool de 72 preguntas y un holdout de 48, con rubrica binaria de tres items por pregunta. La progresion documentada va de 13 aciertos (18%) en v0.1 hasta 54 (75%) en v0.8, con 25 (52%) en el holdout. En la v0.6 se aplico una tecnica llamada *CJK output-veto*, que pone a cero 31.098 filas del `lm_head` para evitar salidas en caracteres CJK. La v0.8 se reentreno con 216 trazas y 432 pasos usando codificacion de chat.

## Capacidades

- Generacion de texto en ingles con razonamiento paso a paso heredado del modelo destilado de DeepSeek-R1 (etiquetas think en la plantilla de chat).
- Razonamiento de juicio cotidiano: autoverificacion, costes hundidos, contraste de hipotesis, contingencias, calibracion y actualizacion ante sorpresas.
- Decisiones practicas con tasas base y evaluacion de escenarios.
- Inferencia en CPU mediante GGUF y Ollama (aproximadamente 10-15 tokens por segundo con 8 hilos).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Asistente de decision personal en local: el modelo puede responder preguntas cotidianas de juicio (por ejemplo, si conviene aceptar una oferta o revisar un plan) en equipos sin GPU, gracias a su formato GGUF Q4_K_M de 1,1 GB y a su velocidad de 10-15 tok/s en CPU.
- Filtro de autoverificacion en pipelines de agentes: por su entrenamiento en autoverificacion y contraste de hipotesis, puede actuar como paso intermedio que revisa la salida de otro modelo antes de ejecutar una accion, siempre que la tarea sea en ingles y de baja criticidad.
- Prototipado docente e investigacion sobre ajuste fino: el modelo y su linaje de versiones documentado sirven como caso de estudio reproducible de como un curriculum pequeno y evaluacion ciega mejoran una habilidad concreta en un modelo de 1,5B.
- Analisis de costes hundidos y decisiones de continuidad: util para evaluar si merece la pena seguir invirtiendo en un proyecto, dado su buen rendimiento documentado en esa categoria (4/4 en el pool).
- Generacion de borradores de analisis de escenarios en ingles: el modelo puede producir razonamientos estructurados sobre contingencias y calibracion, utiles como punto de partida para un analista humano.
- Evaluacion comparativa de tecnicas de ajuste: sirve como referencia para medir el impacto de LoRA, fusion de pesos y cuantizacion Q4_K_M en un modelo pequeno.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion interna del autor (rubrica binaria de 3 items, grading ciego, un solo evaluador LLM frontera). No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

| Version | Cambio | Pool 72 | Holdout 48 |
|---|---|---|---|
| v0.1 | LoRA sobre 26 trazas de judgment | 13 (18%) | — |
| v0.2 | +correcciones, 26 trazas x 3 epocas | 17 (24%) | — |
| v0.3 | 44 trazas | 22 (31%) | 5 (10%) |
| v0.4 | +120 trazas generadas por swarm (164) | 29 (40%) | 8 (17%) |
| v0.5 | +52 trazas (216, re-drill) | 25 (35%) | 9 (19%) |
| v0.6 | CJK output-veto (31.098 filas de `lm_head` a cero) | 34 (47%) | 10 (21%) |
| v0.7b | pesos v0.6 con prompt de formato de entrenamiento | 20 (28%) | — |
| v0.8 | reentrenamiento con codificacion de chat (216 trazas, 432 pasos) | 54 (75%) | 25 (52%) |

Nota del autor: con n=4 por pregunta, el ruido es de aproximadamente ±2-4 etiquetas; las diferencias menores de 5 deben tratarse como ruido.

## Requisitos de hardware

- VRAM estimada: no disponible para fp16; el GGUF Q4_K_M ocupa aproximadamente 1,1 GB en disco y puede ejecutarse integramente en RAM.
- GPU recomendadas: no se especifican; el modelo esta disenado para inferencia en CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB de VRAM (por ejemplo, GTX 1650 o superiores), aunque no es el escenario principal.
- Opciones de despliegue: Ollama (documentado por el autor con `Modelfile.ruby`), llama.cpp y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM ni TGI.
- Latencia y throughput: aproximadamente 10-15 tokens por segundo en CPU con 8 hilos (Q4_K_M).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ruby-1.5B (v0.8) | 1,78B | no disponible | 75% pool / 52% holdout (rubrica propia de judgment) | MIT | Hugging Face, GGUF/Ollama |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible | modelo base; sin datos de judgment en la informacion | MIT | Hugging Face |
| Qwen2-1.5B-Instruct | 1,5B | no disponible | sin datos comparables en la informacion | Apache 2.0 (segun modelo original) | Hugging Face |

La comparacion directa con alternativas no es posible con los datos proporcionados: Ruby-1.5B solo reporta metricas en su propia rubrica de judgment, no en benchmarks estandar. Frente a su modelo base, la mejora documentada es de 18% a 75% en el pool interno, pero no hay medicion independiente que permita situarlo frente a otros modelos de 1,5B.

## Limitaciones y advertencias

- Debil en varias categorias de judgment: encuadre de negociacion e incentivos (q6 0/4), asimetria de arrepentimiento (q17 1/4), pausa en estado alterado (h10 0/4), efectos de segundo orden (h11 0/4), sesgo de disponibilidad (h12 1/4) y conflictos de valores (h06 1/4).
- A veces produce respuestas de dos parrafos con "eco" (el segundo repite el primero), artefacto conocido del curriculum.
- La calidad depende fuertemente del formato del prompt; se evaluo con la plantilla de chat de DeepSeek.
- No esta ajustado para seguridad; el autor advierte explicitamente de no usarlo para consejos de alto riesgo.
- Solo soporta ingles.
- La evaluacion es interna, con un unico evaluador LLM frontera y sin verificacion independiente; el ruido estimado es de ±2-4 etiquetas con n=4.
- Licencia MIT: permite uso comercial, pero el modelo hereda sesgos y limitaciones del base y no incluye garantias.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente y sin adopcion publica documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Saucee/ruby-1.5b
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
