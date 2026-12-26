# zenlm/zen-asr

## Resumen
Zen ASR (`zenlm/zen-asr`) es un modelo de reconocimiento automatico del habla (ASR) de pesos abiertos publicado por Zen LM, una suite de especialistas desarrollada conjuntamente por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation. El modelo esta disenado para transcripcion multilingue y flujos de audio en streaming, orientado a agentes de voz y pipelines de transcripcion.

Se distribuye en la libreria `transformers` con pipeline `automatic-speech-recognition` y arquitectura `qwen3_asr`, con aproximadamente 2.349 millones de parametros (2,3B) y un repositorio de 4,7 GB en formato safetensors. Soporta los idiomas ingles y chino, y se publica bajo licencia Apache-2.0, lo que facilita su uso tanto en investigacion como en despliegues comerciales.

Su relevancia actual radica en la combinacion de un tamano medio (2,3B), soporte explicito de streaming y una licencia permisiva, junto con su integracion en el ecosistema Zen LM como pieza para agentes de voz (acompanado de Zen ASR 0.6B y Zen Aligner).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_asr (familia Qwen3-ASR, transformers) |
| Parametros totales | 2.349.217.408 (aprox. 2,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura `qwen3_asr` (pipeline `automatic-speech-recognition`), un transformer orientado a reconocimiento automatico del habla con capacidades de streaming. La model card no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste (RLHF/DPO u otras). Tampoco se documenta ninguna innovacion tecnica adicional como decodificacion especulativa o mecanismos de atencion especiales.

El unico dato cuantitativo de arquitectura disponible es su tamano total de 2,349 mil millones de parametros de pesos completos, segun los metadatos del Hub. No se proporciona informacion sobre la dimension del encoder de audio, la tasa de muestreo esperada ni la longitud maxima de audio o de transcripcion.

## Capacidades
- Reconocimiento automatico del habla y transcripcion multilingue en ingles y chino.
- Soporte de audio en streaming, apto para transcripcion en tiempo real y agentes de voz.
- Integracion con la libreria `transformers` y pipeline `automatic-speech-recognition`.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- No se documentan capacidades de traduccion, diarizacion, timestamps a nivel de palabra ni `tool calling` en la informacion disponible.
- No se documenta un modo de razonamiento ni etiquetas think.

## Casos de uso
- Transcripcion de reuniones y llamadas en ingles y chino: el modelo permite convertir audio a texto con soporte de streaming, adecuado para actas y notas automaticas.
- Agentes de voz en tiempo real: su soporte de streaming y su tamano de 2,3B permiten alimentar pipelines conversacionales con baja huella de memoria.
- Subtitulado y transcripcion de contenido multimedia: genera texto a partir de audio en ingles/chino para videos, podcasts y emisiones.
- Atencion al cliente automatizada: convierte la voz del usuario en texto para sistemas de IVR o bots que operan en entornos bilingues en-zh.
- Generacion de datos para entrenamiento: transcripcion masiva de audio para construir corpora de texto etiquetado.
- Integracion con Zen Aligner: combinado con el modelo de alineacion de la misma suite, permite generar transcripciones con marcas temporales en flujos de postproduccion.
- Investigacion en ASR: base de pesos abiertos bajo Apache-2.0 para experimentacion y ajuste fino en tareas especificas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; como referencia orientativa, un modelo de 2,3B en FP16 requiere del orden de 5-6 GB de VRAM (solo pesos), aunque este dato no esta confirmado en la model card.
- GPU recomendadas: no especificadas por el autor; por tamano, GPUs profesionales como A100, H100 o L40S son aptas, y GPUs de consumo con 8-16 GB (RTX 4080/4090) podrian alojarlo en precision reducida.
- Cabe en GPU de consumo: probable pero no confirmado (depende de cuantizacion y overhead del encoder de audio).
- Opciones de despliegue: `transformers` (biblioteca declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no confirmada en la documentacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Idiomas | Licencia | Contexto | Notas |
|---|---|---|---|---|---|
| Zen ASR (`zenlm/zen-asr`) | ~2,3B | en, zh | Apache-2.0 | no disponible | qwen3_asr, streaming |
| Zen ASR 0.6B (`zenlm/zen-asr-0.6b`) | 0,6B | no disponible | no disponible | no disponible | version ligera de la misma suite |
| Zen Aligner (`zenlm/zen-aligner`) | no disponible | no disponible | no disponible | no disponible | modelo de alineacion complementario |
| Otros ASR (Whisper, etc.) | no disponible | no disponible | no disponible | no disponible | datos no recogidos en la informacion proporcionada |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion suministrada.

## Limitaciones y advertencias
- Idiomas limitados a ingles y chino; no se documenta cobertura de otros idiomas.
- No se publica informacion sobre sesgos, tasas de alucinacion ni robustez ante ruido o acentos.
- Alucinacion: riesgo tipico de los modelos ASR no cuantificado; se desconoce el comportamiento en audio con silencios o musica.
- Contexto y longitud maxima de audio: no documentados; podria limitar la transcripcion de audios muy largos sin segmentacion previa.
- Licencia Apache-2.0: permisiva para uso comercial, pero deben respetarse `LICENSE` y `NOTICE` del repositorio.
- La model card incluye informacion organizativa (CEO, CTO) y enlaces de marca; no aporta datos tecnicos de entrenamiento.
- Número de descargas muy bajo (41) y creado en 2026: ecosistema y validacion externa limitados.

## Enlaces
- Hugging Face: https://huggingface.co/zenlm/zen-asr
- Zen LM: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Conjunto ASR de Zen: https://huggingface.co/collections/zenlm/zen-3-asr-transcription-and-alignment
- Zen ASR 0.6B: https://huggingface.co/zenlm/zen-asr-0.6b
- Zen Aligner: https://huggingface.co/zenlm/zen-aligner
