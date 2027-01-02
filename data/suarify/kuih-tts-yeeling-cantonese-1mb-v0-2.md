# Suarify/kuih-tts-yeeling-cantonese-1mb-v0.2

## Resumen

kuih-tts-yeeling-cantonese-1mb-v0.2 es un modelo de sintesis de voz (text-to-speech) en cantonés desarrollado por Suarify, publicado el 30 de diciembre de 2026 en Hugging Face. Convierte texto en caracteres chinos (tradicionales o simplificados) en audio mono de 24 kHz con una voz femenina, y lo hace dentro de un unico archivo ONNX de 985 KB que se ejecuta integramente en CPU.

El modelo forma parte de la familia Kuih TTS, orientada a TTS de huella minima: la parte acustica tiene 0,57 millones de pesos y la parte textual 0,52 millones, empaquetados a 8 y 4 bits respectivamente. Su relevancia radica en que demuestra que es posible sintetizar voz en una lengua de bajos recursos como el cantonés con un coste de almacenamiento inferior a 1 MB y velocidades de hasta 31 veces el tiempo real en un solo hilo de CPU.

No es un modelo de lenguaje general ni un transformer grande: es un sistema TTS especializado, de un solo idioma (yue), pensado para entornos con recursos muy limitados, dispositivos embebidos o aplicaciones donde el tamano del binario es critico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en dos partes (acustica y textual) con pesos empaquetados a baja precision; no se especifica la arquitectura interna exacta (no disponible) |
| Parametros totales | 1,09 millones aproximadamente (0,57 M en la parte acustica + 0,52 M en la parte textual) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (parte acustica) y mayoritariamente a 4 bits (parte textual), desempaquetados al cargar el archivo |
| Idiomas soportados | Cantonés (yue) unicamente |
| Licencia | CC-BY-4.0 (texto de entrenamiento tambien CC-BY-4.0); el codigo de ejecucion es Apache-2.0 |
| Formato de pesos | ONNX (un unico archivo de 985 KB) |

Otros datos tecnicos: audio de salida mono a 24 kHz, frecuencia de muestreo fija, diccionario de entrada basado en el vocabulario de Kokoro v1.1, entrada `input_ids` de tipo int64 con forma [1, T], y controles de inferencia `speed`, `pitch` y `range` (float32).

## Arquitectura y entrenamiento

El modelo se compone de dos submodulos: una parte acustica de 0,57 millones de pesos que hereda del modelo Yeeling 1 MB y se adapta a esta voz con unas 600 lineas leidas por el modelo profesor de 9 MB (kuih-tts-yeeling-cantonese-9mb-v0.1); y una parte textual de 0,52 millones de pesos que aprende el timing, la altura tonal (pitch) y las caracteristicas del modelo de 9 MB a partir de 6.000 lineas. Los pesos se empaquetan a 8 bits en la parte acustica y mayoritariamente a 4 bits en la parte textual, y se desempaquetan una sola vez al cargar el archivo, lo que reduce el tamano en disco sin exigir desempaquetado en cada paso de inferencia.

El frontend textual usa el vocabulario de Kokoro v1.1 y se apoya en herramientas externas: ToJyutping para generar romanizacion jyutping y OpenCC para la conversion entre caracteres tradicionales y simplificados. El texto de entrenamiento procede del corpus Multi-purpose Cantonese life-scenarios (`leeduckgo/cantonese-life-scenarios-corpus`), bajo CC-BY-4.0. El audio profesor proviene de OmniVoice (`k2-fsa/OmniVoice`) y la comprobacion de calidad se realizo con SenseVoiceSmall (FunAudioLLM). No se menciona el uso de RLHF ni DPO, algo coherente con un modelo TTS de estas caracteristicas.

## Capacidades

- Sintesis de voz en cantonés a partir de texto en caracteres chinos, tanto tradicionales como simplificados.
- Voz femenina unica (Yeeling), sin clonacion de voz ni seleccion de hablante.
- Control de velocidad de habla mediante el parametro `speed` (1 = normal, >1 mas rapido).
- Control de altura tonal mediante `pitch` en semitonos y de variacion tonal mediante `range` (1 normal, 0,5 mas plano, 1,5 mas expresivo).
- Conversion automatica de texto a jyutping integrada en el frontend (ToJyutping) y normalizacion de escritura (OpenCC).
- Ejecucion en CPU sin GPU, con un unico archivo ONNX.
- No soporta tool calling, agentes, razonamiento, vision ni audio de entrada.
- No es multilingue: solo cantonés. La model card advierte explicitamente que solo habla cantonés.

