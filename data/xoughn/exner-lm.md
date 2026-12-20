# xoughn/exner-lm

## Resumen

Exner LM v1.0 es un modelo de lenguaje japonés especializado en conversión kana-kanji (かな漢字変換) para el IME japonés Exner (Exner 日本語入力). A diferencia de un modelo generativo, no produce texto: puntúa las candidatas propuestas por un diccionario (Mozc) para un determinado contexto de lectura y selecciona la mejor segmentación mediante el algoritmo de Viterbi sobre una malla (lattice) de candidatos.

El modelo parte del encoder ModernBERT japonés `sbintuitions/modernbert-ja-310m` (310 millones de parámetros, licencia MIT) y se ha afinado con unos 26.000 millones de tokens de texto japonés público (web, Wikipedia, actas del parlamento, documentos oficiales, patentes) con lecturas anotadas automáticamente. Se distribuye como un único fichero ONNX cuantizado a int8 con vocabulario podado, lo que permite ejecutarlo en CPU sin GPU.

Su relevancia radica en su enfoque: en lugar de generar token a token, codifica una sola vez la concatenación de contexto previo, borrador de conversión y lectura, y puntúa todas las aristas de la malla en una pasada, reduciendo la latencia en equipos convencionales y ofreciendo una alternativa de código abierto (MIT) a los motores de conversión propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-Ja, base `sbintuitions/modernbert-ja-310m`) |
| Parametros totales | 310 M (modelo base); el ONNX int8 distribuido tiene pesos cuantizados y vocabulario podado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (configurable mediante `exner-lm.json`, valor concreto no publicado) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | japonés (ja) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.int8.onnx`) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT japonés de 310 M de parámetros adaptado a una tarea de puntuación de aristas. La entrada ONNX concatena contexto previo, borrador de conversión y lectura en una única secuencia (`input_ids`), acompañada de tensores auxiliares: `align` (mapeo de posiciones a palabras del borrador), `edge_s` y `edge_e` (inicio y fin de cada arista de la malla), `word_ids` y `word_mask` (tokens de las representaciones candidatas) y `edge_w` (índice de palabra por arista). La salida es una puntuación `score` por arista. Con esas puntuaciones, el sistema externo (`exner_lm.py` del IME) aplica Viterbi para decidir simultáneamente segmentación y palabras.

El entrenamiento parte de ModernBERT-Ja y utiliza aproximadamente 26.000 millones de tokens de texto japonés público (web, Wikipedia, actas parlamentarias, documentos oficiales, patentes), limpiado y con lecturas anotadas automáticamente, incluyendo normalización de variantes ortográficas y corrección de errores de lectura y de homófonos. No se han empleado registros de entrada de usuarios del IME ni para entrenamiento ni para evaluación. No se menciona en la documentación disponible el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Puntuación de candidatas de conversión kana-kanji condicionada por el contexto previo.
- Selección conjunta de segmentación de frase y palabras mediante Viterbi sobre la malla del diccionario.
- Resolución contextual de homófonos y palabras que se escriben de forma distinta según el contexto (por ejemplo, variantes de escritura de una misma lectura).
- Inferencia en CPU sin GPU mediante ONNX Runtime.
- Integración con diccionarios tipo Mozc; no genera texto libre ni realiza otras tareas de lenguaje.
- No dispone de tool calling, soporte de agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Integración en el IME Exner: el modelo se instala junto con Exner 日本語入力 y se usa para puntuar las candidatas del diccionario en cada conversión, sin descarga adicional por parte del usuario.
- Investigación en conversión kana-kanji: permite reproducir y comparar experimentos de puntuación contextual sobre mallas de diccionario usando el fichero ONNX y el tokenizador publicados.
- Desarrollo de IME alternativos: cualquier implementación que construya una malla de candidatos (por ejemplo, con diccionario Mozc) puede consumir las puntuaciones del modelo y combinarlas con los costes del diccionario mediante los coeficientes de `exner-lm.json`.
- Evaluación de modelos de desambiguación de homófonos: el modelo sirve como referencia en conjuntos como AJIMEE-Bench o MCK-Bench para medir la precisión de selección de la primera candidata con contexto.
- Despliegue en equipos de escritorio sin GPU: al ejecutarse en CPU con ONNX int8, encaja en portátiles y equipos de oficina donde no hay acelerador dedicado.
- Procesamiento por lotes de texto japonés con lecturas anotadas: puede usarse para puntuar conversiones en pipelines de normalización o anotación, siempre que se aporte una malla de candidatos construida externamente.
- Aplicaciones de accesibilidad o entrada en entornos restringidos: al no requerir red ni GPU, es adecuado para sistemas con requisitos de privacidad o de recursos limitados.

## Benchmarks y rendimiento

Resultados publicados por el autor con `model.int8.onnx` en CPU (onnxruntime), con contexto previo y midiendo la precisión de la primera candidata:

| Evaluacion | Condicion | Precision |
|---|---|---|
| AJIMEE-Bench (JWTD_v2, 200 preguntas) | Con contexto, coincidencia de la primera candidata | 87,5% |
| MCK-Bench 400 (400 preguntas, 931 frases) | Con contexto, primera candidata entre las soluciones aceptables (tras normalizacion NFKC) | 88,8% por frase; 76,2% por pregunta (una pregunta es correcta si todas sus frases lo son) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para ejecutarse en CPU. El repositorio ocupa 0,3 GB y el fichero principal es `model.int8.onnx`.
- GPU recomendadas: no disponibles; no se documenta uso de GPU.
- Cabe en GPU de consumo: sí, en principio cualquier GPU con memoria suficiente para un modelo de 310 M en int8, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime en CPU; el modelo se integra en Exner IME mediante `exner_lm.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que una conversión requiere una sola pasada del encoder, pero no publica cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Exner LM v1.0 | 310 M (base ModernBERT-Ja) | no disponible | Puntuacion de candidatas de conversion kana-kanji | MIT | ONNX en Hugging Face |
| `sbintuitions/modernbert-ja-310m` | 310 M | no disponible | Encoder japonés de propósito general | MIT | Hugging Face |
| Motores de conversion propietarios de IME (por ejemplo, los incluidos en sistemas operativos o suites comerciales) | no disponible | no disponible | Conversion kana-kanji integrada | Propietaria | Incluidos en sus productos |

