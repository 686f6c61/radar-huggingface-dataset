# pacyuzu/kinyamath-qwen3-4b

## Resumen

Kinyamath-qwen3-4b es un ajuste fino de Qwen3-4B-Instruct-2507 orientado a resolver problemas de matematicas de primaria redactados en kinyarwanda y a explicar cada paso en ese mismo idioma. Lo desarrolla pacyuzu (equipo liderado por @pacyuzu16) en el marco de la competicion White Circle Halo, pista ft-hf. El modelo parte de un SFT previo sobre el mismo backbone y anade una etapa de GRPO en linea que premia la respuesta correcta y la calidad del kinyarwanda.

El problema que aborda es concreto: los modelos multilingues genericos rinden muy mal en matematicas en kinyarwanda. Segun la model card, Qwen3-4B-Instruct-2507 sin ajustar acierta solo un 3,2% en AfriMGSM-kin y responde en kinyarwanda en el 20,3% de los casos. Este ajuste eleva el acierto al 43,6% manteniendo la respuesta en kinyarwanda en el 97,7% de las ocasiones, con 4.022 millones de parametros y licencia Apache 2.0.

Es relevante porque demuestra que un modelo denso de 4B, con un pipeline de traduccion filtrada y RL con recompensa de idioma, puede cubrir una lengua de bajos recursos sin sacrificar del todo el rendimiento en ingles. La salida termina siempre con la respuesta numerica dentro de `\boxed{}`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajustado sobre Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; el repo ocupa 32,2 GB) |
| Idiomas soportados | kinyarwanda (rw) y ingles (en) |
| Licencia | Apache 2.0 (con caveat sobre los datos de entrenamiento, ver limitaciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3, derivado de Qwen3-4B-Instruct-2507 mediante dos etapas de ajuste. La etapa 1 es un SFT sobre 10.651 filas en kinyarwanda (5.359 problemas GSM8K traducidos con facebook/nllb-200-3.3B y 5.292 reformulaciones de MetaMathQA traducidas y filtradas) mezcladas con 5.359 filas de GSM8K en ingles, durante 2 epocas con learning rate 2e-5 en una H100. El filtro de traduccion solo conserva una frase si preserva todos los numeros y se detecta como kinyarwanda.

La etapa 2 aplica GRPO en linea durante 300 pasos partiendo del checkpoint SFT, con 8 muestras por pregunta y learning rate 1e-6. La recompensa combina el acierto de la respuesta con 0,5 veces la puntuacion `language` de Halo para kinyarwanda, de modo que el modelo no solo acierte sino que explique en el idioma correcto. El entrenador corrio en una H100 y el servidor de rollout vLLM de Halo en otra, sincronizando pesos por NCCL en cada paso; el proceso completo duro unos 35 minutos en Modal. Los hiperparametros se eligieron sobre un conjunto de validacion de 223 preguntas de entrenamiento de GSM8K traducidas con Gemini, nunca sobre los conjuntos de evaluacion.

## Capacidades

- Razonamiento matematico de nivel de primaria (problemas tipo GSM8K) con explicacion paso a paso.
- Generacion de texto conversacional en kinyarwanda e ingles.
- Salida estructurada: la respuesta final se emite como numero dentro de `\boxed{}`, lo que facilita el parseo automatico.
- Cumplimiento de un system prompt especifico que fija idioma de explicacion y formato de respuesta.
- Capacidad de mantener la respuesta en kinyarwanda de forma consistente (97,7% de las respuestas en la evaluacion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso mas alla de la resolucion de un problema: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Tutoria de matematicas en kinyarwanda: el modelo recibe un problema escolar y devuelve la resolucion paso a paso en kinyarwanda, adecuado para plataformas educativas dirigidas a Ruanda.
- Correccion automatica de ejercicios: gracias al formato `\boxed{}`, un corrector puede extraer la respuesta numerica y compararla con la solucion de referencia sin postprocesado complejo.
- Generacion de material didactico: producir soluciones explicadas a partir de enunciados para alimentar bancos de ejercicios en kinyarwanda.
- Asistente conversacional bilingue rw/en en entornos escolares, usando el system prompt entrenado para fijar el idioma de salida.
- Evaluacion comparativa de modelos en lenguas de bajos recursos: sirve como referencia de ajuste eficiente (4B, dos etapas, menos de una hora de computo en dos H100) para otros idiomas.
- Despliegue en infraestructura modesta: con 4B parametros y pesos en safetensors, es candidato a servirse con vLLM o llama.cpp en una unica GPU, aunque la cuantizacion concreta no esta documentada.
- Investigacion en RL con recompensa de idioma: el pipeline SFT + GRPO con recompensa de Halo es replicable para otras lenguas de bajos recursos.

## Benchmarks y rendimiento

Resultados publicados en la model card (medias de 3 semillas de muestreo, temperatura 0,7, top_p 0,95, maximo 1024 tokens nuevos):

| Modelo | AfriMGSM-kin (acierto) | Correcto y en kinyarwanda | Respuestas en kinyarwanda | Problemas nuevos con contexto ruandes, acierto |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 | 3,2% | 1,6% | 20,3% | 29,0% |
| Kinyamath SFT solo (v1-sft) | 33,9% | 31,6% | 93,7% | 90,4% |
| Kinyamath SFT + GRPO (v2-grpo) | 39,5% | 39,2% | 98,5% | 94,4% |
| Este modelo | 43,6% | 43,6% | 97,7% | 98,0% |

GSM8K en ingles (500 problemas de test, respuesta `\boxed{}` debe coincidir): 90,4% para el modelo base, 8,2% para el modelo solo SFT y 82,0% para este modelo. AfriMGSM-kin corresponde a los 250 problemas de test de kinyarwanda traducidos por humanos de `masakhane/afrimgsm`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.022 millones de parametros, en fp16 requiere aproximadamente 8 GB de pesos mas overhead de activaciones y KV cache.
- GPU recomendadas: el entrenamiento uso H100; para inferencia, cualquier GPU con al menos 16 GB de VRAM en fp16 resulta holgada.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080, 4090, etc.) en fp16; con cuantizacion a 8 o 4 bits cabria en GPUs de 8 GB, aunque los artefactos cuantizados no estan publicados en la informacion disponible.
- Opciones de despliegue: vLLM (usado en el rollout de entrenamiento), llama.cpp u Ollama mediante conversion a GGUF, y TGI; no se documentan recetas oficiales para estos ultimos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AfriMGSM-kin | GSM8K ingles | Licencia |
|---|---|---|---|---|---|
| Kinyamath-qwen3-4b (este) | 4,02B | no disponible | 43,6% | 82,0% | Apache 2.0 |
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | 3,2% | 90,4% | Apache 2.0 |
| Kinyamath-qwen3-4b-sft (v1) | ~4B | no disponible | 33,9% | 8,2% | Apache 2.0 |

No se dispone de datos de otros ajustes especializados en kinyarwanda en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- El texto de entrenamiento es traduccion automatica, por lo que el registro linguistico es mas estrecho que el kinyarwanda natural.
- El rendimiento en matematicas en ingles cae del 90,4% del base al 82,0%; el chat general no se midio.
- Riesgo de alucinacion en problemas fuera de la distribucion de GSM8K o con enunciados que no sigan el patron entrenado.
- El modelo espera un system prompt concreto; usarlo sin el puede degradar el formato de salida y el idioma de la explicacion.
- Los datos derivan de salidas de NLLB-200, cuya licencia es CC-BY-NC-4.0; aunque los pesos se publican como Apache 2.0, conviene revisar esa restriccion antes de un uso comercial.
- Cobertura limitada a kinyarwanda e ingles; no se documenta soporte para otras lenguas.
- No hay informacion sobre sesgos especificos ni sobre la longitud de contexto soportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pacyuzu/kinyamath-qwen3-4b
- Modelo base SFT: https://huggingface.co/pacyuzu/kinyamath-qwen3-4b-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/pacyuzu/kinyamath-gsm8k-rw
- Repositorio Halo: https://github.com/whitecircle/halo
- Scripts y configuraciones: https://github.com/pacyuzu16/halo/tree/work/scripts/kinyamath
- Dataset AfriMGSM: https://huggingface.co/datasets/masakhane/afrimgsm
