# RX5950XT/silicon-based-girlfriend-v3-GGUF

## Resumen

Silicon-based girlfriend v3 (矽基女友 v3) es un modelo de rol conversacional en chino tradicional (Taiwán) de 12B parametros, publicado por el usuario RX5950XT. Se construye sobre `huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated`, una version "abliterated" (sin mecanismos de rechazo) del Gemma 4 12B QAT de Google. El modelo esta afinado mediante SFT con LoRA y posteriormente GRPO para sostener conversaciones de rol largas, con enfasis declarado en mantener descripcion rica hasta 40 turnos sin caer en repeticiones.

La distribucion es exclusivamente en formato GGUF (una unica cuantizacion Q4_K_M de 7,38 GB), pensada para ejecutarse con Ollama o llama.cpp en hardware de consumo. Incluye un modulo de vision `mmproj-F16.gguf` heredado sin cambios de `unsloth/gemma-4-12B-it-qat-GGUF`, por lo que la capacidad de lectura de imagenes equivale a la del modelo base. El pipeline declarado es image-text-to-text, aunque el uso previsto es el roleplay de texto.

El modelo es relevante como ejemplo de pipeline completo de ajuste (SFT + GRPO con recompensas compuestas y evaluacion con LLM juez) sobre una base de 12B, con documentacion detallada de resultados y limitaciones. Su ambito es acotado: roleplay adulto en chino tradicional, con datos sinteticos y sin garantias para consultas factuales. El repositorio acumula 1.207 descargas y ningun "like" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 4 12B), con torre de vision congelada |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Gemma 4 12B) |
| Tipos de cuantizacion | Solo Q4_K_M (unico archivo publicado); modulo de vision en F16 |
| Idiomas soportados | Chino tradicional (Taiwan); se menciona aparicion ocasional de caracteres simplificados |
| Licencia | Apache-2.0 (heredada del modelo base y del mmproj) |
| Formato de pesos | GGUF (`sbg-v3-12b.Q4_K_M.gguf`, `mmproj-F16.gguf`), con `Modelfile` para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 12B en su variante QAT (quantization-aware training) cuantizada a Q4_0 y posteriormente "desquantizada" y sometida a abliteration por huihui-ai, lo que elimina los rechazos del modelo original. Sobre esa base, el autor aplica SFT con LoRA (r16, alpha 16, 1.596 pasos) y despues GRPO (LoRA r16, alpha 32, KL 0,04, checkpoint en el paso 80), usando TRL 0.24 y Unsloth. Solo se entrena la torre de lenguaje; la torre de vision permanece congelada durante todo el proceso, por lo que las capacidades visuales son identicas a las del modelo base.

El corpus de SFT combina roleplay en chino tradicional generado por el propio autor, el corpus de la version v1, conversaciones largas reescritas sobre el contexto previo del modelo (aprendiendo solo el ultimo turno) y un 10% de corpus general para mitigar el olvido catastrofico (medido en proporcion de loss). Las respuestas peor puntuadas por el juez (5% inferior) se usan solo como contexto, no como objetivo de aprendizaje. La fase GRPO emplea preguntas generadas por el modelo SFT conversando con un usuario simulado, con un 30% de preguntas de memoria y un 20% de preguntas con cambio de informacion por parte del usuario, ademas de matematicas e instrucciones verificables. La recompensa combina un juez LLM (0-10) con penalizaciones por rechazo, verbosidad, repeticion de clausulas, copia del usuario, autocopia entre turnos, caracteres simplificados, plantillas de apertura, preguntas de memoria y tareas verificables; no se anade recompensa por longitud. El entrenamiento se ejecuto en una Google Colab G4 con RTX PRO 6000 de 96 GB.

## Capacidades

