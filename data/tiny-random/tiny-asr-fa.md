# tiny-random/tiny-asr-fa

## Resumen

`tiny-random/tiny-asr-fa` es un modelo de reconocimiento automático de voz (ASR) diminuto y de inicialización aleatoria, derivado de `TelegramMessenger/TinyASR`. Lo publica el espacio de usuario `tiny-random` con fines explícitos de prueba y depuración de la infraestructura de inferencia, no como un modelo utilizable en producción para transcribir voz real. El artefacto principal es un fichero `model.tzf` del runtime nativo tinyasr, acompañado de un `model.safetensors` en formato de entrenamiento y de un VAD Silero compartido.

El modelo emplea la arquitectura Zapformer-v10 en cuatro stacks (frontend CNN más encoder de cuatro bloques, decoder y joiner), con un vocabulario de 1.056 tokens para persa (`fa`). A diferencia del checkpoint float32 original de TelegramMessenger (64,43 M de elementos), esta versión reducida conserva 5,85 M de parámetros en float32 y mantiene las mismas anchuras de decoder y joiner (512) para que las agrupaciones de cuantización INT4/INT8 del runtime sigan siendo válidas.

Su relevancia es acotada: sirve como fixture mínimo para validar streaming y transcripción de ficheros en el runtime tinyasr (API `Model.stream` / `Model.transcribe`), comprobar soporte de cuantización INT4/G64 e INT8/G64, G512 y G2432, y generar pruebas automáticas de integración con un peso de 23,43 MB en safetensors y un repositorio de tamaño efectivamente nulo en el Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zapformer-v10, cuatro stacks (frontend CNN + encoder + decoder + joiner); 2 capas por stack en esta versión |
| Parámetros totales | 5.848.981 (5,85 M, float32); checkpoint fuente: 64,43 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT4/G64, INT8/G64, INT8/G512, INT8/G2432 (con escalas FP16) y checkpoints float32 |
| Idiomas soportados | Persa (`fa`) |
| Licencia | No disponible (no consta en la model card ni en los metadatos del Hub) |
| Formato de pesos | `model.tzf` (runtime, 250 tensores) y `model.safetensors` (254 tensores); VAD `silero_vad.onnx` |

## Arquitectura y entrenamiento

La arquitectura es un ASR transformer del tipo transducer, denominado Zapformer-v10 en el código fuente, organizado en cuatro stacks. El frontend CNN usa una anchura d0 de 64 (frente a 256 en el modelo fuente) y el encoder tiene anchuras 64/128/128/128 (frente a 256/384/512/384), con 2 capas por bloque (3/4/12/4 en el original). Decoder y joiner mantienen anchura 512, igual que el modelo de referencia, para no invalidar las agrupaciones de cuantización dependientes de columnas. Las dimensiones de cabeza de atención son 48/64/4 para Q/V/posición y los kernels de CNN son 31/31/0/31. El vocabulario es de 1.056 tokens con tokenizador persa y se incluye un VAD Silero compartido más un fichero `own.json` de configuración.

No ha habido entrenamiento: la model card indica explícitamente que es un modelo de inicialización aleatoria para pruebas. Por tanto no existen datos de entrenamiento, número de tokens procesados ni fases de RLHF, DPO o ajuste fino que reportar; todos esos valores están "no disponibles". La única relación con un modelo real es la derivación estructural de `TelegramMessenger/TinyASR`, cuyos totales float32 del checkpoint persa ascienden a 64,43 M de elementos repartidos en 257,79 MB de safetensors, frente a los 23,43 MB y 5,85 M de esta versión.

## Capacidades

- Reconocimiento automático de voz en persa mediante el runtime nativo tinyasr, tanto en modo streaming (`Model.stream`) como sobre ficheros WAV (`Model.transcribe`).
- Integración de detección de actividad de voz (VAD) con `silero_vad.onnx`.
- Exportación y carga de pesos cuantizados en cuatro familias de granularidad (INT4/G64, INT8/G64, INT8/G512, INT8/G2432) con escalas FP16.
- Sincronización de dos formatos de pesos: `safetensors` completo (254 tensores, incluidas cuatro proyecciones auxiliares que el exportador de runtime omite) y `model.tzf` (250 tensores).
- Funcionamiento offline y monoconsola con `threads=1` en CPU, según el ejemplo de la model card.
- No hay soporte documentado de tool calling, agentes, razonamiento multi-paso, matemáticas, código ni visión.

## Casos de uso

