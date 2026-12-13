# sensenova/SenseNova-Realita-V1.0

## Resumen

SenseNova-Realita V1.0 es un modelo generativo de vídeo y audio en tiempo real desarrollado por SenseNova (SenseTime), diseñado para crear avatares animados parlantes a partir de una única imagen de referencia. El modelo combina generación de voz y movimiento de forma conjunta, permitiendo guiar la interpretación mediante texto o audio grabado, y está construido como un fine-tune sobre MiniMax-H3, un modelo base de generación de vídeo.

La propuesta diferencial es la inferencia en streaming: el modelo genera audio y vídeo fragmento a fragmento (chunk a chunk), donde cada fragmento se apoya en el flujo generado hasta el momento y sigue el prompt de movimiento activo. Con cuatro pasos de denoising por fragmento y 24 fps, los prompts de movimiento pueden cambiar cada 17 frames, y la mayoría de las acciones comienzan a responder en un solo fragmento (0,71 s entre prompts según la demo del autor).

Es relevante ahora porque aborda dos problemas prácticos de los avatares generativos: la latencia (streaming con respuesta casi inmediata a cambios de instrucción) y la consistencia a largo plazo (el autor muestra una misma identidad mantenida durante 24 horas de generación continua). El repositorio ocupa 144 GB e incluye el transformer específico de Realita junto con los componentes compartidos de MiniMax-H3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión sobre transformer (fine-tune de MiniMax-H3), generación conjunta de audio y vídeo por fragmentos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (generación en streaming por fragmentos; cambio de prompt de movimiento cada 17 frames a 24 fps) |
| Tipos de cuantizacion | FP8 (recomendado por el autor), GGUF (ambos publicados en repositorios de lightx2v) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | no disponible (el código de inferencia se publica bajo Apache-2.0; la licencia de los pesos no se especifica) |
| Formato de pesos | safetensors (librería diffusers); variantes FP8 y GGUF |

## Arquitectura y entrenamiento

Realita se construye sobre MiniMax-H3 y añade un transformer específico (`transformer_realita/`) que se combina con los componentes compartidos del modelo base. La generación es autorregresiva por fragmentos: cada chunk de audio-vídeo se denoisa en cuatro pasos condicionado por la imagen de referencia, un prompt global de personaje y escena, y prompts de movimiento para segmentos individuales. Este esquema de pocos pasos por fragmento es lo que habilita la inferencia en streaming.

El modelo soporta tres modos de generación según la entrada de audio: Ref2VA (sin audio, voz y vídeo generados desde texto), RefA2V (audio de conducción que fija palabras y sincronización) y RefA2VA (audio de referencia que aporta las características vocales mientras el texto define las nuevas líneas). No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generación conjunta de voz y movimiento de un personaje a partir de una imagen de referencia.
- Tres modos de control de audio: generación de voz desde texto, animación guiada por audio de conducción y clonación de voz desde audio de referencia.
- Cambio dinámico de instrucciones de movimiento durante la generación (prompts por segmento).
- Consistencia de identidad a largo plazo (demostrada hasta 24 horas de generación continua).
- Generación en streaming con baja latencia de respuesta a cambios de prompt.
- Soporte de texto en inglés y chino.
- Salida de vídeo a 24 fps con audio sincronizado.

## Casos de uso

- Presentadores virtuales de larga duración: el modelo mantiene la identidad del personaje durante horas, lo que permite generar programas o retransmisiones continuas con un único avatar.
- Atención al cliente con avatar: un agente visual puede responder en tiempo real guiado por texto, con cambios de instrucción cada pocos frames para adaptar gestos y expresiones.
- Doblaje y localización: con el modo RefA2V, una grabación de voz existente conduce la animación del personaje, útil para doblar contenido a inglés o chino manteniendo la sincronización labial.
- Clonación de voz para formación corporativa: el modo RefA2VA permite generar nuevas líneas de texto con las características vocales de un locutor de referencia.
- Creación de contenido para redes sociales: a partir de una sola imagen se generan vídeos parlantes con voz sintetizada, reduciendo el coste de producción frente a captura real.
- Prototipado de personajes interactivos: desarrolladores pueden integrar el modelo en pipelines de difusión (librería diffusers) para experimentar con avatares controlados por texto en entornos de investigación.
- Demostraciones en vivo: la respuesta en menos de un segundo a cambios de prompt lo hace adecuado para aplicaciones interactivas donde el usuario modifica instrucciones sobre la marcha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de comportamiento en demo: 0,71 s entre prompts, 31 instrucciones seguidas en 22,2 segundos, cambio de prompt de movimiento cada 17 frames a 24 fps y consistencia de identidad durante 24 horas.

