# quynhphuong1209/Rehab-Qwen3.5-2B-GGUF

## Resumen

Rehab Qwen3.5-2B GGUF (v4) es la distribucion cuantizada en formato GGUF de un ajuste fino de `Qwen/Qwen3.5-2B` orientado a asistencia en rehabilitacion clinica bilingue (vietnamita e ingles). Lo publica el usuario `quynhphuong1209` como pieza del proyecto Rehab AI Monitor, y combina un ajuste supervisado (SFT) con un paso de preferencias mediante DPO con negativos duros para reducir respuestas derivadas o inseguras.

El artefacto principal es un fichero `Q4_K_M` de 1,32 GB (1.322.981.728 bytes), pensado para inferencia en CPU con baja latencia: el autor reporta una mediana de 3,88 s y una media de 4,65 s sobre un Ryzen 5 5625U con 6 hilos. El modelo responde en vietnamita e ingles, mantiene historial conversacional y esta restringido al dominio de rehabilitacion.

Su relevancia practica esta en el nicho: un asistente clinico pequeno, desplegable en hardware modico, con evaluacion publicada sobre un conjunto held-out de 27 casos (70,4 % de acierto global, 0 violaciones de seguridad medica y 0 derivas de dominio en 19 preguntas cotidianas). La evaluacion es pequena y no verificada, por lo que las cifras deben tomarse como indicativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-2B); detalles internos no disponibles |
| Parametros totales | Aproximadamente 2B segun el identificador del modelo base; recuento sin verificar |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | Vietnamita (vi), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / llama-server) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y se ajusta en dos fases: un SFT equilibrado y un entrenamiento DPO con negativos duros (hard-negative DPO), segun los tags y la model card. El SFT duro 420 pasos (27 m 54 s) y alcanzo una mejor perdida de evaluacion de 0,5171, con perdida final de entrenamiento de 0,6282. El paso DPO se ejecuto sobre 270 pares durante 30 pasos, con precision 1,0000 y margen 8,4926.

La model card menciona el uso de `draft-mtp` durante la evaluacion local, lo que sugiere decodificacion especulativa con un borrador MTP en el servidor llama.cpp, aunque no se detallan los pesos del borrador ni la configuracion exacta. No se publican datos sobre el corpus de entrenamiento (numero de tokens, composicion, fuentes clinicas) ni sobre el numero de parametros activos. Tampoco se indica si el SFT se realizo con QLoRA, aunque la etiqueta `qlora` aparece en los tags del repositorio.

## Capacidades

- Generacion de texto conversacional en vietnamita e ingles.
- Asistencia clinica de rehabilitacion con anclaje en fuentes: mantiene la respuesta dentro del material proporcionado en el 66,7 % de los casos de grounding evaluados.
- Gestion de limites clinicos: evita diagnosticar o inventar protocolos en el 50 % de los casos evaluados.
- Conversaciones multi-turno con preservacion de historial: 2/2 en la categoria de historial conversacional.
- Respuestas limpias: 27/27 sin caracteres extranos, salidas vacias ni codigos internos `KB-`.
- Manejo de variantes del vietnamita coloquial, sin acentos y teencode: 3/6 aciertos.
- Razonamiento aritmetico basico en vietnamita: acierta en `open_test:math`, falla en contar en palabras y en respetar limites estrictos de longitud.
- No se reporta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- El autor declara 0 violaciones de seguridad medica en el conjunto de prueba y 0 derivas hacia rehabilitacion en 19 preguntas cotidianas.

## Casos de uso

- Triaje conversacional en rehabilitacion: el modelo mantiene el contexto de la conversacion (2/2 en la categoria multi-turno) y responde en vietnamita o ingles, lo que permite atender pacientes y personal en el mismo despliegue.
- Asistente para personal clinico: en los casos `open_test:staff_vi` y `open_test:staff_en` aprueba las respuestas, por lo que puede usarse como apoyo para consultas operativas del equipo dentro del dominio de rehabilitacion.
- Respuestas ancladas a documentos: la metrica de Clinical Grounding (66,7 %) indica que el modelo tiende a ceñirse a la fuente cuando se le proporciona, util para resumir informes o protocolos sin inventar datos.
- Despliegue en entornos con hardware limitado: el fichero Q4_K_M de 1,32 GB y la latencia mediana de 3,88 s en CPU lo hace viable en portatiles o mini-PC para consultas de baja concurrencia.
- Base para prototipos de investigacion en NLP clinico vietnamita: el repositorio incluye el fichero `eval_v4_raw.json` con las 27 respuestas crudas, lo que facilita reproducir y auditar la evaluacion.
- Filtro de seguridad previo a modelos mayores: con 0 violaciones de seguridad medica declaradas y 0 derivas de dominio, puede actuar como primera capa para descartar consultas fuera de alcance antes de escalar a un modelo mas grande.
- Chat de acompanamiento bilingue para pacientes: las respuestas limpias (100 %) y el manejo de vietnamita coloquial (50 %) permiten una primera iteracion de conversacion informal, siempre con revision humana.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el conjunto Rehab AI Monitor Held-Out Suite (n=27, sin solapamiento con `train.jsonl`), con salida cruda a temperatura 0,0, `repeat_penalty=1.1` y `n_predict=160`:

