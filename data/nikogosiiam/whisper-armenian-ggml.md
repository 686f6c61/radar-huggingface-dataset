# nikogosiiam/whisper-armenian-ggml

## Resumen

`nikogosiiam/whisper-armenian-ggml` es una conversion al formato GGML del modelo `BuzzASR/armenian` (revision `fa7c9cc`), un modelo de reconocimiento automatico del habla en armenio. Esta pensado para ejecutarse con `whisper.cpp`, lo que permite inferencia en CPU, sin dependencias de Python ni de GPU, algo relevante para integrar transcripcion en apps de escritorio, movil o sistemas embebidos.

El modelo original deriva de OpenAI Whisper large-v3 y fue desarrollado por Shivam Singh, Aditya Yadavalli, Catherine Arnett y Alex Warstadt en el trabajo "BuzzASR: A Swarm of 100+ Monolingual Speech Recognition Models". La conversion ha sido realizada por nikogosiiam, recortando 1.608 tokens de marcas temporales del vocabulario de texto para ajustarlo a los 50.257 tokens que espera `whisper.cpp`, y cuantizando a q5_0. El repo ocupa 1.1 GB y la licencia es MIT.

Su relevancia radica en que cubre una lengua de bajos recursos (armenio, codigo `hy`) con un modelo poner-and-play en `whisper.cpp`, pero con restricciones importantes: solo soporta audios cortos (~7 segundos), sin timestamps, y se publica sin benchmarks propios ni validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) heredada de Whisper large-v3 via BuzzASR/armenian |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q5_0 (unica disponible en este repo) |
| Idiomas soportados | armenio (hy) |
| Licencia | MIT |
| Formato de pesos | GGML (whisper.cpp) |
| Tamano del repo | 1.1 GB |
| Modelo base | BuzzASR/armenian (revision fa7c9cc) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Whisper, un encoder-decoder transformer con atencion estandar, base OpenAI Whisper large-v3. El modelo `BuzzASR/armenian` fue entrenado por Singh, Yadavalli, Arnett y Warstadt como parte de BuzzASR, una coleccion de mas de 100 modelos monolingues de ASR publicado en arXiv:2609.09554. No se dispone de detalles en la informacion proporcionada sobre volumen de horas de audio, composicion del dataset, tecnicas de destilacion, RLHF/DPO ni procedimiento exacto de fine-tuning.

La intervencion realizada en esta conversion es puramente de post-procesado: se eliminan 1.608 tokens de marcas temporales del vocabulario de texto (hasta dejar los 50.257 que exige `whisper.cpp`) y se cuantiza a q5_0. No se ha entrenado ni fine-tuneado el modelo durante la conversion. La restriccion de uso sin timestamps y con piezas de ~7 segundos se deriva directamente de esa eliminacion de tokens temporales.

## Capacidades

- Transcripcion automatica de voz monolingue en armenio (codigo `hy`).
- Compatible con `whisper.cpp` y su CLI (`whisper-cli`), lo que permite ejecucion en CPU.
- Funciona con audio corto (aproximadamente 7 segundos por segmento).
- Uso sin marcas temporales: la decodificacion con `-nt` es la ruta recomendada.
- No soporta deteccion o prediccion de timestamps por palabra o segmento, al haberse recortado los tokens temporales.
- No soporta traduccion a otros idiomas, solo transcripcion en armenio.
- No soporta tool calling, function calling, agentes ni modos de razonamiento: es un modelo puramente de ASR.
- No hay capacidades de vision, audio generativo ni texto general fuera del pipeline de ASR.

## Casos de uso

