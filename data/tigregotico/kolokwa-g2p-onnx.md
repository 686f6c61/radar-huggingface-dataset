# TigreGotico/kolokwa-g2p-onnx

## Resumen

Kolokwa G2P ONNX es la exportación a formato ONNX del modelo `michsethowusu/kolokwa-g2p`, un sistema de conversión de grafemas a fonemas (G2P) para el inglés liberiano o kolokwa (ISO 639-3 `lir`). El modelo original lo desarrolla michsethowusu y esta exportación la mantiene TigreGotico. Su función es transformar texto en ortografía convencional a transcripción fonética en IPA, un paso intermedio habitual en pipelines de síntesis de voz (TTS) y de reconocimiento automático del habla.

Técnicamente no es un modelo de lenguaje: se trata de un Forward Transformer no autorregresivo de 6 capas, procedente del paquete `phonemize` 0.2.4, que predice la secuencia de fonemas de una palabra en una sola pasada. El repositorio pesa unos 0,1 GB y contiene únicamente `model.onnx` (opset 18), las tablas de tokens y el diccionario de pronunciación (`kolokwa.json`, 12.006 palabras) y el script de exportación.

La relevancia de esta ficha está en que elimina la dependencia de PyTorch en inferencia: el grafo se ejecuta solo con `onnxruntime` y `numpy`, lo que facilita el despliegue en entornos ligeros y en producción. La exportación declara paridad byte a byte con el checkpoint original sobre 12.161 palabras del léxico y 11 frases de prueba.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Forward Transformer no autorregresivo (6 capas), paquete `phonemize` 0.2.4 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; procesa una palabra por invocación (entrada `[1, length]`, sin padding) |
| Tipos de cuantización | no disponible (exportación en float32; el grafo ONNX no declara cuantización) |
| Idiomas soportados | inglés liberiano / kolokwa (`lir`) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 18); metadatos y diccionario en JSON |

## Arquitectura y entrenamiento

El modelo es un Forward Transformer no autorregresivo de 6 capas que recibe una secuencia de identificadores de carácter y emite, para cada posición, una distribución sobre 65 símbolos (fonemas IPA más símbolos especiales). La entrada se construye repitiendo cada letra tres veces (`char_repeats: 3`), en minúsculas, y se delimita con los identificadores `text_start` y `text_end`. La salida se decodifica tomando el argmax por posición, colapsando repeticiones consecutivas y truncando en el primer `phoneme_end`.

El entrenamiento se realizó sobre el dataset `michsethowusu/kolokwa-text-ipa-jw`. No se dispone de datos sobre volumen de tokens, composición del corpus ni sobre si hubo ajuste por RLHF o DPO; esa información no está en la model card. La innovación práctica del repositorio es la exportación a ONNX con paridad verificada frente al original sobre torch 2.8.0, y la inclusión de un diccionario de pronunciación de 12.006 palabras que actúa como atajo antes de invocar la red.

## Capacidades

- Conversión de texto a IPA para inglés liberiano (kolokwa), palabra a palabra.
- Consulta prioritaria al diccionario de pronunciación (`dictionary`) antes de la inferencia neuronal, con búsqueda en forma literal, en minúsculas y en capitalización inicial.
- Segmentación de texto por espacios y por los signos `().,:?!/–`, conservando esos caracteres en la salida.
- División de palabras desconocidas por guiones y antes de cada mayúscula interna, procesando cada fragmento por separado.
- Inferencia sin PyTorch: solo requiere `onnxruntime` y `numpy`.
- Integración con `scriptconv` mediante `Phonemizer.KOLOKWA`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento; no es un modelo generativo de propósito general.

## Casos de uso