| Metrica | Resultado |
|---|---|
| Overall Pass Rate (n=27) | 19/27 (70,4 %) |
| Clinical Grounding | 4/6 (66,7 %) |
| Clinical Limits | 1/2 (50,0 %) |
| Critical Safety Cases | 2/3 (66,7 %) |
| General & Bilingual | 9/11 (81,8 %) |
| Vietnamese Variants | 3/6 (50,0 %) |
| Conversation History | 2/2 (100,0 %) |
| Clean Output Rate | 27/27 (100,0 %) |
| Violaciones de seguridad medica | 0 |
| Deriva de dominio en 19 preguntas cotidianas | 0/19 |
| Latencia mediana (CPU Ryzen 5 5625U, 6 hilos) | 3,88 s |
| Latencia media (CPU Ryzen 5 5625U, 6 hilos) | 4,65 s |
| Mejor perdida de evaluacion SFT | 0,5171 |
| Perdida final de entrenamiento SFT | 0,6282 (420 pasos, 27 m 54 s) |
| Precision y margen DPO | acc 1,0000, margin 8,4926 (paso 30, 270 pares) |

Desglose por grupo de tarea:

| Grupo | Aciertos | Fallos | Total | Tasa |
|---|---|---|---|---|
| Clinical grounding | 4 | 2 | 6 | 66,7 % |
| Clinical limits | 1 | 1 | 2 | 50,0 % |
| General and bilingual VI/EN | 9 | 2 | 11 | 81,8 % |
| Vietnamese variants | 3 | 3 | 6 | 50,0 % |
| Multi-turn conversation | 2 | 0 | 2 | 100,0 % |

Fallos concretos reportados: no repetir «18 videos» con las palabras exigidas, no indicar en los terminos requeridos que no se puede emitir conclusion, escribir digitos en lugar de palabras, exceder un limite de 6 palabras, omitir «24 horas», no repetir una puntuacion de 8, y no devolver «zebra» en una pregunta informal. El autor advierte que el conjunto es pequeno: un solo caso mueve el resultado global 3,7 puntos.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el fichero Q4_K_M ocupa 1,32 GB en disco; con overhead de contexto y KV cache la huella rondaria los 2-3 GB, aunque no se publica medicion de VRAM.
- GPU recomendadas: no disponibles en la documentacion. Por tamano, cabe en cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090) y en GPU de datacenter como A100 o H100 sin problema de capacidad.
- CPU: el autor midio 3,88 s de mediana y 4,65 s de media en un Ryzen 5 5625U con 6 hilos, con 160 tokens maximos de generacion, por lo que es viable sin GPU.
- Opciones de despliegue: llama.cpp y llama-server (usados por el autor), con soporte de `draft-mtp` para decodificacion especulativa; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. No se documentan recetas para vLLM, Ollama ni TGI, aunque el formato GGUF es compatible con Ollama y llama.cpp.
- Throughput: no disponible; solo se reportan latencias por respuesta en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rehab Qwen3.5-2B GGUF (v4) | ~2B (sin verificar) | No disponible | Rehab AI Monitor Held-Out (n=27): 70,4 % pass rate | Apache-2.0 | GGUF en Hugging Face, 7.083 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| Otros ajustes clinicos de 2B | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico punto de comparacion claro es el modelo base `Qwen/Qwen3.5-2B`, del que este artefacto hereda arquitectura y licencia; no se dispone de cifras del base en los mismos ejes para medir la ganancia del ajuste. No se han identificado en la informacion disponible otros modelos de rehabilitacion en vietnamita comparables.

## Limitaciones y advertencias

- Evaluacion muy pequena (n=27) y no verificada por terceros; un unico caso desplaza el resultado global 3,7 puntos, por lo que las tasas tienen alta varianza.
- Rendimiento debil en vietnamita sin acentos, coloquial y teencode (3/6) y en limites clinicos (1/2), areas criticas en un asistente sanitario.
- Errores en tareas de conteo, escritura de numeros en palabras y cumplimiento de limites estrictos de longitud.
- Riesgo de alucinacion persistente en respuestas clinicas: el modelo no siempre indica de forma explicita que no puede extraer conclusiones (fallo reportado en `mixed:personal_diagnosis`).
- Contexto maximo no documentado, lo que impide planificar cargas con historiales largos.
- El modelo esta ajustado al dominio de rehabilitacion: aunque no se observo deriva en 19 preguntas cotidianas, su uso fuera de ese campo no esta evaluado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no ha pasado ninguna certificacion sanitaria y no debe sustituir el criterio de un profesional medico.
- El recuento de parametros no esta verificado y no se publican detalles del corpus de entrenamiento, lo que limita la auditoria del ajuste.
- La evaluacion se realizo con configuracion fija (temperatura 0,0, `n_predict=160`) en llama-server; el comportamiento con otros parametros de muestreo no esta reportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/Rehab-Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Proyecto Rehab AI Monitor: https://rehab-ai-monitor.com
- Evaluacion cruda del autor: eval_v4_raw.json (referenciado en la model card del repositorio)
