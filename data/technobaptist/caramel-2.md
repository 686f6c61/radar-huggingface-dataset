# TechnoBaptist/caramel-2

## Resumen

Caramel-2 es un modelo de síntesis de voz (text-to-speech) de 1.100.845.632 parámetros (aproximadamente 1,1 mil millones) desarrollado por TechnoBaptist, distribuido bajo licencia Apache 2.0 y diseñado para ejecutarse en hardware de consumo con Apple Silicon. El modelo convierte texto en audio WAV a 48 kHz con un enfoque orientado a que la locución suene humana: incorpora pausas, titubeos, tartamudeos, risas y respiraciones, y ofrece seis tonos distintos (normal, thinking, happy, excited, serious y shout) además de dos voces en inglés (femenina y masculina).

La relevancia de Caramel-2 radica en que se distribuye en formato MLX y safetensors, funciona completamente en local y sin conexión en un Mac con Apple Silicon, y su licencia Apache 2.0 permite uso comercial sin restricciones. El repositorio ocupa 2,4 GB y el modelo se distribuye en ficheros `model.safetensors`, `vocoder.safetensors` y `voices.safetensors`, junto con `config.json` y `tokenizer.json`.

El autor lo presenta como el estado del arte en generación de voz con sonido humano, si bien no se han publicado resultados de benchmarks independientes en la información disponible. El modelo se construyó íntegramente en la plataforma Cloudy y el código de inferencia está disponible en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de síntesis de voz con vocoder; detalles de la arquitectura no especificados) |
| Parametros totales | 1.100.845.632 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); ficheros `model.safetensors`, `vocoder.safetensors`, `voices.safetensors` |
| Frecuencia de salida | 48 kHz WAV |
| Voces | 2 (caramel-2-female y caramel-2-male) |
| Tonos | 6 (normal, thinking, happy, excited, serious, shout) |
| Tamano del repositorio | 2,4 GB |
| Libreria | mlx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que se trata de un sistema text-to-speech con un componente vocoder separado (`vocoder.safetensors`) y un fichero de voces (`voices.safetensors`). El modelo se ejecuta mediante la librería MLX de Apple, orientada a Apple Silicon, y el código de inferencia completo reside en un único fichero `caramel.py`. El autor indica que los pesos son ficheros safetensors convencionales, lo que permite en principio portar las partes MLX a PyTorch en otras plataformas, aunque no se ha probado fuera de macOS.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. El autor afirma que el modelo se construyó íntegramente en Cloudy, sin más detalle sobre el proceso de entrenamiento.

## Capacidades

- Generación de voz a partir de texto en inglés, con salida en WAV a 48 kHz.
- Dos voces integradas en un mismo modelo (femenina y masculina), lo que permite generar diálogos entre dos interlocutores.
- Seis tonos de locución: normal, thinking, happy, excited, serious y shout.
- Control de pausas mediante etiquetas en el texto (`<p:200>`, `<p:500>`, `<p:900>`), que actúan como sugerencias de duración variable.
- Titubeos y tartamudeos: el modelo los reproduce si se escriben en el texto tal como se pronuncian (por ejemplo, "um," o "I... I think so").
- Risas y respiraciones generadas por el modelo cuando la línea lo requiere, sin etiqueta específica.
- Variedad de tomas: con `--seed` distinto se obtiene una versión diferente de la misma línea; por defecto genera cuatro tomas y conserva la más limpia (`--best-of 1` genera una sola y es aproximadamente el doble de rápido).
- Streaming desde Python: el audio empieza a reproducirse mientras se genera el resto; en un M3 Pro el primer sonido tarda unos 0,2 segundos.
- Interfaz web local para escribir texto, elegir voz y tono y escuchar el resultado (`.venv/bin/python web.py`).
- Ejecución completamente offline.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo más allá del inglés.

## Casos de uso

