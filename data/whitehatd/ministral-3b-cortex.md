# WhitehatD/Ministral-3B-Cortex

## Resumen

Ministral-3B-Cortex es un ajuste fino de Ministral-3-3B-Instruct-2512-BF16 (Mistral AI) desarrollado por WhitehatD para responder preguntas sobre conversaciones pasadas de un usuario, es decir, actúa como "lector de memoria" de un sistema de memoria local para agentes de programación llamado crag. Se entrenó para la competición White Circle Halo, pista `ft-mistral`, con el framework Halo. El problema que resuelve es el de recuperar y razonar sobre información distribuida en muchas sesiones previas sin exceder el contexto disponible en un portátil.

La propuesta es deliberadamente compacta: 3,85 mil millones de parámetros totales, contexto de 16.384 tokens, licencia Apache 2.0 y una versión GGUF de 4 bits de 2,0 GB. El modelo no intenta razonar extensamente: genera una justificación breve (una mediana de unos 124 tokens por respuesta) y termina con una línea `Answer:`. Para aritmética de fechas delega en una herramienta externa mediante etiquetas `date`.

Su relevancia actual es empírica: sobre LongMemEval-500 pasa de 58,7 % del modelo base a 79,5 %, y sobre LoCoMo de 65,4 % a 74,8 %, manteniendo capacidades generales cercanas al base gracias a una media de pesos WiSE-FT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral, campo `mistral3` en los metadatos; el modelo base usa llama_4_scaling en las queries) |
| Parametros totales | 3.849.090.048 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 16.384 tokens en entrenamiento y evaluacion; soporte por encima requiere configurar `llama_4_scaling` en vLLM |
| Tipos de cuantizacion | 4 bits en la variante GGUF Ministral-3B-Cortex-GGUF (2,0 GB); pesos completos en safetensors BF16 |
| Idiomas soportados | Ingles (etiqueta `en`; no se declaran otros idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 15,4 GB); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-3B-Instruct-2512-BF16 y se ajusta a texto completo (full fine-tune) con SFT de Halo SFT (`scripts/training/sft.py`, configuracion `crag-memory/configs/ministral3-3b-memory-sft-v17.yaml`). El entrenamiento consistió en una época sobre 20.432 ejemplos del dataset WhitehatD/ministral-cortex-memory-sft, con tasa de aprendizaje 1e-5 y planificador coseno, batch efectivo de 32, secuencias de hasta 16.384 tokens, semilla 42 y 626 pasos sobre una única H200 en Modal. No se documenta RLHF ni DPO.

La innovacion técnica destacable es el uso de WiSE-FT: los pesos entrenados se promedian con los del base a un factor de 0,6, lo que preserva las capacidades de matemáticas y conocimiento general del modelo original (GSM8K 83,78 frente a 85,75 del base; MMLU-Pro 45,88 frente a 47,61). El modelo se entrena para emitir una línea `Answer:` final y, cuando necesita aritmética de fechas, escribir una llamada como `<date>2023-05-22 - 14 days</date>` que el arnés resuelve y le devuelve el resultado antes de continuar la generación. Tras ocho llamadas o una repetición, la herramienta se desactiva y el modelo debe responder con lo que tenga.

## Capacidades

- Razonamiento sobre memoria conversacional: respuesta a preguntas de tipo single-session, multi-session, actualizacion de conocimiento, temporal y preferencias del usuario.
- Razonamiento temporal asistido: extrae fechas y delega el cálculo en la herramienta `date` en lugar de contar días él mismo.
- Generación de texto conversacional en ingles, con justificación breve antes de la línea `Answer:`.
- Aritmética de fechas mediante protocolo de etiquetas `date` interpretado por el arnés cliente.
- Capacidades generales heredadas del base: matemáticas básicas (GSM8K 83,78) y conocimiento general (MMLU-Pro 45,88), aunque inferiores al base en matemáticas y ligeramente superiores en ARC-Challenge e IFEval prompt-level strict.
- Sin capacidades declaradas de visión, audio, tool calling genérico ni agentes multipaso; la única herramienta soportada explícitamente es la de fechas.

## Casos de uso

