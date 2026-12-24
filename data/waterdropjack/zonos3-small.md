# WaterDropjack/ZONOS3-Small

## Resumen

ZONOS3-Small es un modelo multimodal de tipo any-to-any desarrollado por Zyphra, publicado como espejo en Hugging Face bajo el identificador WaterDropjack/ZONOS3-Small. Se trata de un modelo de lenguaje y audio basado en arquitectura Mixture-of-Experts (MoE) con 61.000 millones de parametros totales y 3.900 millones activos, disenado para unificar sintesis de voz (TTS), reconocimiento automatico del habla (ASR) y comprension general de audio (Omni) en un unico modelo.

El modelo emplea un backbone hibrido de 48 capas que combina Gated DeltaNet con atencion global y un codec de audio propio denominado Zyphra Audio Codec 1 (ZAC 1), con 15 fotogramas por segundo, 10 codebooks y frecuencia de muestreo de 44,1 kHz. Esta construccion le permite cubrir mas de 100 idiomas de habla y 195 idiomas de traduccion, ademas de generacion de sonido y musica a partir de texto.

Su relevancia actual radica en que consolida en un solo modelo tareas que habitualmente requieren varios sistemas independientes (TTS con clonacion y diseno de voz, ASR descriptivo, traduccion de habla y comprension de audio), todo bajo licencia Apache 2.0 y con datos de entrenamiento abiertos. El repositorio ocupa 499,4 GB e incluye pesos en safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con backbone hibrido de 48 capas Gated DeltaNet + atencion global y codec de audio ZAC 1 |
| Parametros totales | 61.000 millones (no verificado por el recuento de parametros) |
| Parametros activos | 3.900 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (tipos concretos no disponibles) |
| Idiomas soportados | Mas de 100 idiomas de habla y 195 idiomas de traduccion (lista completa en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

ZONOS3-Small se apoya en un backbone de 48 capas que alterna capas de Gated DeltaNet con capas de atencion global, un diseno hibrido que combina eficiencia de contexto largo con capacidad de recuperacion de informacion. Sobre ese backbone se aplica una capa MoE con 61.000 millones de parametros totales y solo 3.900 millones activos por token, lo que reduce de forma sustancial el coste computacional por token frente a un modelo denso de tamano equivalente.

El modelo integra el Zyphra Audio Codec 1 (ZAC 1), un codec de audio de 44,1 kHz, 15 fps y 10 codebooks que permite representar audio de alta fidelidad y lo convierte en una representacion discreta manejable por el transformer. El entrenamiento se ha realizado sobre dos conjuntos de datos abiertos: Zyphra/ZONOS3-dataset (audio de habla y etiquetas ASR) y Zyphra/ZONOS3-Omni-Atlas (etiquetas de tareas de chat). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

Una innovacion destacable es el control de la salida en lenguaje natural tanto del estilo de locucion como del formato de transcripcion, lo que permite dirigir el modelo con prompts en lugar de configuraciones especificas de cada tarea.

## Capacidades

- Generacion de texto y comprension general de audio, con respuestas libres y descripciones detalladas de eventos, hablantes y entornos de grabacion.
- Sintesis de voz (TTS) controlable, con clonacion zero-shot a partir de uno o varios clips de referencia de hasta 240 segundos en total, con o sin transcripcion.
- Diseno de voz a partir de una descripcion escrita (por ejemplo, una voz susurrada o un locutor ASMR).
- Control del estilo de entrega y del entorno acustico mediante el prompt de sistema o el parametro `instructions`.
- Etiquetas inline en lenguaje natural como `[laughs]`, `[dog barking in the background]`, `[nvidia pronounced en vi dee uh]`, `[seething and growling with rage]` o `[clears throat and pauses]`, junto con 65 eventos no verbales canonicos y pausas temporizadas `[pause:x]`.
- Generacion de dialogos y escenas multi-hablante con etiquetas `[speaker:1]`, `[speaker:2]`, cada una con su propio clip de referencia o descripcion.
- Reconocimiento automatico del habla (ASR) controlado por prompt, con formatos que van desde transcripciones limpias y turnos de hablante hasta tarjetas estructuradas en YAML/JSON y ASR descriptivo con anotaciones entre corchetes.
- Traduccion de habla a 195 idiomas.
- Comprension de audio (Omni) con preguntas abiertas y descripciones libres.
- Soporte de salidas estructuradas y uso de herramientas de audio en el formato de tool use de OpenAI.
- Generacion de paisajes sonoros y musica a partir de texto, continuacion de audio y finalizacion de texto.
- Cobertura multilingue extensa: mas de 100 idiomas de habla y 195 idiomas de traduccion.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones de voz multi-turno con TTS de salida y ASR de entrada en un mismo sistema, con control del tono y del estilo de locucion mediante el prompt de sistema, lo que simplifica el despliegue de agentes telefonicos.
- Generacion de audiolibros y narracion: permite disenar voces a partir de descripciones escritas y controlar la entrega (susurro, intensidad, pausas temporizadas `[pause:x]`), con clonacion de voces autorizadas mediante clips de referencia.
- Doblaje y localizacion de audio: con traduccion de habla a 195 idiomas y clonacion de voz, permite reemplazar la pista de voz original preservando el timbre del hablante y las marcas no verbales.
- Accesibilidad y transcripcion descriptiva: el ASR con anotaciones permite generar tarjetas estruturadas en JSON/YAML con identificacion de hablante, emocion, respiraciones y sonidos de fondo, util para personas con discapacidad auditiva y para indexacion de contenido.
- Analisis de contenido audiovisual: el modelo Omni responde preguntas abiertas sobre clips y describe el entorno de grabacion, util para moderacion, catalogacion de archivos y busqueda semantica de audio.
- Produccion de efectos y paisajes sonoros: generacion de sonidos no verbales y musica a partir de texto, asi como continuacion de clips de audio, para prototipado rapido en produccion multimedia.
- Agentes de voz con herramientas: con soporte de tool use en formato OpenAI y salidas estructuradas, se puede integrar el modelo en pipelines de automatizacion donde un agente interpreta el audio del usuario y llama a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 61.000 millones de parametros totales y pesos publicados en 499,4 GB, la inferencia a precision completa o alta exigira multiples GPU de gran capacidad. La cuantizacion en GGUF reduce el requisito, pero no se proporcionan cifras exactas.
- GPU recomendadas: no disponible en la informacion proporcionada, aunque por el tamano del modelo cabe esperar uso de GPU de centro de datos tipo A100 o H100 en configuraciones multi-GPU.
- Encaje en GPU de consumo: no disponible. La model card desaconseja ZONOS3-Small para navegadores, moviles y portatiles, y recomienda en su lugar ZONOS3-Mini con runtimes WebGPU y GGML, lo que sugiere que ZONOS3-Small no esta pensado para hardware de consumo.
- Opciones de despliegue: motor de inferencia nativo `zonos3-serve`, biblioteca de Python y Studio UI distribuidas en el repositorio de GitHub; soporte de safetensors y GGUF; API hospedada en Zyphra Inference Cloud; compatibilidad con `transformers` y motor `zonos3`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZONOS3-Small | 61.000 M totales / 3.900 M activos (MoE) | no disponible | Sin benchmarks publicados en la informacion disponible | Apache 2.0 | Hugging Face (espejo WaterDropjack/ZONOS3-Small), API y Cloud de Zyphra |
| ZONOS3-Mini | no disponible | no disponible | no disponible | no disponible | Recomendado por el autor para navegadores, moviles y portatiles; runtimes WebGPU y GGML |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de 61.000 millones de parametros totales y repositorio de 499,4 GB: el despliegue en local requiere infraestructura de centro de datos y no es adecuado para portatiles, moviles ni navegadores segun la propia model card.
- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse sobre datos abiertos de habla y chat, cabe esperar los sesgos presentes en esos corpus.
- Riesgo de alucinacion: no evaluado en la informacion disponible. En tareas de ASR y transcripcion, el formato descriptivo generado por prompt podria introducir interpretaciones no presentes en el audio original.
- Limitaciones de contexto e idioma: longitud de contexto no disponible; aunque se cubren mas de 100 idiomas de habla y 195 de traduccion, no se detalla la calidad relativa entre idiomas ni la disponibilidad de evaluacion por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y cumplimiento de sus condiciones; no se mencionan restricciones adicionales para uso comercial.
- Advertencias para produccion: el recuento de parametros no ha sido verificado; no hay benchmarks publicados que respalden las cifras de calidad; la clonacion de voz debe usarse con consentimiento explicito de los hablantes; el despliegue en local exige planificar GPUs de alta capacidad o utilizar la API hospedada de Zyphra.

## Enlaces

- [Hugging Face: WaterDropjack/ZONOS3-Small](https://huggingface.co/WaterDropjack/ZONOS3-Small)
- [Blog de lanzamiento: ZONOS3-Small](https://www.zyphra.com/our-work/zonos3-small)
- [Repositorio GitHub: Zyphra/ZONOS3-Small](https://github.com/Zyphra/ZONOS3-Small)
- [Zyphra Inference Cloud](https://platform.zyphra.com/)
- [Dataset Zyphra/ZONOS3-dataset](https://huggingface.co/datasets/Zyphra/ZONOS3-dataset)
- [Comunidad Discord de Zyphra](https://discord.gg/gTW9JwST8q)
