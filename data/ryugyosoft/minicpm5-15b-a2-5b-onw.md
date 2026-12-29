# ryugyosoft/MiniCPM5-15B-A2.5B-onw

## Resumen
MiniCPM5-15B-A2.5B-onw es una conversión del modelo Mixture-of-Experts (MoE) MiniCPM5-15B-A2.5B de OpenBMB, publicada por ryugyosoft, optimizada para ejecutarse en las NPU de Intel (a partir de Lunar Lake, con compatibilidad total en NPU 3720 de Arrow Lake). El modelo tiene 15.000 millones de parámetros totales y activa aproximadamente 2.500 millones por token, con 28 capas y 160 expertos enrutados de los que se seleccionan 16 más un experto compartido. Está cuantizado a INT4 (con corrección GPTQ en los expertos enrutados, INT8 en el head de lenguaje) y empaquetado para la aplicación onw 3.22.0 o superior, que expone un servidor OpenAI-compatible.

Este repositorio complementa al modelo base con un modelo borrador (DSpark) también en INT4, lo que permite decodificación especulativa en el dispositivo: se predicen 7 tokens siguientes y el modelo principal verifica lotes de 2 a 8. En pruebas sobre NPU 3720, la generación de texto ronda los 8,5-10,7 tok/s según la longitud de contexto (256 a 2K tokens), mientras que tareas de código y matemáticas alcanzan 15-31 tok/s cuando el borrador acierta. La conversión está pensada para usuarios que necesitan inferencia local en PC con NPU Intel sin GPU dedicada.

La relevancia actual reside en que democratiza la inferencia de un MoE de 15B en silicio de baja potencia y con un consumo de memoria de unos 11 GB. La ficha corresponde a una conversión ligera (8,1 GB de repo) frente a la versión bf16 original, verificada contra esta última (coincidencia del top-1 de aproximadamente el 89 % y divergencia KL mediana de 0,03 y media de 0,10 sobre 160 posiciones). Soporta los idiomas en, zh y ja.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas, 160 expertos enrutados, selección de 16 + 1 compartido) |
| Parámetros totales | 15B (según el nombre del modelo y la model card) |
| Parámetros activos | 2,5B por token |
| Longitud de contexto | No disponible explícita; la model card reporta rendimiento para contextos de 256, 1K y 2K tokens (los límites máximos no se detallan) |
| Tipos de cuantización | INT4 (atención, expertos compartidos con bloque de 128, expertos enrutados con corrección GPTQ), INT8 en el LM head; borrador DSpark en INT4 |
| Idiomas soportados | Inglés (en), chino (zh), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible explícitamente (empaquetado para onw / OpenVINO NPU) |

## Arquitectura y entrenamiento
El modelo base es una arquitectura MoE de 28 capas con 160 expertos enrutados, de los que se activan 16 por token, más un experto compartido; el número activo por token es de aproximadamente 2.500 millones de parámetros. La conversión introduce tres cambios: (1) cuantización INT4 con corrección GPTQ en los expertos enrutados, INT4 por grupos de 128 en atención y expertos compartidos, e INT8 en el head; (2) eliminación de un sesgo del router (+170 a +257, sesgo común que no altera el orden de selección) para evitar que, en fp16 sobre NPU, entre un 10-30 % de los expertos cambie; y (3) preguntado de prompt en trozos de 64 tokens con grafos de atención y multiplicaciones de matrices agrupadas por experto.

La decodificación especulativa se incorpora mediante un modelo borrador DSpark de OpenBMB convertido a INT4 y empaquetado con el principal: predice 7 tokens y el principal verifica lotes de 2 a 8, lo que acelera código (≈1,3×) y cálculo (≈2,8×) sin degradar la calidad (verificación determinista). No se dispone en la información proporcionada de datos sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni otras innovaciones del modelo base. La model card indica que el modelo original soporta "modo de pensamiento" (etiquetas think) y llamadas a herramientas.

## Capacidades
- Generación de texto en inglés, chino y japonés.
- Razonamiento de varios pasos con "modo de pensamiento" (etiquetas think del modelo base).
- Llamadas a herramientas y funcionamiento como agente (tool calling y function calling, según model card).
- Escritura y razonamiento sobre código y problemas matemáticos, con aceleración mediante decodificación especulativa integrada.
- Conversaciones multi-turno (pipeline conversacional).
- Ejecución local en NPU Intel (Arrow Lake NPU 3720 y posteriores; en Lunar Lake se recomienda la versión NF4).
- Exposición como API compatible con OpenAI a través de la aplicación onw.
- No dispone de visión, audio ni modalidades adicionales en la información disponible.

