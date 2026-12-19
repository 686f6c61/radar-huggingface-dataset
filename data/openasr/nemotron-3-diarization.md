# OpenASR/nemotron-3-diarization

## Resumen

OpenASR/nemotron-3-diarization es un paquete de soporte para diarizacion de hablantes (speaker diarization) distribuido en el formato `.oasr` del runtime OpenASR, un motor de inferencia escrito en Rust que no requiere Python en tiempo de ejecucion. El modelo subyacente es NVIDIA Nemotron 3 Diarization, entrenado por NVIDIA, y este repositorio contiene unicamente la conversion de formato realizada por OpenASR a partir de la exportacion GGUF en BF16 de audio.cpp (`audio-cpp/Nemotron-3-Diarization-GGUF`).

El paquete resuelve la tarea de segmentacion de turnos de habla: identifica que hablante esta activo en cada instante de una grabacion local, con soporte para hasta 8 hablantes y solapamientos. No realiza transcripcion por si mismo; para obtener texto es necesario combinarlo con un modelo ASR separado (por ejemplo, `xasr-zh-en` en el mismo runtime). Su relevancia practica radica en que ofrece diarizacion local, sin envio de audio a la nube, con un unico build FP16 de 199 MB y sin necesidad de inscripcion de voces (modo anonimo).

El repositorio ocupa 0,2 GB y fue creado el 18 de diciembre de 2026. La licencia es OpenMDW-1.1, heredada del modelo original de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de diarizacion basado en Sortformer, segun la model card) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (unico build publico; pesos de proyeccion en fp16, normas/sesgos y tensores sensibles a paridad en f32) |
| Idiomas soportados | No disponibles (la tarea es de diarizacion, no de transcripcion) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | `.oasr` (contenedor respaldado por GGUF); origen GGUF BF16 |

## Arquitectura y entrenamiento

La model card indica que el componente de seguimiento de hablantes es Sortformer, capaz de rastrear hasta 8 hablantes incluyendo solapamientos. No se proporcionan detalles sobre el numero de parametros, la arquitectura interna exacta (transformer, atencion lineal, etc.), el volumen de datos de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta la composicion del dataset.

La innovacion destacable de este repositorio no es el entrenamiento, sino el empaquetado: el modelo se convierte desde la exportacion GGUF BF16 de audio.cpp mediante el importador de OpenASR (`tooling/nemotron/convert_nemotron.py`), renombrando tensores, omitiendo una cabeza auxiliar extra y almacenando las matrices de proyeccion en FP16 mientras las normas y sesgos permanecen en f32 para preservar la paridad numerica. El resultado es un pack `.oasr` de 199 MB ejecutable con inferencia nativa en Rust, sin Python en tiempo de ejecucion.

## Capacidades

- Diarizacion de hablantes: detecta actividad y turnos de hasta 8 hablantes, incluyendo solapamientos.
- Modo anonimo: etiquetado local de hablantes sin inscripcion de voz ni speaker embedder.
- Salida de actividad de hablante (speaker activity) utilizable como segmentador en pipelines de transcripcion.
- Integracion con ASR: funciona como `--speaker-segmenter` junto a un modelo de transcripcion separado en OpenASR.
- Identificacion de voz (voice ID matching): posible si se anade un speaker embedder y hay suficiente habla limpia (no incluido en el pack).
- Inferencia nativa en CPU y GPU mediante el runtime OpenASR en Rust, sin dependencia de Python.

## Casos de uso

- Transcripcion de reuniones con etiquetado de hablantes: combinado con un modelo ASR como `xasr-zh-en` y la opcion `--anonymous-diarize`, el modelo segmenta quien habla en cada turno de una grabacion local, permitiendo generar actas con atribucion de intervenciones sin subir el audio a servicios externos.
- Analisis forense o de compliance de grabaciones: al ejecutarse en local con inferencia Rust y sin Python, encaja en entornos con requisitos de privacidad estrictos donde no se permite enviar audio a la nube.
- Segmentacion previa en pipelines de ASR: actua como `--speaker-segmenter` para dividir el audio en turnos antes de la transcripcion, mejorando la precision en conversaciones multi-hablante con solapamientos.
- Procesado por lotes de entrevistas o podcasts: el build FP16 de 199 MB permite procesar grandes volumenes de audio en CPU o GPU con huella de memoria reducida.
- Sistemas de actas automaticas en entornos empresariales: integrado en un flujo OpenASR, genera transcripciones etiquetadas por hablante para revision humana posterior.
- Investigacion en diarizacion: al ser un pack reproducible con script de conversion documentado, sirve como base para experimentar con el modelo Nemotron 3 Diarization en formato GGUF/FP16 sin depender de Python.
- Identificacion de participantes en grabaciones controladas: si se dispone de un speaker embedder adicional y habla limpia suficiente, el pack puede complementarse para asociar etiquetas anonimas a identidades conocidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack FP16 ocupa 199 MB en disco; la huella en memoria es del orden de cientos de MB, aunque no se especifica el consumo exacto en inferencia.
- GPU recomendadas: no se indican modelos concretos; el runtime OpenASR soporta CPU y GPU.
- Compatibilidad con GPU de consumo: por el tamano del pack (199 MB), es previsible que quepa en cualquier GPU de consumo moderna, aunque no se confirma en la documentacion.
- Opciones de despliegue: runtime OpenASR (version 0.2.5 o superior), con el comando `openasr pull nemotron-3-diarization:fp16` y uso mediante `openasr transcribe ... --speaker-segmenter nemotron-3-diarization`. No se documentan otras opciones de despliegue para este pack.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo upstream NVIDIA Nemotron 3 Diarization y su exportacion GGUF (`audio-cpp/Nemotron-3-Diarization-GGUF`) son las alternativas directas, pero no se han publicado metricas comparativas en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenASR/nemotron-3-diarization | No disponible | No disponible | No disponible | OpenMDW-1.1 | Pack `.oasr` (199 MB, FP16) |
| audio-cpp/Nemotron-3-Diarization-GGUF | No disponible | No disponible | No disponible | OpenMDW-1.1 (heredada) | GGUF BF16 |
| NVIDIA Nemotron 3 Diarization | No disponible | No disponible | No disponible | OpenMDW-1.1 | Modelo original de NVIDIA |

## Limitaciones y advertencias

- El pack solo produce actividad de hablante; no transcribe audio. Requiere un modelo ASR separado para obtener texto.
- La identificacion de voz (asociar etiquetas a personas concretas) requiere un speaker embedder adicional y habla limpia suficiente; no viene incluido.
- No se especifican sesgos conocidos ni tasas de alucinacion en la documentacion disponible.
- No se documentan limitaciones de idioma ni de longitud de contexto; al ser un modelo de diarizacion, el idioma afecta principalmente al ASR con el que se combine, no al segmentador.
- Licencia OpenMDW-1.1: es necesario revisar los terminos completos antes de uso comercial y conservar los avisos de copyright y origen al redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado recientemente (18 de diciembre de 2026), por lo que no hay evidencia publica de uso en produccion.
- Solo existe un build FP16; no hay niveles de cuantizacion adicionales publicos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenASR/nemotron-3-diarization
- Modelo base GGUF: https://huggingface.co/audio-cpp/Nemotron-3-Diarization-GGUF
- Modelo original NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Runtime OpenASR (GitHub): https://github.com/QuintinShaw/openasr
- Web de OpenASR: https://openasr.org
