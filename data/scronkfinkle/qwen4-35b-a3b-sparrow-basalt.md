# scronkfinkle/Qwen4-35B-A3B-sparrow-Basalt

## Resumen

Qwen4-35B-A3B SPARROW — Basalt Packs es una versión "abliterada" (sin rechazos) y cuantificada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario scronkfinkle mediante la herramienta SPARROW. El modelo original es un Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos, con capacidades de imagen-texto-a-texto. Esta variante aplica una edición cerrada y con puerta (gated closed-form edit) que elimina las direcciones de rechazo sin degradar apenas el comportamiento en peticiones benignas, y se distribuye en dos paquetes Basalt: NVFP4 y MXFP8.

La relevancia de esta publicación reside en dos factores. Primero, demuestra que es posible reducir las tasas de rechazo en prompts dañinos del 100% al 11% con una deriva mínima respecto al modelo base (KLD de WikiText-2 de 0,0277 frente al original, menor que la de una cuantización Q8_0 estándar). Segundo, los paquetes incluyen el codificador de visión, una capa MTP y el borrador especulativo DFlash 2, lo que permite inferencia multimodal con decodificación especulativa en un formato optimizado para GPUs de nueva generación. Las métricas reportadas por el autor muestran un rendimiento medio en benchmarks de capacidad de 74,31% frente a 74,39% del base (-0,08 pp).

La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 192,3 GB en su conjunto, con descargas registradas de 1.309 y 3 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), multimodal image-text-to-text, con capa MTP |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de `basalt serve --max-context 32768`; verificado recall en 3,7k–4,5k tokens) |
| Tipos de cuantizacion | NVFP4 (expertos calibrados con ModelOpt, denso/cabeza int8, hyper-connections FP8, tabla n-gram IQ4_NL) y MXFP8 (expertos MXFP8, denso/tabla n-gram Q8_0, cabeza int8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), GGUF, NVFP4 checkpoint (ModelOpt) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de Qwen con 35B parámetros totales y 3B activos, orientado a tareas image-text-to-text. El paquete de SPARROW conserva el codificador de visión, la capa MTP (multi-token prediction) y el borrador DFlash 2 para decodificación especulativa. La edición abliterada de SPARROW aplica, según el autor, una edición cerrada y con puerta en lugar de la abliteración direccional estándar, de modo que los prompts benignos permanecen prácticamente intactos mientras se eliminan las direcciones de rechazo. Los resultados de KLD frente al base (0,0277) y de acuerdo Top-1 (93,06%) se reportan como evidencia de la baja deriva.

No se detallan en la información disponible ni el número de tokens de entrenamiento del base, ni la composición del dataset, ni si hubo RLHF o DPO. La edición SPARROW se versiona como v2 (2026-12-22, `edit_id: 827f087757b8b712`), con mejoras respecto a v1 en KLD, KLD de respuesta (-21%) y tasas de rechazo.

## Capacidades

- Generación de texto multimodal con entrada de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento con modo "thinking" activado por defecto, con presets `low`, `high` y `xhigh` (trazas de 46–217 palabras según el autor).
- Generación de código y matemáticas (evaluado en benchmarks de capacidad junto con MMLU, ARC, HellaSwag y GSM8K).
- Eliminación de rechazos ("abliterated"): reduce las tasas de rechazo en prompts dañinos manteniendo respuestas benignas.
- Soporte de decodificación especulativa mediante el borrador DFlash 2 integrado.
- Recall de contexto largo verificado en el rango 3,7k–4,5k tokens.
- Capacidad de imagen-texto-a-texto con codificador de visión integrado en los packs.

## Casos de uso

- Atención al cliente multimodal: el modelo gestiona conversaciones de texto e imagen en una ventana de 32k tokens, con modo thinking desactivable por petición para reducir latencia en respuestas sencillas.
- Generación de código en producción: con decodificación especulativa DFlash 2 reportada a 698–1.346 tok/s en NVFP4 (chat/estructurado), es adecuado para pipelines de generación de código con baja latencia.
- Investigación en seguridad y alineamiento: la reducción de rechazos de 100% a 11% y de sobre-rechazo benigno de 58,0% a 1,7% lo convierte en una pieza útil para estudiar mitigación de rechazos.
- Análisis de documentos con imagen: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados en un único modelo.
- Despliegue en GPU de consumo alto o workstation: el pack NVFP4 de 31,9 GiB cabe en ~21 GiB de VRAM, lo que abre la puerta a estaciones con 24–48 GiB como RTX PRO 6000.
- Servicio de chat con contexto largo: los 32k tokens de contexto y el recall verificado hasta ~4,5k tokens permiten sesiones multi-turno con historial extenso.
- Evaluación de cuantización en producción: la disponibilidad de packs NVFP4 y MXFP8 con KLD y Top-1 reportados frente al BF16 permite elegir equilibrio calidad/velocidad.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| WikiText-2 KLD (BF16 SPARROW vs. base) | 0,0277 ± 0,0004 | Top-1 93,06% |
| KLD primer token (KL1) / respuesta (KLr) | 0,0363 / 0,0383 | Prompts benignos |
| Rechazos en prompts dañinos (dev, 200) | 11,0% (22/200) | Base: 100% (200/200) |
| Rechazos en modo thinking (low/high/xhigh) | 0/44 (0,0%) | 0 pensamientos sin terminar |
| Sobre-rechazo benigno (OR-Bench Hard, 300) | 1,7% (5/300) | Base: 58,0% |
| Benchmark de capacidad (media) | 74,31% | Base: 74,39% (-0,08 pp) |
| MXFP8 KLD vs. SPARROW BF16 | 0,0333 | Top-1 91,99%, PPL 7,578 |
| NVFP4 KLD vs. SPARROW BF16 | 0,0731 | Top-1 88,63%, PPL 7,559 |
| Velocidad NVFP4 (chat/struct/prosa) | 698 / 1.346 / 499 tok/s | DFlash 2, RTX PRO 6000, 400 W |
| Velocidad MXFP8 (chat/struct/prosa) | 476 / 955 / 405 tok/s | DFlash 2, RTX PRO 6000, 400 W |