## Casos de uso
- Asistente local en PC con NPU Intel: integración en la aplicación onw para chat personal y pruebas de prompt en escritorio, aprovechando que el modelo cabe en unos 11 GB de memoria y no requiere GPU dedicada.
- Automatización de tareas en terminal: uso del servidor OpenAI-compatible de onw para conectar herramientas de CLI o plugins que envíen prompts en inglés o japonés y reciban respuestas con tool calling.
- Generación asistida de código en entornos sin GPU: el modelo con borrador DSpark obtiene hasta ~15-31 tok/s en tareas de código, suficiente para autocompletado y generación de parches en un portátil con NPU 3720.
- Resolución de problemas matemáticos paso a paso: el modo de pensamiento del modelo base y la decodificación especulativa (aceleración ≈2,8× en cálculo) lo hacen adecuado para calcular derivadas, álgebra o cuentas en local.
- Atención al cliente o chat multilingüe en tres idiomas: con contexto de al menos 2K tokens de forma práctica (rendimiento medido a 2K) puede gestionar conversaciones encadenadas cortas y respuestas en en, zh y ja.
- Prototipado de agentes con verificación: la decodificación especulativa solo adopta tokens verificados, por lo que las respuestas mantienen la calidad del modelo original en pipelines de agentes sensible a latencia en NPU.
- Evaluación de cuantizaciones INT4 vs bf16 en investigación: la model card reporta 160 puntos de comparación con top-1 del 89 % y divergencia KL mediana de 0,03, útil para estudiar el efecto de la cuantización en NPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks tipo MMLU o HumanEval en la información disponible. La model card proporciona métricas de rendimiento y de fidelidad frente al bf16 en NPU 3720:

| Métrica | Valor |
|---|---|
| Generación de texto (contexto 256 / 1K / 2K) | ≈10,7 / 10,1 / 8,5 tok/s |
| Código y matemáticas (borrador acierta) | ≈15-31 tok/s |
| Prompt (256 / 1K / 2K tokens) | ≈110 / 150 / 130 tok/s |
| Memoria usada | ≈11 GB |
| Divergencia KL vs bf16 (mediana / media) | ≈0,03 / ≈0,10 |
| Coincidencia del token más probable vs bf16 | ≈89 % |

No hay datos de rendimiento para otros hardware ni de otros benchmarks.

## Requisitos de hardware
- Hardware específico: NPU Intel kick (compatible con Lunar Lake, Arrow Lake y posteriores; la model card indica que funciona en todas las NPU Intel, recomendando la versión NF4 en Lunar Lake y posteriores por velocidad).
- Memoria: aproximadamente 11 GB de RAM en el sistema reportado (Arrow Lake NPU 3720).
- VRAM de GPU: no aplica; el despliegue es sobre NPU. No se proporcionan requisitos para CUDA o ROCm.
- No es posible ejecutarlo en una GPU de consumo mediante este repositorio (está empaquetado para NPU/OpenVINO); para GPUs consumer sería necesario recurrir al modelo base en bf16, GGUF o vLLM, no incluido en este repo.
- Despliegue: aplicación onw 3.22.0 o superior; expone servidor local OpenAI-compatible. vLLM, llama.cpp, Ollama o TGI no están documentados para esta conversión.
- Latencia/throughput: los valores de la tabla anterior (10,7-8,5 tok/s de generación según contexto; 110-150 tok/s de prefill). El primer arranque requiere compilación para NPU de varios minutos.
- Espacio en disco: repo de 8,1 GB; descarga de aproximadamente 8,2 GB.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento / notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-onw (este) | 15B totales / 2,5B activos | Al menos 2K en medidas | Apache 2.0 | HF: ryugyosoft | NPU 3720: 8,5-10,7 tok/s generación, KL mediana 0,03 vs bf16 |
| MiniCPM5-15B-A2.5B-nf4-onw | 15B totales / 2,5B activos | No disponible | Apache 2.0 | HF: ryugyosoft | Versión NF4 recomendada para Lunar Lake y posteriores; no hay cifras en la información disponible |
| MiniCPM5-15B-A2.5B (base) | 15B totales / 2,5B activos | No disponible | Apache 2.0 | HF: openbmb | Original en bf16; referencia de calidad para la cuantización |
| MiniCPM5-15B-A2.5B-DSpark | No disponible | No disponible | No disponible en la información | HF: openbmb | Borrador para decodificación especulativa; empaquetado en INT4 en este repo |

No se dispone de datos comparativos de otros modelos de la misma categoría (MoE de 15B o inferencia en NPU).

## Limitaciones y advertencias
- La cuantización INT4 introduce divergencia respecto a bf16: KL mediana ≈0,03 y media ≈0,10, con ≈89 % de coincidencia en el token más probable; en tareas sensibles a tokens exactos puede haber diferencias.
- Para que la conversión funcione en fp16 sobre NPU fue necesario eliminar un sesgo del router; si el usuario emplea los pesos en otros entornos, los resultados pueden diferir del original.
- Solo se reportan idiomas en, zh y ja; no hay datos de calidad para otros idiomas.
- No hay resultados de benchmarks académicos publicados en la información disponible; la comparación es en todo caso frente al bf16 del mismo modelo.
- Riesgo de alucinación propio de un modelo de 2,5B parámetros activos; no se han reportado mediciones específicas.
- Uso comercial permitido bajo Apache 2.0, con obligación de conservar LICENSE y NOTICE; no se documentan restricciones adicionales.
- El primer arranque exige compilación para NPU (varios minutos) y depende de onw ≥ 3.22.0; no hay garantía de compatibilidad con otros runtimes.
- Las métricas de la model card corresponden a un único entorno (Arrow Lake NPU 3720); no hay datos para otras NPU o sistemas.

## Enlaces
- Hugging Face: https://huggingface.co/ryugyosoft/MiniCPM5-15B-A2.5B-onw
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Borrador DSpark: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- App onw: https://huggingface.co/ryugyosoft/onw
- Versión NF4: https://huggingface.co/ryugyosoft/MiniCPM5-15B-A2.5B-nf4-onw
