# Vana-Labs/stt-tinyasr-armenian-decoder

## Resumen

Vana-Labs/stt-tinyasr-armenian-decoder es un decodificador experimental escrito en Rust para el sistema de reconocimiento automático del habla TinyASR, desarrollado originalmente por Telegram. El componente aporta una capa de posprocesado sobre las transcripciones en armenio que corrige errores de transcripción de cantidades numéricas: por ejemplo, evita que TinyASR escriba `8000` cuando el hablante dijo `ութ հարյուր հազար` (800.000). El decodificador exige dos lecturas coincidentes para cantidades simples y tres para combinaciones de centenas y decenas antes de "mil".

Se trata de una publicación exclusivamente de código, sin pesos nuevos ni ajuste fino: los cuatro ficheros del modelo utilizados coinciden byte a byte con la release original de Telegram. El paquete incluye scripts de evaluación, pruebas de regresión y un programa de ejemplo que procesa audio PCM monofónico a 16 kHz en segmentos de hasta 90 segundos. Soporta detección automática de idioma y decodificación en armenio (hy), georgiano (ka), inglés (en), ruso (ru) y ucraniano (uk), aunque la corrección numérica solo se aplica al armenio.

Su relevancia radica en que documenta un fallo concreto y reproducible de TinyASR en aritmética hablada en armenio y demuestra que puede mitigarse en el decodificador sin reentrenar el modelo base, con un coste de 76.029.181 bytes comprimidos de descarga y ejecución completamente offline tras la compilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador posprocesado en Rust sobre TinyASR (ASR neuronal de Telegram); arquitectura interna del modelo base no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; cada fichero de audio debe ser de hasta 90 segundos |
| Tipos de cuantizacion | No disponible (se usan los ficheros originales de Telegram sin cuantizar) |
| Idiomas soportados | Armenio (hy), georgiano (ka), ingles (en), ruso (ru), ucraniano (uk) |
| Licencia | MIT para el adaptador Tetro, programa de ejemplo y scripts de evaluacion; Apache 2.0 para la libreria TinyASR incluida y sus modificaciones |
| Formato de pesos | No aplica (publicacion solo de codigo); el script `tools/fetch_models.py` descarga los ficheros del modelo desde la revision fijada de Telegram y verifica tamano y SHA-256 |

## Arquitectura y entrenamiento

El repositorio no entrena ni ajusta ningun modelo. Implementa un decodificador en Rust (edicion 2024) que envuelve a TinyASR, el ASR de Telegram, y aplica dos correcciones sobre la salida textual: una comprobacion de numeros en armenio que exige dos lecturas coincidentes en segmentos independientes para cantidades simples y tres para cantidades compuestas con centenas y decenas antes de "mil", y un arreglo de puntuacion que impide que TinyASR anada un punto ingles tras un punto armenio. La deteccion de voz corre a cargo de Silero y la identificacion de idioma de TinyLID; ningun paso requiere llamadas externas ni un segundo reconocedor.

Los cuatro ficheros de TinyASR empleados son identicos byte a byte a la release original de Telegram en la revision `0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239`, y la libreria Rust upstream esta fijada en el commit `c2e03f26442ab2e4b9e14c3919a85eede2f86d84` del repositorio `dkaraush/tinyasr`. El ajuste de las reglas se realizo sobre cinco frases armenias con 12 errores revisados; el autor advierte que ese conjunto es demasiado pequeno para estimar la frecuencia de aciertos o falsos positivos en habla nueva. No se publican datos sobre el corpus de entrenamiento del modelo base ni sobre el volumen de tokens utilizados.

## Capacidades

- Reconocimiento automatico del habla en armenio, georgiano, ingles, ruso y ucraniano, con deteccion automatica de idioma por segmento mediante TinyLID.
- Deteccion de actividad vocal mediante Silero antes de la decodificacion.
- Correccion de cantidades numericas habladas en armenio: dos lecturas coincidentes para importes simples y tres para combinaciones de centenas y decenas antes de "mil".
- Correccion de puntuacion para evitar puntos ingleses duplicados tras un punto armenio.
- Salida en tres campos separados por tabuladores: idioma detectado, transcripcion previa a la comprobacion numerica y texto final.
- Procesamiento por lotes de uno o mas ficheros de audio PCM float32 little-endian, mono, 16 kHz, de hasta 90 segundos cada uno.
- Ejecucion completamente offline tras la descarga inicial de 76.029.181 bytes comprimidos y la compilacion.
- Evaluacion reproducible sin descarga de modelos mediante `python3 tools/verify.py`, que recalcula la tabla de error de palabra desde las transcripciones guardadas.

