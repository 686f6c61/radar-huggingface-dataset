# SonoJot/sonojot-format-head-en-v1

## Resumen

SonoJot Format Head EN v1 es una cabeza de post-procesado para sistemas de reconocimiento automático del habla (ASR) en inglés, desarrollada por SonoJot. No es un modelo de lenguaje generativo ni un ASR completo: es un módulo auxiliar que recibe las representaciones internas del encoder de un ASR y las transcripciones en bruto, y devuelve el texto con puntuación, mayúsculas, normalización inversa de texto (ITN) y eliminación conservadora de muletillas. Resuelve un problema muy concreto de los pipelines ASR: la salida cruda de un CTC o transducer carece de formato legible y de normalización de entidades numéricas.

La arquitectura es un transformer bidireccional compacto de 6 capas con `d=256`, 4 cabezas de atención, `FF=1024` y RoPE, acoplado a adaptadores FiLM por nivel de encoder congelado. Cuatro cabezas paralelas predicen puntuación (5 clases), spans BIO de 13 tipos de ITN (27 clases), decisión de borrado (2 clases) y capitalización (3 clases). El modelo se distribuye en formato ONNX INT8 con un tamaño de 6,12 a 6,25 MB según la variante, y latencias de 0,49 a 0,50 ms para 20 palabras en 4 hilos de CPU.

Su relevancia reside en la eficiencia: sustituye transformadores de puntuación de unos 181 MB por un módulo unas 29 veces menor, con licencia Apache-2.0 y entrenamiento clean-room, lo que lo hace apto para despliegue en edge y en dispositivos móviles dentro de un pipeline ASR ya existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional de 6 capas, `d=256`, `nhead=4`, `FF=1024`, RoPE; adaptadores FiLM por nivel de encoder congelado; 4 cabezas de salida paralelas |
| Parametros totales | no disponible (pesos INT8 de 6,12 a 6,25 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado hasta 120 palabras por utterance) |
| Tipos de cuantizacion | INT8 (ONNX); se reporta paridad INT8/FP32 del 99,95 al 100,00 % |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (INT8) para onnxruntime |

## Arquitectura y entrenamiento

El tronco es un transformer bidireccional de 6 capas con dimensión de modelo 256, 4 cabezas de atención, feed-forward de 1024 y codificación posicional rotatoria (RoPE). Sobre el tronco se aplican adaptadores FiLM específicos por tier de encoder ASR, con un dropout del 30 % sobre la señal `audio_on=0` para permitir un modo de respaldo estrictamente textual. La entrada incorpora además una condición de 8 dimensiones con pistas de la superficie del ASR en bruto y una señal de preservación de la forma escrita. Cuatro cabezas producen las predicciones: `punct_logits` (none, `.`, `,`, `?`, `;`), `span_logits` (27 clases BIO sobre 13 tipos de ITN: CARDINAL, DECIMAL, MONEY, PERCENT, MAGNITUDE, YEAR, DATE, TIME, ORDINAL, MEASURE, VERSION, MODEL, AMP), `delete_logits` (KEEP, DELETE, calibrado en dev para eliminación conservadora de muletillas y repeticiones) y `case_logits` (lower, Capitalised, UPPER).

El entrenamiento se realizó desde cero con 481,45 horas y 185.000 clips, más 25.000 ejemplos sintéticos de ITN. Las fuentes son corpus públicos permisivos en inglés: VoxPopuli (CC0), Common Voice 17 (CC0), People's Speech clean (CC-BY-4.0), LoquaciousSet, LibriSpeech y AMI (CC-BY-4.0). Se emplearon profesores Apache-2.0 (`Horizon-Labs/punctuation-restoration-base` y `Qwen/Qwen3-ASR-1.7B-hf`) y un generador determinista de reverse-TN para los 13 tipos de ITN. El autor declara entrenamiento clean-room, sin pesos, etiquetas ni destilación de `sonojot-punct-v4` ni de materiales CC-BY-SA, y sin usar conjuntos de evaluación reservados (Earnings-22, FLEURS, EDACC, SPGI, GigaSpeech) ni audio privado de usuarios.

## Capacidades

