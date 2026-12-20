# QuantFunc/LTX-2.5-QuantFunc-4bit

## Resumen
LTX-2.5-QuantFunc-4bit es una cuantizacion INT4 del modelo Lightricks LTX-2.5 (variante destilada de 22B parametros) realizada por QuantFunc. Se trata de un modelo de generacion conjunta de video y audio sincronizado que soporta text-to-video, image-to-video y audio-to-video. La cuantizacion reduce el checkpoint original en BF16 de 42 GB a 15,79 GB (~14,71 GiB), aproximadamente un tercio del tamano, manteniendo, segun el autor, calidad cercana a BF16 en textura fina, iluminacion, movimiento temporal y audio estereo sincronizado a 48 kHz.

La relevancia practica reside en que permite ejecutar un modelo de 22B parametros en GPU de consumo, incluidas tarjetas con 8 GB de VRAM como la RTX 5060 Ti mediante offloading dinamico, y cubre arquitecturas NVIDIA SM75, SM86, SM89 y SM120 (series RTX 20, 30, 40 y 50, ademas de T4, A10, A40, L4, L40, RTX 6000 Ada y RTX PRO 6000 Blackwell). No es un checkpoint compatible con Diffusers ni ComfyUI estandar: requiere el ecosistema QuantFunc (ComfyUI-QuantFunc o el SDK de Python).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para video y audio; pipeline LTX2VideoPipeline en Diffusers) |
| Parametros totales | 22B (variante destilada de Lightricks LTX-2.5) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (4-bit, r128) |
| Idiomas soportados | no disponible |
| Licencia | ltx-2-community-license-agreement (other) |
| Formato de pesos | QuantFunc safetensors propietario (`ltx-2.5-22b-distilled-quantfunc-int4-r128.safetensors`) |

## Arquitectura y entrenamiento
No se dispone de informacion detallada sobre la arquitectura interna del modelo base LTX-2.5 en la documentacion proporcionada. Se conoce que es un modelo de difusion para generacion conjunta de video y audio, con un pipeline de dos etapas: una primera etapa con un schedule sigma fijo de 8 pasos y una segunda etapa de refinamiento con upscaling de 3 pasos. El modelo es de tipo "guidance-distilled", por lo que se muestrea con CFG=1.0 y STG deshabilitado; usar schedules genericos degrada la salida.

La cuantizacion INT4 ha sido realizada por QuantFunc con su propio formato de pesos y motor de inferencia. No se detalla el metodo de cuantizacion (calibracion, granularidad, etc.) ni los datos de entrenamiento originales del modelo base.

## Capacidades
- Generacion de video a partir de texto (text-to-video)
- Generacion de video a partir de imagen (image-to-video)
- Generacion de video a partir de audio (audio-to-video)
- Generacion conjunta de video y audio sincronizado estereo a 48 kHz
- Pipeline de dos etapas con refinamiento por upscaling latente
- Resolucion de ejemplo: 896 x 1152, 121 fotogramas, 24 FPS (~5 segundos)
- Soporte en ComfyUI mediante el nodo QuantFunc LTX loader
- Soporte en Python mediante Quantfunc-Python-SDK
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues (no aplica a un modelo generativo de video)

## Casos de uso
- Generacion de clips publicitarios con audio: el modelo produce video y audio estereo sincronizado en una sola pasada, lo que permite generar anuncios cortos con locucion y efectos sin postprocesado de audio independiente.
- Prototipado rapido de storyboards: con image-to-video se pueden animar keyframes fijos y obtener clips de ~5 segundos a 24 FPS para validar escenas antes de produccion.
- Doblaje y sincronizacion con audio existente: la modalidad audio-to-video permite generar video que acompanie una pista de audio dada, util para visualizaciones musicales o contenido con narracion.
- Creacion de contenido para redes sociales: la resolucion 896 x 1152 en formato vertical y la duracion de ~5 segundos encajan con formatos de video corto.
- Iteracion en local en GPU de consumo: al ocupar 15,79 GB en INT4 y soportar offloading dinamico, permite experimentar con un modelo de 22B en tarjetas de 8 GB o 16 GB sin depender de la nube.
- Integracion en flujos de ComfyUI: el modelo se carga sustituyendo unicamente el loader, manteniendo prompts, imagenes de entrada, text encoder, VAEs y el resto del workflow LTX-2.5 sin cambios.
- Generacion de material visual para videojuegos y animacion: la coherencia temporal y el detalle de textura descritos por el autor lo hacen apto para fondos animados y cinemáticas cortas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor afirma calidad "BF16-level" y muestra clips de ejemplo (Arctic Aurora, Cathedral Cello, Volcanic Lava, Abyssal Jellyfish) a 896 x 1152, 121 fotogramas, 24 FPS y audio estereo a 48 kHz, pero no se proporcionan metricas cuantitativas (FVD, CLIP score, MOS, etc.).

