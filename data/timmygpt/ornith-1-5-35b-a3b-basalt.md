# timmyGPT/Ornith-1.5-35B-A3B-Basalt

## Resumen

Ornith-1.5-35B-A3B-Basalt es una conversion comunitaria del modelo Ornith-1.5-35B-A3B de ornith-ai, empaquetada en un unico fichero para el motor de inferencia local Basalt. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (segun la nomenclatura A3B), derivado de la geometria de Qwen3.6-35B-A3B: 40 capas y tamano oculto de 2048. El modelo base se convirtio a partir del checkpoint NVFP4 oficial de Ornith.

La relevancia de esta ficha reside en que permite ejecutar un modelo MoE de 35B con vision, ventana de contexto de hasta 262.144 tokens y decodificacion especulativa (MTP drafter integrado) en una unica GPU NVIDIA Blackwell de 24 GB o mas, con todos los pesos residentes en la tarjeta y una API compatible con OpenAI y Anthropic. Es una opcion interesante para despliegues locales en hardware Blackwell (sm_120) que necesitan contexto muy largo y cuantizacion NVFP4 nativa.

La licencia es MIT, heredada del modelo original, y el fichero pesa 22,3 GB (20,7 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen35moe), 40 capas, hidden size 2048 |
| Parametros totales | 35B (aproximado, segun nomenclatura del nombre) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | Hasta 262.144 tokens (por defecto 8.192; configurable con `--max-context`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, experto compartido y cabeza de salida), FP8 (proyecciones por capa); cache KV en int8 o nvfp4 opcional |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (fichero unico autocontenido con pesos, tokenizador, plantilla de chat, torre de vision y drafter MTP) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5 MoE (etiqueta `qwen35moe`) con 40 capas y tamano oculto de 2048, coincidiendo con la geometria de Qwen3.6-35B-A3B. Cada capa dispone de 256 expertos enrutados con top-8 activacion, ademas de un experto compartido. El fichero Basalt almacena los expertos enrutados en NVFP4 (codigos y escalas, con una escala por tensor al final de cada blob), las proyecciones por capa en FP8, y el experto compartido y la cabeza de salida en NVFP4. La torre de vision se conserva tal cual del checkpoint original, y el drafter MTP (multi-token prediction) del propio modelo se incluye para decodificacion especulativa, con sus expertos BF16 redondeados a NVFP4 en la GPU.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La conversion fue realizada con el conversor de Basalt sobre el checkpoint NVFP4 `ornith-ai/Ornith-1.5-35B-A3B-NVFP4` (revision `94e431d9`). Se advierte que no existe una referencia BF16 construida para este modelo, y que es obligatorio usar Basalt 0.11.0 o superior, que incluye el arreglo del experto compartido del PR #3962 (sin el, la ruta de prompt escala dos veces el experto compartido NVFP4, con una KL media de aproximadamente 0,2 entre filas de prompt y filas decodificadas, frente a 0,01 con el arreglo).

## Capacidades

- Generacion de texto en conversacion multi-turno con contexto de hasta 262.144 tokens.
- Capacidades de vision: el fichero incluye la torre de vision del modelo original.
- Decodificacion especulativa mediante drafter MTP integrado, con verificacion de tokens borrador para preservar la salida del modelo (`--spec 0` lo desactiva).
- Salida estructurada: el motor Basalt reporta una tasa de aceptacion del drafter del 74,9% en structured output, lo que indica soporte efectivo para generacion restringida.
- Capacidades multilingues: no disponible (idiomas no especificados en la informacion).
- Soporte de tool calling y agentes: no disponible explicitamente en la informacion proporcionada.
- Modo de razonamiento ("thinking"): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de conversacion local de contexto largo: con hasta 262.144 tokens de ventana, el modelo puede mantener conversaciones extensas o procesar documentos completos en una sola GPU Blackwell de 24 GB.
- Procesamiento de documentos extensos con vision: al incluir la torre de vision y contexto largo, permite analizar conjuntos de imagenes y texto (por ejemplo, informes con figuras) sin fragmentar el contexto.
- Generacion de codigo con salida estructurada: la tasa de aceptacion del drafter del 74,9% en structured output lo hace util para generar JSON, configuraciones o codigo con esquemas estrictos en pipelines locales.
- Despliegue como servicio compatible con OpenAI/Anthropic: Basalt expone una API compatible, lo que permite sustituir endpoints en aplicaciones existentes sin cambiar el cliente.
- Inferencia de baja latencia en workstation: con 291-371 tok/s de decodificacion en una RTX PRO 4000 Blackwell de 24 GB, es apto para prototipado interactivo y tareas de generacion en tiempo real moderado.
- Procesamiento de prompts masivos: con 11.230 tok/s de lectura de prompt en 16K tokens, resulta adecuado para escenarios de resumen o extraccion sobre entradas grandes por lotes.
- Desarrollo y evaluacion de tecnicas de cuantizacion NVFP4: el paquete sirve como caso de referencia para estudiar el impacto de NVFP4/FP8 en un MoE de 35B en hardware Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento medidos son los de velocidad del motor Basalt, ejecutados con `basalt-bench --seed 7` en una RTX PRO 4000 Blackwell (24 GB) a 145 W, con todos los pesos en la tarjeta y el drafter MTP en su configuracion por defecto:

