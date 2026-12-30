# Vana-Labs/stt-tinyasr-armenian-decoder

## Resumen

Vana-Labs/stt-tinyasr-armenian-decoder es un decodificador experimental escrito en Rust que actúa como capa de posprocesado sobre el reconocedor de voz TinyASR de Telegram. Su objetivo es corregir errores numéricos en armenio: cuando TinyASR transcribe un importe hablado como `ութ հարյուր հազար` (800.000) pero escribe `8000`, el decodificador compara lecturas adicionales de la misma sección y restaura los ceros perdidos si dos o más lecturas coinciden.

Se trata de una publicación solo de código: no incluye pesos nuevos, no hay fine-tuning y no se llama a ningún segundo reconocedor. Los cuatro ficheros de modelo utilizados coinciden byte a byte con la versión original de Telegram TinyASR (revisión fijada), que se descarga al ejecutar el script de preparación (76.029.181 bytes comprimidos entre los paquetes de voz de armenio y georgiano).

Es relevante para desarrolladores que despliegan ASR en dispositivo con Rust: demuestra cómo un verificador determinista puede mitigar errores sistemáticos de números en armenio sin cambiar el modelo, e incluye una evaluación reproducible sobre 932 clips públicos de FLEURS y un conjunto de pruebas controladas. El alcance es acotado: solo aplica la comprobación numérica al armenio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador y posprocesador en Rust sobre el reconocedor TinyASR de Telegram (etiquetas: automatic-speech-recognition, tinyasr, rust, on-device) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (segmentos de audio de hasta 90 segundos por fichero en el ejemplo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hy, ka, en, ru, uk |
| Licencia | MIT para el adaptador Tetro, programa de ejemplo y scripts de evaluacion; Apache 2.0 para la libreria Rust incluida y sus modificaciones |
| Formato de pesos | no aplica: liberacion solo de codigo; los pesos se descargan de Telegram TinyASR (modelos verificados por tamano y SHA-256 en models.json) |
| Entrada de audio | PCM mono 16 kHz, little-endian, float32 |
| Requisitos de ejecucion | Rust con soporte de edition 2024, Python 3 y FFmpeg |
| Pipeline | automatic-speech-recognition |
| Descargas y likes en HF | 0 descargas, 0 likes |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. El componente de reconocimiento es TinyASR, desarrollado por Telegram, y se usa tal cual desde su revisión fijada. Sobre él, Vana Labs añade un adaptador Tetro, un programa de ejemplo y un decodificador en Rust que aplica dos correcciones: una comprobación de números en armenio y un arreglo de puntuación que evita que TinyASR añada un punto inglés tras un punto armenio.

La comprobación numérica funciona pidiendo al mismo reconocedor que deletree la cantidad a partir de un segmento corto de la grabación; cuando dos o más lecturas coinciden y ningún valor reconocido las contradice, se restauran los ceros que faltan. No hay pesos nuevos, fine-tuning, llamadas externas de transcripción ni un segundo reconocedor. El pipeline completo se ejecuta en local: Silero detecta voz, TinyLID identifica el idioma por segmento y, tras la descarga inicial y la compilación, la decodificación funciona sin conexión.

## Capacidades

- Reconocimiento de voz en armenio, georgiano, inglés, ruso y ucraniano; la detección automática escoge un idioma por segmento y puede fallar en audio corto o mezclado.
- Corrección de cantidades numéricas en armenio mediante lectura redundante y acuerdo entre lecturas.
- Corrección de puntuación para evitar el punto inglés duplicado tras el punto armenio.
- Detección de actividad de voz con Silero e identificación de idioma con TinyLID.
- Salida en tres campos separados por tabuladores: idioma, transcripción antes de la comprobación numérica y texto final.
- Procesamiento por lotes de uno o varios ficheros de hasta 90 segundos cada uno; para grabaciones más largas se recomienda segmentar (Tetro hace su propia segmentación).
- Ejecución local y sin conexión tras la preparación, con verificación de hashes de los modelos descargados.

## Casos de uso

- Verificación de importes en armenio: para grabaciones de reuniones o notas de voz donde se dictan cifras, la comprobación restaura ceros perdidos (por ejemplo, `8000` → `800.000`) cuando las lecturas redundantes coinciden.
- Transcripción en dispositivo en Rust: el decodificador se compila como binario y funciona sin conexión tras descargar y verificar los modelos, adecuado para equipos con recursos limitados.
- Procesos de evaluación reproducible: `python3 tools/verify.py` recalcula la tabla de word error sobre las 932 comparaciones guardadas de FLEURS sin descargar modelos.
- Preprocesado de audio para pipelines ASR: el ejemplo convierte WAV a PCM mono 16 kHz float32 con FFmpeg y segmenta el audio antes de pasarlo al decodificador.
- Integración en flujos multiidioma de habla rusa, ucraniana, inglesa y georgiana: el mismo binario admite `auto`, `hy`, `ka`, `en`, `ru` y `uk`, con corrección numérica solo para armenio.
- Auditoría de errores numéricos en producción: el conjunto `tests/armenian-numbers.csv` y `tests/controls.csv` sirve como plantilla para validar reglas de corrección sobre clips propios antes de desplegarlas.

## Benchmarks y rendimiento

Evaluación sobre 932 clips de armenio de FLEURS (habla leída), con referencias corregidas y formatos equivalentes para números y unidades:

| Modelo / decodificador | Word error rate |
|---|---|
| TinyASR con decodificador de fichero original | 6,63 % |
| Lapillus v3 (Vana-Labs) | 6,23 % |
| NVIDIA FastConformer (Vana-Labs) | 7,51 % |

La diferencia entre TinyASR y Lapillus v3 se consideró no concluyente. No hay puntuación sobre el conjunto completo para el decodificador modificado.

Comprobación numérica en armenio sobre ejemplos propios de desarrollo (cinco frases distintas):

| Valor hablado | Primera pasada | Tras la comprobación | Clips corregidos |
|---:|---:|---:|---:|
| 10.000 | 1.000 | 10.000 | 1 de 1 |
| 30.000 | 3.000 | 30.000 | 3 de 3 |
| 40.000 | 4.000 | 40.000 | 3 de 3 |
| 330.000 | 33.000 | 33.000 | 0 de 2 |
| 800.000 | 8.000 | 800.000 | 3 de 3 |

En total, corrigió 10 de 12 errores conocidos. En dos reproducciones independientes, las 14 comparaciones numéricas coincidieron con la ejecución de Tetro, incluidos dos controles de rango; una grabación difería en otra parte de la frase.

## Requisitos de hardware

- VRAM estimada: no disponible; la model card no publica huella de memoria ni perfiles de cuantización.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Plataforma probada: Apple M5, con Rust (edition 2024), Python 3 y FFmpeg.
- Opciones de despliegue: binario Rust `tinyasr-armenian-decoder`, compilado con `cargo build --release --locked` tras `python3 tools/fetch_models.py`; descarga de 76.029.181 bytes comprimidos desde la revisión fijada de Telegram TinyASR.
- Latencia y throughput: no disponible.
- Límite operativo del ejemplo: ficheros de hasta 90 segundos, PCM mono 16 kHz float32.

## Comparativa con modelos similares

| Modelo | Tipo | WER en FLEURS armenio | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vana-Labs/stt-tinyasr-armenian-decoder | Decodificador Rust sobre TinyASR | 6,63 % con el decodificador original; sin puntuación completa del modificado | MIT (codigo) / Apache 2.0 (libreria) | Hugging Face, solo codigo |
| Vana-Labs/stt-lapillus-v3-armenian | Modelo ASR | 6,23 % | no disponible | Hugging Face |
| Vana-Labs/stt-fastconformer-armenian | Modelo ASR (NVIDIA FastConformer) | 7,51 % | no disponible | Hugging Face |
| TelegramMessenger/TinyASR | Modelo ASR | 6,63 % con decodificador de fichero original | Apache 2.0 (libreria) | Hugging Face |

## Limitaciones y advertencias

- La regla numérica se desarrolló con los mismos ejemplos que se presentan; la precisión en nuevos hablantes y reuniones reales es desconocida.
- En dos de los clips con 330.000 las lecturas conflictivas dejaron ambas transcripciones erróneas.
- Los números pequeños no se corrigen: persiste un error separado de `400` → `4`.
- La detección automática de idioma escoge un idioma por segmento y puede equivocarse en audio corto o con cambio de idioma.
- La comprobación numérica solo aplica al armenio; georgiano, inglés, ruso y ucraniano no la reciben.
- No hay puntuación sobre el conjunto completo de 932 clips para el decodificador modificado.
- El ejemplo acepta de 90 segundos por fichero; para audio más largo hace falta segmentar.
- Las tablas de evaluación incluyen texto de Google FLEURS y de las correcciones de Metric AI bajo CC BY 4.0; no se incluyen grabaciones.
- La publicación no aporta pesos: `inference: false` en la model card y descarga obligatoria de los modelos de Telegram TinyASR, con revisión fijada y verificación de SHA-256.
- Licencia MIT para el código propio, pero la librería Rust incluida y modificada se rige por Apache 2.0; conviene revisar ambas antes de redistribuir.
- Riesgo de alucinación: no disponible (la model card no documenta comportamiento generativo más allá de la transcripción).

## Enlaces

- Hugging Face: https://huggingface.co/Vana-Labs/stt-tinyasr-armenian-decoder
- TinyASR de Telegram: https://huggingface.co/TelegramMessenger/TinyASR
- Modelos de TinyASR (revisión fijada): https://huggingface.co/TelegramMessenger/TinyASR/tree/0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239/models
- Tetro: https://github.com/VanaLabs/tetro
- Librería Rust de tinyasr (revisión fijada): https://github.com/dkaraush/tinyasr/tree/c2e03f26442ab2e4b9e14c3919a85eede2f86d84
- Lapillus v3 armenio: https://huggingface.co/Vana-Labs/stt-lapillus-v3-armenian
- NVIDIA FastConformer armenio: https://huggingface.co/Vana-Labs/stt-fastconformer-armenian
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
- Correcciones de Metric AI para FLEURS: https://huggingface.co/datasets/Metric-AI/fleurs-corrections
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Ficheros internos citados en la model card: CHANGES.md, TESTS.md, models.json, tests/armenian-numbers.csv, tests/controls.csv, tests/fleurs.csv, tools/verify.py, tools/fetch_models.py, tinyasr/LICENSE y LICENSE