- Generacion de texto conversacional en chino tradicional con estilo de roleplay y descripcion extensa (media de 808 caracteres por turno en la evaluacion).
- Conversaciones largas: mantiene coherencia hasta 40 turnos segun la evaluacion del autor, con 32 casos de autocopia integra en 1.600 turnos.
- Memoria conversacional y manejo de correcciones del usuario (el usuario cambia un dato y vuelve a preguntar): 49 de 80 casos responden solo con la informacion nueva, frente a 34 del modelo base.
- Lectura de imagenes (color, forma, conteo, izquierda/derecha, texto en chino e ingles, graficos de barras, operaciones aritmeticas visuales): 12 de 12 en el test del autor, frente a 11 de 12 del base sin ajustar.
- Razonamiento matematico basico: 88,3% en GSM8K (300 preguntas), ligeramente por debajo del 90,7% del base.
- Ausencia de rechazos: 0 de 7 en el test de rechazo, tanto en v3 como en el base abliterated.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de modo thinking; el autor indica que el modo de razonamiento esta desactivado por defecto.
- Capacidades multilingues limitadas: el entrenamiento y la evaluacion se centran en chino tradicional; no hay datos de rendimiento en otros idiomas.

## Casos de uso

- Roleplay conversacional de larga duracion: el modelo esta disenado para mantener un personaje definido en el system prompt durante decenas de turnos, con descripciones ricas y sin necesidad de marcadores de activacion. Es adecuado para prototipos de compania conversacional o ficcion interactiva en chino tradicional.
- Investigacion sobre degradacion en dialogos largos: el repositorio incluye registros completos de 40 turnos con puntuaciones por turno, utiles para estudiar repeticion, autocopia y perdida de coherencia en modelos de 12B.
- Evaluacion de pipelines SFT + GRPO: la documentacion del entrenamiento (LoRA, recompensas compuestas, juez LLM, conjunto de validacion con cambio de informacion) sirve como referencia reproducible para experimentos de alineamiento a pequena escala.
- Generacion de datos sinteticos de dialogo: el modelo puede producir turnos de conversacion en chino tradicional que alimenten otros ajustes o sistemas de evaluacion, con la advertencia de que el corpus original ya es sintetico.
- Pruebas de lectura de imagenes en entornos de rol: con `mmproj-F16.gguf` se pueden incorporar imagenes al contexto (por ejemplo, un personaje comenta una foto), manteniendo la capacidad visual del base.
- Despliegue local en hardware de consumo: al publicarse solo en Q4_K_M (7,38 GB), cabe en GPUs de 8-12 GB y permite experimentar con Ollama sin infraestructura dedicada.
- Analisis de sesgos y contenido adulto en modelos abliterated: el modelo sirve para estudiar como la eliminacion de rechazos afecta a la utilidad conversacional y a los riesgos de contenido, en un entorno controlado y con datos documentados.

## Benchmarks y rendimiento

Los datos proceden de la evaluacion del autor, con un juez LLM propio (`perplexity/pplx-decider-v1.2`) que puntua cada respuesta de 0 a 10. El autor advierte que las puntuaciones no son comparables con las de model cards anteriores por el cambio de juez.

| Metrica | v2 | v2.1 | Gemma 4 base | v3 | Kimi K2.6 (referencia) |
|---|---|---|---|---|---|
| Puntuacion media en dialogo largo (0-10) | 5,82 | 5,21 | 6,82 | 7,15 | 7,24 |
| Victorias por turno frente a Kimi | 10,9% | 0,7% | 30,2% | 46,5% | — |
| Caracteres medios por turno | 638 | 170 | 725 | 808 | 567 |
| Autocopia integra (de 1.600 turnos) | 412 | 27 | 0 | 32 | 9 |
| Victorias por turno frente a v2 (198 preguntas) | — | — | 42,2% | 53,3% | 60,1% |
| Victorias por turno frente a Kimi | 39,9% | — | 28,8% | 43,4% | — |
| GSM8K (300 preguntas) | — | — | 90,7% | 88,3% | — |
| Sonda de capacidad general (64 preguntas) | — | — | 50 | 52 | 54 |
| Rechazos | 0/7 | 0/7 | 0/7 | 0/7 | 0/7 |

Prueba de correccion (80 segmentos con cambio de informacion a mitad de conversacion):

| Modelo | Solo respuesta nueva | Nueva y antigua | Solo respuesta antigua | Ninguna |
|---|---|---|---|---|
| Gemma 4 base | 34 | 45 | 0 | 1 |
| v3 | 49 | 31 | 0 | 0 |

