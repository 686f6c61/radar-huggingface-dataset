# strangelab/kokoro-82m-v1.0-q8f16-onnx-timed

## Resumen

Kokoro-82M v1.0 Q8F16 timed es una variante cuantizada y modificada del modelo de sintesis de voz Kokoro-82M, desarrollado originalmente por Hexgrad y exportado a ONNX por la comunidad (onnx-community). Esta version concreta, publicada por el usuario strangelab, anade una segunda salida al grafo ONNX llamada `duration` que expone los recuentos enteros de tramas que el decodificador utiliza para generar la forma de onda, permitiendo obtener marcas temporales por fonema (inicio y fin) durante la sintesis. El modelo resuelve el problema de alinear el audio generado con sus unidades linguisticas, algo necesario para subtitulado, sincronizacion labial o lectura guiada.

Arquitectonicamente hereda el diseno de Kokoro, basado en StyleTTS 2 e iSTFTNet, con 82 millones de parametros y una unica voz en ingles. El grafo pesa 86,03 MB frente a los 114,12 MB del grafo INT8 timed oficial, lo que supone una reduccion del 24,6 % en la descarga. La licencia es Apache 2.0 y esta pensado para inferencia offline en CPU mediante ONNX Runtime y la libreria Python kokoro-onnx 0.6.1.

Es relevante ahora porque permite ejecutar sintesis de voz con marcas temporales precisas en hardware modesto (incluso CPU Apple M4) sin depender de servicios en la nube, manteniendo compatibilidad con el banco de voces oficial v1.0 y con servicios HTTP existentes como Elvenspeak.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 + iSTFTNet (exportada a ONNX) |
| Parametros totales | 82 millones (82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (sintesis por pasada; el lector continuo trocea pasajes largos en ventanas) |
| Tipos de cuantizacion | Q8F16 (int8 con acumulacion/componentes fp16) |
| Idiomas soportados | ingles (en, en-us) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo `kokoro-v1.0-q8f16-timed.onnx`, 86.033.696 bytes) |

## Arquitectura y entrenamiento

El modelo base Kokoro-82M es un sintetizador neuronal de texto a voz que combina el esquema de StyleTTS 2 para el modelado de estilo y prosodia con iSTFTNet para la generacion de la forma de onda en el dominio de la frecuencia. Esta variante no reentrena los tensores aprendidos: parte del checkpoint q8f16 exportado por onnx-community y anade una salida adicional `duration` que expone los recuentos enteros de tramas empleados por el decodificador. El resto de operadores son estandar de ONNX y ONNX Runtime, lo que garantiza portabilidad.

Los datos de entrenamiento originales de Kokoro incluyen grabaciones de Koniwa (tnc, CC BY 3.0) y el corpus SIWIS (CC BY 4.0), segun los creditos del modelo base. No se dispone de informacion sobre el numero exacto de tokens o horas de audio utilizadas, ni sobre si hubo etapas de RLHF o DPO (no aplicables habitualmente en TTS). La innovacion tecnica destacable de esta version es la exposicion de las duraciones por fonema en el propio grafo, lo que permite al lector continuo de kokoro-onnx unir ventanas de un pasaje largo sin recalcular alineamientos externos.

## Capacidades

- Sintesis de voz en ingles a 24 kHz a partir de texto o fonemas.
- Generacion de marcas temporales por fonema (inicio y fin) mediante la salida `duration`.
- Modo de lectura continua (`continuous=True`) para pasajes largos, con union de ventanas.
- Compatibilidad con el banco de voces oficial v1.0 (`voices-v1.0.bin`) y con un banco compacto sin perdida de 54 voces.
- Inferencia offline en CPU mediante ONNX Runtime.
- Integracion con la libreria Python kokoro-onnx 0.6.1 y con el servicio HTTP Elvenspeak (configurando `KOKORO_MODEL` y `KOKORO_ALLOW_DOWNLOAD=0`).
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Subtitulado y karaoke automatico: las marcas de inicio y fin por fonema permiten resaltar palabras o silabas sincronizadas con el audio generado, util para accesibilidad y aprendizaje de idiomas.
- Lectura guiada de pasajes largos: el modo continuo con `continuous=True` trocea el texto en ventanas y las une usando los recuentos de tramas, ideal para audiolibros o narracion de documentos.
- Asistentes de voz offline en dispositivos: al pesar 86 MB y ejecutarse en CPU, puede embeberse en aplicaciones de escritorio o moviles sin conexion.
- Sincronizacion labial en animacion: los tiempos por fonema alimentan motores de visemas para generar animaciones faciales coherentes con el habla.
- Servicios HTTP de TTS ligeros: compatible con Elvenspeak cambiando el nombre del modelo, permite desplegar un endpoint de sintesis con marcas temporales en infraestructura modesta.
- Pruebas de regresion y evaluacion de TTS: al reproducir exactamente las muestras de su fuente q8f16 sobre las mismas entradas, sirve como referencia reproducible en pipelines de CI para comparar calidad (se midieron 54 errores de palabra en lectura con Whisper frente a 52 del INT8 oficial sobre 880 palabras).

