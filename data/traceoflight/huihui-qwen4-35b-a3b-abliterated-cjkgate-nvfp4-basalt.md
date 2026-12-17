# TraceofLight/Huihui-Qwen4-35B-A3B-abliterated-CJKGate-NVFP4-Basalt

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-CJKGate-NVFP4-Basalt es un empaquetado en formato NVFP4 para el motor Basalt de una variante "abliterated" del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario TraceofLight. El modelo parte de huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, una version sin los mecanismos de rechazo del modelo original, y le anade una modificacion en la capa de salida (`lm_head`) destinada a reducir la fuga de idioma (language leakage) en respuestas en coreano, japones y chino.

La innovacion principal es una "CJK gate" de rango 3: una penalizacion lineal sobre el estado oculto final que se pliega dentro de `lm_head` sin coste adicional en inferencia. El empaquetado usa cuantizacion NVFP4 para los expertos (calibrada con GPTQ), INT8 para las capas densas y la cabeza de salida, FP8 para la hiperconexion y Q8_0 para el modulo PLE, con decodificacion especulativa DFlash2 + MTP.

El modelo es relevante para desarrolladores que necesitan un MoE abliterated de ~35B parametros totales con soporte multilingue (ko, ja, zh, en) y vision (pipeline image-text-to-text), desplegable en hardware con soporte NVFP4, y que quieran evitar mezclas de idioma en respuestas CJK.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) tipo transformer, con hiperconexion y modulo PLE |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo, A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos, GPTQ calibrado), INT8 (capas densas / output head), FP8 (hiperconexion), Q8_0 (PLE) |
| Idiomas soportados | ko, ja, zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (Basalt v0.7.3); repo de 89.2 GB |

## Arquitectura y entrenamiento

El modelo es un MoE de 35B parametros totales con 3B activos, derivado de Qwen4-35B-A3B. Sobre la base abliterated de huihui-ai se aplico una modificacion en `lm_head.weight` en dos pasos, sumados en FP32 y redondeados a BF16 (error relativo 0.20%): primero un blend del LoRA de LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (release v3.2), y despues una CJK gate de rango 3 aplicada como termino matricial adicional. La gate calcula una penalizacion no negativa por clase de script (Hangul, Kana, Han, Han solo chino, Latin por forma) segun la direccion de puntuacion `d_l · h` para cada idioma (ko, ja, zh). Al ser lineal en `h`, se pliega en `lm_head` sin coste extra de inferencia.

El empaquetado NVFP4 usa GPTQ calibrado con las estadisticas de activacion del propio modelo huihui. Incluye decodificacion especulativa DFlash2 (borrador de RadixArk/Qwen4-35B-A3B-Dflash2) y MTP. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto multilingue en coreano, japones, chino e ingles.
- Razonamiento con modo thinking (on/off) y decodificacion especulativa DFlash2 + MTP.
- Capacidad de vision (pipeline image-text-to-text).
- Reduccion de fuga de idioma en respuestas CJK mediante la CJK gate.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales: modelo abliterated (sin mecanismos de rechazo) y uncensored.

## Casos de uso

- Atencion al cliente automatizada en coreano, japones o chino: el modelo mantiene respuestas en el idioma del usuario con una reduccion de fugas de hasta 122.3 por 10.000 caracteres (japones con thinking on), lo que evita mezclas de idioma en conversaciones multi-turno.
- Generacion de codigo y asistencia tecnica en entornos CJK: el modelo mantiene capacidades de MATH-500 (0.602) y MMLU-Pro (0.755) tras la modificacion, util para asistentes de programacion en japones, coreano o chino.
- Traduccion y localizacion de contenidos: la CJK gate reduce la aparicion de tokens en scripts extranos, mejorando la coherencia de traducciones entre ko, ja, zh y en.
- Analisis de imagenes con descripcion textual (image-text-to-text): el pipeline permite tareas de vision-lenguaje en los idiomas soportados.
- Despliegue en produccion con hardware NVFP4: el empaquetado Basalt con cuantizacion NVFP4/INT8/FP8 reduce el peso del modelo a 41.55 GiB, adecuado para servidores con GPUs compatibles con NVFP4.
- Investigacion sobre modelos abliterated y control de idioma: la gate lineal en `lm_head` sirve como referencia tecnica para estudiar la supresion de fuga de idioma sin coste de inferencia.
- Evaluacion comparativa de modelos MoE multilingues: los benchmarks publicados (MMLU-Pro, GPQA Diamond, IFEval, MATH-500, KMMLU-HARD, HRM8K) permiten comparar contra huihui-ai/Huihui-Qwen4-35B-A3B-abliterated.

## Benchmarks y rendimiento

Resultados medidos en el pack NVFP4 Basalt con el mismo motor y ajustes, thinking off, greedy decoding, lm-evaluation-harness 0.4.13 (solo tareas generativas):

