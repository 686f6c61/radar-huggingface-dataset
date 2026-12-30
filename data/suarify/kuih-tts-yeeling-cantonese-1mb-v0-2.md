# Suarify/kuih-tts-yeeling-cantonese-1mb-v0.2

## Resumen

kuih-tts-yeeling-cantonese-1mb-v0.2 es un modelo de sintesis de voz (text-to-speech) en cantonés desarrollado por Suarify, publicado como un unico archivo ONNX de 985 KB. Genera audio mono a 24 kHz a partir de caracteres chinos, tanto en escritura tradicional como simplificada, y esta disenado para ejecutarse en CPU sin GPU. La voz es femenina y corresponde al perfil Yeeling.

El modelo forma parte de la familia Kuih TTS del mismo autor, que prioriza un tamano minimo de despliegue (del orden de 1 MB) frente a modelos TTS convencionales de cientos de megabytes. Su relevancia practica esta en escenarios con recursos muy limitados: dispositivos embebidos, navegadores, sistemas sin aceleracion y aplicaciones donde el peso del binario es critico. Incluye control de velocidad, tono y rango de entonacion mediante tensores de entrada.

El repositorio indica que los pesos estan empaquetados a 8 bits en la parte de audio (0,57 M parametros) y mayoritariamente a 4 bits en la parte de texto (0,52 M parametros), con desempaquetado al cargar el archivo. La salida es compatible con los ids de vocabulario de Kokoro v1.1 generados por el frontend incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS de dos componentes: parte de texto de 0,52 M parametros y parte de audio de 0,57 M parametros, exportado a ONNX) |
| Parametros totales | Aproximadamente 1,09 M (0,57 M audio + 0,52 M texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Empaquetado a 8 bits (parte de audio) y mayoritariamente 4 bits (parte de texto), con desempaquetado al cargar el archivo |
| Idiomas soportados | Cantonés (yue) exclusivamente, con entrada en caracteres chinos tradicionales o simplificados |
| Licencia | CC-BY-4.0 (modelo); codigo de ejecucion Apache-2.0 |
| Formato de pesos | ONNX (archivo unico de 985 KB) |

## Arquitectura y entrenamiento

El modelo se compone de dos submodulos empaquetados en un unico ONNX. La parte de audio (0,57 M parametros) parte de la voz Yeeling 1 MB y se adapto a la voz objetivo con aproximadamente 600 lineas leidas por la variante de 9 MB del mismo autor. Posteriormente, la parte de texto (0,52 M parametros) aprendio de 6.000 lineas el timing, la entonacion y las caracteristicas acusticas de la variante de 9 MB. Los pesos se almacenan cuantizados a 8 y 4 bits y se desempaquetan una sola vez en el momento de cargar el archivo.

La entrada del modelo son `input_ids` de tipo int64 con forma [1,T], correspondientes a los ids de vocabulario Kokoro v1.1 producidos por el frontend incluido en el repositorio (`frontend/`). Ademas, acepta cuatro tensores escalares de control: `speed` (1 = normal, valores mayores aceleran), `pitch` (semitonos arriba o abajo, 0 por defecto) y `range` (movimiento de entonacion: 1 = normal, 0,5 = mas plano, 1,5 = mas expresivo). El frontend emplea ToJyutping para el romanizado jyutping y OpenCC para la conversion de escritura. Los datos de texto de entrenamiento proceden del corpus Multi-purpose Cantonese life-scenarios (`leeduckgo/cantonese-life-scenarios-corpus`, CC-BY-4.0); el audio de profesor es OmniVoice (`k2-fsa/OmniVoice`) y la comprobacion de calidad se realizo con SenseVoiceSmall (FunAudioLLM).

## Capacidades

- Sintesis de voz en cantonés a 24 kHz, mono, en un unico archivo ONNX de 985 KB.
- Entrada de texto en caracteres chinos tradicionales o simplificados, convertidos internamente mediante OpenCC.
- Control de velocidad (`speed`), tono en semitonos (`pitch`) y rango de entonacion (`range`).
- Ejecucion en CPU sin requerir GPU; el autor reporta 31 veces el tiempo real en un hilo de CPU en un Ryzen 7 7730U.
- Voz femenina del perfil Yeeling, con coincidencia de voz de 0,95 respecto a la variante de 9 MB.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multimodal; el modelo es exclusivamente de texto a voz.

## Casos de uso

- Lectura de avisos y notificaciones en aplicaciones moviles y de escritorio: la huella de 985 KB permite incluirlo en paquetes pequenos sin inflar el tamano de la aplicacion y funciona sin GPU.
- Sistemas embebidos y dispositivos IoT con CPU: la ejecucion a 31 veces el tiempo real en un hilo permite sintetizar frases cortas en tiempo real o en modo casi instantaneo.
- Integracion en el navegador mediante ONNX Runtime Web: al ser un unico ONNX de menos de 1 MB, encaja en entornos donde el tamano de descarga es restrictivo (la velocidad en navegador no ha sido medida por el autor).
- Accesibilidad en cantonés: lectura en voz alta de contenido en chino, tanto tradicional como simplificado, para usuarios con discapacidad visual en entornos sin hardware dedicado.
- Prototipado y desarrollo de asistentes de voz en cantonés: sirve como base con licencia permisiva (CC-BY-4.0) para pruebas rapidas y demos antes de escalar a modelos mayores.
- Aplicaciones educativas de aprendizaje de cantonés: con el control de `speed` y `pitch`, se pueden generar locuciones mas lentas o con entonacion ajustada para ejercicios de pronunciacion.

## Benchmarks y rendimiento

| | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1,83 | 1,82 | 1,74 |
| Coincidencia de voz con 9 MB (1 = igual) | 0,95 | 0,95 | 1 |
| Lineas comprendidas por SenseVoice (error de caracter 35 % o menor) | 113 de 125 | no ejecutado | 107 de 125 |
| Error medio de caracter en las mismas lineas | 16 % | no ejecutado | 20 % |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 71x tiempo real | 31x | 22x |
| Tamano de archivo | 992 KB | 985 KB | 9,3 MB |

La evaluacion se hizo con 125 lineas de cantonés no usadas en entrenamiento. La comprobacion de la voz se ejecuto sobre la variante Fast; el archivo estandar contiene los mismos pesos. El autor advierte que UTMOS mide calidad sonora, no acento ni tonos, y que las puntuaciones solo son comparables dentro de esta tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (ejecucion en CPU); al ser un ONNX de 985 KB, el consumo de memoria adicional es minimo.
- GPU recomendadas: no son necesarias; el modelo esta pensado para CPU. No se han publicado datos sobre aceleracion en GPU.
- Cabe en cualquier GPU consumer, aunque el uso de GPU no aporta datos medidos.
- Opciones de despliegue: ONNX Runtime (Python, `onnxruntime`), y por extension entornos compatibles con ONNX (incluido ONNX Runtime Web, mencionado por el autor aunque sin medicion de velocidad).
- Latencia y throughput: 31 veces el tiempo real en un hilo de CPU Ryzen 7 7730U (variante estandar); 71 veces en la variante Fast 0.2. No se han medido velocidades en navegador.
- Dependencias de ejecucion: `onnxruntime`, `soundfile`, `numpy`, `opencc-python-reimplemented` y `ToJyutping`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Calidad (UTMOS22) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yeeling-cantonese-1mb-v0.2 | ~1,09 M | Texto en chino (cantonés) | 1,82 | CC-BY-4.0 | Hugging Face, ONNX |
| kuih-tts-yeeling-cantonese-1mb-fast-0.2 | ~1,09 M | Texto en chino (cantonés) | 1,83 | CC-BY-4.0 | Hugging Face, ONNX |
| kuih-tts-yeeling-cantonese-9mb-v0.1 | No disponible (~9,3 MB de archivo) | Texto en chino (cantonés) | 1,74 | CC-BY-4.0 | Hugging Face, ONNX |
| Otros modelos TTS en cantonés | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo habla cantonés; no cubre mandarin ni otros idiomas.
- Las frases cortas y las palabras poco frecuentes pueden resultar poco inteligibles.
- Las puntuaciones proceden de evaluacion automatica, no de una prueba de escucha humana.
- UTMOS es bajo para esta voz, incluso en la variante de 9 MB.
- La evaluacion de la variante estandar v0.2 no incluye la prueba con SenseVoice (marcada como "not run"), por lo que las cifras de inteligibilidad mostradas corresponden a la variante Fast.
- La velocidad en navegador no ha sido medida.
- Licencia CC-BY-4.0: el uso comercial esta permitido, pero exige mantener la atribucion del autor y de las fuentes de datos (corpus de vida cotidiana en cantonés, CC-BY-4.0); el codigo de ejecucion es Apache-2.0.
- Las metricas de la tabla solo son comparables dentro del mismo conjunto de lineas de prueba del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-1mb-v0.2
- Variante Fast 1 MB: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-1mb-fast-0.2
- Variante 9 MB: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Corpus de entrenamiento: https://huggingface.co/leeduckgo/cantonese-life-scenarios-corpus (referencia indicada por el autor)
- Profesor de audio OmniVoice: `k2-fsa/OmniVoice` (referencia indicada por el autor)
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-1mb-v0.2/resolve/main/samples/01.wav (y 02.wav a 10.wav en el mismo directorio)
