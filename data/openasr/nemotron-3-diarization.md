# OpenASR/nemotron-3-diarization

## Resumen

OpenASR/nemotron-3-diarization es un paquete de soporte para diarizacion de hablantes (speaker diarization) distribuido en formato `.oasr` para el runtime OpenASR, un motor de inferencia escrito en Rust que no requiere Python en tiempo de ejecucion. El paquete es una conversion del modelo GGUF `audio-cpp/Nemotron-3-Diarization-GGUF`, a su vez derivado del modelo original de NVIDIA Nemotron 3 Diarization. Su funcion es producir actividad de hablante (quien habla y cuando) sobre grabaciones locales, no transcripcion: para obtener texto se necesita un modelo ASR separado.

El componente clave es un segmentador tipo Sortformer capaz de seguir hasta 8 hablantes, incluyendo solapamientos, y de operar en modo anonimo sin necesidad de enrolamiento de voz ni de un speaker embedder. Se distribuye en dos niveles de cuantizacion (fp16 y q8_0) con tamanos de 199 MB y 107 MB respectivamente, dentro de un repositorio de 0,3 GB. La licencia heredada del modelo original es OpenMDW-1.1.

Su relevancia actual radica en que permite diarizacion local, sin dependencias Python y con huella de memoria reducida, lo que facilita integrarla en pipelines de audio en produccion o en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sortformer (segmentador de actividad de hablante); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 y q8_0 |
| Idiomas soportados | no disponible (tarea independiente del idioma) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | `.oasr` (contenedor respaldado por GGUF) |

## Arquitectura y entrenamiento

El paquete implementa un segmentador de hablantes basado en Sortformer, segun la model card, con capacidad de seguir hasta 8 hablantes y detectar solapamientos. El contenedor `.oasr` esta respaldado por GGUF: cada cuantizacion almacena los pesos a la precision solicitada, mientras que los tensores sensibles a la paridad se mantienen en f32 cuando es necesario.

El proceso de conversion parte de `audio-cpp/Nemotron-3-Diarization-GGUF` mediante el importador de OpenASR (`tooling/nemotron/convert_nemotron.py`). En el caso del paquete fp16, las matrices de proyeccion se convierten desde la exportacion BF16 de audio.cpp a FP16, se renombran los tensores y se omite una cabeza auxiliar adicional. El paquete q8_0 utiliza la exportacion Q8_0 de NVIDIA. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Diarizacion de hablantes: genera actividad de hablante (speaker turns) sobre audio local.
- Seguimiento de hasta 8 hablantes simultaneos, con deteccion de solapamientos.
- Modo anonimo: asigna etiquetas locales de hablante sin enrolamiento de voz ni speaker embedder.
- Integracion con ASR: se combina con un modelo de transcripcion (por ejemplo, `xasr-zh-en`) para obtener transcripciones atribuidas a hablantes.
- Inferencia nativa en Rust mediante OpenASR, sin Python en tiempo de ejecucion.
- Ejecucion en CPU y GPU dentro del runtime OpenASR.
- No realiza transcripcion por si mismo; requiere un modelo ASR separado.
- La coincidencia de identidad de voz (voice ID matching) requiere un speaker embedder adicional y suficiente voz limpia.

## Casos de uso

- Actas de reuniones: combinar el paquete con un modelo ASR para transcribir reuniones y atribuir cada intervencion a un hablante, usando `--anonymous-diarize --speaker-segmenter nemotron-3-diarization`.
- Analisis de llamadas de atencion al cliente: separar las intervenciones de agente y cliente para medir tiempos de habla, turnos y solapamientos en grabaciones locales.
- Investigacion cualitativa con entrevistas: etiquetar automaticamente multiples entrevistados en grabaciones sin necesidad de enrolar voces previamente.
- Pipelines de audio en produccion sin Python: desplegar diarizacion dentro de servicios escritos en Rust gracias al runtime OpenASR, evitando dependencias de Python en inferencia.
- Entornos con recursos limitados: usar la cuantizacion q8_0 (107 MB) en equipos con poca memoria o para distribucion en dispositivos locales.
- Indexacion y busqueda de archivos de audio: segmentar grabaciones largas por hablante antes de aplicar ASR y almacenar metadatos de turnos de palabra.
- Analisis de debates o paneles: detectar hasta 8 participantes y sus solapamientos para estudiar dinamicas de conversacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el paquete fp16 ocupa 199 MB y el q8_0 107 MB en disco, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponible; el runtime OpenASR soporta CPU y GPU.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano reducido de los pesos, aunque no se especifican modelos concretos.
- Opciones de despliegue: runtime OpenASR (`openasr pull nemotron-3-diarization:fp16` o `:q8`, y `openasr transcribe ... --speaker-segmenter nemotron-3-diarization`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio paquete deriva de `audio-cpp/Nemotron-3-Diarization-GGUF` y del modelo original `nvidia/Nemotron-3-Diarization`, pero no se han publicado metricas comparativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenASR/nemotron-3-diarization | no disponible | no disponible | no disponible | OpenMDW-1.1 | Hugging Face (formato `.oasr`) |
| audio-cpp/Nemotron-3-Diarization-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face (GGUF) |
| nvidia/Nemotron-3-Diarization | no disponible | no disponible | no disponible | OpenMDW-1.1 | Hugging Face |

## Limitaciones y advertencias

- El paquete solo produce actividad de hablante; no transcribe audio. Requiere un modelo ASR independiente.
- La identificacion de voces concretas (voice ID matching) necesita un speaker embedder y voz limpia suficiente; el modo anonimo no identifica personas.
- Limite de 8 hablantes simultaneos segun la model card.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento en audio ruidoso.
- La licencia OpenMDW-1.1 impone condiciones que deben revisarse antes de uso comercial; se deben conservar los avisos de copyright y origen al redistribuir.
- El paquete fp16 omite una cabeza auxiliar del modelo original y renombra tensores, por lo que puede haber diferencias menores respecto al modelo upstream.
- No se han publicado benchmarks que permitan estimar la precision (DER u otras metricas) en produccion.
- El formato `.oasr` esta ligado al runtime OpenASR; no es directamente utilizable en otros motores sin conversion.

## Enlaces

- Hugging Face: https://huggingface.co/OpenASR/nemotron-3-diarization
- Modelo base (GGUF): https://huggingface.co/audio-cpp/Nemotron-3-Diarization-GGUF
- Modelo original NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Repositorio OpenASR: https://github.com/QuintinShaw/openasr
- Sitio web OpenASR: https://openasr.org
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Exportacion Q8_0 de NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Diarization/tree/52a432672732425e4c19765b9fec9b5810e6f4ba
