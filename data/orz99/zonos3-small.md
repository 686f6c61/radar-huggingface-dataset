# orz99/ZONOS3-Small

## Resumen

ZONOS3-Small es un modelo omni de audio y lenguaje desarrollado por Zyphra, publicado con licencia Apache 2.0. Se trata de un Mixture-of-Experts (MoE) de 61.000 millones de parametros totales con 3.900 millones activos por token, disenado para unificar en un solo modelo generacion de voz (TTS con clonacion y diseno de voz), reconocimiento automatico del habla (ASR), traduccion de voz y comprension general de audio.

El modelo combina un backbone hibrido de 48 capas con Gated DeltaNet y atencion global en una arquitectura MoE latente, acoplado al codec de audio Zyphra Audio Codec 1 (ZAC 1), que opera a 44,1 kHz con 15 fps y 10 codebooks. Cubre mas de 100 idiomas de voz y 195 idiomas de traduccion, y soporta cualquier-a-cualquier (any-to-any) mediante instrucciones en lenguaje natural.

Su relevancia actual radica en dos factores: por un lado, agrupa tareas que habitualmente requieren modelos separados (TTS, ASR, omni, generacion de sonido y musica) en un unico checkpoint librado bajo Apache 2.0; por otro, mantiene solo 3,9 B de parametros activos, lo que reduce el coste computacional de inferencia frente a alternativas densas de tamano equivalente. Los pesos se distribuyen en safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 48 capas con Gated DeltaNet + atencion global, acoplada a codec de audio ZAC 1 (44,1 kHz, 15 fps, 10 codebooks) |
| Parametros totales | 61 mil millones (segun model card) |
| Parametros activos | 3,9 mil millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (formatos concretos no disponibles) |
| Idiomas soportados | Mas de 100 idiomas de voz; 195 idiomas de traduccion; lista completa de 130+ codigos ISO en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

La model card describe una backbone MoE de 48 capas con una combinacion de Gated DeltaNet (atencion lineal recurrente) y atencion global, recurriendo a un diseno MoE latente. El modulo de audio utiliza el codec propio Zyphra Audio Codec 1 (ZAC 1), configurado a 15 fotogramas por segundo, 10 codebooks y una frecuencia de muestreo de 44,1 kHz, lo que permite representar voz y sonido general en un espacio discreto compartido con el modelo de lenguaje.

El entrenamiento emplea dos datasets abiertos publicados por Zyphra: `Zyphra/ZONOS3-dataset` (audio de voz y etiquetas de ASR) y `Zyphra/ZONOS3-Omni-Atlas` (etiquetas de tareas de chat). El numero total de tokens de entrenamiento, la composicion exacta de los datos y si se aplicaron etapas de RLHF o DPO no estan disponibles en la informacion proporcionada. Tampoco se detallan innovaciones adicionales como decodificacion especulativa.

## Capacidades

- Generacion de texto a voz (TTS) controlable mediante prompts en lenguaje natural, incluyendo estilo de entrega y entorno de grabacion.
- Clonacion de voz zero-shot a partir de uno o varios clips de referencia, hasta 240 segundos en total, con o sin transcripciones.
- Diseno de voz a partir de una descripcion escrita.
- Etiquetas en linea para control fino: `[laughs]`, `[clears throat and pauses]`, 65 eventos de sonido no vocal canonicos y pausas temporizadas `[pause:x]`.
- Generacion de dialogos y escenas multi-hablante con etiquetas `[speaker:1]`, `[speaker:2]`, cada una con su propia referencia o descripcion.
- Reconocimiento automatico del habla (ASR) con formato de salida configurable mediante system prompt: transcripcion limpia, turnos de hablante, etiquetado de cambios de idioma, tarjetas YAML/JSON o ASR descriptivo enriquecido (emocion, respiraciones, sonidos de fondo).
- Traduccion de voz a 195 idiomas objetivo.
- Comprension general de audio (Omni): preguntas abiertas y descripciones detalladas de eventos, hablantes y entornos de grabacion.
- Soporte de tool calling en formato OpenAI, ademas de salidas estructuradas.
- Generacion de paisajes sonoros no vocales a partir de texto, continuacion de clips de audio y completado de texto.
- Capacidad multilingue amplia (mas de 100 idiomas de voz, 195 de traduccion).

## Casos de uso

