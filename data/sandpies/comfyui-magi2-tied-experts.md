# sandpies/ComfyUI-MAGI2-Tied-Experts

## Resumen

MAGI-2 Tied Experts es un paquete de cuantización y nodos personalizados para ComfyUI que permite ejecutar el modelo generativo de vídeo con audio MAGI-2 (desarrollado por sand-ai) en tarjetas gráficas de consumo RTX de las series 30, 40 y 50 en Windows nativo. El modelo original pesa 482 mil millones de parámetros, por lo que no cabe en ninguna GPU; este pack aplica un formato propio de "expertos ligados" (Tied Experts) que reduce el volumen leído por paso de 261 GB a 133 GB, manteniendo la calidad cercana al original.

El modelo es de tipo Mixture of Experts (MoE) con pipeline text-to-video y generación conjunta de audio y vídeo. Acepta como referencias hasta 50 imágenes, 10 vídeos y 10 sonidos, y soporta flujos de trabajo con borradores (drafts) para iterar rápido antes de renderizar la versión final. Es relevante porque demuestra que modelos de casi 500 mil millones de parámetros pueden ejecutarse en un PC doméstico con una RTX de 12 GB o más, siempre que se disponga de 64 GB de RAM y un SSD NVMe rápido.

La licencia es la MAGI Model Community License, restringida a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) generativa de vídeo y audio |
| Parametros totales | 482 mil millones (482B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Tied Experts Small (2,3 bits/peso), Tied Experts Big (3,1 bits/peso), NVFP4 (4,5 bits/peso) |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License (no comercial) |
| Formato de pesos | Formato propio Tied Experts y NVFP4; requiere FP8 base pack |
| Tamano del repo | 314,6 GB |
| Tamano de instalacion | Small: 218 GB; Big: 268 GB; NVFP4: 385 GB |
| Pipeline | text-to-video (con audio) |

## Arquitectura y entrenamiento

MAGI-2 es un modelo Mixture of Experts de 482 mil millones de parámetros orientado a la generación conjunta de vídeo y audio a partir de texto y referencias multimodales. La arquitectura divide el modelo en una parte base (empaquetada en FP8) y una colección de expertos por capa (denominados `experts_L02` a `experts_L37`), que se leen desde el SSD en cada paso de denoising. El encoder de texto empleado es Qwen3.5-27B, y se utilizan tres VAE: uno principal, un `turbo_vae` y un `ear_vae` para audio.

El pack Tied Experts no modifica el entrenamiento original de MAGI-2: es una recuantización del modelo base en NVFP4 hacia un formato empaquetado propio que reduce el tamaño leído por paso. No se dispone de información detallada sobre la composición del dataset de entrenamiento, número de tokens, ni sobre si se aplicó RLHF o DPO en el modelo original sand-ai/MAGI-2. El pack soporta además un LoRA turbo opcional (no incluido) para reducir el número de pasos de inferencia de 16 a 6.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con audio sincronizado.
- Generación de audio integrada en el mismo proceso de difusión.
- Condicionamiento por referencias multimodal: hasta 50 imágenes, 10 vídeos y 10 sonidos.
- Flujo de borradores (drafts): generar varias versiones pequeñas con audio y renderizar a alta resolución solo la elegida.
- Muestreo en dos etapas (two-stage): pasos pequeños a baja resolución seguidos de upscale y pasos finales a 720p.
- Soporte de LoRA externo (con "magi" en el nombre del fichero).
- Reutilización de condiciones codificadas (caché de prompts) para acelerar iteraciones.
- Integración nativa con ComfyUI en Windows mediante nodos personalizados (Loader, Omni Prompt + References, Encode Prompt/Ref, Load Cached Cond, LoRA, Two-Stage Sampler, Drafts, Finish Draft, Sampler).
- No hay soporte documentado de tool calling, agentes ni razonamiento multi-paso: el modelo es puramente generativo audiovisual.

## Casos de uso

- Prototipado rápido de escenas con audio: generar borradores de 5 segundos a 896x512 con 6 pasos turbo LoRA (1 min 55 s) para validar idea, composición y sonido antes de renderizar a 720p.
- Producción de clips musicales o cortos: usando referencias de hasta 10 vídeos y 10 sonidos, el modelo puede mantener coherencia de estilo y sincronía audio-vídeo en una misma generación.
- Creación de contenido para redes sociales: renderizar a 1280x720 y 25 fps en una RTX 5090 con 4 min 51 s por plano (6 pasos turbo), suficiente para producir varios planos por sesión.
- Storyboarding audiovisual: alimentar hasta 50 imágenes de referencia (personajes, localizaciones, paletas) para generar planos coherentes con el guion visual.
- Publicidad y motion graphics: usar el flujo de dos etapas (`magi2_two_stage_720p.json`: 8 pasos pequeños, upscale, 4 pasos a 720p) para equilibrar calidad y tiempo en entregas con plazo ajustado.
- Investigación en generación audiovisual: el formato Tied Experts permite estudiar el efecto de la cuantización (2,3 vs 3,1 vs 4,5 bits/peso) sobre la calidad de generación con el mismo prompt y semilla.
- Evaluación de modelos MoE de gran escala en hardware de consumo: útil para laboratorios que quieran comparar el rendimiento de un MoE de 482B en una RTX 5090 frente a alternativas densas más pequeñas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son métricas de velocidad medidas por el autor:

| Configuracion | 896x512, 12.5 fps | 1280x720, 12.5 fps | 1280x720, 25 fps |
|---|---|---|---|
| Small (133 GB leidos/paso) | 13,4 s/paso | 18,2 s/paso | 34,5 s/paso |
| NVFP4 anterior (261 GB leidos/paso) | 26,4 s/paso | no medido | 39,5 s/paso |
| NVFP4 actual | no disponible | no disponible | 33,8 s/paso |

Tiempos totales de una película completa con Small (sin carga ni decodificación):

| Resolucion | 16 pasos | 6 pasos (turbo LoRA) |
|---|---|---|
| 896x512, 12.5 fps | 4 min 7 s | 1 min 55 s |
| 1280x720, 25 fps | no medido | 4 min 51 s |

Medido en un PC con RTX 5090 a 450 W y un SSD Gen5 rápido.

## Requisitos de hardware

- VRAM mínima: 12 GB (hasta 1280x720 a 12,5 fps, muy justo); 16 GB (hasta 1280x720 a 25 fps, justo); 24 GB o más (hasta 1280x720 a 25 fps con holgura).
- RAM del sistema: 64 GB obligatorios.
- Almacenamiento: SSD NVMe rápido con aproximadamente 218 GB libres (Small), 268 GB (Big) o 385 GB (NVFP4). El NVFP4 admite repartir entre dos SSD físicos (270 GB + 120 GB).
- GPU compatibles: RTX 50 (Small, Big y NVFP4, probado con películas completas en RTX 5090); RTX 40 (Small y Big, probado en pasos individuales en NVIDIA L4); RTX 30 (Small y Big, probado en pasos individuales en NVIDIA A40).
- Sistema operativo: Windows 11 con ComfyUI reciente (probado con Python 3.12, PyTorch 2.13, CUDA 13.2); también se documenta instalación manual en Linux mediante `git clone` y `download_models.py`.
- Despliegue: exclusivamente mediante ComfyUI con los nodos del pack; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de difusión de vídeo).
- Latencia y throughput: según las tablas anteriores (13,4 s/paso a 896x512 en Small con RTX 5090; 34,5 s/paso a 720p 25 fps).

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2 Tied Experts (Small) | 482B (2,3 bits/peso) | MoE texto-vídeo+audio | hasta 1280x720, 25 fps | MAGI Community (no comercial) | Hugging Face, ComfyUI |
| MAGI-2 Tied Experts (Big) | 482B (3,1 bits/peso) | MoE texto-vídeo+audio | hasta 1280x720, 25 fps | MAGI Community (no comercial) | Hugging Face, ComfyUI |
| MAGI-2 NVFP4 | 482B (4,5 bits/peso) | MoE texto-vídeo+audio | hasta 1280x720, 25 fps | MAGI Community (no comercial) | Hugging Face, ComfyUI |
| sand-ai/MAGI-2 (original) | 482B | MoE texto-vídeo+audio | no disponible | MAGI Community | Hugging Face |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: la MAGI Model Community License restringe el uso comercial. Cualquier despliegue en producción con ánimo de lucro requiere permiso expreso del titular.
- Requisitos de hardware elevados: 64 GB de RAM, SSD NVMe con más de 218 GB libres y una RTX con al menos 12 GB. No cabe en portátiles ni en equipos con menos de 64 GB de RAM.
- La generación depende críticamente de la velocidad del SSD: cuanto más lento sea el disco, mayor es la penalización por paso, ya que los expertos se leen de disco en cada paso.
- La variante Big no ha sido medida en velocidad; el autor recomienda empezar con Small.
- El muestreo en dos etapas produce resultados ligeramente más suaves y con audio más bajo que el muestreo completo a resolución final.
- Las pruebas en RTX 30 y RTX 40 se limitaron a pasos individuales en máquinas Linux alquiladas, no a películas completas en Windows; la fiabilidad en esas tarjetas no está garantizada.
- El LoRA turbo no está incluido en el pack; hay que obtenerlo por separado para usar los flujos de 6 pasos.
- El repositorio tiene 314,6 GB, lo que implica descargas muy largas y espacio en disco considerable.
- No se dispone de información sobre sesgos, idiomas soportados, riesgo de alucinación visual o limitaciones de contenido del modelo base.
- Los borradores y pasos intermedios se acumulan en `output/magi2_drafts`; hay que borrar manualmente esa carpeta para recuperar espacio.
- El modelo no ofrece tool calling ni razonamiento multi-paso: es un generador audiovisual, no un asistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sandpies/ComfyUI-MAGI2-Tied-Experts
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Repositorio GitHub del pack: https://github.com/sandpies/ComfyUI-MAGI2-Tied-Experts
- Issues del pack: https://github.com/sandpies/ComfyUI-MAGI2-Tied-Experts/issues
- Repositorio GitHub de MAGI-2: https://github.com/SandAI-org/MAGI-2
- Git para Windows: https://git-scm.com
