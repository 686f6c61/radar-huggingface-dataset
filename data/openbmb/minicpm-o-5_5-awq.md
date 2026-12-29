# openbmb/MiniCPM-o-5_5-AWQ

## Resumen

MiniCPM-o 5.5 es un modelo multimodal y omnicanal desarrollado por OpenBMB (grupo de investigacion asociado a la Universidad de Tsinghua) que se presenta como el primer agente omnicanal nativo full-duplex. A diferencia de los modelos multimodales convencionales, que procesan entrada y salida de forma secuencial, MiniCPM-o 5.5 puede escuchar y ver mientras habla, piensa y ejecuta llamadas a herramientas en una misma linea temporal, lo que lo habilita para colaboracion humano-agente en tiempo real. Se apoya en una arquitectura MoE de 35B parametros totales con 3B activos (35B-A3B).

El modelo integra comprension de vision, audio y lenguaje, genera voz y permite tool calling nativo en modo full-duplex mediante un mecanismo de multiplexacion por division temporal (OmniAgent-Flow). Incluye innovaciones como Lookahead Expert Scheduling 2.0 (LES 2.0), que extiende la programacion anticipada de expertos al prefill, y optimizaciones para ejecucion local en dispositivos como un iPad M4. La version publicada en este repositorio es la cuantizacion AWQ (W4A16) del modelo base en BF16, orientada a reducir el consumo de memoria y facilitar el despliegue en inferencia con menos recursos.