- Síntesis de voz para kolokwa: el modelo proporciona la secuencia de fonemas IPA que un motor TTS necesita para generar audio en inglés liberiano, un idioma con pocos recursos fonéticos disponibles.
- Normalización fonética en pipelines de TTS multilingües: al ejecutarse sobre ONNX Runtime, se puede insertar como etapa ligera dentro de un servicio de síntesis sin arrastrar una dependencia de PyTorch.
- Transcripción fonética de léxicos y diccionarios: permite generar la pronunciación IPA de listas de palabras (por ejemplo, las 12.161 entradas de `lexicon.tsv`) de forma reproducible y con paridad verificada.
- Investigación lingüística sobre el kolokwa: facilita el análisis de correspondencias grafema-fonema y la documentación fonológica del inglés liberiano.
- Preprocesado para reconocimiento del habla: la transcripción IPA puede emplearse para alinear o validar léxicos de pronunciación en sistemas ASR de bajos recursos.
- Despliegue en entornos con recursos limitados: al ocupar 0,1 GB y no requerir torch, cabe en contenedores pequeños, dispositivos periféricos o funciones serverless.
- Herramientas educativas de pronunciación: permite mostrar la transcripción IPA de una palabra kolokwa al instante en aplicaciones de aprendizaje de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta pruebas de paridad con el modelo original:

| Prueba | Casos | Coincidencias |
|---|---|---|
| Todas las palabras de `lexicon.tsv` leídas como texto | 12.161 | 12.161 |
| Todas las palabras de `lexicon.tsv` solo por el modelo, sin diccionario | 12.161 | 12.161 |
| 5 frases de ejemplo de la model card original y 6 textos con mayúsculas, guiones y puntuación | 11 | 11 |

## Requisitos de hardware

- VRAM estimada: muy baja; el repositorio completo ocupa 0,1 GB y el grafo es un transformer de 6 capas, por lo que la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU; cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) acelera el proceso, pero el cuello de botella no es el cómputo.
- GPU consumer: sí, cabe en cualquier modelo, incluidos integrados y placas de gama baja.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), integración mediante `scriptconv` (`Phonemizer.KOLOKWA`), y cualquier runtime compatible con ONNX opset 18.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TigreGotico/kolokwa-g2p-onnx | G2P Forward Transformer (6 capas) | kolokwa (`lir`) | ONNX + JSON | MIT | Hugging Face |
| michsethowusu/kolokwa-g2p | G2P Forward Transformer (6 capas) | kolokwa (`lir`) | checkpoint `phonemize` (torch) | MIT | Hugging Face |
| `phonemize` (paquete) | Framework G2P con modelos por idioma | varios | torch / ONNX | según paquete | PyPI |

La comparación directa más relevante es con el modelo base: misma arquitectura y mismos resultados, pero el original requiere PyTorch y esta exportación solo ONNX Runtime. No se dispone de datos de benchmarks frente a otros sistemas G2P para kolokwa, por lo que la comparativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Cobertura limitada a un único idioma: solo inglés liberiano (kolokwa); no es un modelo multilingüe.
- Procesa una palabra por invocación; la segmentación de frases y la gestión de puntuación las realiza el código cliente (`phonemize` o `scriptconv`), no el grafo.
- Los dígitos permanecen en el texto pero el modelo no tiene símbolo para ellos, por lo que no generan fonemas.
- Las palabras fuera del diccionario y con letras desconocidas pueden producir salidas vacías o incompletas.
- Riesgo de pronunciaciones incorrectas en palabras fuera del diccionario y en préstamos léxicos no cubiertos por el corpus de entrenamiento.
- No se documentan sesgos específicos, pero al ser un modelo de un idioma de bajos recursos, la cobertura dialectal puede ser desigual.
- Licencia MIT: permite uso comercial y modificación, manteniendo el aviso de copyright; conviene verificar la licencia del checkpoint original y del dataset de entrenamiento.
- Los bytes de `model.onnx` pueden variar entre reconstrucciones; el repositorio se declara como referencia canónica.
- No apto para tareas generativas, de razonamiento o de agente; su uso está restringido a la fonemización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TigreGotico/kolokwa-g2p-onnx
- Modelo base: https://huggingface.co/michsethowusu/kolokwa-g2p
- Dataset de entrenamiento: https://huggingface.co/datasets/michsethowusu/kolokwa-text-ipa-jw
- Paquete `phonemize`: https://pypi.org/project/phonemize/
- Repositorio `scriptconv`: https://github.com/TigreGotico/scriptconv
