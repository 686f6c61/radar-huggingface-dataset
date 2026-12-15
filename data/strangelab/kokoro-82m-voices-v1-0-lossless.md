# strangelab/kokoro-82m-voices-v1.0-lossless

## Resumen

`strangelab/kokoro-82m-voices-v1.0-lossless` es un banco de voces empaquetado para el modelo de síntesis de voz Kokoro-82M de Hexgrad. No es un modelo de generación de audio en sí: contiene los 54 embeddings de voz (estilo de habla) que el runtime `kokoro-onnx` necesita para sintetizar texto a voz, almacenados en un único fichero NumPy comprimido con LZMA y orden column-major. El autor, Strange Lab, lo publica como alternativa a `voices-v1.0.bin` original, reduciendo el tamaño de descarga de 28,21 MB a 17,69 MB sin pérdida de calidad.

La propuesta es puramente de ingeniería de empaquetado: los 27.540 valores de fila de los 54 vectores de voz se decodifican byte a byte idénticos al banco original, y las pruebas del autor con `kokoro-onnx` 0.6.1 y 0.4.9 sobre ONNX Runtime 1.32.0 en CPU devuelven muestras de audio idénticas en inglés americano, inglés británico, francés y español. El coste es una búsqueda por nombre más lenta (47 ms frente a 0,19 ms en Apple M4), porque el banco se descomprime bajo demanda.

