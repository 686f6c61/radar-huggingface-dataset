# Suarify/kuih-tts-yana-rojak-1mb-fast-0.2

## Resumen

kuih-tts-yana-rojak-1mb-fast-0.2 es un modelo de sintesis de voz (text-to-speech) de 1 MB desarrollado por Suarify, identificado como parte de la familia Kuih TTS. Emplea una voz femenina de "rojak" malasio, termino que designa la mezcla natural de ingles, malayo y mandarin propia del habla cotidiana de Malasia, y genera audio mono a 24 kHz. Su propuesta principal es un empaquetado extremo de pesos: un unico fichero ONNX de 992 KB que ejecuta sintesis a 78x tiempo real en un solo hilo de CPU, aproximadamente el doble de rapido que su version base Yana 1 MB v0.2.

El modelo nace como destilacion del modelo Yana de 9 MB (v0.1), del que hereda voz y pesos tras un proceso de compresion en dos etapas (componente de audio y componente de texto). La version "Fast 0.2" mantiene los mismos pesos y no requiere reentrenamiento: optimiza las operaciones matematicas internas sustituyendo 64 ondas senoidales por una formula cerrada y aplicando una transformada de Fourier de dos pasos. Licenciado bajo Apache-2.0, su relevancia actual radica en ofrecer TTS multilingue de calidad aceptable en un tamano inferior a 1 MB, apto para entornos sin GPU, servidores modestos o dispositivos con restricciones severas de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS por destilacion en dos componentes (modelo de audio + modelo de texto), inferencia ONNX |
| Parametros totales | ~1,09 M aproximados (0,57 M de audio + 0,52 M de texto, empaquetados a 8 y 4 bits respectivamente) |
| Dimensionalidad de salida | Audio mono a 24 kHz |
| Longitud de contexto | No aplica (modelo TTS; longitud de entrada no indicada) |
| Tipos de cuantizacion | Empaquetado a 8 bits (parte de audio) y principalmente 4 bits (parte de texto); se desempaca al cargar |
| Idiomas soportados | Ingles, malayo, mandarin y mezclas entre ellos (codigo en, ms, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero unico de 992 KB) |
| Tamano del repositorio | 0,0 GB (según HF) |
| Pipeline | text-to-speech |
| Libreria | onnx |
| Entradas | `input_ids` (int64 [1,T]), `speed`, `pitch`, `range` (float32 [1]) |

## Arquitectura y entrenamiento

El modelo se compone de dos piezas: un componente de sonido de 0,57 M de pesos, entrenado primero con perdidas espectrales y despues con una etapa adversarial sobre ~12.400 lineas generadas por el modelo Yana de 9 MB a velocidades y tonos variados; y un componente de texto de 0,52 M de pesos, entrenado para reproducir el timing, tono y features del modelo de 9 MB. El vocabulario de entrada corresponde al de Kokoro v1.1 y se obtiene desde el directorio `frontend/` del repositorio. Los pesos se empaquetan a 8 bits (audio) y 4 bits (texto) y se desempaquetan una unica vez en carga.

La optimizacion de la version Fast no conlleva reentrenamiento: sustituye el calculo de 64 ondas senoidales por una formula cerrada y emplea una transformada de Fourier de dos pasos, reduciendo la carga aritmetica manteniendo los mismos pesos. El modelo acepta controles explicitos de `speed` (1 normal, >1 mas rapido), `pitch` (semitons arriba/abajo, por defecto 0) y `range` (amplitud tonal: 1 normal, 0,5 mas plano, 1,5 mas vivo).

## Capacidades

- Sintesis de voz femenina con acento malasio y configuracion "rojak" (mezcla de idiomas).
- Idiomas: ingles local malasio, malayo y mandarin, incluido trabajo en lineas que mezclan dos o tres de ellos.
- Control de velocidad de habla mediante parametro `speed`.
- Control de tono mediante parametro `pitch` (en semitonos).
- Control de rango tonal mediante parametro `range`.
- Inferencia en CPU con alta velocidad (78x tiempo real a 1 hilo; 90x a 4 hilos).
- Salida de audio mono a 24 kHz.
- No dispone de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Atcencion al cliente en Malasia: atiende conversaciones en ingles local, malayo o mixto, con un coste de inferencia minimo en servidores sin GPU.
- Sistemas embebidos y dispositivos con poca memoria: el fichero ONNX de 992 KB cabe en dispositivos IoT, Raspberry Pi o navegador, permitiendo voces sinteticas sin elevado consumo.
- Aplicaciones de navegacion o asistentes de voz locales en vehiculos: la velocidad de 78x a 1 hilo permite respuestas casi instantaneas sin GPU dedicada.
- Prototipos de chatbots multiidioma: permite experimentar TTS en una mezcla de ingles, malayo y mandarin con una sola voz y un binario trivial.
- Generacion de audio para contenidos de redes sociales en dialecto rojak: reproduce frases cotidianas con acento local y mezclas linguisticas reales.
- Traduccion o doblaje ligero de avisos y notificaciones: sintesis de avisos cortos con control de pitch y velocidad para sonidos compensatorios.
- Sistemas de lectura de texto en kioscos o puntos de informacion: servicio sin GPU con latencia baja y sin consumir almacenamiento.
- Investigacion sobre destilacion de modelos TTS: util como caso de estudio de compresion a <1 MB con perdidas controladas.