- Audiolibros y cuentos infantiles: el modelo permite generar narraciones con pausas controladas (`<p:500>`) y cambios de tono, y puede insertar el nombre del niño en el texto para personalizar la historia; la salida a 48 kHz y el streaming facilitan la producción por capítulos.
- Podcasts y diálogos entre dos personajes: al incluir dos voces en un mismo modelo, se pueden generar conversaciones entre un interlocutor femenino y otro masculino alternando `--voice caramel-2-female` y `--voice caramel-2-male` en líneas separadas.
- Doblaje y locución para vídeo o juegos: los seis tonos (happy, excited, serious, shout, etc.) permiten ajustar la interpretación a distintas escenas, y la generación de varias tomas con `--seed` ayuda a elegir la mejor versión.
- Asistentes de voz y apps de escritorio en macOS: al ejecutarse offline sobre Apple Silicon y con streaming de baja latencia (unos 0,2 s hasta el primer sonido en M3 Pro), el modelo es adecuado para integrarse en aplicaciones locales que necesiten síntesis de voz sin depender de servicios en la nube.
- Accesibilidad y lectura en voz alta: la capacidad de reproducir titubeos, risas y pausas realistas hace que la locución resulte más natural para usuarios con discapacidad visual o para lectura de documentos largos.
- Prototipado rápido de contenido de audio: la interfaz web local y el script `caramel.py` permiten generar clips de una a tres frases en segundos, útil para maquetas de anuncios, pruebas de concepto o demos.
- Automatización de producción de audio por lotes: mediante `CaramelEngine` desde Python se carga el modelo una sola vez y se generan muchas líneas, lo que reduce el coste frente a cargar el modelo por cada fichero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor afirma que el modelo es el estado del arte en generación de voz con sonido humano, pero no se aportan métricas objetivas (MOS, WER, comparativas con otros sistemas TTS) en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: el autor indica que se necesitan aproximadamente 4 GB de espacio libre en disco para el modelo (2,4 GB de pesos). No se especifica el consumo de memoria en ejecución, aunque por el tamaño de los pesos (1,1 mil millones de parámetros en safetensors) cabe esperar un uso de memoria del orden de varios GB.
- GPU recomendadas: el modelo está diseñado y probado para Mac con Apple Silicon (el autor cita un M3 Pro como referencia de latencia). No se ha probado en GPUs NVIDIA, aunque el autor menciona la posibilidad de portarlo a CUDA mediante `mlx[cuda]` o reescribiendo las partes MLX en PyTorch.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple Silicon de gama consumer; en GPUs NVIDIA no está verificado.
- Opciones de despliegue: inferencia directa con MLX mediante `caramel.py` y `CaramelEngine` (Python), interfaz web local (`web.py`) y streaming desde Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en un M3 Pro el primer sonido tarda aproximadamente 0,2 segundos con streaming. No se proporcionan cifras de throughput (caracteres o segundos de audio por segundo de cómputo).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. A continuación se comparan únicamente aspectos estructurales conocidos frente a alternativas habituales de TTS open source, marcando como "no disponible" los datos que no constan.

| Modelo | Parametros | Contexto | Licencia | Ejecucion local | Idiomas |
|---|---|---|---|---|---|
| Caramel-2 | 1,1 B | no disponible | Apache 2.0 | Si (Apple Silicon, MLX) | Ingles |
| Alternativas TTS open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables concretos con datos verificables; cualquier comparación numérica sería especulativa.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Solo se ha probado en macOS con Apple Silicon; el funcionamiento en Linux, Windows o GPUs NVIDIA no está verificado y requeriría portar el código MLX.
- El texto largo produce más errores según el autor; se recomienda generar líneas de una a tres frases y escribir los números con palabras.
- Las pausas (`<p:200>`, `<p:500>`, `<p:900>`) son sugerencias y su duración exacta varía.
- Las risas y respiraciones no tienen etiqueta de control; aparecen cuando el modelo lo considera adecuado, lo que reduce la previsibilidad en producción.
- No se han publicado benchmarks objetivos, por lo que la afirmación de "estado del arte" no está respaldada por métricas verificables.
- Riesgo de alucinación y sesgos: no se documentan sesgos conocidos ni tasas de error, pero al ser un modelo de voz entrenado con datos no especificados, pueden aparecer artefactos o pronunciaciones incorrectas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento, que no se detallan.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación por parte de la comunidad.
- La fecha de creación y actualización del repositorio es 2026-12-16, sin historial de versiones documentado.

## Enlaces

- Hugging Face: https://huggingface.co/TechnoBaptist/caramel-2
- Repositorio GitHub: https://github.com/naklecha/caramel-2
- Demo con 16 clips de audio: https://cloudy.so/caramel
- Plataforma de construcción: https://cloudy.so
