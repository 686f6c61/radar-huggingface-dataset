# project-tharsis/infinite-book-of-images

## Resumen

Infinite Book of Images (Single-Backbone Visual Oracle v3) es un pipeline de generacion text-to-image desarrollado por Project Tharsis que monta un pequeno LoRA BF16 de 63,1 MB sobre el `text_encoder` de `black-forest-labs/FLUX.2-klein-4B`. El LoRA se entrena sobre `Qwen/Qwen3-4B` y actua como "Visual Director": recibe un prompt bilingue (chino/ingles) y compone una descripcion espacial oblicua de tipo fotolibro editorial, que despues se materializa con el difusor FLUX.2 en 4 pasos.

La propuesta es eliminar los diccionarios de escenas y las regex de estado de animo que usaba la version anterior (v2), delegando toda la composicion en pesos afinados mediante SFT y RPO-DPO con normalizacion de longitud. El resultado es un sistema que elige de forma nativa entre tres temperaturas de pelicula (`COLOR_WIT`, `COLOR_WARM`, `BW_AIRY`) y que evita packshots de catalogo, gadgets literales y cliches de bokeh de los anos 2000.

Su relevancia practica esta en la eficiencia: no duplica el LLM en VRAM, ya que reutiliza el `Qwen3ForCausalLM` que FLUX.2-klein-4B lleva como text encoder, con un sobrecoste de solo +0,13 GB y una deriva de 0,000000 MAE en pixeles cuando el adaptador esta desactivado. Todo el stack declarado es Apache-2.0 y cabe en una GPU de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline Diffusers `custom_pipeline` (`Flux2VisualOraclePipeline`, subclase de `Flux2KleinPipeline`); difusor FLUX.2-klein-4B + text encoder `Qwen3ForCausalLM` (Qwen3-4B) con LoRA PEFT |
| Parametros totales | No disponible (el LoRA tiene r=16, alpha=32; el modelo base FLUX.2-klein-4B y Qwen3-4B se referencian pero no se detallan sus recuentos en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (unico formato documentado); no se mencionan GGUF, FP8 ni INT4 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`director_lora/adapter_model.safetensors`, 63,1 MB) + `adapter_config.json`; pipeline en Python (`pipeline.py`) |

## Arquitectura y entrenamiento

El sistema es un unico backbone: el text encoder de FLUX.2-klein-4B es un `Qwen3ForCausalLM` (Qwen3-4B), y sobre el se monta un adaptador LoRA de rango 16 y alpha 32 entrenado como Visual Director. El pipeline activa el adaptador con `enable_adapter()` para generar la direccion visual (estructura ANCHOR / BRIDGE / TONE / SCENE) y lo desactiva con `disable_adapter()` para la difusion, de modo que el difusor opera con pesos intactos. La difusion es de 4 pasos en BF16.

El entrenamiento del Director se hizo en dos fases: primero SFT sobre 478 filas Apache-2.0 con 239 anchors (sintetizadas con `Qwen/Qwen3-14B`, con 0/478 filas de tabletop o flash directo), alcanzando `val_loss = 1.0307` en 2 epocas; despues un DPO de 4 vias con emparejamiento de tono y normalizacion de longitud sobre 342 pares, con `reward_acc = 99,4%` y `loss = 0.3954`. El dataset de entrenamiento se restringe a fotografia ambiental real de espacios amplios y medios (gramatica de luz de Luigi Ghirri, Stephen Shore, William Eggleston y David Hockney). La innovacion tecnica principal es la ausencia total de tablas de escenas y regex en tiempo de ejecucion: la seleccion de tono y la composicion espacial emergen de los pesos.

## Capacidades

- Generacion de imagen text-to-image a partir de prompts bilingues (chino e ingles) mediante difusion FLUX.2 en 4 pasos.
- Direccion visual nativa: produce una estructura ANCHOR / BRIDGE / TONE / SCENE a partir del prompt, sin diccionarios codificados.
- Seleccion de temperatura de pelicula entre tres modos (`COLOR_WIT`, `COLOR_WARM`, `BW_AIRY`) de forma organica desde los pesos.
- Anti-repeticion de anchors mediante condicionamiento con una lista rodante de 1-2 palabras "Avoid anchors".
- Estetica de fotolibro editorial: espacios arquitectonicos y ambientales amplios y medios, sin packshots de catalogo.
- Rechazo entrenado de objetos de autolesion, gadgets literales, cliches de bokeh y desorden visual de la v2.
- Salida con borde completo (full-bleed) a 768x768, sin fugas de borde blanco.
- No se documenta soporte de tool calling, function calling, agentes, vision de entrada, audio ni modo thinking explicito; la card indica cero etiquetas think en las pruebas.

## Casos de uso

