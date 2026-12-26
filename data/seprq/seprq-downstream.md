# SepRQ/seprq-downstream

## Resumen
SepRQ Downstream es el repositorio de cabezales (heads) downstream del ecosistema SepRQ, una familia de modelos de procesamiento de audio orientada a separación de fuentes, diarización de hablantes y tareas derivadas como extracción de voz objetivo o ASR dirigido a un hablante concreto. Lo desarrolla el equipo SepRQ (usuario SepRQ en Hugging Face) y agrupa en un único repositorio los checkpoints específicos de cada tarea, entrenados sobre distintos codificadores upstream (el propio SepRQ con 2 y 3 flujos, HuBERT Base, WavLM Base y WavLM Base Plus).

El problema que resuelve es la fragmentación típica del procesamiento de audio multihablante: en lugar de un modelo por tarea y por codificador, el repositorio ofrece cabezales intercambiables para diez tareas (SS, SD, SE, TSE, PSE, PVAD, TS-ASR, DH3, WSJ2 y WSJ3) que se invocan con una única API, `SepRQPipeline`, seleccionando automáticamente el checkpoint correspondiente. Cinco de las tareas requieren una locución de enrolamiento del hablante objetivo.

Es relevante por su licencia Apache 2.0, por el tamaño compacto del repositorio (2,9 GB para el conjunto de cabezales) y porque permite combinar codificadores de referencia del ecosistema (HuBERT, WavLM) con el modelo propietario SepRQ, lo que facilita comparativas y despliegues mixtos en pipelines de audio en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezales downstream sobre codificadores speech (SepRQ, HuBERT Base, WavLM Base, WavLM Base Plus); tipo de transformer concreto no disponible |
| Parametros totales | No disponible (el repositorio de cabezales ocupa 2,9 GB en total) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo de audio; las tareas de diarización con DH3 se describen como segmentación local, no apta para grabaciones largas sin clustering) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (los datasets de entrenamiento son en inglés: Libri2Mix, WSJ0-2mix/3mix, VoiceBank-DEMAND, DIHARD 3, SparseLibriMix) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento
El repositorio agrupa cabezales downstream entrenados para tareas concretas sobre codificadores upstream de tipo red neuronal de extracción de características de habla. Los modelos base declarados son SepRQ/seprq-2spk, SepRQ/seprq-3spk, facebook/hubert-base-ls960, microsoft/wavlm-base y microsoft/wavlm-base-plus. Cada combinación de tarea y upstream tiene su propio checkpoint, y la clase `SepRQPipeline` del paquete `seprq` (instalable desde GitHub) selecciona el checkpoint y decodifica la salida.

Las tareas cubiertas y sus datasets de referencia son: separación de habla (Libri2Mix, WSJ0-2mix, WSJ0-3mix), diarización (Libri2Mix, DIHARD 3), mejora de habla (VoiceBank-DEMAND), extracción de hablante objetivo (Libri2Mix), extracción personalizada de habla y VAD personalizado (SparseLibriMix) y ASR dirigido a hablante objetivo (Libri2Mix). Los cabezales existen para SepRQ con `streams=2` y, en DIHARD 3 y WSJ0-mix, también `streams=3`. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta de los datasets, ni si se emplearon técnicas de ajuste como RLHF o DPO; al tratarse de modelos de audio, el ajuste supervisado sobre los datasets mencionados es el procedimiento descrito.

## Capacidades
- Separación de habla en 2 y 3 flujos (speech separation) sobre mezclas de audio.
- Diarización de hablantes (speaker diarization) y diarización sobre DIHARD 3, con salida en formato RTTM.
- Mejora de habla (speech enhancement) para reducir ruido de fondo.
- Extracción de hablante objetivo (TSE) y extracción personalizada de habla (PSE) mediante locución de enrolamiento.
- VAD personalizado (PVAD): detección de actividad de voz condicionada a un hablante de referencia.
- ASR dirigido a hablante objetivo (TS-ASR): transcripción de la voz de un hablante concreto en una mezcla.
- Interoperabilidad con codificadores HuBERT Base, WavLM Base y WavLM Base Plus además de los modelos SepRQ propios.
- API unificada `SepRQPipeline` con salida a disco en WAV y RTTM según la tarea.
- Capacidades de procesamiento de audio; no se documentan capacidades de visión, generación de texto ni tool calling.