Es relevante para despliegues offline o con ancho de banda limitado que necesiten el conjunto completo de 54 voces, y para integrarlo en frameworks como Pipecat mediante `voices_path`. La licencia Apache 2.0 y el hecho de que el modelo base Kokoro-82M sea de 82 millones de parámetros lo hacen adecuado para inferencia local en CPU y dispositivos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: banco de embeddings de voz (fichero NumPy `.bin` comprimido con LZMA) para el modelo Kokoro-82M |
| Parametros totales | 82 M (del modelo base Kokoro-82M; el banco de voces no contiene parámetros de red) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo Kokoro-82M y del runtime) |
| Tipos de cuantizacion | No aplica al banco; el modelo de síntesis asociado se distribuye en INT8 y FP32 |
| Idiomas soportados | No disponibles en la model card; las pruebas del autor cubren inglés americano, inglés británico, francés y español |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bin` (archivo NumPy comprimido con LZMA, orden column-major); el modelo de síntesis asociado usa ONNX |

## Arquitectura y entrenamiento

Este repositorio no entrena ni define una arquitectura de red neuronal: es un artefacto de datos que empaqueta los 54 vectores de estilo de voz de Kokoro v1.0. Cada voz es un array NumPy que `kokoro-onnx` consume como condicionamiento de estilo en la síntesis. El fichero compacto almacena cada array en orden column-major y aplica compresión ZIP LZMA, de modo que el banco completo ocupa 17,69 MB frente a los 28,21 MB del original, un ahorro de 10,53 MB (7,4 % con el modelo INT8 y 3,0 % con FP32).

El modelo base, `hexgrad/Kokoro-82M`, es un TTS de 82 millones de parámetros con licencia Apache 2.0. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no se documentan en la información disponible. La innovación técnica del repositorio es el empaquetado sin pérdida: los 27.540 valores de fila decodificados coinciden byte a byte con el banco original, y la expansión con NumPy 2.5.5 reproduce el SHA-256 del fichero original. El coste es que la búsqueda por nombre descomprime la voz en cada llamada, por lo que el autor recomienda reutilizar el array decodificado o expandir el banco una sola vez si la aplicación busca voces por nombre en cada petición.

## Capacidades

- Síntesis de voz offline a 24 kHz en mono mediante `kokoro-onnx` y ONNX Runtime en CPU.
- Acceso a las 54 voces del banco Kokoro v1.0 por nombre (por ejemplo, `af_heart`).
- Reutilización del array de voz entre múltiples llamadas a `tts.create` para evitar descompresiones repetidas.
- Integración con Pipecat 1.16.0 mediante `KokoroTTSService(voices_path=..., model_path=...)`.
- Compatibilidad verificada con `kokoro-onnx` 0.6.1 (grafo INT8 actual) y 0.4.9 (grafo INT8 anterior) sobre ONNX Runtime 1.32.0.
- Expansión a un banco sin comprimir de 28,21 MB que restaura el comportamiento de búsqueda original.
- No incluye el modelo de síntesis: requiere descargar por separado `kokoro-v1.0.int8.onnx` (114,12 MB) o `kokoro-v1.0.onnx` FP32 (325,51 MB).

## Casos de uso

- Lectura de texto en aplicaciones offline: el banco permite sintetizar frases con las 54 voces sin conexión, usando `kokoro-v1.0.int8.onnx` y ONNX Runtime en CPU; el ahorro de 10,53 MB es útil en instaladores y actualizaciones OTA.
- Asistentes de voz embebidos en Pipecat: se integra como `voices_path` en `KokoroTTSService` y ofrece audio mono a 24 kHz en local, sin depender de servicios cloud.
- Aplicaciones con ancho de banda limitado que necesitan todo el catálogo de voces: el banco compacto reduce la descarga inicial; si la app busca voces por nombre en cada petición, se expande una vez tras la descarga y se conserva el ahorro de transferencia.
- Pipelines de audio multi-idioma: las pruebas del autor cubren inglés americano, británico, francés y español con audio idéntico al banco original, lo que permite validar la paridad antes de migrar.
- Servicios de lectura de documentos o noticias por lotes: se decodifica la voz una vez y se reutiliza el array en llamadas sucesivas a `tts.create`, evitando el coste de 47 ms por búsqueda.
- Despliegue en dispositivos de consumo (por ejemplo, Apple M4 en CPU): el autor midió 1,89 s para cargar el modelo INT8 y terminar la primera frase, frente a 1,81 s con el banco original, un sobrecoste de 80 ms.
- Sustitución transparente en instalaciones existentes: al ser byte a byte idéntico tras decodificar, se puede reemplazar el fichero de voces sin cambiar el código de síntesis.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en Apple M4 con CPU y el modelo INT8:

| Metrica | Banco original | Banco lossless |
|---|---:|---:|
| Banco de voces solo (MB) | 28,21 | 17,69 |
| Banco + modelo INT8 de 114,12 MB (MB) | 142,33 | 131,81 |
| Banco + modelo FP32 de 325,51 MB (MB) | 353,72 | 343,19 |
| Ahorro por compresión del banco (MB) | — | 10,53 |
| Filas de voz idénticas byte a byte (de 27.540) | — | 27.540 |
| Búsqueda mediana por nombre (ms) | 0,19 | 47 |
| Carga de INT8 y primera frase (s) | 1,81 | 1,89 |

No se han publicado resultados de benchmarks de calidad de audio (MOS, WER) en la información disponible. La única métrica de calidad es la paridad byte a byte de las filas de voz y la identidad de las muestras de audio en cuatro lecturas cortas.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia se ejecuta en CPU con ONNX Runtime. El modelo INT8 ocupa 114,12 MB en disco y el banco 17,69 MB.
- GPU recomendadas: no disponibles; el autor solo documenta ejecución en CPU (Apple M4).
- Cabe en cualquier equipo de consumo: el total con INT8 es de 131,81 MB y con FP32 de 343,19 MB.
- Opciones de despliegue: `kokoro-onnx` 0.6.1 o 0.4.9 con ONNX Runtime 1.32.0, y Pipecat 1.16.0 mediante `KokoroTTSService`.
- Latencia y throughput: búsqueda por nombre de 47 ms de mediana (frente a 0,19 ms del original); carga del INT8 y primera frase en 1,89 s. No se documenta throughput de síntesis.

## Comparativa con modelos similares

| Alternativa | Tipo | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Banco original `voices-v1.0.bin` | Banco de voces Kokoro | 28,21 MB | No aplica | Apache 2.0 | Búsqueda por nombre en 0,19 ms; sin compresión |
| Voces individuales `onnx-community/Kokoro-82M-v1.0-ONNX` | Ficheros de voz sueltos | ~0,52 MB por voz | No aplica | Apache 2.0 | Instalación inicial más pequena si solo se usan pocas voces |
| `hexgrad/Kokoro-82M` | Modelo TTS base | 82 M parámetros | No disponible | Apache 2.0 | Requiere banco de voces y runtime para sintetizar |

## Limitaciones y advertencias

- No es un modelo completo: sin un fichero de síntesis Kokoro (`kokoro-v1.0.int8.onnx` o FP32) no genera audio.
- La búsqueda por nombre es unas 247 veces más lenta que en el banco original (47 ms frente a 0,19 ms); en aplicaciones que buscan voz en cada petición conviene reutilizar el array o expandir el banco.
- La expansión restaura el tamano original de 28,21 MB, por lo que el ahorro de espacio en disco desaparece tras expandir.
- Los datos de benchmarks son declarados por el autor y figuran como no verificados.
- No se documentan sesgos, tasas de alucinación ni límites de contexto del modelo base en la información disponible.
- Los idiomas soportados no se listan formalmente; las pruebas solo cubren inglés americano, británico, francés y español.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribución correspondiente al modelo base de Hexgrad.
- El repositorio tiene 0,0 GB de tamano declarado y 103 descargas, lo que sugiere un artefacto pequeno y poco adoptado; conviene validar la integridad del fichero antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/kokoro-82m-voices-v1.0-lossless
- Model card (fuente de mediciones): https://huggingface.co/strangelab/kokoro-82m-voices-v1.0-lossless/blob/b7eec6a60f9e775011c0f1f8fe7173feb116dc27/README.md
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Ficheros del modelo de síntesis INT8: https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.1
- Voces individuales ONNX: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/tree/main/voices
- Servicio TTS de Pipecat: https://reference-server.pipecat.ai/en/latest/_modules/pipecat/services/kokoro/tts.html
