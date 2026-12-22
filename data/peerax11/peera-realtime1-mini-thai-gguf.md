# peerax11/peera-realtime1-mini-thai-gguf

## Resumen

Peera Realtime1-Mini Thai GGUF es una cuantizacion en formato GGUF del modelo multimodal `fishaudio/realtime1-mini-thinker`, publicada por el usuario peerax11. El modelo original tiene 33.759.621.760 parametros y un tamano de repositorio de 67,4 GB; esta version lo reduce a 11,85 GiB (un 82,4 % menos), con el objetivo de ejecutarlo en GPU de consumo de 12 a 16 GB mediante llama.cpp.

Se trata de un modelo de comprension de audio y texto (pipeline `audio-text-to-text`) orientado a conversacion en tiempo real, con soporte de tailandes e ingles. Incorpora un proyector de audio (`mmproj`) que permite procesar audio crudo directamente, lo que le da capacidad de transcripcion, analisis de emociones, separacion de hablantes y respuesta conversacional de baja latencia.

Su relevancia actual radica en que demuestra que un modelo multimodal de 33.700 millones de parametros puede ejecutarse en hardware domestico con cuantizacion agresiva, manteniendo velocidades de generacion de 112 a 125 tokens por segundo en una GPU NVIDIA de 16 GB. La licencia es la Fish Audio Community License 1.1, que debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 33.759.621.760 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizacion de 11,19 GiB para el modelo principal); nivel de cuantizacion exacto no disponible |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | fish-audio-community-license-1.1 |
| Formato de pesos | GGUF (modelo principal y proyector `mmproj` en GGUF) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `fishaudio/realtime1-mini-thinker`. Se trata de un modelo multimodal de tipo audio-texto a texto, con un codificador de audio separado que se distribuye como archivo `mmproj` (`mmproj-peera_realtime1_mini_thai_12gb.gguf`, 671 MB). El modelo principal cuantizado ocupa 11,19 GiB y el total del paquete son 11,85 GiB, frente a los 67,4 GiB del modelo original.

No se han publicado en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona un modo de razonamiento alternativo ("think", con etiquetas think) que puede activarse o desactivarse en caliente sin reiniciar el motor de inferencia, lo que sugiere un entrenamiento orientado a razonamiento por pasos. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

## Capacidades

- Comprension de audio nativa: procesa audio crudo a traves del proyector `mmproj` sin transcripcion intermedia.
- Transcripcion de voz en tailandes e ingles, incluido audio mixto con terminos tecnicos y cifras.
- Separacion de hablantes en conversaciones de dos o mas personas.
- Deteccion de emociones, tono y elementos paralinguisticos como risas.
- Resumen de contenido de archivos de audio (`.mp3`, `.wav`, `.m4a`, `.flac`, `.ogg`, `.mp4`).
- Traduccion tailandes-ingles bidireccional.
- Conversacion multi-turno en tiempo real con latencias de respuesta de 0,6 a 1,3 segundos.
- Modo de razonamiento ("think", con etiquetas think) conmutables en caliente entre respuesta rapida y razonamiento profundo.
- Soporte de MCP con 9 herramientas en la aplicacion de estudio que lo acompana.
- Generacion de texto y razonamiento en tailandes e ingles.

## Casos de uso

- Atencion al cliente automatizada en tailandes: el modelo puede gestionar conversaciones de voz multi-turno con baja latencia (0,6 a 1,3 s), lo que permite respuestas naturales en tiempo real sin transcripcion intermedia. El soporte de dos idiomas cubre clientes locales y extranjeros.
- Analisis de llamadas y reuniones: procesa grabaciones de audio para generar resumenes, transcripciones detalladas y analisis de emociones. La separacion de hablantes permite atribuir intervenciones en conversaciones de dos personas.
- Subtitulado y traduccion de contenido audiovisual: transcribe audio en tailandes o ingles y traduce al otro idioma, util para creadores de contenido que publican en ambos mercados.
- Asistentes de voz locales sin conexion: al ejecutarse con llama.cpp en una GPU de 16 GB, permite desplegar un asistente de voz completamente local sin enviar audio a servicios en la nube, relevante para entornos con requisitos de privacidad.
- Analisis de contenido en centros de contacto: la deteccion de emociones y tono permite clasificar llamadas por satisfaccion del cliente o detectar situaciones de riesgo en tiempo real.
- Prototipado de aplicaciones de voz en investigacion: la disponibilidad de pesos GGUF y un servidor web de estudio con MCP facilita experimentar con tecnicas de comprension de audio sin infraestructura de gran escala.
- Accesibilidad: transcripcion y resumen de audio en tiempo real para personas con dificultades auditivas, con soporte para dos idiomas y deteccion de emociones.

