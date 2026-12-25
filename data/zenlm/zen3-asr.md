# zenlm/zen3-asr

## Resumen

zen3-asr (zenlm/zen3-asr) es un modelo de reconocimiento automatico del habla (ASR) de pesos abiertos publicado por Zen LM, proyecto co-desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation (organizacion 501(c)(3)). El modelo se distribuye bajo licencia Apache-2.0 y esta orientado a transcripcion multilingue, agentes de voz y audio en streaming.

Segun los metadatos del Hub, el checkpoint contiene 2.349.217.408 parametros (aproximadamente 2,35 mil millones) en formato safetensors y se ejecuta mediante la libreria transformers, con pipeline `automatic-speech-recognition`. La etiqueta de arquitectura declarada es `qwen3_asr`, lo que indica que deriva de la familia ASR de Qwen3, aunque la model card no detalla el tipo de backbone ni la longitud de contexto de audio.

La propia model card lo clasifica como checkpoint "legacy / archival o utility" dentro del catalogo de Zen LM, no certificado `hanzo-gate` (12/12) para generacion de texto insignia, y remite a zen7-35b-a3b y zen6-nano como modelos activos. Es relevante ahora como opcion abierta y permisiva para transcripcion en ingles y chino, con soporte declarado de streaming, aunque su adopcion en el Hub es muy baja (19 descargas, 0 likes a fecha de actualizacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR basada en `qwen3_asr` (detalle del backbone no disponible) |
| Parametros totales | 2.349.217.408 (~2,35 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La unica informacion tecnica disponible en la model card es la etiqueta de arquitectura `qwen3_asr`, el pipeline `automatic-speech-recognition` y la libreria de ejecucion `transformers`. No se especifica si el codificador de audio es un encoder tipo Whisper o conformer, si el decodificador es autoregresivo o CTC, ni el numero de capas, dimensiones ocultas o atencion utilizada.

Tampoco se publican datos sobre el corpus de entrenamiento: numero de horas de audio, composicion del dataset, proporciones por idioma (en/zh) ni si hubo ajuste supervisado, RLHF o destilacion. La model card unicamente declara capacidades de transcripcion multilingue y streaming, sin detallar la tecnica empleada para el modo streaming (chunking, atencion con mascara deslizante, etc.). No se han encontrado innovaciones tecnicas documentadas.

## Capacidades

- Reconocimiento automatico del habla en ingles y chino.
- Transcripcion de audio con pipeline estandar de Hugging Face (`automatic-speech-recognition`).
- Soporte declarado de streaming de audio (etiqueta `streaming` en la model card).
- Orientado a agentes de voz y transcripcion multilingue segun la descripcion del autor.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling, razonamiento multi-paso ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de reuniones en ingles y chino: el modelo puede procesar audio completo a traves de `transformers` y devolver texto, util para actas y subtitulado en entornos corporativos bilingues.
- Subtitulado y transcripcion de contenido audiovisual: con soporte declarado de streaming, puede alimentar pipelines de subtitulado casi en tiempo real para video en ingles o mandarin.
- Atencion al cliente por voz: integrado como componente ASR de un pipeline RAG, convierte las intervenciones del usuario en texto antes de pasarlo a un LLM de generacion.
- Agentes de voz: la etiqueta `streaming` permite construir asistentes conversacionales donde el audio se transcribe por fragmentos y se envia al orquestador de dialogo.
- Analitica de llamadas y contacto: transcripcion masiva de grabaciones para busqueda, clasificacion y cumplimiento, aprovechando la licencia Apache-2.0 sin restricciones de uso comercial.
- Investigacion en ASR: al ser un checkpoint abierto de ~2,35B en safetensors, sirve como base para fine-tuning en dominios especificos (medico, legal) o para estudiar tecnicas de streaming.
- Prototipos de dictado por voz: su tamano permite ejecutarlo en una GPU consumer con cuantizacion, adecuado para aplicaciones de escritorio o demos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los metadatos indican ~2,35 mil millones de parametros y un tamano de repositorio de 4,7 GB en safetensors (compatible con pesos en FP16/BF16; el repositorio puede incluir ademas ficheros auxiliares).
- VRAM estimada en FP16/BF16: aproximadamente 5-6 GB para pesos, mas memoria de activaciones y buffers de audio; en INT8 en torno a 3-4 GB; en INT4 en torno a 2 GB (estimacion orientativa, no confirmada por el autor).
- Cabe en GPU consumer: se espera que quepa en tarjetas con 8 GB o mas (RTX 3060 8GB, RTX 4060 8GB, RTX 4070, RTX 4090) en precision reducida.
- GPU de datacenter recomendadas para produccion o alto throughput: A100 40GB/80GB, H100, L40S (no confirmado por benchmarks).
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles con el Hub; no se documenta soporte de vLLM, llama.cpp, Ollama, TGI ni ONNX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zen3-asr | ~2,35B | no disponible | en, zh | Apache-2.0 | Hugging Face (zenlm/zen3-asr) |
| Whisper large-v3 (OpenAI) | ~1,55B | 30 s por ventana | ~99 idiomas | MIT | Hugging Face / openai |
| Qwen3-ASR (familia base) | no disponible | no disponible | segun variante | Apache-2.0 | segun variante publicada |

No se dispone de datos de benchmarks que permitan comparar rendimiento con estas alternativas; la comparativa se limita a parametros, cobertura de idiomas y licencia.

## Limitaciones y advertencias

- La model card lo declara como checkpoint "legacy / archival o utility" y no certificado `hanzo-gate` (12/12) para generacion de texto insignia, por lo que no es la recomendacion activa del autor para produccion.
- Solo se declaran ingles y chino; el rendimiento en otros idiomas no esta soportado ni documentado.
- No se publican benchmarks, por lo que no hay evidencia objetiva de calidad de transcripcion (WER) ni de latencia.
- Riesgo de alucinacion en pasajes con ruido, silencios o audio fuera de dominio: no hay informacion sobre entrenamiento con datos de ruido o manejo de segmentos sin habla.
- No se documenta la longitud maxima de audio ni la ventana de contexto, lo que limita el diseno de pipelines para audios largos.
- Adopcion muy baja en el Hub (19 descargas, 0 likes) y actualizacion de metadatos reciente (2026-12-25) sin evidencia de mantenimiento activo.
- Licencia Apache-2.0: uso comercial permitido, pero conviene revisar los ficheros `LICENSE` y `NOTICE` del repositorio por atribuciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen3-asr
- Zen LM: https://zenlm.org
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Modelo insignia referenciado: https://huggingface.co/zenlm/zen7-35b-a3b
- Modelo nano referenciado: https://huggingface.co/zenlm/zen6-nano
