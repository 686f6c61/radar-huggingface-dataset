# zenlm/zen3-asr-0.6B

## Resumen

Zen ASR 0.6B es un modelo compacto de reconocimiento automático del habla (ASR) de pesos abiertos desarrollado por Zen LM, una iniciativa conjunta de Hanzo AI, Inc. y Zoo Labs Foundation. Esta pensado para transcripcion multilingue de baja latencia y agentes de voz en el borde (edge), un caso de uso donde el tamano del modelo y el coste de inferencia son criticos.

El modelo se distribuye bajo licencia Apache-2.0, con arquitectura `qwen3_asr` segun los metadatos del repositorio y un total de 938.008.576 parametros. Soporta ingles y chino, y se integra con la libreria `transformers` mediante `safetensors`, con un tamano de repositorio de 1.9 GB.

Su relevancia actual radica en la combinacion de un tamano sub-1000M con una licencia permisiva (Apache-2.0), lo que permite despliegues comerciales y en dispositivo sin las restricciones de licencias de algunos modelos ASR de referencia, ademas de ofrecer una alternativa ligera para pipelines de transcripcion en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_asr` (transformer, segun metadatos del Hub) |
| Parametros totales | 938.008.576 |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los metadatos del repositorio identifican la arquitectura como `qwen3_asr`, lo que sugiere una arquitectura transformer basada en la familia Qwen3 adaptada a la tarea de reconocimiento automatico del habla. Con 938.008.576 parametros totales, se situa en la franja de modelos ASR sub-1000M, coherente con su objetivo declarado de inferencia de baja latencia en el borde.

No se ha publicado informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion (RLHF/DPO) ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El modelo se presenta como parte de la coleccion "Zen ASR transcription and alignment", junto con Zen ASR y Zen Aligner, lo que indica un ecosistema orientado a transcripcion y alineacion temporal.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto).
- Soporte multilingue limitado a dos idiomas: ingles y chino.
- Orientado a inferencia de baja latencia y despliegue en el borde (tags `edge` y `low-latency`).
- Compatible con la API de `transformers` y con `endpoints_compatible` segun los tags.
- Capacidades de alineacion temporal mediante el modelo complementario Zen Aligner (no integradas directamente en este modelo).
- Soporte de tool calling, function calling, agentes, vision, audio generativo o modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion en tiempo real para agentes de voz en el borde: el tamano sub-1000M y la orientacion a baja latencia permiten ejecutar ASR en dispositivos con recursos limitados, alimentando pipelines de atencion al cliente por voz.
- Subtitulado y transcripcion de reuniones en ingles y chino: permite generar transcripciones de sesiones grabadas con una licencia permisiva que facilita la integracion en productos comerciales.
- Busqueda y analisis sobre audio archivado: transcripcion masiva de grabaciones para indexacion y busqueda full-text, aprovechando el bajo coste por hora de audio frente a modelos de mayor tamano.
- Integracion en asistentes de voz embebidos: el modelo puede desplegarse junto al componente de sintesis de voz en sistemas empotrados, reduciendo la dependencia de servicios en la nube.
- Cumplimiento de privacidad en transcripcion local: al ejecutarse en el dispositivo o en infraestructura propia, evita el envio de audio sensible a APIs externas.
- Prototipado rapido de aplicaciones ASR: la licencia Apache-2.0 y el formato `safetensors` con `transformers` permiten servir el modelo en pocos pasos con vLLM/TGI o en CPU con cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `safetensors` (fp16/bf16): aproximadamente 1.9-2.5 GB para cargar los pesos, mas memoria de activaciones para el procesamiento de audio.
- VRAM estimada con cuantizacion a 8 bits: aproximadamente 1 GB; con cuantizacion a 4 bits: aproximadamente 0.5-0.6 GB (estimaciones derivadas del numero de parametros, no confirmadas por el autor).
- Cabe en GPU de consumo: si, con gran margen, en tarjetas como RTX 3060, RTX 4090, RTX A6000, A100, H100 o incluso iGPU con suficiente memoria, y en CPU con cuantizacion.
- Opciones de despliegue: `transformers` (libreria declarada), ademas de `endpoints_compatible` segun los tags; no se documentan configuraciones especificas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible (el autor la cataloga como de baja latencia y orientada a edge, sin cifras publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen ASR 0.6B | 938 M | no disponible | en, zh | Apache-2.0 | Hugging Face (zenlm/zen3-asr-0.6B) |
| Whisper small | ~244 M | 30 s por ventana | multilengua | MIT | OpenAI / Hugging Face |
| Whisper medium | ~769 M | 30 s por ventana | multilengua | MIT | OpenAI / Hugging Face |
| Whisper large-v3 | ~1.55 B | 30 s por ventana | multilengua | MIT | OpenAI / Hugging Face |

Nota: los datos de Whisper se ofrecen como referencia de categoria; no se dispone de comparativas publicadas de Zen ASR 0.6B frente a estos modelos.

## Limitaciones y advertencias

- Amenazas de sesgo: no hay informacion publicada sobre evaluaciones de sesgo en la model card.
- Riesgo de alucinacion: los modelos ASR pueden generar texto plausible en segmentos con ruido, silencio o audio de baja calidad; no se documentan tasas especificas para este modelo.
- Cobertura idiomatica limitada a ingles y chino; no se soportan otros idiomas segun los metadatos.
- Longitud de contexto no documentada: se desconoce el limite de duracion de audio procesable por inferencia.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificaciones, con obligaciones de atribucion segun la propia licencia (revisar `LICENSE` y `NOTICE` en el repositorio).
- Documentacion tecnica incompleta en el repositorio: no se especifican datos de entrenamiento, cuantizaciones oficiales ni benchmarks, lo que dificulta la evaluacion previa a produccion.
- Slug de repositorio divergente: el repositorio se llama `zenlm/zen3-asr-0.6B` mientras la model card hace referencia a `zenlm/zen-asr-0.6b`; verificar la version correcta al descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen3-asr-0.6B
- Zen LM: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Coleccion Zen ASR: https://huggingface.co/collections/zenlm/zen-3-asr-transcription-and-alignment
- Zen ASR: https://huggingface.co/zenlm/zen-asr
- Zen Aligner: https://huggingface.co/zenlm/zen-aligner