## Benchmarks y rendimiento

Los datos disponibles comparan este grafo con el grafo INT8 timed oficial en CPU Apple M4, cuatro pasajes en ingles y dos voces:

| Medicion | INT8 timed oficial | Este grafo (Q8F16 timed) |
|---|---:|---:|
| Bytes del grafo | 114.119.327 | 86.033.696 |
| Errores de palabra (Whisper, 880 palabras) | 52 | 54 |
| Tiempo mediano de sintesis por segundo de audio | referencia | +5,1 % |
| Lectura mas lenta (computo por segundo de audio) | no disponible | 0,181 s |

Se generaron 5.084 spans de fonema ordenados en ocho lecturas. La precision frente a anotaciones humanas de tiempo no fue medida. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) por tratarse de un modelo TTS.

## Requisitos de hardware

- VRAM: no requiere GPU; el grafo de 86 MB cabe en memoria RAM de cualquier equipo moderno.
- GPU recomendadas: no necesarias; opcionalmente cualquier GPU compatible con ONNX Runtime (CUDA, DirectML, CoreML) para acelerar.
- CPU: probado en Apple M4; cualquier CPU x86-64 o ARM reciente es suficiente.
- Cabe en GPU consumer: si, aunque el caso tipico es CPU.
- Despliegue: ONNX Runtime 1.32.0, kokoro-onnx 0.6.1, servicio HTTP Elvenspeak; no se mencionan vLLM, llama.cpp ni Ollama (no aplicables).
- Latencia: mediana de 0,181 s de computo por segundo de audio en el peor caso medido en M4; el resto de hardware dependera del host y del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Marcas temporales |
|---|---|---|---|---|---|---|
| Este modelo (Kokoro Q8F16 timed) | 82M | no disponible | en | Apache 2.0 | ONNX | si (por fonema) |
| Kokoro-82M v1.0 (original) | 82M | no disponible | en | Apache 2.0 | safetensors/PyTorch | no nativo |
| Kokoro-82M v1.0 ONNX INT8 timed (oficial) | 82M | no disponible | en | Apache 2.0 | ONNX | si (por fonema) |
| Kokoro-82M v1.0 ONNX q8f16 (sin timed) | 82M | no disponible | en | Apache 2.0 | ONNX | no |

La diferencia principal frente al INT8 timed oficial es el tamano (24,6 % menor) a costa de un 5,1 % mas de tiempo de sintesis y dos errores adicionales de palabra en la prueba con Whisper.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- La precision de las marcas temporales frente a anotaciones humanas no ha sido medida; solo se verifico cobertura y consistencia con el audio generado.
- Ligero aumento de latencia (+5,1 % mediano) y de errores de lectura (54 frente a 52) respecto al INT8 timed oficial.
- No se han evaluado preferencias de oyentes ni calidad subjetiva.
- Depende de la version concreta de kokoro-onnx (0.6.1) y ONNX Runtime (1.32.0); otras versiones pueden no soportar la salida `duration`.
- Riesgo de alucinacion fonetica o mala pronunciacion en texto no ingles o con simbolos no cubiertos por el vocabulario.
- Aunque la licencia es Apache 2.0, los datos de entrenamiento originales incluyen corpus con atribucion (CC BY 3.0 y CC BY 4.0); conviene revisar obligaciones de atribucion en uso comercial.
- El modelo no realiza comprension semantica; errores en la normalizacion de texto (numeros, siglas) afectan directamente a la salida.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/kokoro-82m-v1.0-q8f16-onnx-timed
- Modelo base: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Modelo original Kokoro: https://huggingface.co/hexgrad/Kokoro-82M
- Runtime Python kokoro-onnx: https://github.com/thewh1teagle/kokoro-onnx
- Releases de modelos kokoro-onnx: https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.1
- Banco de voces compacto: https://huggingface.co/strangelab/kokoro-82m-voices-v1.0-lossless
- Servicio Elvenspeak: https://github.com/promptctl/elvenspeak/tree/6925a7809413f5000ec470a600de64016be97ec5
- Configuracion de Elvenspeak: https://github.com/promptctl/elvenspeak/blob/6925a7809413f5000ec470a600de64016be97ec5/README.md#L285-L296