## Casos de uso

- Transcripcion de notas de voz en armenio con importes economicos: el decodificador exige dos lecturas coincidentes antes de aceptar una cifra simple y tres antes de aceptar una cifra con centenas y decenas, lo que evita confundir 800.000 con 8.000 en grabaciones de compras, pagos o presupuestos.
- Integracion en Tetro, el cliente de mensajeria de Vana Labs: el adaptador del repositorio aisla la logica de segmentacion y posprocesado, de modo que la aplicacion no necesita reimplementar la comprobacion numerica.
- Procesado por lotes de grabaciones cortas en un servidor: la herramienta acepta varios ficheros por invocacion y converte el audio con una sola orden de FFmpeg a `speech.f32le` antes de decodificar, lo que permite automatizar la transcripcion de archivos ya segmentados.
- Investigacion sobre errores de ASR en lenguas de baja presencia de recursos: el repositorio publica `tests/fleurs.csv` con 932 comparaciones sobre FLEURS en armenio, lo que permite auditar el comportamiento del modelo base frente a alternativas sin ejecutar inferencia.
- Verificacion continua en CI sobre los ficheros de transcripcion: `tools/verify.py` recalcula la tabla de error de palabra a partir de las transcripciones guardadas, sin descargar modelos, lo que lo hace adecuado como prueba de regresion reproducible.
- Escenarios con requisitos de privacidad: al funcionar offline tras la compilacion y no realizar llamadas de transcripcion externas, el modelo es apto para entornos en los que el audio no puede salir del equipo, como un Apple M5 documentado por el autor.
- Deteccion automatica de idioma en audio mixto: la herramienta acepta el modo `auto` y elige un idioma por segmento, util en grabaciones que alternan armenio, georgiano, ingles, ruso y ucraniano, con la advertencia de que puede equivocarse en fragmentos cortos o de idioma mezclado.

## Benchmarks y rendimiento

Evaluacion sobre 932 clips de FLEURS en armenio (habla leida), con referencias corregidas y formatos equivalentes para numeros y unidades:

| Modelo o configuracion | WER (%) |
|---|---:|
| TinyASR con decodificador de fichero original | 6,63 |
| Lapillus v3 | 6,23 |
| NVIDIA FastConformer | 7,51 |
| Decodificador modificado (conjunto completo) | No disponible |

La diferencia entre TinyASR original y Lapillus se declara no concluyente en la model card. El autor no publica puntuacion sobre el conjunto completo para el decodificador modificado.

Resultados de la comprobacion numerica sobre cinco frases armenias revisadas (conjunto de ajuste, no de evaluacion general):

| Valor hablado | Primera pasada | Tras la comprobacion | Clips corregidos |
|---:|---:|---:|---:|
| 10.000 | 1.000 | 10.000 | 1 de 1 |
| 30.000 | 3.000 | 30.000 | 3 de 3 |
| 40.000 | 4.000 | 40.000 | 3 de 3 |
| 330.000 | 33.000 | 330.000 | 2 de 2 |
| 800.000 | 8.000 | 800.000 | 3 de 3 |

En total, el decodificador corregido arregla 12 de 12 errores revisados, frente a 10 de la primera version. Dos grabaciones donde los hablantes dicen `երեք հարյուր երեսուն հազար` recuperan 330.000, incluso tras importar en Tetro Dev. Queda un error independiente de `400` a `4`, dos cantidades correctas `6000` y dos ejemplos de `35 մմ` permanecen sin cambios.

## Requisitos de hardware

- VRAM en GPU: no disponible. El autor no publica el tamanado de los ficheros de TinyASR descargados (76.029.181 bytes comprimidos en total, sin desglose por fichero), lo que impide calcular memoria de inferencia.
- GPU recomendadas: no disponibles. El hardware de referencia declarado es un Apple M5 con el que se probo la compilacion y la decodificacion.
- Inferencia en GPU de consumo: no disponible. La ejecucion documentada es en CPU via la herramienta Rust compilada en modo release (`cargo build --release --locked`).
- Despliegue: incluye un binario propio (`tinyasr-armenian-decoder`), la libreria Rust upstream `dkaraush/tinyasr` y el adaptador para Tetro. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de software y entorno: Rust con soporte de edicion 2024, Python 3 y FFmpeg. La conversion a `speech.f32le` se hace con `ffmpeg -v error -i speech.wav -ac 1 -ar 16000 -f f32le speech.f32le`.
- Latencia y throughput: no disponibles; no se publican medidas.