## Benchmarks y rendimiento

La model card incluye pruebas verificadas en llama.cpp con CUDA sobre una GPU NVIDIA de 16 GB en modo de respuesta rapida:

| Prueba | Velocidad / tiempo de respuesta | Resultado |
|---|---|---|
| Resumen de clip en tailandes de 17 s (`.mp3`) en Audio Lab | 120,2-125,7 tok/s (1,27 s) | Resumen y puntos clave correctos |
| Audio mixto tailandes-ingles con cifras (`AI · Studio · 44.1 kHz`) | 125,1 tok/s (0,60 s) | Captura de nombres tecnicos, frecuencia y caracteristicas |
| Conversacion de dos personas (hombre-mujer) con emociones y risas | 123,0 tok/s (1,32 s) | Separacion correcta de hablantes, deteccion de emocion y risa |
| Chat de razonamiento en tailandes (modo rapido y modo profundo) | 112-123 tok/s (0,96-1,78 s) | Tailandes natural y razonamiento paso a paso |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 13,2 GB en configuracion completa en GPU (`-ngl 99`), incluyendo el modelo principal de 11,19 GiB y el proyector de 671 MB.
- GPU recomendadas: NVIDIA RTX serie 20/30/40/50 con 16 GB o 24 GB o mas para velocidad completa (120-125 tok/s).
- GPU de 12 GB: funciona con descarga parcial a RAM (`-ngl 32`), con 32 GB de RAM del sistema recomendados (minimo 16 GB).
- GPU de 8 GB, AMD o Intel: funciona con `-ngl 20` o backend Vulkan, con 16-32 GB de RAM del sistema.
- Modo solo CPU: funciona con `-ngl 0` y minimo 16 GB de RAM (32 GB recomendados), pero notablemente mas lento que en GPU.
- Si cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores; en 8 GB con descarga parcial.
- Opciones de despliegue: llama.cpp (version b13361 o superior, con backend CUDA o Vulkan), y la aplicacion web Peera Realtime1-Mini Studio (React + Node.js 18+, con 9 herramientas MCP).
- Latencia y throughput estimados: 112-125 tok/s en GPU de 16 GB; latencias de primera respuesta de 0,60 a 1,78 segundos segun tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Peera Realtime1-Mini Thai GGUF (este) | 33.759.621.760 | no disponible | th, en | fish-audio-community-license-1.1 | GGUF |
| fishaudio/realtime1-mini-thinker (base) | 33.759.621.760 | no disponible | no disponible | fish-audio-community-license-1.1 | no disponible |
| peerax11/peera-drama3-thai-gguf | no disponible | no disponible | th | no disponible | GGUF |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La licencia Fish Audio Community License 1.1 es "other", no una licencia permisiva estandar; es obligatorio revisar sus terminos antes de cualquier uso comercial o redistribucion.
- El modelo solo soporta tailandes e ingles; no hay soporte documentado para castellano ni otros idiomas.
- No se documenta la longitud de contexto, lo que impide planificar tareas que requieran ventanas largas.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni evaluaciones de robustez en dominios especificos.
- El modelo base no documenta detalles de entrenamiento (tokens, dataset, RLHF), lo que limita la evaluacion de su origen y comportamiento.
- La ejecucion en GPU de 12 GB requiere descarga parcial a RAM y 32 GB de RAM del sistema recomendados; el rendimiento cae respecto a la configuracion completa en GPU.
- En GPU de 16 GB con otro modelo como `peera-drama3-thai-gguf`, la model card recomienda alternar entre modelos para evitar conflictos de VRAM.
- El modo solo CPU es funcional pero mucho mas lento que la ejecucion en GPU.
- El modelo cuantizado a 11,19 GiB puede presentar perdida de precision respecto al original de 67,4 GiB; no se documenta la cuantizacion exacta utilizada.

## Enlaces

- Hugging Face: https://huggingface.co/peerax11/peera-realtime1-mini-thai-gguf
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Modelo relacionado: https://huggingface.co/peerax11/peera-drama3-thai-gguf
- Aplicacion de estudio: https://huggingface.co/peerax11/peera-realtime1-mini-thai-gguf/resolve/main/Peera-Realtime1-Mini-Studio.zip?download=true
- llama.cpp: https://github.com/ggml-org/llama.cpp