- Transcripcion local de notas de voz en armenio: con `whisper-cli -m ggml-buzz-hy-q5_0.bin -l hy -nt -f piece.wav` se pueden transcribir grabaciones cortas en escritorio sin depender de la nube, segmentando previamente el audio en bloques de unos 7 segundos.
- Subtitulado o transcripcion de entrevistas divididas en clips: como no genera timestamps, se procesaria clip a clip usando la marca de tiempo del archivo original para alinear el texto con el video.
- Integracion en apps moviles o de escritorio basadas en `whisper.cpp`: al pesar el repo 1.1 GB y estar en formato GGML, se puede empaquetar una libreria de transcripcion en armenio que corra en CPU en dispositivos de consumo.
- Voice assistants o bots de atencion al cliente en armenio: el modelo sirve como capa ASR en un pipeline donde otro componente gestiona el dialogo; se segmentaria la entrada del usuario en turnos de ~7 segundos.
- Archivado y busqueda de audio: transcripcion offline de colecciones de grabaciones cortas para indexar su contenido y permitir busqueda por texto.
- Entornos sin GPU o con conectividad limitada: al ser GGML y cuantizacion q5_0, permite transcripcion en servidores sin aceleracion o en equipos portatiles, sin necesidad de enviar audio a servicios externos.
- Evaluacion comparativa de ASR armenio por parte de investigadores: el modelo sirve como referencia GGML de un modelo BuzzASR monolingue para comparar con Whisper large-v3 multilingue u otras alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el peso en disco es de 1.1 GB, lo que da una cota inferior del orden de 1,1-2 GB de memoria durante la inferencia.
- GPU recomendadas: no hay datos especificos para este modelo. Al estar en formato GGML y ejecutarse con `whisper.cpp`, no requiere GPU; puede acelerarse en GPU consumer (RTX 3090, RTX 4090, etc.) si se compila con soporte CUDA/Metal/Vulkan, aunque no se reportan numeros.
- Capacidad consumer: cabe en CPU y en cualquier GPU consumer con mas de 2 GB de memoria, ya que el archivo pesa 1.1 GB.
- Opciones de despliegue: `whisper.cpp` (CLI `whisper-cli` o libreria), y cualquier wrapper que acepte GGML de `whisper.cpp`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nikogosiiam/whisper-armenian-ggml` | no disponible | no disponible | no publicado | MIT | GGML para whisper.cpp, 1.1 GB |
| `BuzzASR/armenian` | no disponible | no disponible | no publicado en la informacion | MIT (heredada) | Hugging Face |
| OpenAI Whisper large-v3 | no disponible | no disponible | no recogido en la ficha | MIT (version publicada por OpenAI) | Hugging Face, whisper.cpp (GGML) |
| Whisper base/tiny multilingue | ~39M / ~74M | no disponible | no disponible | MIT | Hugging Face, whisper.cpp |

Nota: la comparativa se limita a los modelos citados o deducibles del contexto. No se han incorporado cifras de benchmark porque no estaban disponibles.

## Limitaciones y advertencias

- Restriccion de longitud de audio: la model card recomienda piezas de unos 7 segundos; audios mas largos deben segmentarse manualmente.
- Sin timestamps: los 1.608 tokens de marcas temporales fueron eliminados, por lo que no es posible generar timestamps por palabra ni por segmento.
- Monolingue en armenio: puede degradarse drásticamente si se le pasa audio en otros idiomas.
- Sin benchmarks ni validacion publicada: no hay datos que confirmen calidad frente a Whisper large-v3 u otros modelos en armenio.
- Sin garantia de mantenimiento ni soporte: el modelo esta recien publicado (0 descargas, 0 likes) y la conversacion corre a cargo de un tercero, no de los autores originales.
- Licencia MIT: permisiva para uso comercial, pero debe conservarse el aviso de copyright y las condiciones MIT; la model card indica que la conversion no esta avalada por los autores originales.
- Riesgo de alucinacion: como cualquier Whisper, puede generar texto plausible en pasajes con silencio, ruido o audio ininteligible; conviene usar deteccion de voz previa (VAD) al segmentar.
- Compatibilidad estricta: al haberse recortado el vocabulario a 50.257 tokens para ajustarse a `whisper.cpp`, no es intercambiable con otras herramientas que esperen el vocabulario completo de Whisper.

## Enlaces

- Hugging Face: https://huggingface.co/nikogosiiam/whisper-armenian-ggml
- Modelo base BuzzASR/armenian: https://huggingface.co/BuzzASR/armenian
- Repositorio whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Paper BuzzASR (arXiv): https://arxiv.org/abs/2609.09554
