# snkii/Sori-1B

## Resumen

Sori-1B es un modelo de comprension de audio y texto a texto desarrollado por el usuario snkii y publicado en Hugging Face bajo la licencia `sori-research-license`. Con aproximadamente 932 millones de parametros, el modelo se presenta como un audio-language-model orientado a tareas de comprension de audio, extraccion de caracteristicas, captioning, reconocimiento automatico del habla (ASR) y respuesta a preguntas de opcion multiple sobre contenido sonoro. Su pipeline declarado es `audio-text-to-text`, lo que lo situa en la categoria de modelos que reciben audio (y opcionalmente texto) y generan texto.

El modelo se construye a partir de tres componentes base: `LiquidAI/LFM2.5-350M-Base` y `LiquidAI/LFM2.5-Encoder-350M` como backbone de lenguaje y encoder, y `nvidia/audio-flamingo-next-hf` como referencia para el componente de audio. La presencia de etiquetas como `distillation`, `lfm2.5` y `custom_code` sugiere un proceso de destilacion sobre la familia LFM2.5 de LiquidAI, con codigo personalizado necesario para cargar la arquitectura. El modelo esta marcado como acceso restringido (gated), por lo que requiere aceptar condiciones en el Hub antes de su descarga.

Su relevancia actual reside en la escasez de modelos de audio comprensivo de tamano contenido (~1B) con licencia de investigacion y pipeline audio-text-to-text, un nicho dominado por modelos mucho mayores. No obstante, la ausencia de documentacion publica detallada, benchmarks y la licencia restrictiva limitan su adopcion en produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio-language model basado en LFM2.5 (encoder de audio + backbone de lenguaje), con `custom_code` |
| Parametros totales | 932.510.976 (~932 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | sori-research-license (licencia personalizada, acceso restringido) |
| Formato de pesos | safetensors (repo de 3.7 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del Hub. Sori-1B combina un encoder de audio derivado de `LiquidAI/LFM2.5-Encoder-350M` con un backbone de lenguaje `LiquidAI/LFM2.5-350M-Base`, e incorpora componentes inspirados en `nvidia/audio-flamingo-next-hf`. La familia LFM2.5 de LiquidAI se caracteriza por arquitecturas eficientes para despliegue en dispositivos, aunque no se confirma en la informacion proporcionada si Sori-1B emplea atencion lineal, SSM hibrido u otro mecanismo. La etiqueta `custom_code` indica que la carga requiere `trust_remote_code=True` y que la implementacion no es la estandar de Transformers.

Respecto al entrenamiento, solo se dispone de la etiqueta `distillation`, que apunta a un proceso de destilacion de conocimiento, presumiblemente desde un modelo profesor de mayor tamano hacia esta variante de ~932 M. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones tecnicas como decodificacion especulativa o modos de razonamiento extendido.

## Capacidades

- Comprension de audio: el pipeline `audio-text-to-text` y las etiquetas `audio-understanding` y `audio-language-model` indican capacidad de procesar entrada sonora y generar texto descriptivo o respuestas.
- Reconocimiento automatico del habla (ASR): etiqueta `asr` explicita, orientada a transcripcion de audio a texto.
- Captioning de audio: generacion de descripciones textuales de contenido sonoro.
- Respuesta a preguntas de opcion multiple sobre audio: etiqueta `multiple-choice`, util para evaluacion tipo benchmark.
- Extraccion de caracteristicas: pipeline secundario `feature-extraction`, lo que permite usar representaciones internas del modelo.
- Interpretacion de codigo Python: etiqueta `python-interpreter`, aunque no se detalla su alcance ni como se integra con la modalidad de audio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a ingles (`en`).
- Capacidades especiales (vision, audio bidireccional, thinking mode): solo audio; no se documentan otras.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo puede recibir audio y generar transcripciones en ingles gracias a su etiqueta ASR, adecuado para resumenes posteriores en pipelines de productividad.
- Descripcion automatica de archivos de audio: util en bibliotecas multimedia o archivos sonoros donde se necesita captioning para indexacion y busqueda por texto.
- Evaluacion de modelos de audio: su soporte de `multiple-choice` permite construir benchmarks de comprension auditiva con preguntas de opcion multiple sobre clips.
- Extraccion de embeddings de audio para recuperacion: mediante el pipeline `feature-extraction`, se pueden generar representaciones para busqueda semantica o clustering de audio.
- Moderacion de contenido sonoro: clasificacion y descripcion de audio para detectar contenido inapropiado en plataformas, con intervencion humana posterior.
- Asistentes de accesibilidad: generacion de descripciones textuales de audio para personas con discapacidad auditiva en entornos controlados y en ingles.
- Investigacion en destilacion multimodal: al ser un modelo destilado de ~932 M, sirve como caso de estudio para experimentos academicos sobre eficiencia en audio-language models.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,9 GB solo para pesos (932 M x 2 bytes), mas overhead de activaciones y del encoder de audio; en la practica, entre 3 y 5 GB.
- Cuantizacion a 8 bits: ~1 GB de pesos; a 4 bits: ~0,5 GB, aunque no se documentan variantes cuantizadas oficiales.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) deberia ser suficiente; para lotes grandes o baja latencia, A10G, L4 o A100.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de tarjetas con 6 GB o mas, siempre que el `custom_code` sea compatible.
- Opciones de despliegue: Transformers con `trust_remote_code=True` es la via documentada; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, y la ausencia de formatos GGUF lo hace improbable sin conversion propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sori-1B | ~932 M | no disponible | Audio + texto | sori-research-license (gated) | Hugging Face, acceso restringido |
| Qwen2-Audio-7B-Instruct | ~8 B | no disponible en la informacion | Audio + texto | Apache 2.0 (segun conocimiento general) | Hugging Face |
| Audio Flamingo Next (NVIDIA) | no disponible | no disponible | Audio + texto | no disponible | Hugging Face |
| LFM2.5-350M-Base | ~350 M | no disponible | Texto | no disponible | Hugging Face |

La comparativa se limita a la informacion disponible; no se dispone de datos de rendimiento para contrastar Sori-1B con alternativas. Frente a modelos como Qwen2-Audio, Sori-1B es mucho mas pequeno y ligero, pero su licencia restrictiva y la falta de benchmarks impiden una comparacion objetiva.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no se documenta cobertura multilingue.
- Licencia `sori-research-license` de tipo "other": restricciones para uso comercial no especificadas, por lo que se debe revisar el texto completo antes de cualquier despliegue productivo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la evaluacion y a la integracion en CI/CD.
- Requiere `trust_remote_code=True` por el uso de `custom_code`, con el riesgo de seguridad asociado a ejecutar codigo de terceros.
- No se publican benchmarks, ficha tecnica detallada ni datos de entrenamiento, lo que impide validar su calidad de forma independiente.
- Riesgo de alucinacion inherente a los modelos generativos, agravado en tareas de ASR donde puede inventar palabras en audio con ruido o acentos no vistos.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no se pueden anticipar sesgos demograficos, acusticos o de dominio.
- Longitud de contexto no disponible, lo que complica planificar su uso con audios largos.
- Sin garantias de mantenimiento: el autor es un particular, con 0 descargas y 36 likes, lo que sugiere un proyecto de investigacion temprano.

## Enlaces

- Hugging Face: https://huggingface.co/snkii/Sori-1B
- Modelo base de lenguaje: https://huggingface.co/LiquidAI/LFM2.5-350M-Base
- Modelo base encoder: https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M
- Modelo base de audio: https://huggingface.co/nvidia/audio-flamingo-next-hf