- Doblaje y localizacion de contenido: el modelo traduce voz a 195 idiomas y puede clonar la voz original de hasta 240 segundos de referencia, lo que permite doblar un video manteniendo el timbre del hablante en un unico pipeline.
- Audiolibros y podcast sinteticos: con diseno de voz por descripcion y etiquetas de control de entrega, se pueden generar narraciones con varios personajes usando `[speaker:1]`/`[speaker:2]` y pausas temporizadas.
- Atencion al cliente con voz sintetica personalizada: TTS controlable y clonacion de voz para generar respuestas de voz consistentes con la marca, con ASR integrado para transcribir la entrada del usuario (formato de salida configurable para enrutado posterior).
- Actas y transcripcion enriquecida de reuniones: el ASR descriptivo puede etiquetar cambios de hablante, emocion, respiraciones y sonidos de fondo, generando actas en YAML/JSON listas para consumo por downstream.
- Accesibilidad: transcripcion y descripcion de audio para personas con discapacidad auditiva, incluyendo la generacion de descripciones libres de clips (eventos, hablantes, entorno).
- Generacion de sonido y musica para produccion audiovisual: paisajes sonoros no vocales generados por texto y continuacion de clips existentes, util para prototipado rapido de bandas sonoras o ambientes.
- Asistentes de voz agenticos: con tool calling en formato OpenAI y capacidades omni, un asistente puede transcribir, entender el audio, invocar herramientas y responder con voz generada por el propio modelo.
- Analisis de contenido multimedia: preguntas abiertas sobre un clip ("explicame todo lo que ocurre en este audio") para moderacion, catalogacion o control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision nativa: no disponible. Con 61 B de parametros totales en pesos de 16 bits, el checkpoint completo rondaria los 122 GB, aunque la model card no confirma la precision de los pesos safetensors ni ofrece cifras de VRAM medidas. La web de ZONOS3-Mini sugiere como regla general que los modelos Mini son la opcion para navegadores, moviles y portatiles, lo que implica que Small esta orientado a servidor.
- Los parametros activos (3,9 B) reducen ELA coste de computo por token, pero no de almacenamiento: el checkpoint completo debe residir en memoria si no se aplica descuantizacion o offload.
- Tamano del repositorio en Hugging Face: 499,4 GB.
- GPU recomendadas: no disponible en la informacion proporcionada. El autor recomienda ZONOS3-Mini para portatiles y moviles.
- Compatibilidad con GPU de consumo: no confirmada; la informacion disponible no incluye configuraciones validadas en RTX 4090 ni similares.
- Opciones de despliegue: motor nativo `zonos3-serve`, libreria Python `zonos3`, Studio UI, y pesos en GGUF (lo que habilita despliegues basados en GGML/llama.cpp). La model card menciona runtimes WebGPU y GGML para ZONOS3-Mini. Tambien existe API gestionada en Zyphra Inference Cloud.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables dentro de la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. A titulo estructural:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZONOS3-Small | 61 B totales / 3,9 B activos | no disponible | Apache 2.0 | Safetensors, GGUF | TTS, ASR, Omni en un unico modelo |
| ZONOS3-Mini | no disponible | no disponible | no disponible | GGML, WebGPU (segun model card) | Orientado a navegadores, moviles y portatiles |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada. La amplia cobertura de idiomas (mas de 100 en voz) hace previsible una calidad desigual entre idiomas de alto y bajo recurso, aunque no hay datos que lo confirmen.
- Riesgo de alucinacion: no cuantificado. En tareas ASR y de comprension de audio, el modelo puede describir eventos o transcribir contenido no presente; la model card no reporta tasas de error.
- Limitacion de clonacion de voz: la ventana de referencia maxima es de 240 segundos totales entre todos los clips aportados.
- Contexto y longitud de secuencia: no disponibles, lo que impide evaluar el limite para dialogos o audios largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo genera voces sinteticas clonadas, lo que puede conllevar obligaciones legales adicionales (derechos de imagen y voz, consentimiento) ajenas a la licencia del modelo.
- Advertencia sobre watermarking y deteccion: no se menciona ninguna marca de agua ni mecanismo de deteccion implementado en la informacion disponible.
- El repositorio de 499,4 GB implica un coste de almacenamiento y transferencia considerable; conviene verificar la integridad de los pesos antes del despliegue.
- El ID `orz99/ZONOS3-Small` es un espejo o copia subida por un tercero (autor `orz99`, 0 descargas, 0 likes) de un modelo cuyo desarrollo atribuye la model card a Zyphra. Para produccion, los enlaces canonicos a la web y GitHub de Zyphra son la referencia.
- Los datos de la model card no especifican la precision de los pesos ni configuraciones recomendadas de cuantizacion, por lo que cualquier decision de despliegue debe validarse empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/orz99/ZONOS3-Small
- Blog de lanzamiento: https://www.zyphra.com/our-work/zonos3-small
- Repositorio GitHub: https://github.com/Zyphra/ZONOS3-Small
- API gestionada (Zyphra Cloud): https://platform.zyphra.com/
- Dataset de voz y ASR: https://huggingface.co/datasets/Zyphra/ZONOS3-dataset
- Dataset de tareas Omni: https://huggingface.co/datasets/Zyphra/ZONOS3-Omni-Atlas
- Discord de Zyphra: https://discord.gg/gTW9JwST8q