## Comparativa con modelos similares

| Modelo | Uso | WER en FLEURS armenio (%) | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Vana-Labs/stt-tinyasr-armenian-decoder | Decodificador Rust sobre TinyASR con correccion de numeros | 6,63 (decodificador original; modificado sin puntuacion completa) | MIT (adaptador) y Apache 2.0 (libreria TinyASR) | Hugging Face, solo codigo |
| Vana-Labs/stt-lapillus-v3-armenian | ASR completo para armenio | 6,23 | No disponible | Hugging Face |
| Vana-Labs/stt-fastconformer-armenian | ASR NVIDIA FastConformer para armenio | 7,51 | No disponible | Hugging Face |
| Telegram TinyASR | ASR base multiidioma | No disponible | No disponible | Hugging Face (TelegramMessenger/TinyASR) |

La diferencia entre TinyASR y Lapillus v3 no se considera concluyente segun la model card. No se dispone de datos de parametros, contexto ni licencia de Lapillus v3 y FastConformer en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de ajuste es de cinco frases y 12 errores revisados; el autor advierte explicitamente de que no permite estimar la frecuencia de aciertos o falsos positivos en habla nueva.
- No existe puntuacion sobre el conjunto completo de 932 clips para el decodificador modificado, por lo que su rendimiento agregado en FLEURS es desconocido.
- Persiste un error independiente de `400` a `4`; la comprobacion deja intactas las cantidades pequenas, de modo que no cubre todos los errores numericos.
- La deteccion automatica de idioma elige uno por segmento y puede fallar en audio corto o con idiomas mezclados.
- La correccion numerica solo se aplica al armenio; los demas idiomas soportados (georgiano, ingles, ruso y ucraniano) no se benefician de esa comprobacion.
- Cada fichero de audio debe durar como maximo 90 segundos; las grabaciones largas requieren segmentacion previa, que en Tetro realiza la propia aplicacion.
- El proyecto se publica con `inference: false` en la model card y sin pesos propios; dependen de que la revision fijada de Telegram siga siendo accesible y de que la compilacion Rust con edicion 2024 funcione en el entorno destino.
- La licencia MIT del adaptador y los scripts no cubre la libreria TinyASR incluida, sujeta a Apache 2.0; cualquier redistribucion debe respetar ambas.
- Las tablas de evaluacion incluyen texto de Google FLEURS y de las correcciones de Metric AI bajo CC BY 4.0, con atribucion obligatoria; el repositorio no incluye grabaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vana-Labs/stt-tinyasr-armenian-decoder
- Version anterior del decodificador: https://huggingface.co/Vana-Labs/stt-tinyasr-armenian-decoder/tree/2febca42aa160565c2102cb69ef61f2040b95ffd
- TinyASR de Telegram: https://huggingface.co/TelegramMessenger/TinyASR
- Revision fijada de los ficheros de TinyASR: https://huggingface.co/TelegramMessenger/TinyASR/tree/0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239/models
- Libreria Rust upstream tinyasr (commit fijado): https://github.com/dkaraush/tinyasr/tree/c2e03f26442ab2e4b9e14c3919a85eede2f86d84
- Repositorio Tetro: https://github.com/VanaLabs/tetro
- Lapillus v3 para armenio: https://huggingface.co/Vana-Labs/stt-lapillus-v3-armenian
- NVIDIA FastConformer para armenio: https://huggingface.co/Vana-Labs/stt-fastconformer-armenian
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
- Correcciones de Metric AI sobre FLEURS: https://huggingface.co/datasets/Metric-AI/fleurs-corrections
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Ficheros internos citados en el repositorio: `CHANGES.md`, `TESTS.md`, `models.json`, `tests/armenian-numbers.csv`, `tests/controls.csv`, `tests/fleurs.csv`, `tools/fetch_models.py`, `tools/verify.py`, `tinyasr/LICENSE`, `LICENSE`