No se dispone de datos comparativos de rendimiento con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo puede seleccionar palabras presentes en la malla del diccionario; las palabras nuevas o nombres propios requieren registro en el diccionario del usuario.
- Las lecturas se anotaron automáticamente durante el entrenamiento, por lo que las lecturas poco frecuentes y las variantes de lectura presentan debilidades.
- En palabras que se distinguen por matiz semántico o de uso (por ejemplo, 聞く frente a 聴く), tiende a elegir la escritura más frecuente en los datos de entrenamiento.
- El modelo no convierte por sí solo: necesita un diccionario y un constructor de mallas (como el de Exner IME).
- Licencia MIT: uso comercial y no comercial permitido, pero al redistribuir hay que incluir las declaraciones de copyright de Exner LM y de SB Intuitions (ModernBERT-Ja). El autor solicita, sin que sea condición de la licencia, citar «Exner LM を使っています (https://exner.jp)».
- No se han publicado cifras de latencia ni de contexto máximo efectivo, lo que dificulta dimensionar despliegues en producción.
- El repositorio no presenta descargas ni valoraciones en el momento de la consulta, y no hay pipeline declarado.

## Enlaces

- Hugging Face: https://huggingface.co/xoughn/exner-lm
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-310m
- Sitio del IME Exner: https://exner.jp
- AJIMEE-Bench: https://github.com/azooKey/AJIMEE-Bench
- Librería tokenizers: https://github.com/huggingface/tokenizers
