# Suarify/kecil-sean2-malay

## Resumen

kecil-sean2-malay es un modelo de síntesis de voz (TTS) de un solo hablante para bahasa melayu (malayo), publicado por el usuario Suarify bajo el paraguas del proyecto KecilTTS. Se distribuye en formato ONNX a 24 kHz y está pensado para generar audio conversacional en malayo a partir de texto, con un front-end propio que incluye G2P (grafema a fonema) malayo, normalizador de texto y léxicos. El modelo se presenta como un "student" destilado de un "teacher" propietario, con un tamaño muy reducido: 34,8 MB en fp32 y 8,5 MB en int8.

El modelo resuelve el caso concreto de generar voz sintética en malayo para asistentes y servicios de atención, con un sesgo claro hacia frases conversacionales y de mostrador de servicio. Su relevancia radica en que es un TTS de huella mínima (34,8 MB) que puede ejecutarse en CPU con onnxruntime, lo que lo hace apto para despliegues ligeros o embebidos. No obstante, la información pública es muy escasa: el repositorio ocupa 0,0 GB, no declara pipeline, licencia ni idiomas en los metadatos, y no hay descargas ni likes.

La model card es la única fuente técnica disponible y en ella se detallan métricas de error de caracteres (CER) por categoría, el nivel de salida y las limitaciones conocidas. No se especifican arquitectura interna, número de parámetros ni datos de entrenamiento más allá de la mención al teacher y al proceso de destilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS tipo student destilado, exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | fp32 (model.onnx, 34,8 MB) e int8 (model_int8.onnx, 8,5 MB) |
| Idiomas soportados | bahasa melayu (malayo); ingles y code-switching con rendimiento degradado |
| Licencia | no disponible (la model card remite a comprobar las licencias del checkpoint base y del teacher; permiso de voz solo para la voz del propietario) |
| Formato de pesos | ONNX (model.onnx, model_int8.onnx) |
| Frecuencia de muestreo | 24 kHz, mono, float32 |
| Tamano del repositorio | 0,0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo (tipo de encoder, decoder o vocoder). La model card indica que se trata de un modelo "student" destilado de un "teacher" y que esta release carece de etapa de vocoder GAN, lo que se atribuye a una "textura robótica" en algunas palabras. El front-end incluye G2P malayo, normalizador y léxicos, empaquetados en el directorio `kecil_tts/`. El archivo `manifest.json` contiene la procedencia (teacher, filas, pasos, selección de checkpoint), pero esos datos no se reproducen en la información disponible.

El grafo incorpora una ganancia fija de x1,35 (+2,61 dB), de modo que la salida queda en torno a -36,9 dBFS RMS y -37,2 LUFS, unos 16 dB por debajo del teacher de entrenamiento de forma deliberada. No se documentan número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Síntesis de voz (TTS) de un solo hablante en bahasa melayu a 24 kHz.
- Generación de audio conversacional en malayo con CER de 0,055 en frases conversacionales.
- Lectura de números con CER de 0,096, equivalente al teacher.
- Frases cortas de mostrador de servicio con buena calidad.
- Front-end integrado: G2P malayo, normalizador de texto y léxicos.
- Ejecución en CPU mediante onnxruntime con hilos configurables (`threads=2` en el ejemplo).
- Salida normalizada en ganancia dentro del grafo, sin clipping a x1,35.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz para atención al cliente en malayo: el modelo está entrenado y evaluado específicamente en frases conversacionales de mostrador de servicio (CER 0,055), por lo que encaja en respuestas cortas de un turno.
- Anuncios y avisos en aeropuertos o estaciones: la model card incluye como ejemplo una frase de salida de vuelo con hora y fecha, y el modelo mantiene CER 0,096 en números, adecuado para este tipo de locuciones.
- Sistemas de megafonía o avisos pregrabados en malayo: al ser un ONNX de 34,8 MB ejecutable en CPU, puede integrarse en dispositivos de bajo consumo sin GPU.
- Pruebas de concepto y prototipos de TTS en malayo: el tamaño reducido y el CLI `infer.py` permiten generar audio en minutos sin infraestructura pesada.
- Generación de audio para aplicaciones educativas o de accesibilidad en malayo: útil para leer contenido textual corto, siempre que no incluya nombres raros, marcas o números largos.
- Evaluación comparativa de destilación TTS: el par student/teacher y las métricas CER por categoría permiten estudiar la degradación de un modelo destilado frente a su profesor en condiciones controladas.

## Benchmarks y rendimiento

La model card proporciona métricas de error de caracteres (CER) por categoría, comparadas con el teacher. No se aportan MMLU, HumanEval ni GSM8K por tratarse de un modelo TTS.

| Categoria | CER del modelo | CER del teacher | Ratio |
|---|---|---|---|
| Conversacional BM | 0,055 | no disponible | no disponible |
| Números | 0,096 | igual al teacher (valor no disponible) | ~1x |
| Inglés / préstamos | 0,202 | no disponible | 4,4x teacher |
| Code-switching | 0,325 | no disponible | 4,5x teacher |

Nivel de salida: -36,9 dBFS RMS / -37,2 LUFS, con ganancia fija de x1,35 (+2,61 dB) integrada en el grafo.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para CPU con onnxruntime.
- Tamaño en disco: 34,8 MB (fp32) y 8,5 MB (int8).
- GPU recomendadas: no se documentan; al ser un ONNX de 34,8 MB, cualquier GPU consumer podría ejecutarlo, pero no hay datos de rendimiento en GPU.
- Cabe en cualquier GPU consumer y en CPU de gama baja; el ejemplo usa `threads=2`.
- Opciones de despliegue: onnxruntime (Python), con dependencias `onnxruntime`, `numpy` y `soundfile`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los TTS multilingües open source habituales (por ejemplo, familias tipo VITS o Piper) no se mencionan en la model card ni se aportan métricas cruzadas, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| kecil-sean2-malay | no disponible | no aplica | no disponible | ONNX | Hugging Face (Suarify) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy degradado en inglés y préstamos (CER 0,202, 4,4x el teacher) y en code-switching (CER 0,325, 4,5x el teacher).
- Debilidad con nombres raros, marcas y números largos.
- Textura robótica en algunas palabras por ausencia de etapa de vocoder GAN en esta release.
- Nivel de salida deliberadamente bajo (-36,9 dBFS RMS); requiere aplicar ganancia aguas abajo.
- La variante int8 (8,5 MB) no está probada como equivalente a fp32.
- Licencia no declarada en los metadatos; la model card solo cubre el permiso de la voz del propietario y remite a comprobar las licencias del checkpoint base y del teacher antes de redistribuir más allá del uso interno.
- Sin descargas ni likes en el momento de la consulta; sin pipeline declarado en Hugging Face.
- No hay información sobre sesgos, alucinación (no aplica directamente a TTS) ni restricciones comerciales explícitas.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kecil-sean2-malay
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