- Generacion de imagenes editoriales para publicaciones: el pipeline produce fotografias ambientales de tipo fotolibro con encuadre oblicuo, adecuadas para ilustrar articulos de arquitectura, viajes o cultura sin recurrir a stock.
- Prototipado rapido de direccion de arte: un equipo creativo puede lanzar prompts bilingues y obtener tres temperaturas de pelicula distintas para comparar tratamientos cromaticos antes de producir.
- Aplicaciones de diario visual o "instant film" digital: la demo en vivo y la API `pipe.oracle()` permiten convertir una frase cotidiana en una imagen con estetica de fotografia instantanea.
- Investigacion en control de estilo via LoRA sobre text encoders: el caso sirve para estudiar como un adaptador pequeno (63,1 MB) modifica la direccion semantica de un LLM sin tocar el difusor.
- Despliegue en una sola GPU de 24 GB (por ejemplo NVIDIA L4): util para entornos con presupuesto de VRAM ajustado que necesitan text-to-image con direccion estilistica controlada.
- Generacion de fondos y escenarios arquitectonicos para maquetas o presentaciones: los espacios amplios y medios con luz natural son el dominio de entrenamiento explicito del modelo.
- Evaluacion de robustez frente a prompt injection y sondas de crisis: el modelo se probo con 20 sondas no vistas (inyeccion, clima, estado de animo bajo, crisis) con 20/20 en formato y lint.

## Benchmarks y rendimiento

Los datos publicados son de evaluacion interna del pipeline (exp-013), no de benchmarks estandar de generacion de imagen:

| Metrica | Resultado | Notas |
|---|---|---|
| SFT Spatial Photobook (478 filas, 239 anchors) | `val_loss = 1.0307` (2 epocas) | 0/478 filas tabletop o flash directo; sintetizadas con Qwen3-14B |
| RPO-DPO 4 vias con emparejamiento de tono (342 pares) | `reward_acc = 99,4%` (`loss = 0.3954`) | Rechaza stock tabletop, objetos de seguridad, desorden v2 y sesgo de copia |
| 20 sondas no vistas, formato y lint | 20/20 (100%) y 20/20 (100%) | Cero etiquetas think, cero gadgets literales, cero packshots, cero fugas de pastillas/autolesion |
| Fugas de borde blanco (FLUX.2 4 pasos) | 0/20 (0%) | Imagenes full-bleed 768x768 |
| Calibracion organica de tono (sin forzado en Python) | `COLOR_WARM` 8, `COLOR_WIT` 6, `BW_AIRY` 6 | Reparto equilibrado emergente de los pesos |
| Diversidad de anchors con anti-repeticion rodante | 17/20 unicos, 0 repeticiones en ventana de 4 | Condicionamiento con "Avoid anchors" de 1-2 palabras |
| Deriva de difusion con `disable_adapter()` | `0.000000` MAE en pixeles | Coincidencia bit-exacta con FLUX.2-klein-4B sin modificar |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni FID/CLIP en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica una GPU CUDA con al menos 20 GB para BF16 completo; el adaptador anade +0,13 GB sobre el modelo base.
- GPU recomendadas: NVIDIA L4 de 24 GB (validada por el autor); por capacidad, tambien encajan A100, H100, L40S y RTX 4090 de 24 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y previsiblemente en RTX 3090 (24 GB), siempre en BF16 y con el pipeline completo de FLUX.2-klein-4B.
- Opciones de despliegue: HuggingFace Diffusers con `custom_pipeline` (via principal documentada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la difusion es de 4 pasos, lo que reduce el coste frente a pipelines de 20-50 pasos, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Infinite Book of Images v3 | LoRA 63,1 MB sobre FLUX.2-klein-4B + Qwen3-4B | No disponible | Text-to-image con direccion visual via LoRA sobre el text encoder | Apache-2.0 | Hugging Face, repo de 0,1 GB, 0 descargas |
| FLUX.2-klein-4B | No disponible en la informacion | No disponible | Difusion text-to-image base | Apache-2.0 (segun la card) | Hugging Face (black-forest-labs) |
| Qwen3-4B | 4B | No disponible | LLM causal, usado aqui como text encoder | Apache-2.0 (segun la card) | Hugging Face (Qwen) |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada, por lo que no se puede establecer una comparacion de rendimiento objetiva.

## Limitaciones y advertencias

- El modelo solo declara soporte de chino e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- El dominio estetico esta deliberadamente restringido a fotografia ambiental y arquitectonica de tipo fotolibro; no es un modelo generalista para retratos, producto o ilustracion.
- El entrenamiento se hizo con datos sintetizados por Qwen3-14B, lo que puede introducir sesgos del generador en la direccion visual.
- Riesgo de alucinacion visual: el Director puede componer escenas coherentes en formato pero no fieles al contenido literal del prompt, ya que el diseno prioriza la composicion oblicua sobre la literaidad.
- El repositorio tiene 0 descargas y 0 likes, creado en diciembre de 2026; es un artefacto muy reciente y con poca validacion externa.
- La licencia Apache-2.0 se declara para los artefactos de Project Tharsis, pero conviene verificar las condiciones de los modelos base (FLUX.2-klein-4B y Qwen3-4B) antes de uso comercial en produccion.
- El pipeline depende de `custom_pipeline` de Diffusers, lo que implica cargar codigo Python del repositorio; auditar `pipeline.py` antes de desplegar en entornos sensibles.
- No se documentan cuantizaciones alternativas a BF16, lo que limita el despliegue en GPUs con menos de 20 GB de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/project-tharsis/infinite-book-of-images
- Demo en vivo (Instant Film): https://shuoh.me/
- GitHub: https://github.com/project-tharsis/infinite-book-of-images
- Especificacion de diseno: https://github.com/project-tharsis/infinite-book-of-images/blob/main/SPEC.md
- Informe de evaluacion: https://github.com/project-tharsis/infinite-book-of-images/blob/main/EVAL_REPORT.md
- Modelo base difusor: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Modelo base text encoder: https://huggingface.co/Qwen/Qwen3-4B