- Restauración de puntuación con cinco clases (ninguna, punto, coma, interrogación, punto y coma).
- Capitalización en tres clases (minúscula, capitalizada, mayúscula sostenida).
- Normalización inversa de texto (ITN) sobre 13 tipos de entidades numéricas y de medida, con spans BIO.
- Eliminación conservadora de muletillas y repeticiones, calibrada en conjunto de desarrollo.
- Condicionamiento acústico-prosódico mediante adaptadores FiLM sobre el encoder ASR, con modo de respaldo solo texto (`audio_on=0`).
- Preservación de la forma escrita original y condicionamiento con pistas de superficie del ASR.
- No incluye tool calling, function calling, capacidades de agente, visión, audio directo ni modo de razonamiento; es un módulo de formateo, no un modelo conversacional.
- Multilingüe: no; únicamente inglés.

## Casos de uso

- Post-procesado en pipelines ASR de producción: insertar el módulo tras el decoder CTC o transducer para convertir transcripciones sin puntuación en texto legible, sin tocar los IDs de token del ASR (deriva CTC nula reportada).
- Subtitulado y transcripción en tiempo real: con 0,49 a 0,50 ms por utterance de 20 palabras en 4 hilos de CPU y unos 23 MB de RSS adicionales, encaja en servicios de baja latencia donde un transformer de puntuación de 181 MB sería prohibitivo.
- Despliegue en edge y móvil: la variante `format_head_micro_int8.onnx` (512-d, 6,12 MB) está pensada para encoders ASR pequeños en dispositivos con recursos limitados.
- Normalización de entidades en dictado: conversión de cifras habladas a forma escrita (CARDINAL, MONEY, PERCENT, DATE, TIME, ORDINAL, MEASURE, VERSION, MODEL) para actas, informes y notas de voz.
- Limpieza de transcripciones de reuniones: eliminación conservadora de muletillas y repeticiones en audio de tipo AMI, con control explícito de la tasa de borrado (`wDel/1k` de 0,24 a 0,42 según tier).
- Preprocesado para NLP posterior: entregar texto puntuado y con mayúsculas a sistemas de extracción de entidades, resumen o traducción, reduciendo el ruido de la salida ASR cruda.
- Evaluación comparativa de encoders ASR: usar el módulo como capa fija para medir la calidad de formato (PC-WER, F1 de sentencia, coma e interrogación) de distintos backends ASR.

## Benchmarks y rendimiento

Resultados públicos declarados en `SonoJot-FormatBench-v1` (5.229 utterances: FLEURS-EN, Earnings-22 Test, VoxPopuli Test), evaluados zero-shot con los perfiles de inferencia calibrados en dev (Mode B, mezcla residual que preserva la superficie):

| Sistema | PC-WER (FE) | FLEURS PC-WER | E22 PC-WER | Sent F1 | Comma F1 | Q? F1 | Case F1 | Real ITN % | wDel/1k |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Desktop Live (raw) | 16,13 % | 12,23 % | 20,02 % | 0,933 | 0,731 | 0,826 | 0,877 | 73,4 % | 0,00 |
| Desktop Live + Format Head (Mode B) | 15,88 % | 11,84 % | 19,93 % | 0,933 | 0,734 | 0,823 | 0,890 | 76,0 % | 0,24 |
| Mobile v2 (raw) | 19,28 % | 16,13 % | 22,43 % | 0,926 | 0,690 | 0,663 | 0,874 | 61,8 % | 0,00 |
| Mobile v2 + Format Head (Mode B) | 18,80 % | 15,56 % | 22,03 % | 0,926 | 0,692 | 0,663 | 0,884 | 68,8 % | 0,29 |
| Micro b128+PE (raw) | 20,95 % | 15,59 % | 26,31 % | 0,923 | 0,571 | 0,761 | 0,898 | 0,0 % | 0,00 |
| Micro + Format Head (Mode B) | 18,99 % | 14,01 % | 23,97 % | 0,926 | 0,579 | 0,764 | 0,902 | 55,4 % | 0,42 |

Datos adicionales declarados por el autor:

| Metrica | Valor |
|---|---|
| Paridad INT8/FP32 (desktop) | 100,00 % |
| Paridad INT8/FP32 (mobile) | 99,98 % |
| Paridad INT8/FP32 (micro) | 99,95 % |
| ITN-763 (desktop, mobile, micro) | 763/763 en las tres variantes |
| Latencia 20 / 60 / 120 palabras, 4 hilos CPU | 0,498 / 0,972 / 1,717 ms (desktop); 0,499 / 0,974 / 1,720 ms (mobile); 0,491 / 0,972 / 1,706 ms (micro) |
| Delta de RSS pico | +22,7 a +23,1 MB |
| Deriva de tokens CTC en bruto | 0,000 pp |

No se han publicado en la información disponible resultados de benchmarks estándar de LLM (MMLU, HumanEval, GSM8K) porque el modelo no es un LLM.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse en CPU con onnxruntime; las latencias reportadas usan 4 hilos.
- VRAM: no aplica; el consumo es de RAM, con un delta de RSS pico de aproximadamente 22,7 a 23,1 MB.
- GPU: no se especifican recomendaciones de GPU; el despliegue objetivo es CPU y edge. Cualquier GPU compatible con onnxruntime podría ejecutarlo, pero no hay datos publicados.
- GPU de consumo: no es el escenario objetivo; el modelo cabe holgadamente en cualquier GPU de consumo, pero no se aportan cifras.
- Opciones de despliegue: onnxruntime (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este módulo.
- Throughput y latencia: 0,491 a 0,499 ms para 20 palabras, 0,972 a 0,974 ms para 60 palabras y 1,706 a 1,720 ms para 120 palabras en 4 hilos de CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| SonoJot Format Head EN v1 | Cabeza de formateo ASR (puntuación, mayúsculas, ITN, borrado) | 6,12–6,25 MB INT8 | no disponible | Apache-2.0 | ONNX INT8 | Clean-room; requiere encoder ASR SonoJot o compatible |
| Transformers de puntuación solo texto (referencia citada por el autor, ~181 MB) | Restauración de puntuación textual | ~181 MB | no disponible | no disponible | no disponible | El autor lo usa como referencia de tamano; no se detalla un modelo concreto |
| Horizon-Labs/punctuation-restoration-base | Restauración de puntuación | no disponible | no disponible | Apache-2.0 | no disponible | Usado como profesor en el entrenamiento; no se publican comparativas de rendimiento |
| Qwen/Qwen3-ASR-1.7B-hf | ASR completo | 1,7 B | no disponible | Apache-2.0 | no disponible | Usado como profesor; es un ASR, no una cabeza de formateo, por lo que la comparación directa no es equivalente |

No se dispone de una comparativa de rendimiento publicada frente a otras cabezas de formateo ASR en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas ni code-switching.
- Dependencia del encoder: las variantes desktop, mobile y micro están acopladas a encoders SonoJot concretos de 1024-d y 512-d; no es un modelo autónomo y requiere integrarse en el pipeline ASR correspondiente.
- No es un modelo generativo: no responde preguntas, no razona, no ejecuta herramientas ni mantiene conversaciones.
- Riesgo de borrado excesivo: la eliminación de muletillas es conservadora pero introduce una tasa de borrado (`wDel/1k`) de 0,24 a 0,42; en dominios con repeticiones legítimas puede eliminar contenido válido.
- Riesgo de error en ITN: la normalización de entidades numéricas puede producir conversiones incorrectas en contextos ambiguos (fechas, versiones, modelos).
- Sin datos de sesgo publicados: la model card no documenta evaluaciones de sesgo demográfico o dialectal.
- Evaluación limitada a tres conjuntos: los resultados proceden de FLEURS-EN, Earnings-22 Test y VoxPopuli Test; el rendimiento en otros dominios (médico, legal, acentos no representados) no está caracterizado.
- Licencia Apache-2.0: permite uso comercial, pero el autor declara que el módulo se entrenó con profesores y corpus concretos; conviene verificar la procedencia si se redistribuye.
- Cifras de benchmarks autodeclaradas: no hay evaluación independiente publicada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SonoJot/sonojot-format-head-en-v1
- Portal de investigación y benchmarks: https://cody-stevens.github.io/sonojot-research/
- Repositorio de investigación: https://github.com/Cody-Stevens/sonojot-research
- Aplicación SonoJot: https://sonojot.com
