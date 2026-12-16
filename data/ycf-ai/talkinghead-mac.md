# YCF-AI/talkinghead-mac

## Resumen

talkinghead-mac es un espejo sin modificaciones de los pesos del modelo Ampixa talkinghead, publicado por el usuario YCF-AI en Hugging Face. No se trata de un modelo de lenguaje, sino de un pipeline de generación de vídeo de tipo talking-head: a partir de una fotografía frontal (o unos segundos de vídeo) y una grabación de voz, produce un vídeo con sincronización labial. El modelo original lo desarrolla Ampixa y deriva de los proyectos Ditto, LivePortrait y S2G-MDDiffusion.

La relevancia de este repositorio concreto es operativa: el wrapper talkinghead-mac, disponible en GitHub, fija exactamente la revisión `4b65dd2b5df7c69264302a086d09dd999f26a185` del modelo original y usa este espejo como respaldo si el repositorio upstream cambia o desaparece. El wrapper además corrige un problema de rendimiento en Apple Silicon: con la configuración por defecto de Core ML (unidades de cómputo `ALL`), la red de warp tarda 460 ms por fotograma en un M1 Ultra, frente a 24 ms con `CPU_AND_GPU`, con una diferencia máxima de salida de 0,00024.

El repositorio ocupa 0,6 GB y se distribuye con formatos Core ML y ONNX. La licencia es Apache-2.0, la misma que la del original. Los idiomas declarados en los metadatos son chino, inglés y nepalí, aunque el modelo es audio-driven y no procesa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline de talking-head derivado de Ditto, LivePortrait y S2G-MDDiffusion; incluye una red de warp) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo audio-driven) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en, ne (según metadatos; el modelo no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML y ONNX |
| Tamano del repositorio | 0,6 GB |
| Pipeline | image-to-video |
| Libreria | ampixa-talkinghead |
| Revision fijada | 4b65dd2b5df7c69264302a086d09dd999f26a185 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. La model card indica que deriva de Ditto, LivePortrait y S2G-MDDiffusion, y menciona explícitamente una red de warp que se ejecuta por fotograma. El pipeline es audio-driven: toma una imagen o vídeo de entrada y una pista de audio, y genera un vídeo de salida con movimiento facial y labial sincronizado con la voz.

Este repositorio es un espejo sin cambios de los pesos originales: no se ha entrenado, ajustado ni convertido nada. No se han publicado datos sobre el número de tokens, la composición del dataset de entrenamiento ni si hubo etapas de RLHF o DPO. El `MANIFEST.json` es idéntico byte a byte al del repositorio original (sha256 `69037b7b107f7a36934e28e9b7d13ed7ba39c22396434fca232d488bc8776c60`) y lista el sha256 de cada archivo de pesos.

## Capacidades

- Generación de vídeo talking-head a partir de una fotografía frontal o de unos segundos de vídeo.
- Sincronización labial (lip-sync) guiada por audio.
- Ejecución local en Mac con Apple Silicon, sin nube ni cuotas.
- Dos modos de calidad: rápido y calidad completa.
- Soporte de entrada de foto o vídeo corto (por ejemplo, 3 segundos).
- Formatos Core ML y ONNX para despliegue en Apple Silicon y otros entornos.
- No incluye visión, tool calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje.

## Casos de uso

- Generación de vídeos de formación interna: con una foto corporativa y un guion grabado se produce un vídeo de presentación sin equipo de grabación, ejecutando el modelo en un Mac local.
- Creación de contenido para redes sociales: un creador puede convertir una foto y una locución en un clip con sincronización labial, con el modo rápido para iterar y el modo de calidad completa para la versión final.
- Doblaje de vídeos cortos: sustituir la pista de audio de un clip de 3 segundos por una nueva locución y regenerar el movimiento labial con el modelo, manteniendo la identidad visual del hablante.
- Prototipado de avatares para aplicaciones: integrar el pipeline Core ML/ONNX en una app de escritorio para Mac y validar la experiencia de usuario antes de invertir en infraestructura en la nube.
- Automatización de tutoriales de producto: generar vídeos explicativos con un presentador virtual a partir de capturas y guiones de audio, sin depender de servicios externos.
- Investigación en sincronización labial: usar el modelo como línea base reproducible (revisión fijada por sha256) para comparar métricas de apertura de boca y evaluar mejoras en el pipeline.
- Demostraciones privadas y sin conexión: al ejecutarse íntegramente en local, es adecuado para entornos donde no se permite enviar audio o imágenes a servicios cloud.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre un Apple M1 Ultra (64 GB, macOS 15):

| Entrada | Audio | Tiempo de render | Memoria pico |
|---|---|---|---|
| Foto, modo rápido | 12,4 s | 21 s | 1,7 GB |
| Foto, modo rápido | 61,7 s | 73 s | 2,5 GB |
| Foto, calidad completa | 61,7 s | 239 s | 3,8 GB |
| Vídeo de 3 s, modo rápido | 12,4 s | 33 s | 2,6 GB |
| Configuración por defecto upstream, foto, modo rápido | 12,4 s | 162 s | 2,5 GB |

Rendimiento de la red de warp en el mismo chip: 460 ms por fotograma con Core ML `ALL` y 24 ms con `CPU_AND_GPU`, con una diferencia máxima de salida de 0,00024. El wrapper talkinghead-mac mide esta diferencia en cada máquina y solo cambia la configuración cuando la opción más rápida produce la misma salida.

La sincronización labial se comprobó a ojo y con una métrica de apertura de boca sobre una voz masculina en mandarín y una cara. No hay puntuación SyncNet para mandarín.

## Requisitos de hardware

- Memoria pico medida en inferencia: entre 1,7 GB y 3,8 GB según el modo y la duración del audio, en un Apple M1 Ultra.
- GPU recomendadas: Apple Silicon (M1 Ultra medido); no hay datos publicados para GPU NVIDIA, AMD ni para otros chips de la familia M.
- Cabe en equipos de consumo con Apple Silicon; no hay datos sobre GPUs de consumo de otras plataformas.
- Opciones de despliegue: Core ML (unidades de cómputo `ALL` o `CPU_AND_GPU`) y ONNX; el wrapper talkinghead-mac automatiza la instalación y la selección de configuración.
- Latencia y throughput: 21 s de render para 12,4 s de audio en modo rápido y 73 s para 61,7 s de audio en el mismo modo; el modo de calidad completa tarda 239 s para 61,7 s de audio. No se publican cifras de throughput por fotograma para otros chips.
- No se dispone de datos de VRAM para GPU dedicadas.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de talking-head en la información disponible. Los proyectos citados como base (Ditto, LivePortrait y S2G-MDDiffusion) no aparecen con especificaciones ni resultados comparativos en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| talkinghead-mac (espejo) | no disponible | no disponible | ver tabla de benchmarks | Apache-2.0 | Hugging Face (espejo) y GitHub wrapper |
| ampixa/talkinghead (original) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Ditto | no disponible | no disponible | no disponible | no disponible | citado como proyecto base |
| LivePortrait | no disponible | no disponible | no disponible | no disponible | citado como proyecto base |
| S2G-MDDiffusion | no disponible | no disponible | no disponible | no disponible | citado como proyecto base |

## Limitaciones y advertencias

- Requiere una foto frontal con la boca cerrada; los dientes visibles impiden que la boca se cierre correctamente.
- Solo genera movimiento de cara y cabeza: no hay manos ni gestos corporales.
- No debe usarse para suplantar a personas reales ni para hacer que alguien parezca decir cosas que no ha dicho.
- La sincronización labial solo se ha validado visualmente y con una métrica de apertura de boca sobre una voz masculina en mandarín y una cara; no hay puntuación SyncNet para mandarín. Se recomienda revisar el primer vídeo de cada nuevo hablante antes de publicarlo.
- Los idiomas declarados (zh, en, ne) son metadatos; el modelo es audio-driven y no procesa texto, por lo que la calidad con otras lenguas o acentos no está documentada.
- Es un espejo de terceros: la responsabilidad del modelo y de sus pesos recae en Ampixa y en los proyectos base. El wrapper verifica la integridad mediante sha256, pero conviene usar el repositorio original si no se necesita el wrapper.
- No hay datos sobre sesgos, tasas de alucinación ni comportamiento en producción más allá de las mediciones en un único chip.
- La licencia Apache-2.0 permite uso comercial, pero las restricciones éticas del autor sobre suplantación deben respetarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/YCF-AI/talkinghead-mac
- Modelo original: https://huggingface.co/ampixa/talkinghead
- Wrapper talkinghead-mac en GitHub: https://github.com/6667084/talkinghead-mac
- Benchmarks del wrapper: https://github.com/6667084/talkinghead-mac/blob/main/docs/benchmarks.md
- Benchmarks en chino: https://github.com/6667084/talkinghead-mac/blob/main/docs/benchmarks.zh-CN.md