- Pruebas de integración del runtime tinyasr: el modelo permite verificar que `snapshot_download`, la carga de `model.tzf` con VAD y las llamadas `stream`/`transcribe` devuelven eventos y texto válidos, con una aserción concreta sobre `model.languages == ("fa",)` y sin depender de un checkpoint pesado.
- Generación de fixtures en pipelines de CI: su tamaño reducido (5,85 M de parámetros, safetensors de 23,43 MB) permite descargarlo en cada ejecución de tests para comprobar la compatibilidad de versiones del runtime sin incurrir en costes de almacenamiento.
- Validación del exportador de cuantización: disponer simultáneamente de un `safetensors` con 254 tensores y un `tzf` con 250 tensores permite detectar regresiones en el proceso que descarta las cuatro proyecciones auxiliares y en la preservación de los grupos INT4/G64 e INT8/G2432.
- Pruebas de streaming conmutado por VAD: el ejemplo de la model card genera un tono sinusoidal de 1 segundo a 16 kHz por bloques de 16.000 bytes y comprueba que se emiten eventos; sirve para validar el manejo de colas y buffers del runtime antes de probar checkpoints reales.
- Evaluación de soporte multiidioma en empaquetados de modelos: como el modelo declara un único idioma (`fa`), se usa para comprobar que el gestor de packs lingüísticos rechaza o resuelve correctamente peticiones a idiomas no incluidos.
- Benchmark de latencia en CPU para hilos limitados (`threads=1`): aunque no se publican cifras, el modelo funciona como referencia mínima de coste de arranque y de carga de VAD en despliegues auditados sin GPU.
- Dependencia de pruebas para librerías de terceros: proyectos que envuelvan `tinyasr` pueden fijar este modelo como dependencia de desarrollo para documentar la API o generar ejemplos de uso ejecutables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El modelo es de inicialización aleatoria, por lo que las métricas de error léxico o de tasa de caracteres (CER/WER) no resultarían informativas.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en float32 (5,85 M de parámetros, safetensors de 23,43 MB); aún menos con las variantes INT4/INT8 del fichero `model.tzf`.
- GPU recomendada: no requiere GPU. El ejemplo oficial ejecuta el modelo en CPU con `threads=1` y funcionamiento offline.
- Consumer GPU: cabe en cualquier GPU doméstica, integrada o incluso en entornos sin acelerador gráfico.
- Opciones de despliegue: runtime nativo `tinyasr` (paquete Python, carga de `model.tzf` con `vad=silero_vad.onnx`). No hay exportaciones documentadas a vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. La única referencia operativa es que el ejemplo procesa 1 segundo de audio a 16 kHz en bloques de 16.000 bytes con un solo hilo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tiny-random/tiny-asr-fa` | 5,85 M (F32) | No disponible | Persa | No disponible | Hub, runtime tinyasr |
| `TelegramMessenger/TinyASR` (checkpoint persa) | 64,43 M (F32) | No disponible | Persa y otros packs | No disponible | Hub, repo multi-checkpoint |
| Otros modelos ASR tiny | No disponible | No disponible | No disponible | No disponible | No disponible |

La diferencia con el checkpoint fuente se limita a la anchura de frontend y encoder (64 y 64/128/128/128 frente a 256 y 256/384/512/384) y al número de capas (2 por stack frente a 3/4/12/4), manteniendo decoder y joiner en 512. No se dispone de alternativas comparables con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Pesos aleatorios: no debe usarse para transcripción real. La model card lo describe explícitamente como modelo para testing y debugging.
- Sesgos: no disponibles; al ser un inicializado aleatorio no existe corpus de entrenamiento del que derivar análisis de sesgo.
- Alucinación: la salida no tiene garantía semántica alguna; el texto generado es esencialmente arbitrario.
- Contexto e idioma: no se documenta longitud de contexto; el único idioma declarado es persa (`fa`) y cualquier otro idioma queda fuera del alcance del modelo.
- Licencia: no disponible en el Hub ni en la model card, lo que impide confirmar condiciones de uso comercial; debe contactarse con el autor antes de cualquier uso que lo requiera.
- Producción: el runtime exige `model.tzf`, que contiene 250 tensores frente a los 254 del safetensors; las cuatro proyecciones auxiliares no están en el artefacto de ejecución, algo a tener en cuenta si se inspeccionan pesos directamente.
- En el Hub aparecen 0 descargas y 0 likes y el tamaño del repositorio se reporta como 0.0 GB, aunque el safetensors anunciado pesa 23,43 MB; conviene comprobar el contenido real antes de descargarlo.
- La cuantización agrupada (G2432) depende de la anchura de columnas de decoder y joiner; reducir esas anchuras rompería el esquema de grupos.

## Enlaces

- Hugging Face: https://huggingface.co/tiny-random/tiny-asr-fa
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Artefactos de creación en el repositorio: `.meta/create_model.py`, `.meta/model.log`, `.meta/env.json`