## Casos de uso

- **Locucion de avisos y anuncios en cantonés en dispositivos embebidos**: por su tamano de 985 KB y su ejecucion en CPU, el modelo cabe en firmware de terminales de transporte, megafonia de comercios o paneles informativos que necesitan locuciones en cantonés sin conexion a red.
- **Aplicaciones moviles o de escritorio con restricciones de espacio**: en apps donde el paquete de instalacion debe mantenerse por debajo de unos pocos megabytes, este modelo ofrece TTS en cantonés con un coste marginal de almacenamiento.
- **Asistentes de voz para atencion al cliente en cantonés**: combinado con un ASR y un sistema de dialogos, puede generar respuestas habladas en cantonés en tiempo real (hasta 31 veces el tiempo real en un solo hilo de CPU segun la model card), lo que reduce el coste de servidores GPU.
- **Lectura automatica de textos cortos en herramientas educativas**: para aplicaciones de aprendizaje de cantonés que leen frases de ejemplo en caracteres chinos y muestran su pronunciacion; el control de `speed` permite adaptar la velocidad al nivel del estudiante.
- **Generacion de audiolibros o podcast de bajo coste**: para contenidos en cantonés donde la naturalidad no es critica y se prioriza la economia de recursos; el modelo permite renderizar grandes volumentes de texto en CPU.
- **Prototipado e investigacion en TTS de bajos recursos**: como referencia reproducible para estudiar tecnicas de empaquetado de pesos a 4 y 8 bits y destilacion de un modelo profesor de 9 MB a uno de 1 MB, con codigo Apache-2.0 disponible.
- **Integracion en pipelines de generacion de contenido**: mediante el script `synth.py` incluido y las dependencias `onnxruntime`, `soundfile`, `numpy`, `opencc-python-reimplemented` y `ToJyutping`, se puede automatizar la produccion de audio por lotes.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor y se evaluaron sobre 125 lineas en cantonés no usadas en entrenamiento. La comprobacion de inteligibilidad se ejecuto sobre la variante Fast; el archivo estandar contiene los mismos pesos.

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1,83 | 1,82 | 1,74 |
| Similitud de voz con el modelo de 9 MB (1 = identica) | 0,95 | 0,95 | 1 |
| Lineas comprendidas por SenseVoice (error de caracteres <= 35%) | 113 de 125 | no se ejecuto | 107 de 125 |
| Error medio de caracteres (mismas lineas) | 16% | no se ejecuto | 20% |
| Velocidad en 1 hilo de CPU (Ryzen 7 7730U) | 71x tiempo real | 31x tiempo real | 22x tiempo real |
| Tamano de archivo | 992 KB | 985 KB | 9,3 MB |

La model card advierte de que UTMOS mide calidad del sonido y no acento ni tonos, que las puntuaciones dependen de las lineas de prueba y que solo deben compararse dentro de esta tabla. La velocidad en navegador no se ha medido.

## Requisitos de hardware

