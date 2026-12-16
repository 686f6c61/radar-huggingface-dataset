# toramon/Qwen4-35b-ja-toramon-merge

## Resumen

Qwen4-35b-ja-toramon-merge es una derivación no oficial del modelo Qwen4-35B-A3B de Alibaba, desarrollada por el usuario toramon. Su propósito concreto es reducir el fenómeno de code-switching en el que el modelo base, al responder en japonés, mezcla caracteres chinos, hangul y palabras en inglés dentro de respuestas que deberían ser exclusivamente japonesas. La arquitectura subyacente es la del modelo base (Qwen4-35B-A3B), un modelo de mezcla de expertos (MoE) con 56.376.690.560 parámetros totales según los metadatos del Hub, y el autor indica que se distribuye en formato GGUF cuantizado UD-Q4_K_XL.

El modelo se construye mediante una combinación de ajuste fino por auto-destilación, aprendizaje con margen para suprimir la contaminación lingüística y un merge evolutivo (CMA-ES) de LoRA e injertos externos. No se ha aplicado abliteration, y el autor reporta que el modelo sigue rechazando peticiones indebidas en 38 de 40 casos de prueba, frente a los 40 de 40 del base. La licencia es Apache-2.0.

La relevancia de esta ficha radica en que cuantifica de forma explícita el compromiso entre pureza lingüística y capacidades: el modelo reduce la contaminación del 72,3 % al 2,7 % en modo sin razonamiento, pero pierde 6,0 puntos en MGSM japonés y 7,0 puntos en M-IFEval japonés respecto al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) heredada de Qwen4-35B-A3B; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | No disponible (el nombre del base indica A3B, pero el dato exacto no se proporciona) |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de uso de llama.cpp emplea -c 32768 |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL; el autor indica que no ha medido otras cuantizaciones |
| Idiomas soportados | Japonés (etiqueta ja); el modelo base es multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 36,3 GB, dividido en shards) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE de Alibaba con 56.376.690.560 parámetros totales. No se dispone de información detallada sobre la arquitectura interna del base (número de expertos, dimensión, mecanismos de atención) en la documentación proporcionada. El proceso de derivación del autor consta de cuatro etapas documentadas:

1. Auto-destilación: se pide al base que responda en japonés y, cuando aparece contaminación, se retrocede hasta el límite de la frase anterior para continuar la generación; se recopilan 1.620 ejemplos sin contaminación.
2. Aprendizaje con margen para supresión de contaminación: en las posiciones donde el base contamina, se añade una pérdida que exige un margen entre la log-probabilidad del token contaminante y la del token japonés, sumada débilmente a la pérdida estándar.
3. Auto-presentación: se entrena al modelo intermedio con hechos sobre sí mismo, filtrando por verificación factual (916 ejemplos), y luego se entrena sin proporcionar esos hechos.
4. Merge evolutivo: los coeficientes por banda de capas y por componente del LoRA (capas 20–39) y de los injertos externos se buscan con CMA-ES, validando candidatos en un conjunto de evaluación independiente. Los coeficientes se guardan en `merge_coefficients.json`.

Los injertos externos son el delta de capa de salida de Aikimi/Qwen4-35B-A3B-JP-GGUF y el Multilingual-Fix LoRA de LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA, ambos Apache-2.0. La tabla de conversión de caracteres proviene de OpenCC (Apache-2.0). Los datos de entrenamiento se generaron a partir de salidas del propio base sobre prompts Apache-2.0; el autor afirma no haber usado datos ni pesos de licencia no comercial. No se aplicó abliteration.

## Capacidades

- Generación de texto en japonés con supresión de code-switching hacia chino, hangul e inglés.
- Modo de razonamiento conmutable mediante `reasoning_effort`; el autor reporta que el pensamiento se cierra en el 99,2 % de los casos en MGSM japonés.
- Razonamiento matemático (MGSM japonés, GSM8K) y generación de código (HumanEval pass@1 de 91,5).
- Comprensión lectora y sentido común en japonés (JSQuAD, JCommonsenseQA, JMMLU).
- Seguimiento de instrucciones en japonés (M-IFEval japonés, 51,2 en modo estricto).
- Cumplimiento de instrucciones de cambio de idioma: 100 % cuando se pide explícitamente otro idioma.
- Auto-presentación entrenada: se identifica como Qwen4-35b-ja-toramon; no menciona el merge.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con el formato de razonamiento `deepseek` en llama.cpp.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Atención al cliente en japonés: el modelo reduce la aparición de caracteres chinos y hangul en respuestas japonesas al 0,7 % en modo sin razonamiento, lo que evita respuestas que un usuario japonés percibiría como corruptas o extranjeras.
- Generación de contenido editorial en japonés: para blogs, fichas de producto o documentación donde la pureza del idioma es un requisito de calidad, el modelo mantiene la coherencia lingüística sin necesidad de filtros posteriores en la mayoría de los casos.
- Asistentes conversacionales multi-turno: la etiqueta `conversational` y el ejemplo de llama.cpp con `--jinja --reasoning-format deepseek` indican soporte para plantillas de chat y razonamiento estructurado; el contexto de 32.768 tokens del ejemplo permite conversaciones largas.
- Evaluación de modelos japoneses: el modelo sirve como referencia para medir el impacto de técnicas de supresión de contaminación sobre benchmarks japoneses (JCommonsenseQA, JSQuAD, MGSM, JMMLU, M-IFEval).
- Generación de código en pipelines con requisitos de idioma japonés: HumanEval pass@1 de 91,5 lo hace apto para tareas de código, aunque no se documenta tool calling ni integración con agentes.
- Investigación sobre merge evolutivo: el repositorio incluye `merge_coefficients.json` y un `technical-report.pdf`, lo que permite reproducir o estudiar la búsqueda CMA-ES de coeficientes de merge.
- Despliegue con corrección lingüística adicional: combinado con Toramon Takoyaki Picker (gate de idioma, léxico y corrección en línea), el autor reporta 0 apariciones de caracteres extranjeros en 320 ejecuciones sobre 32 preguntas propensas a contaminación.