Su relevancia actual radica en que combina capacidades de comprension omnicanal, generacion de voz y ejecucion de herramientas en un unico modelo de codigo abierto con licencia Apache 2.0, compitiendo en benchmarks full-duplex con modelos propietarios de gran tamano como Doubao-Seed-Realtime, GPT-Live-1 y Gemini 4 Live.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal, 35B-A3B |
| Parametros totales | 35B (segun model card del modelo base) |
| Parametros activos | 3B (segun arquitectura 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ W4A16 (compressed-tensors, llm-compressor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato cuantizado AWQ, libreria transformers, custom_code) |

## Arquitectura y entrenamiento

MiniCPM-o 5.5 se construye sobre una arquitectura Mixture of Experts con 35B parametros totales y 3B activos por token, lo que permite un equilibrio entre capacidad y eficiencia computacional. Es un modelo omnicanal que integra encoders y decoders para vision (hereda capacidades de MiniCPM-V 4.7), audio y voz dentro de un unico backbone de lenguaje. La innovacion central es OmniAgent-Flow, un esquema de multiplexacion por division temporal que permite que video, audio, habla, razonamiento y llamadas a herramientas compartan una misma linea temporal en modo full-duplex, de modo que el modelo puede actuar mientras el usuario aun habla y mantener la conversacion y la observacion mientras se ejecutan herramientas.

El repositorio actual contiene exclusivamente la version cuantizada AWQ (W4A16) mediante compressed-tensors y llm-compressor. No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona optimizaciones especificas como Lookahead Expert Scheduling 2.0 (LES 2.0), que extiende la programacion anticipada de expertos desde la decodificacion al prefill, y mejoras de eficiencia en dispositivo que reducen la huella de memoria un 82 % (de 42,4 a 7,58 GiB) y la latencia P95 por decision de fotograma de 2,28 s a 0,88 s.

## Capacidades

- Generacion de texto, razonamiento y comprension de lenguaje natural.
- Comprension de vision-lenguaje: descripcion, respuesta a preguntas visuales y razonamiento visual (hereda capacidades de MiniCPM-V 4.7).
- Comprension de audio y generacion de habla (capacidades omnicanales).
- Interaccion full-duplex nativa: escucha y visiona mientras genera voz y texto simultaneamente.
- Tool calling y function calling nativo en modo full-duplex, con ejecucion de herramientas mientras continua la conversacion.
- Soporte para agentes y razonamiento multi-paso con adaptacion dinamica ante interrupciones o redirecciones del usuario.
- Capacidad de personalizacion full-duplex mediante DuFlex: definicion de que observa el agente, cuando habla o actua en silencio, que herramientas usa y como se presentan los resultados (voz o interfaz).
- Integracion con asistentes de codigo (Codex, Claude Code) a traves de CPM-o Desktop para tareas en segundo plano durante la interaccion en vivo.
- Capacidades multilingues: no disponible (la informacion proporcionada no detalla los idiomas soportados).

## Casos de uso

- Atencion al cliente en tiempo real: el modelo puede escuchar al cliente y comenzar a ejecutar acciones (consultas a bases de datos, apertura de tickets) mientras la conversacion prosigue, gracias al modo full-duplex y al tool calling nativo, reduciendo el tiempo de espera percibido.
- Asistente de videollamadas y soporte tecnico visual: analiza el video en directo, identifica problemas y guia al usuario paso a paso hablando simultaneamente mientras consulta documentacion mediante herramientas.
- Agente de escritorio para programacion asistida: combinado con CPM-o Desktop, puede ejecutar tareas en segundo plano con Codex o Claude Code mientras el desarrollador mantiene una conversacion por voz para supervisar y redirigir el trabajo.
- Interaccion por voz en dispositivos locales: el modelo puede ejecutarse en un iPad M4 gracias a LES 2.0, habilitando asistentes full-duplex sin conexion para aplicaciones de accesibilidad o productividad.
- Traduccion e interpretacion simultanea en videoconferencias: la combinacion de comprension de audio, generacion de voz y procesamiento full-duplex permite transcribir y responder oralmente mientras el interlocutor continua hablando.
- Automatizacion de tareas de vision por computador en produccion: la herencia de MiniCPM-V 4.7 permite tareas de inspeccion visual con razonamiento, donde el agente describe hallazgos y puede invocar herramientas para registrar resultados.
- Agente de atencion multimodal en el hogar o industria: interpretacion de video y audio de sensores en tiempo real, con capacidad de actuar y notificar mientras observa el entorno.

## Benchmarks y rendimiento

| Benchmark | MiniCPM-o 5.5 | Doubao-Seed-Realtime-1.0 | GPT-Live-1 | Gemini 4 Live |
|---|---|---|---|---|
| Omni-StreamingEval | 76,6 | no disponible | no disponible | no disponible |
| FDB v1.5 | 86,4 | no disponible | 80,1 | no disponible |
| FDB v3 | 60,0 | 61,5 | no disponible | 59,0 |

La model card indica que MiniCPM-o 5.5 alcanza el estado del arte entre modelos omnicanales por debajo de 100B parametros. Otros resultados de benchmarks multimodal (vision-lenguaje, lenguaje, comprension omnicanal y audio) se presentan en la model card original en forma de tablas e imagenes no transcritas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio cuantizado ocupa 24,1 GB, lo que sirve de referencia del tamano en disco. La model card del modelo base menciona una reduccion de memoria en dispositivo de 42,4 a 7,58 GiB con LES 2.0.
- GPU recomendadas: no disponible. La model card menciona soporte day-0 para Huawei Ascend, Intel, MetaX y Houmo AI, ademas de vLLM, vLLM-Omni, SGLang-Omni, llama.cpp y llama.cpp-omni.
- Dispositivos consumer: ejecucion local mencionada en iPad M4 (Apple Silicon). No se detalla compatibilidad con tarjetas graficas consumer como RTX 4090.
- Opciones de despliegue: vLLM, vLLM-Omni, SGLang-Omni, llama.cpp y llama.cpp-omni; libreria transformers con custom_code para la version cuantizada AWQ.
- Latencia y throughput: no disponible. La model card reporta latencia P95 por decision de fotograma de 0,88 s en iPad M4 (frente a 2,28 s antes de LES 2.0).

## Comparativa con modelos similares

| Modelo | Parametros | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM-o 5.5 (AWQ) | 35B-A3B (3B activos) | Si (OmniAgent-Flow) | Apache 2.0 | Hugging Face |
| Doubao-Seed-Realtime-1.0 | no disponible | Si | Propietaria | API |
| GPT-Live-1 | no disponible | Si | Propietaria | API |
| Gemini 4 Live | no disponible | Si | Propietaria | API |

Los modelos comparables citados en la model card son de codigo cerrado y acceso via API. En benchmarks full-duplex, MiniCPM-o 5.5 supera a GPT-Live-1 en FDB v1.5 (86,4 frente a 80,1) y a Gemini 4 Live en FDB v3 (60,0 frente a 59,0), y queda por debajo de Doubao-Seed-Realtime-1.0 en FDB v3 (60,0 frente a 61,5). No se dispone de comparativas directas con otros modelos open source de la misma categoria.

## Limitaciones y advertencias

- Riesgo de alucinacion en tareas de razonamiento visual y audio: no hay datos publicados sobre tasas de alucinacion.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no se detalla la longitud de contexto soportada ni la lista de idiomas, por lo que se desconoce el comportamiento fuera de los idiomas de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, pero no se detallan excepciones del modelo base; conviene revisar la model card original por si existen restricciones adicionales.
- Caveats de produccion: la cuantizacion AWQ W4A16 puede degradar la precision respecto al modelo base BF16, especialmente en tareas de vision, audio y razonamiento; se recomienda validar en los casos de uso concretos. El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una version muy reciente sin validacion comunitaria extensa.
- Requiere transformers con custom_code habilitado, lo que puede complicar entornos de despliegue estandarizados.
- No se dispone de informacion sobre el dataset de entrenamiento, lo que limita la evaluacion de riesgos de sesgo y alineacion.

## Enlaces

- Hugging Face (version AWQ): https://huggingface.co/openbmb/MiniCPM-o-5_5-AWQ
- Hugging Face (modelo base BF16): https://huggingface.co/openbmb/MiniCPM-o-5_5
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM-o
- Documentacion DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Blog oficial: https://openbmb-dev.modelbest.co/en/model/minicpm-o-5-5
- Playground (global): https://platform.modelbest.ai/playground/duplex
- Playground (CN): https://platform.modelbest.cn/playground/duplex
- Guia de API (global): https://platform.modelbest.ai/console/docs/api/o5_5
- Guia de API (CN): https://platform.modelbest.cn/console/docs/api/o5_5
- Paper referenciado: arxiv:2604.27393
- Paper referenciado: arxiv:2408.01800
