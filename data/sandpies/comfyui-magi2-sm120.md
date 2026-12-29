# sandpies/ComfyUI-MAGI2-SM120

## Resumen

ComfyUI-MAGI2-SM120 es un paquete de nodos personalizados para ComfyUI, desarrollado por sandpies, que permite ejecutar localmente el modelo multimodal MAGI-2 (texto a vídeo y audio) de Sand AI en una única GPU consumer RTX 5090 de 32 GB (arquitectura SM120) bajo Windows 11 nativo. El paquete se publica como repositorio de código con pesos referenciados y no como un modelo en sí: el modelo subyacente es un sistema MoE de 482B parámetros con un codificador de texto Qwen3.5-27B y varias variantes de VAE (VAE principal, TurboVAE y Ear VAE para audio).

La relevancia de la ficha reside en que resuelve un cuello de botella práctico: la inferencia de un modelo de vídeo+audio de 482B en una GPU de 32 GB y un equipo de 64 GB de RAM. Para ello emplea cuantización FP8 ("non_exp_fp8"), streaming por niveles desde SSD (con opción de repartir los pesos entre dos discos NVMe físicos) y LoRA aplicadas en tiempo de ejecución en FP32 sin fusionar. Ofrece además un muestreo en dos etapas (8 pasos de borrador a 768×432 con ampliación mediante píxeles reales y 4 pasos de refinado a 720p) que reduce el tiempo de generación a unos 9,8 minutos por clip de 720p a 25 fps con audio estéreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (MoE según la model card; el modelo base subyacente es MAGI-2 de Sand AI) |
| Parametros totales | 482B (modelo de vídeo principal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (denominado `non_exp_fp8`) complementado con superficies `bf16` y LoRA aplicadas en FP32 en runtime |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors fraccionado en 37 shards (`model-00001 … model-00037`), más pack FP8 y multiplicador `sparse` no documentado |
| Codificador de texto | Qwen3.5-27B |
| VAE | VAE principal (Wan2.2_VAE), TurboVAE y Ear VAE (audio) |
| Requisitos | Windows 11, RTX 5090 (32 GB), 64 GB de RAM, 1–2 SSD NVMe (~385 GB libres en 1 SSD; ~270 GB + ~120 GB en 2 SSD), ComfyUI, Python 3.12, PyTorch 2.13 (CUDA 13.2) |
| Resolución / salida | 720p a 25 fps con audio estéreo (`768×432` en borrador; ampliación a 720p) |
| Pasos de muestreo | Dos etapas: 8 pasos borrador + 4 pasos refinado (alternativa: 16 pasos en una sola pasada) |
| Tiempo de generación | ~9,8 minutos por clip de 720p (proyección 5–6 min con almacenamiento rápido) |
| VRAM pico | ~17,4 / 23,1 GiB a 720p |
| RAM libre mínima | ~12,9 GiB dentro del límite de 64 GB |

## Arquitectura y entrenamiento

La model card no documenta los detalles de entrenamiento del modelo base MAGI-2 (dataset, número de tokens, etapas de RLHF o DPO), ni la arquitectura interna del bloque de difusión. Sí se confirma que el paquete orquesta un modelo MoE de 482B parámetros con un codificador de texto Qwen3.5-27B y tres VAE diferenciadas: la VAE principal, una TurboVAE para la ampliación de resolución y una Ear VAE dedicada al audio.

La innovación técnica del paquete es la gestión de memoria. La cuantización FP8 (`non_exp_fp8`) reduce el peso del modelo lo suficiente para caber en 32 GB, mientras que el streaming "part-level ring" carga capas progresivamente desde SSD y libera la RAM antes de que el siguiente componente la consuma. El codificador de texto y el modelo de vídeo nunca conviven en RAM simultáneamente. La ampliación de borrador a 720p se hace redimensionando píxeles reales (`TurboVAE → bicubic → Wan2.2_VAE`) en lugar de redimensionar el latente, lo que evita artefactos de ghosting. Las LoRA se aplican como `Wx + scale · B(Ax)` en FP32 antes de la suma para que los deltas DMD2 (usados en una LoRA turbo en desarrollo) no se anulen en `bf16` o `fp8`.

## Capacidades

- Generación de vídeo texto-a-vídeo a 720p y 25 fps, con audio estéreo incorporado y VAE de audio dedicada.
- Generación condicionada por referencias multimodales: hasta 50 imágenes, 10 vídeos y 10 audios como `ref_1`, `ref_2`, etc., con roles seleccionables y reordenación arrastrando.
- Reutilización de la codificación: si el prompt y las referencias no cambian, el codificador de 27B se omite; también se puede cargar una condición cacheada.
- Aplicación de LoRA en tiempo de ejecución sin fusionar, por lo que funciona sobre pesos FP8.
- No aplica razonamiento explícito ni tool calling: es un modelo generativo de medios, no un LLM conversacional.
- No se documentan capacidades multilingües del prompt; el ejemplo y la interfaz están en inglés.

## Casos de uso

- Generación de clips publicitarios cortos con audio: el paquete produce vídeos de 720p a 25 fps con audio estéreo en un solo flujo, suficiente para prototipado de anuncios en redes sociales sin pasar por un pipeline de post-producción de audio.
- Storyboard animado con referencias visuales: el nodo `Omni Prompt + References` acepta hasta 50 imágenes, 10 vídeos y 10 audios como referencias etiquetadas; permite fijar personajes y estilo mediante `ref_1..ref_n` y generar escenas coherentes con ellos.
- Prototipado Rápido en estudio local: con 64 GB de RAM y una única RTX 5090 se pueden iterar ideas sin alquilar GPUs en la nube; la etapa de borrador a 768×432 con 8 pasos permite evaluar composición antes del refinado a 720p.
- Integración en ComfyUI con otros nodos: el paquete expone nodos (`Magi2SM120Loader`, `Magi2SM120EncodeCond`, `Magi2SM120Sampler`) que consumen imágenes de otros nodos, facilitando cadenas que combinan upscalers, segmentación o interpolación.
- Generación de audio contextual: la Ear VAE permite generar la pista de audio junto al vídeo, útil para vídeos cortos sin música y efectos; la etapa de audio se completa en los 8 pasos de borrador.
- Investigación sobre difusión vídeo-audio en consumer hardware: el paquete permite medir empíricamente el impacto de FP8, streaming por disco y ampliación por píxeles reales con límites de memoria (**17,4 / 23,1 GiB** VRAM y ~12,9 GiB de RAM libre), lo que facilita reproducir experimentos de compresión en una sola máquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Sí se refieren métricas de ejecución del propio paquete: ~9,8 minutos por clip de 720p (proyección de 5–6 min con almacenamiento rápido), 29 % más lento en un solo SSD que en dos, y ~5 dB menos de audio en modo dos etapas frente a la referencia de 16 pasos.

## Requisitos de hardware

- VRAM estimada: ~17,4 / 23,1 GiB en 720p con `non_exp_fp8` y streaming por niveles; no funciona en GPUs de 24 GB según la model card, que exige explícitamente una RTX 5090 de 32 GB.
- GPU recomendadas: RTX 5090 (32 GB, SM120) es la configuración probada; no se documenta soporte en A100, H100 ni otras arquitecturas. La cuantización FP8 está orientada a SM120.
- GPU consumer: solo la RTX 5090 con 32 GB entra por VRAM; ninguna variante anterior de RTX está documentada.
- RAM del sistema: 64 GB mínimos; RAM libre mínima ~12,9 GiB durante la ejecución.
- Almacenamiento: ~385 GB en un SSD NVMe, o ~270 GB + ~120 GB en dos SSD físicos distintos; los SSD a Windows 11 no aplican.
- Sistema: Windows 11 nativo; no se ha probado Linux ni macOS. Se recomienda ComfyUI reciente, Python 3.12, PyTorch 2.13 con CUDA 13.2.
- Despliegue: ComfyUI con nodos personalizados. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, por ser un modelo de vídeo.
- Dependencias: FlashInfer 0.7.8 instalado en una ruta corta (por el límite de 260 caracteres de Windows).
- Latencia: ~9,8 minutos para un clip de 720p; con `full_steps=6` se gana definición a costa de más tiempo. El modo 16 pasos es más lento pero da mayor nitidez de partida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Generacion | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|---|
| ComfyUI-MAGI2-SM120 | 482B MoE (modelo base) | no disponible | vídeo 720p + audio estéreo | no disponible | RTX 5090 32 GB, 64 GB RAM | Repositorio GitHub + Hugging Face |
| Alternativas de vídeo-audio comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada; la ruta de cuantización FP8+streaming para 482B apunta a un nicho no cubierto por los paquetes ComfyUI habituales.

## Limitaciones y advertencias

- Requisitos de hardware muy concretos: RTX 5090 32 GB, Windows 11 y 64 GB de RAM. No hay soporte documentado para otras GPU ni sistemas operativos.
- Licencia no indicada ni en la ficha de Hugging Face ni en la model card: verificar la licencia de MAGI-2 (Sand AI) antes de uso comercial; el paquete de nodos tampoco declara licencia propia.
- La cuantización FP8 (`non_exp_fp8`) reduce fidelidad respecto a `bf16`; el modo de 16 pasos es la referencia de calidad y el de dos etapas sacrifica detalle fino.
- El audio en modo dos etapas sale ~5 dB más bajo que en el modo de 16 pasos; la LoRA turbo que el autor probó en 720p no fue satisfactoria y se retiró del flujo por defecto.
- Dependencia de SSD NVMe: si la unidad es lenta, los 9,8 minutos pasan a ser cuello de botella; también obliga a mantener una ruta corta para FlashInfer.
- El modelo no es un LLM: no hay tool calling, agentes, ni razonamiento multi-paso documentado; el prompt se orienta a descripción de escena y referencias.
- La model card no documenta sesgos, alucinación visual ni idiomas soportados. Los sesgos heredados del modelo base MAGI-2 no están evaluados.
- Solo hay un flujo de trabajo listo ("two_stage_720p") y un ejemplo de setup manual; puede haber incompatibilidades con versiones futuras de ComfyUI.
- La instalación requiere descargar cientos de GB y ejecutar scripts `.bat` en Windows; no hay ruta automatizada para Linux.

## Enlaces

- Hugging Face: https://huggingface.co/sandpies/ComfyUI-MAGI2-SM120
- Repositorio del paquete: https://github.com/sandpies/ComfyUI-MAGI2-SM120
- Código de Sand AI MAGI-2: https://github.com/SandAI-org/MAGI-2
- Git para Windows: https://git-scm.com
