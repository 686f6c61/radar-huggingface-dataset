# xoughn/exner-lm-v1

## Resumen

Exner LM v1.0 es un modelo de lenguaje en japonés desarrollado por xoughn para la conversión kana-kanji (かな漢字変換) dentro del IME japonés Exner (Exner 日本語入力). A diferencia de un modelo generativo, su función es puntuar candidatos propuestos por un diccionario (basado en Mozc) dados la lectura y el contexto previo, eligiendo la mejor segmentación y combinación de palabras mediante el algoritmo de Viterbi sobre una retícula (lattice).

Está construido sobre el encoder `sbintuitions/modernbert-ja-310m` (ModernBERT en japonés, 310 millones de parámetros, licencia MIT) y se distribuye en formato ONNX con cuantización int8 y vocabulario recortado, lo que permite ejecutarlo en la CPU de un PC convencional sin GPU. El repositorio ocupa 0,3 GB.

El modelo no genera texto de forma autorregresiva: realiza una única pasada del encoder por conversión, lo que reduce la latencia en un caso de uso de escritura interactiva. Es relevante como ejemplo de aplicación especializada de un encoder moderno a una tarea de puntuación contextual en producción, con pesos liberados bajo licencia MIT para uso comercial y no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder Transformer (ModernBERT, base `sbintuitions/modernbert-ja-310m`) |
| Parámetros totales | 310 millones (modelo base); el ONNX distribuido está cuantizado a int8 y con vocabulario recortado |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la configuración de longitud de contexto está en `exner-lm.json`, no se indica el valor) |
| Tipos de cuantización | int8 (ONNX) |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.int8.onnx`); tokenizador en `tokenizer.json` (formato tokenizers) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT en japonés afinado para puntuar aristas de una retícula de conversión kana-kanji. El flujo es: (1) el diccionario Mozc genera una retícula con todas las segmentaciones y combinaciones posibles para una lectura; (2) se construye una única secuencia con contexto previo, borrador (la primera conversión de la retícula) y lectura, que se pasa una sola vez por el encoder; (3) se puntúan todas las aristas combinando vectores por posición de carácter de la lectura con vectores de la representación de cada palabra candidata; (4) se selecciona la ruta de mayor puntuación con Viterbi, decidiendo simultáneamente segmentación y palabras. Las entradas ONNX son `input_ids`, `align`, `edge_s`, `edge_e`, `word_ids`, `word_mask` y `edge_w`; la salida es `score` por arista.

El entrenamiento usó aproximadamente 26.000 millones de tokens de texto japonés público (web, Wikipedia, actas parlamentarias, documentos oficiales, patentes), limpiado y con lecturas asignadas automáticamente por frase, incluyendo normalización de variantes ortográficas y corrección de errores de lectura y de homófonos. No se usaron registros de entrada de usuarios del IME ni para entrenamiento ni para evaluación. No se menciona el uso de RLHF o DPO.

## Capacidades

- Puntuación contextual de candidatos de conversión kana-kanji sobre retículas de diccionario.
- Selección conjunta de segmentación (bunsetsu) y palabras mediante Viterbi.
- Modelo de encoder de una sola pasada por conversión (no autorregresivo), adecuado para entrada interactiva.
- Ejecución en CPU mediante onnxruntime sin GPU.
- Integración con el diccionario Mozc y con el componente de conversión `exner_lm.py` del IME Exner.
- Capacidad de mezclar la puntuación del modelo con los costes del diccionario mediante coeficientes configurables en `exner-lm.json`.
- No soporta generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Conversión kana-kanji en un IME de escritorio: el modelo puntúa las aristas de la retícula generada por Mozc y elige la ruta óptima con Viterbi, aprovechando que una sola pasada del encoder mantiene la latencia baja durante la escritura.
- Corrección de homófonos en contexto: al recibir contexto previo y una lectura ambigua, el modelo puntúa cada candidato y favorece la escritura coherente con el contexto, útil en editores de texto y procesadores de texto.
- Integración en aplicaciones de terceros basadas en Mozc: cualquier software que construya una retícula de conversión puede usar el ONNX y el tokenizador para reordenar candidatos sin reentrenar un modelo generativo.
- Evaluación de sistemas de conversión: sirve como componente de puntuación para comparar diccionarios o estrategias de segmentación en pipelines de investigación sobre IME en japonés.
- Procesamiento por lotes de texto japonés con lecturas: en tareas donde se dispone de lectura y se necesita desambiguar la escritura (normalización de corpus, anotación), el modelo puntúa candidatos sin coste de generación.
- Despliegue en equipos sin GPU: al ejecutarse en CPU con onnxruntime y pesos int8, es viable en portátiles y entornos de escritorio donde no hay acelerador.
- Investigación sobre encoders ModernBERT en tareas de puntuación estructurada: el modelo ilustra el uso de un encoder de 310M en una tarea de scoring sobre grafos (retículas) en lugar de clasificación o generación.

## Benchmarks y rendimiento

Resultados publicados por el autor con `model.int8.onnx` en CPU (onnxruntime), con contexto previo y tasa de acierto en la primera conversión:

| Evaluación | Condición | Resultado |
|---|---|---|
| AJIMEE-Bench (JWTD_v2, 200 preguntas) | Con contexto, coincidencia en 1.ª posición | 87,5 % |
| MCK-Bench 400 (conjunto propio, 400 preguntas, 931 frases) | Con contexto, 1.ª posición coincide con alguna solución aceptable (tras normalización NFKC) | 88,8 % por frase; 76,2 % por pregunta (una pregunta es correcta si todas sus frases lo son) |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en el modo previsto (CPU con onnxruntime); el repositorio pesa 0,3 GB en disco con pesos int8.
- GPU recomendadas: no se indica ninguna; el modelo está diseñado para CPU sin GPU.
- Cabe en cualquier PC convencional con CPU moderna; no requiere GPU de consumo.
- Opciones de despliegue: onnxruntime en CPU; el modelo se integra en el IME Exner y su componente `exner_lm.py`. No se documentan vLLM, llama.cpp, Ollama ni TGI (el formato es ONNX, no GGUF ni safetensors).
- Latencia y throughput: no disponibles; el autor señala que una conversión requiere una sola pasada del encoder, lo que reduce el coste frente a modelos autorregresivos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Exner LM v1.0 | Encoder ModernBERT (ONNX int8) | 310M (base) | No disponible | Puntuación de candidatos kana-kanji | MIT | Hugging Face (xoughn/exner-lm-v1) |
| `sbintuitions/modernbert-ja-310m` | Encoder ModernBERT | 310M | No disponible | Representaciones de texto japonés (modelo base) | MIT | Hugging Face |
| IME basados en Mozc con modelos de n-gramas | Modelo estadístico | No disponible | No disponible | Conversión kana-kanji | Licencias variables (Mozc: BSD) | Distribuciones de software |

No se dispone de datos de benchmarks comparativos entre Exner LM y alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo puede elegir palabras presentes en la retícula del diccionario; las palabras nuevas o nombres propios requieren registro en el diccionario de usuario.
- Las lecturas se asignaron automáticamente durante el entrenamiento, por lo que puede fallar en lecturas poco frecuentes o con variantes de lectura.
- En palabras que se distinguen por significado o uso (por ejemplo, 聞く frente a 聴く), tiende a elegir la escritura más frecuente en los datos de entrenamiento.
- El modelo no funciona de forma aislada: necesita el diccionario, la construcción de la retícula y la mezcla con costes del diccionario implementados en `exner_lm.py`.
- No es un modelo generativo ni de chat; no soporta tool calling, agentes ni otras tareas de lenguaje general.
- La licencia MIT permite uso comercial y no comercial; al redistribuir hay que incluir las atribuciones de copyright de Exner LM y de SB Intuitions (ModernBERT-Ja). Se solicita, sin ser condición, citar «Exner LM を使っています (https://exner.jp)» en productos, investigación o benchmarks.
- No se han publicado datos sobre sesgos, tasas de alucinación (no aplica en sentido generativo) ni evaluación en dominios fuera del japonés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xoughn/exner-lm-v1
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-310m
- IME Exner: https://exner.jp
- AJIMEE-Bench: https://github.com/azooKey/AJIMEE-Bench
- Librería tokenizers: https://github.com/huggingface/tokenizers
