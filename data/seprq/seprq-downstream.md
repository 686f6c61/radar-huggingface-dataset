# SepRQ/seprq-downstream

## Resumen

SepRQ Downstream es un repositorio de cabezas (heads) de ajuste fino publicadas por el proyecto SepRQ sobre el modelo base SepRQ/seprq-2spk, y sobre codificadores de audio preentrenados como facebook/hubert-base-ls960, microsoft/wavlm-base y microsoft/wavlm-base-plus. El repositorio agrupa diez tareas de procesado de voz orientadas a separacion de hablantes: separacion de fuentes, diarizacion, mejora de voz, extraccion de hablante objetivo, extraccion personalizada, VAD personalizado, ASR de hablante objetivo y separacion en los conjuntos DIHARD 3, WSJ0-2mix y WSJ0-3mix.

El paquete se distribuye bajo licencia Apache 2.0 y se utiliza mediante la clase `SepRQPipeline` del paquete Python `seprq`, instalable directamente desde GitHub. Los checkpoints de cada tarea se seleccionan por identificador de tarea y codificador ascendente, y el pipeline decodifica la salida en formato de audio separado (WAV), activaciones o transcripciones, segun la tarea.

Es relevante ahora porque concentra en un unico repositorio de 2.9 GB un conjunto coherente de cabezas downstream sobre varios codificadores, lo que simplifica la evaluacion comparativa de tareas de separacion y diarizacion en un mismo entorno. No obstante, la informacion publicada no incluye detalles de arquitectura de las cabezas, numero de parametros, metricas de benchmarks ni resultados de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (cabezas downstream sobre codificadores HuBERT/WavLM y sobre el modelo SepRQ) |
| Parametros totales | No disponible (tamano de repositorio: 2.9 GB) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tareas de voz; no se especifican idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio contiene checkpoints y se consume via paquete `seprq`) |
| Modelos base | SepRQ/seprq-2spk, SepRQ/seprq-3spk, facebook/hubert-base-ls960, microsoft/wavlm-base, microsoft/wavlm-base-plus |
| Tareas downstream | SS, SD, SE, TSE, PSE, PVAD, TS-ASR, DH3, WSJ2, WSJ3 |
| Datasets de entrenamiento | Libri2Mix, VoiceBank-DEMAND, SparseLibriMix, DIHARD 3, WSJ0-2mix, WSJ0-3mix |

## Arquitectura y entrenamiento

La informacion disponible no describe en detalle la arquitectura interna de las cabezas downstream. El repositorio agrupa cabezas entrenadas para una tarea especifica sobre un codificador ascendente concreto, y el pipeline `SepRQPipeline` selecciona el checkpoint correspondiente segun el codificador y la tarea. Los codificadores ascendentes declarados como modelos base son SepRQ/seprq-2spk (y seprq-3spk para DIHARD 3 y WSJ0-3mix), facebook/hubert-base-ls960, microsoft/wavlm-base y microsoft/wavlm-base-plus, lo que sitúa las cabezas en la familia de modelos de representacion de voz basados en transformers sobre audio.

Los conjuntos de datos asociados a cada tarea son Libri2Mix (separacion de habla, diarizacion y extraccion de hablante objetivo), VoiceBank-DEMAND (mejora de voz), SparseLibriMix (extraccion personalizada y VAD personalizado), DIHARD 3 y WSJ0-2mix / WSJ0-3mix (diarizacion y separacion en dominios especificos). No se detalla el numero de tokens o horas de entrenamiento, la composicion exacta de los datasets, ni si se emplearon tecnicas de ajuste como RLHF o DPO. Tampoco se describen innovaciones tecnicas especificas de entrenamiento.

## Capacidades

- Separacion de habla en mezclas de dos y tres hablantes (tareas SS, WSJ2 y WSJ3).
- Diarizacion de hablantes con generacion de activaciones y salida RTTM (tareas SD y DH3).
- Mejora de voz (reduccion de ruido) sobre VoiceBank-DEMAND.
- Extraccion de hablante objetivo (TSE) mediante una locucion de enrolamiento.
- Extraccion personalizada de habla (PSE) y VAD personalizado (PVAD), ambos con enrolamiento.
- Reconocimiento automatico de habla para el hablante objetivo (TS-ASR), con transcripcion del hablante seleccionado.
- Generacion de salidas en WAV (fuentes separadas o audio limpio), activaciones `[time, num_speakers]` en RTTM y transcripciones de texto.
- Soporte para dos cocientes ascendentes distintos de SepRQ (2 y 3 streams) segun la tarea.