## Benchmarks y rendimiento

Evaluacion sobre 90 lineas no vistas (20 ingles local, 20 malayo, 20 mandarin, 15 ingles+malayo, 15 mandarin+ingles):

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 2,93 | 2,91 | 2,83 | 2,39 |
| CER medio | 6,7% | 6,9% | 6,8% | 9,9% |
| CER en mandarin + ingles | 13,4% | 12,7% | 11,1% | 20,6% |
| Tamano del fichero | 992 KB | 985 KB | 9,3 MB | 986 KB |
| Velocidad a 1 hilo CPU (Ryzen 7 7730U) | 78x tiempo real | 36x | 27x | 35x |
| Velocidad a 4 hilos CPU | 90x tiempo real | 50x | 37x | 48x |

Verificacion adicional sobre 28 lineas no vistas:

| Metrica | Fast 0.2 | 9 MB v0.1 |
|---|---|---|
| CER mandarin+malayo (14 lineas) | 9,9% | 16,1% |
| CER tres idiomas en una linea (14 lineas) | 11,9% | 10,3% |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el ONNX pesa 992 KB, con pico de memoria bajo (dependiente del runtime ONNX).
- GPU recomendadas: no aplica; probado en CPU (Ryzen 7 7730U).
- Cabe en cualquier CPU moderna y en dispositivos embebidos; no hay requisito de GPU de consumo.
- Opciones de despliegue: onnxruntime en Python (dependencias: `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba`, `pypinyin`). No se documentan otros runtimes.
- Latencia y throughput: 78x tiempo real a 1 hilo, 90x a 4 hilos; la velocidad en navegador no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto/Entrada | Calidad (UTMOS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kuih-tts-yana-rojak-1mb-fast-0.2 | ~1,09 M empaquetados (~992 KB) | en, ms, zh, mezclas | Kokoro v1.1 ids | 2,93 | Apache-2.0 | ONNX en HF |
| kuih-tts-yana-rojak-1mb-v0.2 | ~1 MB | en, ms, zh | Kokoro v1.1 ids | 2,91 | Apache-2.0 | ONNX en HF |
| kuih-tts-yana-rojak-9mb-v0.1 | 9,3 MB | en, ms, zh | Kokoro v1.1 ids | 2,83 | Apache-2.0 | ONNX en HF |
| kuih-tts-yana-rojak-1mb-v0.1 | 986 KB | en, ms, zh | Kokoro v1.1 ids | 2,39 | Apache-2.0 | ONNX en HF |

No se dispone de datos sobre otras familias TTS comparables (por ejemplo Kokoro o XTTS) en la informacion proporcionada; no obstante, la tabla de la model card indica que las comparaciones de UTMOS solo deben interpretarse dentro de la propia familia Kuih TTS, ya que dependen de las lineas de prueba.

## Limitaciones y advertencias

- Las lineas que mezclan mandarin e ingles presentan ligeramente mas errores de reconocimiento que el modelo de 9 MB (13,4% frente a 11,1%).
- Una palabra suelta en malayo dentro de una frase en mandarin puede resultar poco clara.
- No soporta tamil.
- Ciertas expresiones de jerga pueden sintetizarse de forma incorrecta.
- UTMOS mide calidad del sonido, no acento; la mejora frente a 9 MB no implica que suene mejor.
- El modelo de 9 MB se midio sin su filtro tonal opcional, por lo que las comparaciones no son homogeneas en ese aspecto.
- La velocidad en navegador no se ha medido y no hay datos de latencia en GPU.
- El modelo usa alrededor de 1 MB de pesos cuantizados, lo que implica una perdida esperada de fidelidad frente a modelos de mayor tamano.
- El estado del repositorio indica muy reciente creacion y actualizacion (diciembre de 2026) con 0 descargas; no existe validacion de la comunidad.
- Licencia Apache-2.0 permite uso comercial y no comercial, pero el autor remite a la licencia de los modelos upstream declarada en el frontmatter y al NOTICE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yana-rojak-1mb-fast-0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Version base Yana 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yana-rojak-1mb-v0.2
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yana-rojak-1mb-fast-0.2/resolve/main/samples/01.wav (y 02.wav a 10.wav)