- **VRAM estimada**: no requiere GPU; el modelo se ejecuta en CPU por diseno. El archivo de pesos ocupa 985 KB y el consumo de memoria adicional depende del runtime ONNX y del buffer de audio, no de VRAM.
- **GPU recomendadas**: no aplica; no se documenta ejecucion en GPU. Cualquier CPU modesta es suficiente.
- **Cabida en GPU consumer**: irrelevante en la practica; el modelo esta pensado para CPU. En una GPU consumer se ejecutaria mediante ONNX Runtime con backend CUDA o similar, pero no hay datos de rendimiento en GPU.
- **Rendimiento en CPU**: 31 veces el tiempo real en un solo hilo de un Ryzen 7 7730U para el archivo estandar, y 71 veces en la variante Fast 0.2. La latencia por frase depende de la longitud del texto y del numero de caracteres a procesar por ToJyutping y OpenCC.
- **Opciones de despliegue**: ONNX Runtime (`onnxruntime`), con las dependencias Python `soundfile`, `numpy`, `opencc-python-reimplemented` y `ToJyutping`. El repositorio incluye `synth.py` como script de sintesis. No se indican integraciones con servidores de inferencia (vLLM, TGI, Ollama), que ademas no son aplicables directamente a un TTS ONNX.
- **Plataformas**: el formato ONNX permite despliegue en entornos con ONNX Runtime, incluidos escritorio, servidores y, en principio, dispositivos con runtime ONNX. La model card no detalla talentas soportadas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de archivo | Salida | Velocidad (1 hilo de CPU) | Naturalidad | Licencia |
|---|---|---|---|---|---|---|
| kuih-tts-yeeling-cantonese-1mb-v0.2 (este) | TTS cantonés, ONNX | 985 KB | 24 kHz mono | 31x tiempo real | UTMOS22 1,82 | CC-BY-4.0 |
| kuih-tts-yeeling-cantonese-1mb-fast-0.2 | TTS cantonés, ONNX | 992 KB | 24 kHz mono | 71x tiempo real | UTMOS22 1,83 | CC-BY-4.0 |
| kuih-tts-yeeling-cantonese-9mb-v0.1 | TTS cantonés, ONNX | 9,3 MB | 24 kHz mono | 22x tiempo real | UTMOS22 1,74 | CC-BY-4.0 |
| Yeeling 1 MB (rojak) | TTS (voz origen), ONNX | 1 MB | no disponible | no disponible | no disponible | no disponible |

No se han encontrado otras alternativas de TTS en cantonés de tamano comparable en la informacion proporcionada. Los tres modelos de la familia Kuih TTS son directamente comparables entre si: el 1 MB estandar sacrifica velocidad frente al Fast 0.2 a cambio de una diferencia minima de similitud de voz (ambos 0,95) y un tamano ligeramente menor; el 9 MB es mas grande y lento pero no obtiene mejor UTMOS22 que la version de 1 MB segun los datos de la model card.

## Limitaciones y advertencias

- **Idioma unico**: solo habla cantonés. No admite mandarin, ingles ni otras lenguas, y la entrada debe ser texto en caracteres chinos (traditionales o simplificados).
- **Inteligibilidad**: las frases cortas y las palabras poco frecuentes pueden resultar poco claras; el error medio de caracteres medido con SenseVoice es del 16% en las 125 lineas de prueba para la variante Fast.
- **Metricas automaticas**: las puntuaciones provienen de una evaluacion automatica (UTMOS22 y SenseVoice), no de una prueba perceptual con oyentes humanos.
- **Naturalidad baja**: UTMOS22 de 1,82 sobre 5; la propia model card senala que el UTMOS es bajo para esta voz incluso en el modelo de 9 MB.
- **Naturaleza del tono y acento**: UTMOS no mide la correccion de acento ni de tonos; que la puntuacion sea baja no informa directamente sobre si el cantonés suena natural a un oyente nativo.
- **Voz unica**: no hay seleccion de hablante ni clonacion; siempre es la misma voz femenina (Yeeling).
- **Sin datos de rendimiento en navegador**: la velocidad en entorno web no ha sido medida.
- **Licencia CC-BY-4.0**: se permite uso comercial, pero debe mantenerse la atribucion; el texto de entrenamiento es CC-BY-4.0 y el codigo de ejecucion Apache-2.0.
- **Sin garantia**: el modelo y sus salidas se proporcionan tal cual ("AS IS"), sin garantia de ningun tipo ni responsabilidad por parte del autor.
- **Ausencia de contexto largo**: no es un modelo de lenguaje; no gestiona conversaciones multi-turno ni contexto textual extendido, solo texto que se convierte en audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-1mb-v0.2
- Variante Fast 0.2: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-1mb-fast-0.2
- Modelo profesor de 9 MB: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1
- Voz origen Yeeling 1 MB: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-v0.2
- Repositorio GitHub de Kuih TTS: https://github.com/suarify/kuih-tts
- Corpus de texto de entrenamiento: https://huggingface.co/leeduckgo/cantonese-life-scenarios-corpus
- Profesor de audio (OmniVoice): https://huggingface.co/k2-fsa/OmniVoice
- Comprobacion ASR (SenseVoiceSmall): https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-1mb-v0.2/tree/main/samples