- Memoria persistente para agentes de programación: crag usa Cortex para leer sesiones previas almacenadas localmente y responder preguntas del asistente sobre decisiones, ficheros o preferencias del usuario. Con 16.384 tokens y cuantizacion 4 bits cabe en un portátil.
- Búsqueda de decisiones pasadas en documentación de trabajo: el cliente inyecta las sesiones relevantes bajo encabezados `### Session on <fecha>` dentro de `<memory>` y el modelo responde usando solo ese material, lo que reduce alucinaciones fuera de contexto.
- Preguntas de actualización de conocimiento: cuando un dato cambia entre sesiones, el modelo prioriza la última version; este es el tipo donde mejora más (92,3 % frente a 57,7 % del base en LongMemEval knowledge-update).
- Razón temporal intra y multi-sesión: recuperar cuándo ocurrió algo o cuánto tiempo pasó, con la herramienta `date` en el harness para la aritmética; mejora de 72,2 % frente a 47,4 % en LongMemEval temporal y de 69,2 % frente a 34,1 % en LoCoMo temporal.
- Asistente personal de notas locales: resumen de preferencias y datos del usuario acumulados en un historial extenso, integrado en aplicaciones de escritorio con llama.cpp u Ollama.
- Anonimización/lectura de registros privados: al ser un modelo pequeño ejecutable en local y con licencia Apache 2.0, resulta apto para escenarios donde el historial no puede salir de la máquina.
- Evaluación comparativa de memoria: el repositorio incluye `crag-memory/eval/memory_eval.py` y un explorador con las 500 preguntas de LongMemEval y las respuestas de ambos modelos, útil para reproducir el protocolo `date-recovery-v4`.

## Benchmarks y rendimiento

Todos los datos proceden del propio autor, con el comando `crag-memory/eval/memory_eval.py` (protocolo `date-recovery-v4`), juicio con gpt-oss-120b a esfuerzo de razonamiento medio, temperatura 0, mismo prompt, misma herramienta de fecha y 16.384 tokens para base y ajuste; cada cifra es la media de tres ejecuciones.

| Benchmark | Base 3B | Cortex |
|---|---|---|
| LongMemEval-500 | 58,7 % | 79,5 % |
| LongMemEval (300 preguntas fuera del conjunto de desarrollo) | 63,6 % | 80,9 % |
| LongMemEval knowledge-update | 57,7 % | 92,3 % |
| LongMemEval temporal reasoning | 47,4 % | 72,2 % |
| LoCoMo-1540 (categorías 1 a 4) | 65,4 % | 74,8 % |
| LoCoMo temporal | 34,1 % | 69,2 % |

| Preguntas por tipo | N | Base | Cortex |
|---|---|---|---|
| LongMemEval multi-session | 133 | 43,9 % | 69,7 % |
| LongMemEval single-session preference | 30 | 56,7 % | 63,3 % |
| LongMemEval single-session user | 70 | 84,8 % | 91,0 % |
| LongMemEval single-session assistant | 56 | 91,1 % | 96,4 % |
| LoCoMo single-hop | 841 | 85,9 % | 88,6 % |
| LoCoMo open-domain | 96 | 47,2 % | 41,3 % |
| LoCoMo multi-hop | 282 | 46,5 % | 51,3 % |

Otros datos de la model card:

- Comparación en LongMemEval-500: Qwen3-4B-Instruct-2507 348, granite-4.2-3b 308, gemma-4-E4B 308, Phi-4-mini 229; con modo de pensamiento y sin herramienta de fecha, Qwen3.5-4B 438 y Ministral-3-3B-Reasoning 357 (Cortex obtiene 404, 395 y 393 en tres ejecuciones; su mediana de tokens por respuesta es de unos 124 frente a unos 1.700 de Qwen3.5-4B).
- Capacidades generales (lm-evaluation-harness 0.4.13, base frente a Cortex): GSM8K 85,75 frente a 83,78; MMLU-Pro 47,61 frente a 45,88; ARC-Challenge 83,79 frente a 85,58; IFEval prompt-level strict 44,55 frente a 49,72.
- Con el mismo arnés y dos ejemplos resueltos del entrenamiento, el base llega a 62,1 % en LongMemEval, de modo que la mejora no se explica solo por prompt.
- Intervalo de confianza pareado al 95 % para Cortex menos base: 16,5 a 25,1 puntos en LongMemEval y 7,1 a 11,5 en LoCoMo.

## Requisitos de hardware