| Tarea | Metrica | huihui | este modelo |
|---|---|---|---|
| IFEval (541 preguntas) | prompt / instruction strict | 0.799 / 0.859 | 0.795 / 0.857 |
| MATH-500 (500 preguntas) | math_verify | 0.574 | 0.602 |
| GPQA Diamond (198 preguntas) | flexible-extract | 0.662 | 0.712 |
| MMLU-Pro (1.400 preguntas) | exact match | 0.740 | 0.755 |
| MMLU-ProX en / ja / ko / zh (25 por asignatura) | exact match | 0.746 / 0.683 / 0.674 / 0.677 | 0.763 / 0.654 / 0.649 / 0.680 |
| KMMLU-HARD (15 por asignatura) | exact match | 0.422 | 0.412 |
| HRM8K gsm8k (1.319 preguntas) | exact match | 0.917 | 0.914 |
| HRM8K ksm / math / mmmlu / omni_math (100 cada una) | exact match | 0.45 / 0.97 / 0.96 / 0.45 | 0.43 / 0.97 / 0.95 / 0.45 |

Fuga de idioma (fugas por 10.000 caracteres):

| Idioma de respuesta | Thinking | huihui | este modelo | Diferencia [IC 95%] |
|---|---|---|---|---|
| Coreano | off | 46.6 | 2.0 | −44.7 [−64.3, −29.1] |
| Coreano | on | 68.0 | 3.4 | −64.6 [−83.3, −47.7] |
| Japones | off | 58.4 | 4.6 | −53.8 [−67.5, −42.2] |
| Japones | on | 128.0 | 5.7 | −122.3 [−228.5, −65.3] |
| Chino | off | 3.4 | 0.4 | −3.0 [−5.2, −1.3] |
| Chino | on | 3.9 | 0.6 | −3.3 [−5.0, −1.7] |

Todas las diferencias de capacidad estan dentro del error estandar o del ruido entre ejecuciones.

## Requisitos de hardware

- Tamano del pack: 41.55 GiB en formato `.basalt` (repo total de 89.2 GB).
- VRAM estimada para inferencia: no disponible de forma explicita; el archivo de pesos ocupa 41.55 GiB, por lo que se requiere al menos esa cantidad de VRAM mas overhead del motor.
- GPU recomendadas: no disponible; el formato NVFP4 requiere GPUs con soporte de esa precision (no se especifica modelo concreto en la informacion proporcionada).
- Cabe en consumer GPU: no disponible; el tamano de 41.55 GiB excede la VRAM de GPUs consumer habituales.
- Opciones de despliegue: motor Basalt v0.7.3 (unico soportado por el formato `.basalt`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; se menciona decodificacion especulativa DFlash2 + MTP para acelerar la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (CJKGate-NVFP4-Basalt) | 35B totales / 3B activos | no disponible | Apache-2.0 | `.basalt` NVFP4 | Abliterated, gate CJK, vision |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B / 3B | no disponible | Apache-2.0 | no disponible | Base abliterated sin gate CJK; mayor fuga de idioma |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | Apache-2.0 | no disponible | Modelo original con mecanismos de rechazo |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | 35B / 3B (LoRA) | no disponible | Apache-2.0 | LoRA | Correccion multilingue usada como base del blend |

## Limitaciones y advertencias

- Con thinking activado, preguntas sobre temas de Corea formuladas en japones o chino pueden hacer que el razonamiento cambie a coreano; el modelo huihui presenta el mismo comportamiento.
- La CJK gate se ajusto solo sobre contextos en coreano, japones y chino; las respuestas en ingles no son objetivo de la correccion.
- Al ser un modelo abliterated (uncensored), no aplica mecanismos de rechazo, lo que implica riesgo de generar contenido inapropiado y requiere filtros adicionales en produccion.
- Riesgo de alucinacion: no se han publicado datos especificos; el modelo es un LLM generativo y presenta el riesgo habitual.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible; los idiomas soportados son ko, ja, zh, en, sin garantia para otros.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y los componentes derivados deben respetar sus licencias (todas Apache-2.0 segun los creditos).
- El formato `.basalt` requiere el motor Basalt v0.7.3 y hardware compatible con NVFP4; no hay evidencia de soporte en otros motores de inferencia.
- El cambio en `lm_head` puede reducir ligeramente el rendimiento en algunos benchmarks (por ejemplo, KMMLU-HARD pasa de 0.422 a 0.412), aunque dentro del ruido.

## Enlaces

- Hugging Face: https://huggingface.co/TraceofLight/Huihui-Qwen4-35B-A3B-abliterated-CJKGate-NVFP4-Basalt
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- README en coreano: https://huggingface.co/TraceofLight/Huihui-Qwen4-35B-A3B-abliterated-CJKGate-NVFP4-Basalt/blob/main/README.ko.md