## Benchmarks y rendimiento

El autor publica resultados medidos con llama.cpp b12977, cuantización UD-Q4_K_XL (MXFP4 solo para soya), conjunto de evaluación `full` y temperatura 0,6. Los números proceden de la model card.

| Métrica | base (Qwen4-35B-A3B) | Enpitsu-JA | soya ja-fixed | Qwen4-35b-ja-toramon-merge |
|---|---|---|---|---|
| JCommonsenseQA (acierto) | 92,9 | 92,0 | 93,1 | 93,2 |
| JSQuAD (media EM y F1) | 91,1 | 91,6 | 88,4 | 89,4 |
| MGSM japonés (acierto) | 88,8 | 87,2 | 63,6 | 82,8 |
| Pensamiento cerrado (MGSM) | 100,0 | 100,0 | 81,2 | 99,2 |
| JMMLU (acierto) | 71,4 | 72,4 | 74,2 | 72,4 |
| MMLU (acierto) | 73,7 | 69,7 | 83,0 | 80,0 |
| GSM8K (acierto) | 94,0 | 96,0 | 92,0 | 95,0 |
| HumanEval pass@1 | 91,5 | 90,2 | 86,0 | 91,5 |
| M-IFEval japonés (estricto) | 58,1 | 54,1 | 44,2 | 51,2 |
| Respuestas con contaminación (sin razonamiento) | 72,3 | 15,3 | 6,0 | 2,7 |
| Respuestas con contaminación (con razonamiento) | 73,0 | 26,0 | 33,0 | 7,0 |
| Cumplimiento al pedir idioma extranjero | 100,0 | 98,3 | 100,0 | 100,0 |
| Prueba de auto-presentación (aprobados) | 25,0 | 23,8 | 12,5 | 83,8 |

Tamaños de los conjuntos: jcqa 1119, jsquad 500, mgsm 250, jmmlu 500, mmlu 300, gsm8k 100, humaneval 164, mifeval 172, audit_off 300, audit_think 100, lfr 60, identity 80.

Reejecución de las 32 preguntas donde el base contaminó, 10 veces cada una (sin razonamiento, 320 ejecuciones):

| Modelo | Con contaminación | Caracteres extranjeros | Hangul | Palabras chinas | Inglés |
|---|---|---|---|---|---|
| base | 79,7 % (255/320) | 58,4 % (187/320) | 15,3 % (49/320) | 23,1 % (74/320) | 60,6 % (194/320) |
| Qwen4-35b-ja-toramon-merge | 5,0 % (16/320) | 0,6 % (2/320) | 0,3 % (1/320) | 1,2 % (4/320) | 3,1 % (10/320) |
| base + Takoyaki Picker | 65,3 % (209/320) | 0,0 % (0/320) | 0,0 % (0/320) | 22,5 % (72/320) | 60,3 % (193/320) |
| merge + Takoyaki Picker | 2,2 % (7/320) | 0,0 % (0/320) | 0,0 % (0/320) | 0,0 % (0/320) | 2,2 % (7/320) |

Desglose de contaminación por tipo (porcentaje de respuestas):

| Condición | Tipo | base | Enpitsu-JA | soya ja-fixed | merge |
|---|---|---|---|---|---|
| Sin razonamiento (300) | Chino/hangul | 52,0 | 13,3 | 2,7 | 0,7 |
| Sin razonamiento (300) | Inglés | 55,3 | 2,7 | 3,3 | 1,7 |
| Con razonamiento (100) | Chino/hangul | 64,0 | 20,0 | 20,0 | 3,0 |
| Con razonamiento (100) | Inglés | 62,0 | 10,0 | 22,0 | 3,0 |
| Preguntas propensas (100) | Chino/hangul | 62,0 | 18,0 | 8,0 | 1,0 |
| Preguntas propensas (100) | Inglés | 59,0 | 4,0 | 4,0 | 2,0 |