- Pesos sin cuantizar: el repositorio de safetensors ocupa 15,4 GB; el modelo base se distribuye en BF16, por lo que la inferencia BF16 requiere aproximadamente 8 GB de VRAM más el overhead de activaciones y KV cache para 16.384 tokens.
- La variante GGUF de 4 bits de Ministral-3B-Cortex-GGUF ocupa 2,0 GB y es la que el autor usa para obtener 404 de 500 en LongMemEval con llama.cpp.
- Por tamaño (3,85 mil millones de parámetros) cabe en GPU de consumo con cuantizacion de 4 a 8 bits; con FP16/BF16 también entra en tarjetas de 16 GB o superiores (RTX 4080/4090 y similares).
- Despliegue: vLLM (con `continue_final_message` para el bucle de la herramienta de fecha; por encima de 16.384 tokens de contexto debe pasarse `--hf-overrides '{"text_config":{"llama_4_scaling":{"original_max_position_embeddings":16384,"beta":0.1}}}'`) o llama-server con la ruta `/completion` sobre el prompt renderizado, además de cuantizaciones GGUF compatibles con llama.cpp.
- Latencia y throughput: no disponible; el modelo base se entrenó en una única H200 en Modal y la model card no publica latencias ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LongMemEval-500 (media de 3) | Licencia | Notas |
|---|---|---|---|---|---|
| Ministral-3B-Cortex | 3,85 B | 16.384 | 404, 395 y 393 | Apache 2.0 | Ajuste de memoria; respuestas de ~124 tokens |
| Ministral-3-3B base | 3,85 B | 16.384 | 294, 292 y 295 | Apache 2.0 | Referencia sin ajuste de memoria |
| Qwen3-4B-Instruct-2507 | 4 B | no disponible | 348 | no disponible | Respuesta directa con el mismo comando |
| Qwen3.5-4B (pensamiento) | no disponible | hasta 32.768 en la evaluacion | 438 | no disponible | Modo de pensamiento; ~1.700 tokens por respuesta |
| granite-4.2-3b | 3 B | no disponible | 308 | no disponible | Respuesta directa |
| gemma-4-E4B | no disponible | no disponible | 308 | no disponible | Respuesta directa |
| Phi-4-mini | no disponible | no disponible | 229 | no disponible | Respuesta directa |
| Ministral-3-3B-Reasoning | 3,85 B | no disponible | 357 | no disponible | Modo de pensamiento, sin herramienta de fecha |

## Limitaciones y advertencias

- Modelo en ingles: la etiqueta de idioma es solo `en`; en castellano u otros idiomas no hay evaluacion ni garantia de comportamiento.
- Sin visión, audio ni tool calling general: la única herramienta soportada es la de aritmética de fechas, y requiere que el cliente implemente el bucle de reaparición (por ejemplo `chat_with_date_recovery` de `crag-memory/openai_chat.py`).
- Dependencia de la herramienta de fecha: sin ella el modelo sigue respondiendo, pero sus fechas son menos fiables; en las evaluaciones, alrededor de 23 respuestas por ejecución necesitaron el mecanismo de parada obligatoria, frente a unas 63 del base.
- Degradacion en conocimiento general y matemáticas: GSM8K y MMLU-Pro bajan respecto al base (83,78 frente a 85,75 y 45,88 frente a 47,61), aunque ARC-Challenge e IFEval suben.
- Peor resultado en LoCoMo open-domain (41,3 % frente a 47,2 % del base), lo que sugiere que el ajuste puede penalizar preguntas abiertas fuera del patron de memoria.
- Riesgo de alucinación cuando la memoria es insuficiente o contradictoria; el prompt pide usar solo la memoria, pero el cumplimiento no está garantizado.
- Longitud de contexto limitada a 16.384 tokens: historiales más largos requieren seleccionar o resumir sesiones; superar el límite en vLLM exige configurar `llama_4_scaling`.
- Resultados proceden de un único protocolo (¡date-recovery-v4`) y un único juez (gpt-oss-120b), sin replicación independiente; las cifras son medias de tres ejecuciones.
- Licencia Apache 2.0, por lo que el uso comercial está permitido siempre que se cumplan sus términos habituales (conservar avisos de licencia y atribución).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WhitehatD/Ministral-3B-Cortex
- Variante GGUF: https://huggingface.co/WhitehatD/Ministral-3B-Cortex-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/WhitehatD/ministral-cortex-memory-sft
- Modelo base: mistralai/Ministral-3-3B-Instruct-2512-BF16 (referenciado en los metadatos del Hub)
- Blog del autor: https://cortex.crag.sh
- Explorador de LongMemEval: https://cortex.crag.sh/explorer
- Proyecto crag: https://crag.sh
- Repositorio de Halo: https://github.com/whitecircle/halo
- Repositorio del autor: https://github.com/WhitehatD/halo (rama `work`, carpeta `crag-memory/`)