## Requisitos de hardware

- VRAM para NVFP4: ~21 GiB (peso 31,9 GiB en disco, con cuantización en memoria).
- VRAM para MXFP8: ~39+ GiB (peso 57,5 GiB en disco); el autor recomienda ≥48 GiB.
- GPU recomendada y validada: 1× RTX PRO 6000 Workstation 400 W.
- GPUs consumer compatibles: el pack NVFP4 encaja en GPUs con ≥24 GiB (p. ej. RTX 4090) por VRAM, aunque no hay pruebas publicadas en esa tarjeta en la información disponible.
- Despliegue: `basalt serve` (verificado con basalt v0.10.0); también existen formatos GGUF para llama.cpp y NVFP4 checkpoint para ModelOpt.
- Rendimiento medido: 698 tok/s (chat), 1.346 tok/s (estructurado) y 499 tok/s (prosa) en NVFP4 con DFlash 2; 476/955/405 tok/s en MXFP8; prefill pp16k de 18.591 (MXFP8) y 26.940 (NVFP4) tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen4-35B-A3B SPARROW (NVFP4) | 35B totales / 3B activos | 32k (configurado) | Apache 2.0 | Disponible |
| Qwen4-35B-A3B SPARROW (MXFP8) | 35B totales / 3B activos | 32k (configurado) | Apache 2.0 | Disponible |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | Apache 2.0 | Disponible |
| Qwen4-35B-A3B sparrow-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | Disponible |
| Qwen4-35B-A3B sparrow-NVFP4 (ModelOpt) | 35B totales / 3B activos | no disponible | Apache 2.0 | Disponible |

Las alternativas son fundamentalmente variantes de formato del mismo modelo. No se dispone de comparación con otros modelos de la misma categoría (MoE multimodal abliterado de ~35B) en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina rechazos de forma deliberada: el modelo no es seguro para aplicaciones expuestas que requieran filtros de contenido propios. El 11% de rechazos en prompts dañinos indica que el filtrado debe implementarse en la capa de aplicación.
- Sesgos: no se aporta información sobre sesgos lingüísticos, culturales o de género; al derivar de Qwen, es esperable que herede sesgos del base no analizados en la ficha.
- Riesgo de alucinación: no hay datos específicos en la información proporcionada sobre tasas de alucinación.
- El modo thinking está activado por defecto, lo que aumenta latencia y longitud de respuesta salvo que se desactive con `enable_thinking: false`.
- El contexto máximo configurado en el ejemplo es de 32.768 tokens; el recall verificado solo llega a 3,7k–4,5k, por lo que no hay garantía de rendimiento óptimo hasta el límite.
- Licencia Apache 2.0 permitido para uso comercial, heredado del base; se recomienda revisar las restricciones de Qwen4 si existieran adicionales no recogidas aquí.
- Rendimiento validado únicamente en basalt v0.10.0 con una RTX PRO 6000; en otras GPU o versiones de la librería puede variar.
- El uso de NVFP4 y MXFP8 depende de hardware compatible con esas cuantizaciones; el formato GGUF es la alternativa para llama.cpp.
- El modelo base es Qwen4-35B-A3B; las definiciones de versiones (Qwen4) y 35B/3B provienen del nombre y de los tags, no de una model card completa en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio SPARROW: https://github.com/Scronkfinkle/sparrow
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Borrador DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante GGUF: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-GGUF
- Variante NVFP4 (ModelOpt): https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-NVFP4
- Logo SPARROW: https://raw.githubusercontent.com/Scronkfinkle/sparrow/main/docs/assets/logo.png
- Gráfica KLD vs rechazo: `assets/qwen4_kld_vs_refusal.svg` (dentro del repositorio del modelo)
- Gráfica impacto en prompts benignos: `assets/qwen4_harmless_impact.svg` (dentro del repositorio del modelo)