No se documentan capacidades de generacion de texto general, razonamiento, codigo, matematicas, vision, tool calling, agentes o modo de pensamiento.

## Casos de uso

- Diarizacion de reuniones: usar la tarea SD o DH3 para segmentar en el tiempo a cada hablante y producir un RTTM, util para sistemas de transcripcion con atribucion de intervenciones.
- Separacion de grabaciones de entrevistas en dos o tres voces: aplicar la tarea SS o WSJ2/WSJ3 para obtener pistas WAV independientes por hablante y facilitar el analisis posterior.
- Mejora de voz para grabaciones con ruido de fondo: aplicar la tarea SE sobre audio de VoiceBank-DEMAND para entregar una version limpia antes de enviarlo a un ASR.
- Extraccion de un participante concreto en una reunion: emplear TSE/PSE con una locucion de enrolamiento del hablante objetivo para aislar su voz y descartar al resto.
- Transcripcion selectiva de un hablante: usar TS-ASR con enrolamiento para obtener unicamente la transcripcion de un participante clave, evitando transcribir el resto de la mezcla.
- Deteccion de actividad de voz personalizada: aplicar PVAD para saber cuando habla un usuario concreto en un audio largo, lo que puede alimentar sistemas de activacion por voz o analisis de intervenciones.
- Procesado en tiempo casi real de flujos de audio: integrar `SepRQPipeline` en un servicio que consuma mezclas y devuelva activaciones o fuentes separadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion publicada; el repositorio ocupa 2.9 GB, lo que da una cota inferior aproximada del espacio en disco necesario.
- GPU recomendadas: no disponible.
- Capacidad en GPU consumer: no disponible.
- Opciones de despliegue: el uso previsto es mediante el paquete `seprq` instalado desde GitHub (`pip install "seprq @ git+https://github.com/SevKod/SepRQ.git"`) y la clase `SepRQPipeline`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SepRQ Downstream | Cabezas downstream de separacion y diarizacion | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| SepRQ/seprq-2spk | Modelo base 2 streams del proyecto | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| SepRQ/seprq-3spk | Modelo base 3 streams del proyecto | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| facebook/hubert-base-ls960 | Codificador de voz (base) | No disponible en la ficha | No disponible | No disponible en la ficha | No disponible en la ficha | Hugging Face |

La informacion disponible no permite establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Las tareas TSE, PSE, PVAD y TS-ASR requieren una locucion de enrolamiento del hablante objetivo; sin ella no pueden ejecutarse.
- La tarea DH3 (DIHARD 3) se describe como segmentacion local (EEND) y no esta pensada para grabaciones largas sin clustering.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni idiomas soportados; los datasets de entrenamiento son en su mayoria en ingles (Libri2Mix, WSJ0, VoiceBank-DEMAND), lo que puede limitar la generalizacion a otros idiomas.
- No se detalla el rendimiento en condiciones de ruido, reverberacion o numero de hablantes fuera de los datasets indicados.
- La licencia Apache 2.0 permite uso comercial con obligaciones de atribucion y aviso de cambios; sin embargo, no se explicita si los modelos base subyacentes imponen restricciones adicionales.
- Para produccion, la ausencia de benchmarks publicados y de requisitos de hardware documentados obliga a realizar una evaluacion propia antes del despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SepRQ/seprq-downstream
- Modelo base SepRQ: https://huggingface.co/SepRQ/SepRQ
- Modelo base seprq-2spk: https://huggingface.co/SepRQ/seprq-2spk
- Codigo fuente: https://github.com/SevKod/SepRQ
- Articulo referenciado: arxiv:2610.04690 (https://arxiv.org/abs/2610.04690)
- HuBERT base: https://huggingface.co/facebook/hubert-base-ls960
- WavLM base: https://huggingface.co/microsoft/wavlm-base
- WavLM base plus: https://huggingface.co/microsoft/wavlm-base-plus