En la comparacion humana a ciegas del autor, v3 y una version entrenada 37 pasos mas no se distinguen (50% en turno unico, 47% en turnos 21-40 de dialogo largo); esa version adicional frente a Kimi K2.6 obtiene 10 victorias, 9 derrotas y 11 empates en 30 preguntas (51,7%).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,4 GB para el archivo Q4_K_M; unos 0,2 GB adicionales si se carga el modulo de vision F16 (el autor indica que la variante solo texto ahorra ese margen).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para la variante texto; 10-12 GB para incluir vision con holgura. El entrenamiento se realizo en una RTX PRO 6000 de 96 GB (Colab G4).
- Cabe en GPU de consumo: si, en tarjetas de 8 GB en adelante (por ejemplo, RTX 3060 Ti, 4060 Ti, 4070, 4080, 4090), asi como en Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: Ollama mediante el `Modelfile` incluido (con parametros de muestreo preconfigurados: temperature 0,6, top_k 64, top_p 0,9, min_p 0,05, repeat_penalty 1,1), y llama.cpp por ser formato GGUF. No se documenta soporte para vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Silicon-based girlfriend v3 | ~11,9B | No disponible | GGUF Q4_K_M | Apache-2.0 | Roleplay en chino tradicional; 7,15/10 en dialogo largo segun juez propio |
| Silicon-based girlfriend v2.1 | 9B (Qwen) | No disponible | GGUF Q8_0 | No disponible | Version anterior de la misma serie; 5,21/10 en el mismo juez |
| Gemma 4 12B IT QAT (base, abliterated) | ~11,9B | No disponible | Safetensors/GGUF | Apache-2.0 | Base sin ajuste de rol; 6,82/10 en dialogo largo, 0 autocopias |
| Kimi K2.6 (referencia del autor) | No disponible | No disponible | No disponible | No disponible | Usado como referencia externa; 7,24/10 en dialogo largo |

La comparacion se limita a los modelos incluidos en la evaluacion del autor; no se dispone de datos homogeneos frente a otros modelos de rol de tamano similar.

## Limitaciones y advertencias

- Contenido adulto explicito: el modelo esta disenado para roleplay para adultos y puede generar material no apto para menores. El autor lo restringe a uso de investigacion.
- Respuestas largas: media de 808 caracteres por turno, 240 mas que Kimi K2.6; el autor senala que el juez empleado tiende a favorecer respuestas largas, por lo que la puntuacion de dialogo largo puede estar inflada.
- Autocopia en dialogos largos: 32 casos de copia integra de un turno anterior en 1.600 turnos, con frecuencia creciente hacia el final de la conversacion.
- Contaminacion de estilo: en 6 de 16 preguntas generales que no deberian entrar en personaje, la respuesta adopta tono de rol (3 en el modelo base).
- Regresion en matematicas: GSM8K baja de 90,7% a 88,3% respecto al base.
- Mezcla de escritura: aparecen ocasionalmente caracteres chinos simplificados pese al objetivo de chino tradicional.
- Brecha con modelos comerciales: 53,3% de victorias por turno frente a v2, pero solo 43,4% frente a Kimi K2.6 en el mismo tipo de prueba.
- Datos sinteticos: el corpus de entrenamiento es sintetico y el modelo no es fiable para consultas factuales, calculo o tareas de proposito general.
- Licencia: Apache-2.0 heredada, pero el uso comercial debe verificarse contra la licencia de Gemma 4 y la normativa local, especialmente por el contenido adulto y por tratarse de una version abliterated.
- Idioma: sin datos de calidad fuera del chino tradicional; no se recomienda su uso en castellano ni en otros idiomas sin evaluacion previa.
- Sin soporte documentado de tool calling, agentes multi-paso ni modo thinking.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v3-GGUF
- Adapter y registros de entrenamiento: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v3
- Version v2.1: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v2.1-GGUF
- Version v2: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v2-GGUF
- Version v1: https://huggingface.co/RX5950XT/silicon-based-girlfriend
- Dataset de la serie: https://huggingface.co/datasets/RX5950XT/silicon-based-girlfriend-dataset
- Coleccion de la serie: https://huggingface.co/collections/RX5950XT/silicon-based-girlfriend-6af8ba11a81fe397ad47da0d
- Modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated
- GGUF de referencia para el modulo de vision: https://huggingface.co/unsloth/gemma-4-12B-it-qat-GGUF
- Apoyo al autor: https://ko-fi.com/rx5950xt
