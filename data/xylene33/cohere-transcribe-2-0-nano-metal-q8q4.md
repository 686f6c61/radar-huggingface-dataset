# Xylene33/cohere-transcribe-2.0-nano-metal-q8q4

## Resumen

Cohere Transcribe 2.0 Nano Metal Q8Q4 es un bundle pre-exportado del modelo de reconocimiento automatico del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, publicado por el usuario Xylene33. El paquete esta especificamente empaquetado para el runtime cohere-metal, orientado a Apple Silicon (Metal), e incluye cabezas de alineamiento temporal a nivel de palabra con resolucion de 10 ms. Se distribuye bajo licencia Apache 2.0, heredada del checkpoint original de Cohere Labs.

El modelo resuelve la transcripcion de audio a texto con marcas de tiempo por palabra, lo que lo hace adecuado para tareas de subtitulado, diarizacion asistida y busqueda sobre audio. La particularidad de esta publicacion no es el modelo en si, sino el formato: una exportacion cuantizada con encoder Conformer en INT8 y decoder en INT4 con agrupacion de 32, pensada para reducir el consumo de memoria y ejecutarse en hardware Apple.

El repositorio ocupa aproximadamente 0,5 GB y no registra descargas ni interacciones en el momento de la consulta. La model card es muy escueta: no detalla arquitectura completa, numero de parametros, idiomas soportados ni resultados de benchmarks, por lo que buena parte de las especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer (INT8) con decoder autoregresivo (INT4, group-32) y cabezas CTC/boundary de alineamiento a 10 ms |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (encoder), INT4 group-32 (decoder), FP16/FP32 (norms y cabezas de alineamiento) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle cohere-metal (`weights.bin`, `alignment.json`, `index.json`, `vocab.json`) |
| Tamano del repositorio | ~0,5 GB |
| Pipeline | automatic-speech-recognition |
| Modelo base | CohereLabs/cohere-transcribe-2.0-nano (commit 5c711e6) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un modelo ASR con encoder de tipo Conformer, segun se desprende de la descripcion del exportador (`--encoder-quant q8`). El decoder es autoregresivo y se exporta en INT4 con agrupacion de 32 canales. Ademas del decoder principal, el bundle incluye cabezas de alineamiento CTC/boundary que producen marcas de tiempo por palabra con granularidad de 10 ms, materializadas en `alignment.json`.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, el uso de RLHF/DPO ni innovaciones de decodificacion mas alla de la cuantizacion. El proceso de exportacion se realizo con la herramienta BradleyFarquharson/cohere-metal (commit 03ee5b8) mediante `tools/export.py --encoder-quant q8 --decoder-quant q4`. No se documentan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Transcripcion de voz a texto (ASR) en el pipeline `automatic-speech-recognition`.
- Alineamiento temporal a nivel de palabra con resolucion de 10 ms mediante cabezas CTC/boundary.
- Generacion de marcas de tiempo utiles para subtitulado y segmentacion.
- Ejecucion optimizada para Apple Silicon a traves del runtime cohere-metal.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no aplica a un modelo ASR.
- Capacidades de vision o audio mas alla del ASR: no disponible.

## Casos de uso

- Subtitulado automatico con marcas de tiempo: las cabezas de alineamiento a 10 ms permiten generar subtitulos sincronizados por palabra, utiles para plataformas de video y accesibilidad.
- Transcripcion local en Mac: al estar empaquetado para Metal y cuantizado a INT8/INT4, puede ejecutarse en equipos Apple Silicon sin GPU dedicada, reduciendo costes de infraestructura.
- Busqueda sobre archivos de audio: la transcripcion con timestamps facilita indexar reuniones, podcasts o clases y localizar fragmentos por palabra clave.
- Generacion de actas de reuniones: transcripcion de conversaciones multi-hablante con marcas temporales para reconstruir el turno de palabra.
- Prototipado rapido de aplicaciones de voz: el tamano reducido del bundle (~0,5 GB) permite iterar en local antes de desplegar en servidor.
- Preprocesado de datasets de audio: transcripcion masiva en estaciones de trabajo Apple para construir corpus etiquetados con alineamiento temporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el bundle ocupa ~0,5 GB en disco; la memoria en ejecucion dependera del runtime cohere-metal y de la longitud del audio, pero el formato cuantizado INT8/INT4 apunta a un consumo moderado (no disponible con precision).
- GPU recomendadas: hardware Apple Silicon con soporte Metal (familias M1, M2, M3, M4). No se documenta soporte para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no hay datos para GPUs dedicadas convencionales.
- Opciones de despliegue: runtime cohere-metal (repositorio BradleyFarquharson/cohere-metal). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano Metal Q8Q4 (este) | no disponible | no disponible | Bundle cohere-metal INT8/INT4 | Apache 2.0 | Optimizado para Apple Silicon, timestamps 10 ms |
| CohereLabs/cohere-transcribe-2.0-nano (original) | no disponible | no disponible | Pesos originales | Apache 2.0 | Checkpoint de referencia sin cuantizar |
| Whisper (variantes de OpenAI) | no disponible en esta ficha | no disponible | safetensors/GGUF | MIT/Apache segun variante | Referencia habitual en ASR; comparacion no verificada |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta idiomas soportados, sesgos ni tasas de error; no es posible evaluar su calidad sin pruebas propias.
- Riesgo de alucinacion en audio con ruido, musica o solapamiento de hablantes, comun en modelos ASR; no cuantificado.
- El bundle esta atado al runtime cohere-metal y a Apple Silicon; no es portable a otros entornos sin re-exportacion.
- La cuantizacion INT4 del decoder puede degradar la precision respecto al checkpoint original; no se documenta la perdida.
- Repositorio sin descargas ni validacion comunitaria; tratar como publicacion experimental.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base original.
- No se documentan limitaciones de longitud de audio ni de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylene33/cohere-transcribe-2.0-nano-metal-q8q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Exportador cohere-metal: https://github.com/BradleyFarquharson/cohere-metal