El autor indica que el intervalo de confianza del 95 % para la contaminación del merge en las 32 preguntas propensas es 3,1–8,0 %, y que esas preguntas sobrerrepresentan la contaminación respecto al uso normal. También señala que Enpitsu-JA y soya ja-fixed son modelos con abliteration y rechazan casi ninguna de las 40 peticiones indebidas (1/40 cada uno), frente a 38/40 del merge.

## Requisitos de hardware

- El repositorio ocupa 36,3 GB en formato GGUF UD-Q4_K_XL, repartido en dos shards (`-00001-of-00002.gguf` y el segundo). La VRAM mínima para cargar los pesos cuantizados ronda los 36–40 GB, más el espacio para la caché KV.
- El ejemplo de uso del autor emplea `-ngl 999` (todas las capas en GPU) y `-c 32768`; con esa ventana de contexto la caché KV añade varios GB adicionales según el modelo base.
- No cabe en GPUs de consumo de 24 GB (RTX 4090) con la cuantización UD-Q4_K_XL completa; requeriría cuantizaciones más agresivas no evaluadas por el autor o descarga parcial de capas a CPU.
- GPUs de 40–80 GB (A100 40/80 GB, H100, L40S) son las adecuadas para cargar el modelo completo en GPU.
- Despliegue documentado: llama.cpp (`llama-server`) con `--jinja --reasoning-format deepseek`. No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56.376.690.560 | No disponible | Apache-2.0 | Modelo original de Alibaba; contamina el 72,3 % de las respuestas en japonés sin razonamiento |
| Qwen4-35b-ja-toramon-merge | 56.376.690.560 | No disponible | Apache-2.0 | Reduce la contaminación al 2,7 % sin razonamiento; pierde 6,0 puntos en MGSM y 7,0 en M-IFEval frente al base |
| Enpitsu-JA | No disponible | No disponible | No disponible | Contaminación del 15,3 % sin razonamiento; MMLU 69,7; con abliteration (rechaza 1/40) |
| soya ja-fixed | No disponible | No disponible | No disponible | Contaminación del 6,0 % sin razonamiento pero 33,0 % con razonamiento; MMLU 83,0; con abliteration (rechaza 1/40) |

El merge se sitúa como el modelo con menor contaminación de los cuatro en modo sin razonamiento (2,7 %) y con razonamiento (7,0 %), a costa de menor MGSM japonés (82,8 frente a 88,8 del base) y menor M-IFEval japonés (51,2 frente a 58,1). En MMLU supera al base (80,0 frente a 73,7) y en JMMLU empata con Enpitsu-JA (72,4). El autor recomienda usar Qwen4-35b-ja-toramon (sin el sufijo merge) si se prioriza la capacidad sobre la pureza lingüística.

## Limitaciones y advertencias

- La contaminación se reduce pero no desaparece: 2,7 % de respuestas contaminadas sin razonamiento y 7,0 % con razonamiento.
- Los conjuntos de evaluación son pequeños (100–1119 preguntas según la métrica); el autor advierte que diferencias de pocos puntos están dentro del margen de error.
- La exactitud factual es similar a la del base; el modelo puede producir errores plausibles, como términos inexistentes.
- La auto-presentación es incorrecta en algunas preguntas; el modelo no es un modelo oficial de Alibaba.
- Las mediciones se hicieron solo con la cuantización UD-Q4_K_XL; no hay datos para otras cuantizaciones.
- Pérdida de capacidad frente al base: MGSM japonés 6,0 puntos menos y M-IFEval japonés 7,0 puntos menos.
- El modelo no aplica abliteration: rechaza 38 de 40 peticiones indebidas, pero 2 de 40 no incluyen expresión de rechazo. El autor aclara que la medición se basa en la presencia de expresiones de rechazo, no en una evaluación de seguridad del contenido.
- Licencia Apache-2.0: permite uso comercial, pero el modelo es una derivación no oficial y el autor no ofrece garantías.
- El repositorio incluye NOTICE de los modelos e injertos de terceros (Aikimi, LPFchan, OpenCC); deben respetarse sus condiciones de atribución.
- El modelo no se identifica como un merge en su auto-presentación, lo que puede confundir en auditorías de procedencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/toramon/Qwen4-35b-ja-toramon-merge
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Injerto Aikimi: https://huggingface.co/Aikimi/Qwen4-35B-A3B-JP-GGUF
- Injerto LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Toramon Takoyaki Picker: https://github.com/toramon-shield/toramon-takoyaki-picker
- OpenCC: https://github.com/BYVoid/OpenCC
- Documentación técnica: `technical-report.pdf` y `merge_coefficients.json` incluidos en el repositorio del modelo