| Prueba | tok/s | Aceptacion del drafter |
|---|---:|---:|
| Lectura de prompt, 16K tokens | 11.230 | - |
| Decodificacion, conversacion | 291 | 64,5% |
| Decodificacion, salida estructurada | 371 | 74,9% |
| Decodificacion, prosa | 264 | 58,7% |

## Requisitos de hardware

- VRAM: el fichero ocupa 22,3 GB (20,7 GiB) y el autor indica una unica tarjeta Blackwell de 24 GB o mas, con todos los pesos residentes en la GPU. La cache KV puede reducirse con `--kv int8` o `--kv nvfp4`.
- GPU recomendadas: NVIDIA Blackwell con capacidad de computo sm_120; el autor cita expresamente RTX PRO 4000 Blackwell (24 GB). No se admiten modos multi-GPU para este modelo (el motor los rechaza).
- GPU de consumo: requiere arquitectura Blackwell; no es compatible con generaciones anteriores por la dependencia de sm_120.
- Opciones de despliegue: exclusivamente el motor Basalt (version 0.11.0 o una compilacion posterior con `-DBASALT_MODELS=qwen35moe`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion.
- Latencia y throughput: segun la tabla de velocidad anterior (264-371 tok/s de decodificacion; 11.230 tok/s de lectura de prompt a 16K tokens en una RTX PRO 4000 Blackwell).

## Comparativa con modelos similares

| Modelo | Parametros totales/activos | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Basalt (esta ficha) | ~35B / ~3B (MoE) | Hasta 262.144 tokens | 264-371 tok/s en RTX PRO 4000 Blackwell | MIT | Fichero Basalt en Hugging Face |
| ornith-ai/Ornith-1.5-35B-A3B | 35B / 3B (MoE) | No disponible | No disponible | MIT | Checkpoint original en Hugging Face |
| ornith-ai/Ornith-1.5-35B-A3B-NVFP4 | 35B / 3B (MoE) | No disponible | No disponible | MIT | Checkpoint NVFP4 origen de la conversion |
| Qwen3.6-35B-A3B | 35B / 3B (MoE) | No disponible | No disponible | No disponible | Modelo de referencia con la misma geometria (40 capas, hidden 2048) |

Los unicos modelos comparables documentados en la informacion son el modelo base de Ornith y su variante NVFP4. La comparacion con Qwen3.6-35B-A3B se limita a la coincidencia de forma (el registro de Basalt identifica el fichero como Qwen3.6-35B-A3B por su geometria); no hay datos de rendimiento ni licencia disponibles para esa comparacion.

## Limitaciones y advertencias

- Es una conversion comunitaria, no un lanzamiento oficial de Ornith ni de Basalt.
- Requiere Basalt 0.11.0 o posterior especificamente compilado con `-DBASALT_MODELS=qwen35moe`: las compilaciones por defecto posteriores a 0.11.0 excluyen esta arquitectura.
- Sin Basalt 0.11.0 (arreglo del PR #3962), la ruta de prompt escala dos veces el experto compartido NVFP4 y degrada la coherencia (KL media de ~0,2 frente a ~0,01).
- No existe referencia BF16 construida para este modelo, por lo que no hay verificacion numerica completa frente a un baseline en precision completa.
- Compatibilidad restringida a GPUs NVIDIA Blackwell (sm_120); los modos multi-GPU estan rechazados para este modelo.
- Idiomas soportados no documentados; no se puede garantizar el comportamiento multilingue sin evaluacion propia.
- No hay informacion sobre sesgos, riesgo de alucinacion, tool calling ni modo de razonamiento; en produccion conviene evaluar estos aspectos antes de desplegar.
- La licencia MIT del modelo base se hereda en este repackaging; el motor Basalt tambien es MIT.
- Solo 195 descargas y 0 likes en el momento de la consulta; es un artefacto poco validado por la comunidad.
- El registro de Basalt informa el modelo como `Qwen3.6-35B-A3B` por su forma, lo que puede confundir en registros y trazabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/timmyGPT/Ornith-1.5-35B-A3B-Basalt
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Checkpoint NVFP4 original: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-NVFP4
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/main/LICENSE
- Motor Basalt: https://github.com/jesdga95/basalt
- Pull request del arreglo del experto compartido: https://github.com/jesdga95/basalt/pull/3962