## Requisitos de hardware

- Configuración por defecto del autor: cuatro GPUs NVIDIA Hopper en un solo nodo.
- Entorno nativo: Linux, Python 3.11.13, CUDA 12.6, PyTorch 2.13.0 y FlashAttention-3.
- VRAM estimada para inferencia: no disponible. El repositorio de pesos ocupa 144 GB, por lo que la inferencia en precisión completa no cabe en GPUs de consumo.
- Variantes FP8 (recomendadas) y GGUF disponibles para reducir requisitos, aunque no se especifican cifras de VRAM por cuantización.
- No se indica compatibilidad con GPUs de consumo (RTX 4090, etc.); el despliegue documentado exige hardware de centro de datos.
- Opciones de despliegue: runtime nativo del repositorio (`torchrun` con `sensenova_realita.infer`), librería diffusers y LightX2V.
- Latencia y throughput: no disponibles de forma agregada; el autor reporta 0,71 s de latencia entre prompts en su demo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio modelo se basa en MiniMax-H3, que actúa como modelo base de generación de vídeo, pero no se aportan datos de rendimiento que permitan una comparación cuantitativa con alternativas de la misma categoría (avatares parlantes en tiempo real).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Realita V1.0 | no disponible | streaming por fragmentos | sin benchmarks publicados | no disponible (código Apache-2.0) | Hugging Face, FP8 y GGUF |
| MiniMax-H3 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de avatares en tiempo real | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay evidencia de otros idiomas.
- No se han publicado benchmarks objetivos, por lo que la calidad de generación no puede evaluarse de forma cuantitativa frente a alternativas.
- La licencia de los pesos no está especificada; el código de inferencia es Apache-2.0, pero el uso comercial de los pesos requiere verificar los términos del modelo base MiniMax-H3 y del repositorio.
- El checkpoint base de MiniMax-H3 por sí solo no permite ejecutar Realita; es necesario el transformer específico incluido en el repositorio.
- Requiere hardware de centro de datos (cuatro GPUs Hopper por defecto); no se documenta despliegue en GPUs de consumo.
- Riesgo de artefactos en generaciones largas y de deriva de identidad más allá de los 24 horas demostradas; el autor enlaza una página de casos de fallo sobre el cambio de prompts.
- Riesgo de alucinación visual y de sincronización labial imperfecta en audio de conducción, aunque no se cuantifica.
- El tamaño del repositorio (144 GB) complica su descarga y almacenamiento en entornos locales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sensenova/SenseNova-Realita-V1.0
- Página del producto: https://www.sensenova.ai/realita
- Repositorio de código: https://github.com/OpenSenseNova/SenseNova-Realita
- Colección de modelos: https://huggingface.co/collections/sensenova/sensenova-realita
- Pesos FP8: https://huggingface.co/lightx2v/SenseNova-Realita-V1.0-FP8
- Pesos GGUF: https://huggingface.co/lightx2v/SenseNova-Realita-V1.0-GGUF
- Repositorio LightX2V: https://github.com/ModelTC/LightX2V
- Producto NIA: https://nia.sensetime.com/
- Documentación de cambio de prompts: https://github.com/OpenSenseNova/SenseNova-Realita/blob/main/docs/prompt_switching.md
- Licencia del código: https://github.com/OpenSenseNova/SenseNova-Realita/blob/main/LICENSE
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