## Requisitos de hardware
- VRAM estimada: el checkpoint INT4 ocupa 15,79 GB (~14,71 GiB) en disco; el autor indica que los pesos en 4-bit reducen el uso de memoria y ancho de banda aproximadamente 3x frente a BF16. El consumo real de VRAM depende de resolucion, numero de fotogramas y del resto del workflow.
- GPU recomendadas: NVIDIA SM75, SM86, SM89 y SM120, es decir, RTX 20, 30, 40 y 50 series, ademas de T4, A10, A40, L4, L40, RTX 6000 Ada y RTX PRO 6000 Blackwell.
- GPU de consumo: si, el autor menciona tarjetas de 8 GB VRAM como la RTX 5060 Ti con offloading dinamico de VRAM activado.
- Opciones de despliegue: ComfyUI-QuantFunc (>= 0.0.08) o Quantfunc-Python-SDK (QuantFunc PC Engine >= 0.0.18). No es un checkpoint drop-in para Diffusers ni ComfyUI estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| LTX-2.5-QuantFunc-4bit | 22B | INT4 (QuantFunc safetensors) | 15,79 GB | ltx-2-community-license-agreement | Requiere ecosistema QuantFunc |
| Lightricks LTX-2.5 (BF16) | 22B | BF16 | 42 GB | ltx-2-community-license-agreement | Modelo base; mayor huella de memoria |
| Otros modelos de video-audio | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias
- No es compatible con Diffusers ni ComfyUI estandar: aunque el repo declara `library_name: diffusers`, el autor aclara que es solo para el conteo de descargas de Hugging Face; la carga requiere ComfyUI-QuantFunc o el SDK de QuantFunc.
- Schedule de muestreo obligatorio: el checkpoint destilado exige el schedule sigma nativo (8 pasos en etapa 1, 3 pasos en etapa 2), CFG=1.0 y STG deshabilitado; schedules genericos degradan la salida.
- Licencia restrictiva: la ltx-2-community-license-agreement puede imponer condiciones al uso comercial; debe revisarse antes de produccion.
- Calidad de la cuantizacion: la afirmacion de calidad "BF16-level" proviene del autor y no esta respaldada por benchmarks publicados en la informacion disponible.
- Riesgo de artefactos propios de la cuantizacion INT4 en texturas finas y movimiento temporal, no cuantificado.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni comportamiento de alucinacion en la informacion proporcionada.
- Idiomas: no disponible.
- Dependencia del ecosistema QuantFunc: el formato de pesos es propietario y requiere versiones minimas concretas de las herramientas.

## Enlaces
- Hugging Face: https://huggingface.co/QuantFunc/LTX-2.5-QuantFunc-4bit
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Repositorio ComfyUI-QuantFunc: https://github.com/QuantFunc/ComfyUI-QuantFunc
- SDK de Python: https://github.com/QuantFunc/Quantfunc-Python-SDK
- Web de QuantFunc: https://www.quantfunc.com/
- Perfil de QuantFunc en Hugging Face: https://huggingface.co/QuantFunc
- ModelScope: https://www.modelscope.cn/profile/QuantFunc
- Civitai: https://civitai.com/user/quantfunc
- Discord: https://discord.gg/jCp9TpFWcn
- Licencia LTX-2: https://github.com/Lightricks/LTX-2/blob/main/LICENSE