## Casos de uso
- Actas de reuniones con múltiples participantes: ejecutar diarización sobre la grabación (Libri2Mix/DH3) y obtener segmentos por hablante en RTTM para indexar reuniones o generar transcripciones atribuidas, siempre que se añada clustering en grabaciones largas.
- Aislamiento de voz para audio doméstico o podcasts: separación en 2 o 3 flujos (WSJ0-2mix/3mix) para extraer pistas limpias por locutor a partir de mezclas producidas.
- Asistentes personales y dispositivos con activación por usuario: VAD personalizado y extracción personalizada con una locución de enrolamiento para responder solo a la voz autorizada y descartar otras voces o ruido.
- Preprocesado para pipelines ASR en entornos ruidosos: combinar mejora de habla (VoiceBank-DEMAND) y ASR dirigido a hablante para transcribir únicamente al interlocutor relevante en llamadas grabadas.
- Forense de audio y verificación de interlocutores: extracción de hablante objetivo (TSE) con enrolamiento para aislar una voz concreta antes de análisis posteriores o peritajes.
- Evaluación de sistemas de audio en investigación: usar los mismos cabezales sobre HuBERT Base y WavLM Base como línea base reproducible frente a SepRQ con distintas configuraciones de `streams`.
- Aplicaciones de accesibilidad y audiófonos: mejora de habla y aislamiento de voz del interlocutor en tiempo casi real sobre audio capturado con micrófonos convencionales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible. El repositorio ocupa 2,9 GB en disco, pero al contener cabezales de múltiples tareas y codificadores, el requisito por pipeline concreto no se detalla. A modo orientativo, inferencia con codificadores tipo WavLM Base/HuBERT Base y cabezales ligeros suele situarse en el rango de 1 a 3 GB de VRAM en fp16, aunque este dato no procede de la información proporcionada.
- GPUs recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del repositorio (2,9 GB) y los codificadores base de ~95-100 M de parámetros típicos en HuBERT/WavLM Base, es probable que quepa en GPUs de consumo modernas, pero no se confirma.
- Opciones de despliegue: el paquete `seprq` desde GitHub (`pip install "seprq @ git+https://github.com/SevKod/SepRQ.git"`) con `SepRQPipeline`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Codificadores base | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SepRQ Downstream | Cabezales downstream de audio | SepRQ, HuBERT Base, WavLM Base, WavLM Base Plus | 10 tareas (SS, SD, SE, TSE, PSE, PVAD, TS-ASR, DH3, WSJ2, WSJ3) | Apache 2.0 | Hugging Face y GitHub |
| SepRQ/seprq-2spk y seprq-3spk | Modelos upstream propios | — | Codificador para separación 2 y 3 flujos | No disponible | Hugging Face |
| facebook/hubert-base-ls960 | Codificador speech | — | Extracción de características / fine-tuning | No disponible en esta ficha | Hugging Face |
| microsoft/wavlm-base / wavlm-base-plus | Codificadores speech | — | Extracción de características / fine-tuning | No disponible en esta ficha | Hugging Face |

No se dispone de datos comparativos de rendimiento ni de otros sistemas de separación/diarización de propósito general en la información proporcionada.

## Limitaciones y advertencias
- El cabezal de diarización sobre DIHARD 3 está descrito como segmentación local (EEND) y no está pensado para grabaciones largas sin un paso adicional de clustering.
- Las tareas de extracción (TSE, PSE, PVAD, TS-ASR) requieren una locución de enrolamiento del hablante objetivo; sin ella no funcionan.
- Los datasets de entrenamiento son en inglés (Libri2Mix, WSJ0-mix, VoiceBank-DEMAND, DIHARD 3, SparseLibriMix), por lo que el rendimiento en otros idiomas no está garantizado ni documentado.
- No hay resultados de benchmarks publicados en la información disponible, lo que impide estimar calidad objetiva o riesgo de alucinación/errores frente a alternativas.
- No se detallan sesgos conocidos, limitaciones de robustez frente a ruido real ni condiciones de grabación fuera de los datasets de laboratorio.
- Licencia Apache 2.0: permite uso comercial con atribución y las obligaciones habituales del licenciamiento; no se indican restricciones adicionales.
- Al ser un modelo de audio, no tiene capacidades de generación de texto, razonamiento ni tool calling; los casos de ASR se limitan a transcripción dirigida a hablante objetivo.
- La fecha de creación del repositorio (2026-12-25) y su escaso historial (0 descargas, 0 likes) pueden indicar un proyecto emergente con poca validación de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/SepRQ/seprq-downstream
- Repositorio del proyecto SepRQ: https://huggingface.co/SepRQ/SepRQ
- Modelos base SepRQ: https://huggingface.co/SepRQ/seprq-2spk y https://huggingface.co/SepRQ/seprq-3spk
- Modelos base HuBERT/WavLM: https://huggingface.co/facebook/hubert-base-ls960, https://huggingface.co/microsoft/wavlm-base, https://huggingface.co/microsoft/wavlm-base-plus
- Código en GitHub: https://github.com/SevKod/SepRQ
- Paper: referencia arXiv 2610.04690 (no se dispone del enlace directo verificado en la información proporcionada)
