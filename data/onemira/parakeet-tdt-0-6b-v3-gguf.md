# onemira/parakeet-tdt-0.6b-v3-gguf

## Resumen

onemira/parakeet-tdt-0.6b-v3-gguf es un espejo byte a byte del artefacto GGUF Q8_0 oficial de NVIDIA correspondiente al modelo de reconocimiento automatico del habla (ASR) parakeet-tdt-0.6b-v3. El autor del repositorio es onemira, que lo mantiene como artefacto de inferencia local para su ecosistema de producto (OneMira Desktop, OneMira para iOS y el grabador C1). Los bytes del modelo no estan modificados respecto al original de NVIDIA; se trata, por tanto, de una redistribucion, no de un modelo nuevo.

El modelo subyacente es un sistema ASR de NVIDIA basado en la arquitectura Parakeet con decodificacion TDT (Token-and-Duration Transducer), con 637.329.158 parametros totales (aproximadamente 0,6 mil millones). Su proposito es la transcripcion de voz a texto multilingue en tiempo real, segun la model card orientada a 25 idiomas europeos, ejecutable en CPU y Apple Silicon mediante el runtime NeMo-Speech.cpp sin necesidad de subir audio a servicios en la nube.

La relevancia actual del repositorio radica en que ofrece un artefacto GGUF cuantizado a Q8_0 (713.975.456 bytes) listo para inferencia on-device y offline, con verificacion criptografica SHA-256 y una revision upstream fijada, lo que facilita la reproducibilidad en pipelines de privacidad estricta. No incluye el checkpoint de entrenamiento completo, solo el fichero GGUF seleccionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet con decodificacion TDT (Token-and-Duration Transducer), segun el modelo base de NVIDIA |
| Parametros totales | 637.329.158 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico artefacto incluido) |
| Idiomas soportados | 25 idiomas europeos (segun la model card); listado concreto no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (`parakeet-tdt-0.6b-v3.q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR de NVIDIA construido sobre la familia Parakeet, con decodificacion TDT (Token-and-Duration Transducer). Este esquema de decodificacion predice conjuntamente tokens y duraciones, lo que permite transcripcion en streaming con alineamiento temporal implicito. El repositorio no documenta detalles adicionales sobre la arquitectura interna (numero de capas, dimension del encoder, atencion, etc.), por lo que esos datos no estan disponibles en la informacion proporcionada.

Respecto al entrenamiento, la informacion disponible no incluye el numero de horas de audio, la composicion del dataset, ni si hubo etapas de ajuste fino supervisado o preferencias. La model card del espejo indica unicamente que se trata de un mirror del artefacto Q8 GGUF oficial de NVIDIA, con revision upstream `541d1f99c6b0c3cd0b11a95167540bb8edefd82b`, y que los bytes son identicos al original. La innovacion tecnica destacable no es del espejo sino del modelo subyacente: la combinacion de decodificacion TDT con un runtime C++ (NeMo-Speech.cpp) que permite ejecutar ASR cuantizado en CPU y Apple Silicon.

## Capacidades

- Reconocimiento automatico del habla (ASR) con salida de transcripcion de audio.
- Streaming ASR multilingue: la model card indica soporte para 25 idiomas europeos.
- Ejecucion on-device en CPU y Apple Silicon mediante NeMo-Speech.cpp, sin subida obligatoria de audio a la nube.
- Funcionamiento offline tras la descarga inicial del modelo.
- Separacion de hablantes (speaker ID): la model card del ecosistema OneMira menciona separacion automatica multi-hablante en 99 idiomas, aunque no queda claro si esta capacidad la aporta este modelo o el pipeline que lo rodea; tratarlo con cautela.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes; es un modelo exclusivamente de ASR.
- No se documenta un modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones en local: el modelo puede procesar audio de reuniones en streaming sobre CPU o Apple Silicon, manteniendo el audio en el dispositivo y evitando subidas a servicios de transcripcion en la nube.
- Dictado por voz en aplicaciones de escritorio: integrado mediante NeMo-Speech.cpp, permite dictado offline en macOS 12+ y Windows 10/11 sin limite de minutos recurrentes.
- Grabadoras de voz dedicadas: es el artefacto de ASR local del grabador OneMira C1, que graba de forma independiente y transcribe sin conexion, adecuado para entornos sin Wi-Fi.
- Notas de entrevistas y llamadas: combinado con separacion de hablantes en el pipeline, sirve para generar transcripciones atribuidas por interlocutor en entrevistas y llamadas.
- Subtitulado y actas en tiempo real: la decodificacion TDT orientada a streaming lo hace apto para generar subtitulos o actas conforme se produce el audio.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: al ser un GGUF Q8_0 de 714 MB ejecutable en CPU, permite transcribir lotes de audio en infraestructura modesta.
- Escenarios de privacidad estricta (salud, legal, administracion): al no requerir subida a la nube, encaja en flujos donde el audio no puede salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto Q8_0 ocupa 713.975.456 bytes (unos 0,71 GB) en disco; la memoria en ejecucion no esta documentada, aunque por tamano es compatible con equipos de gama consumer.
- GPU recomendadas: no documentadas. El runtime indicado (NeMo-Speech.cpp) esta orientado a CPU y Apple Silicon, no a GPU dedicada.
- Cabe en GPU consumer: si, por tamano del artefacto; no obstante, el runtime documentado es de CPU, por lo que el uso en GPU no esta confirmado.
- Opciones de despliegue: NeMo-Speech.cpp con GGUF Q8_0 es el runtime indicado en la model card. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| onemira/parakeet-tdt-0.6b-v3-gguf | 637.329.158 | no disponible | 25 idiomas europeos (segun model card) | cc-by-4.0 | GGUF Q8_0 |
| nvidia/parakeet-tdt-0.6b-v3 (base) | 637.329.158 | no disponible | 25 idiomas europeos (segun model card) | cc-by-4.0 | checkpoint original NeMo |
| Whisper (variantes de tamano pequeno/medio) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no puede completarse con datos verificados en la informacion proporcionada; los datos de Whisper u otros sistemas ASR no se han incluido para no inventar cifras.

## Limitaciones y advertencias

- Es un espejo, no un modelo original: la autoria y los terminos son de NVIDIA; el repositorio no implica respaldo de NVIDIA a OneMira.
- Solo contiene el fichero GGUF Q8_0, no el checkpoint de entrenamiento completo; no sirve para reentrenamiento ni ajuste fino.
- El runtime documentado es NeMo-Speech.cpp; la compatibilidad con otros motores de inferencia GGUF no esta confirmada.
- La lista concreta de los 25 idiomas europeos no esta disponible; el rendimiento por idioma no se documenta.
- Riesgo de alucinacion y errores de transcripcion en audio ruidoso, con acentos marcados o con solapamiento de hablantes; no se aportan tasas de error (WER) verificables.
- Sesgos conocidos: no documentados en la informacion disponible; en ASR son habituales los sesgos por variedad dialectal y dominio.
- La separacion de hablantes y el soporte de 99 idiomas mencionados en la model card pertenecen al ecosistema OneMira y no estan necesariamente garantizados por este artefacto concreto.
- Licencia cc-by-4.0: permite uso comercial con atribucion; deben respetarse los terminos upstream y el fichero NOTICE.
- Verificar la integridad del fichero mediante el SHA-256 indicado antes de desplegarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemira/parakeet-tdt-0.6b-v3-gguf
- Modelo base en Hugging Face: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Revision upstream fijada: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3/tree/541d1f99c6b0c3cd0b11a95167540bb8edefd82b
- Producto OneMira C1: https://onemira.com/products/c1
- Comparativas OneMira: https://onemira.com/compare
- Guia de grabadoras sin suscripcion: https://onemira.com/ai-voice-recorder-without-subscription
- Dataset TCO de grabadoras de voz: https://huggingface.co/datasets/onemira/ai-voice-recorder-without-subscription-2026
- OKF Wiki MCP Server: https://github.com/onemira-space/okf-wiki-mcp
- Registro MCP oficial: https://registry.modelcontextprotocol.io/v0.1/servers?search=okf-wiki-mcp
- Validador OKF Markdown: https://www.npmjs.com/package/okf-markdown
- MCP Server Card: https://onemira.com/.well-known/mcp/server-card.json
- Plantillas de actas de reunion: https://onemira.com/meeting-minutes-templates
