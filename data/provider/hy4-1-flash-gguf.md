# Provider/Hy4.1-flash-GGUF

## Resumen

Hy4.1-flash es un modelo de lenguaje de tipo mixto de expertos (MoE) desarrollado por Tencent, distribuido en este repositorio como cuantizacion GGUF en formato MXFP4_MOE por el usuario Provider. El modelo cuenta con 218.938.353.741 parametros totales (~220B) y aproximadamente 12B parametros activos por token, con una ventana de contexto de 1M tokens y capacidad de vision nativa. Su arquitectura incorpora Hyper-Connections, MLA (Multi-head Latent Attention) y un modulo Engram de 64B.

La relevancia de esta ficha radica en que la cuantizacion GGUF permite ejecutar un modelo de 220B en hardware de consumo o estaciones de trabajo con VRAM limitada, algo impensable en BF16 (que requeriria mas de 400 GB). El repositorio incluye el proyector de vision en BF16 (`mmproj`) y esta pensado para `llama.cpp` a partir de la build b13689.

Este repositorio es una conversion cuantizada del modelo base `tencent/Hy4.1-flash`; no es un modelo entrenado desde cero, sino una redistribucion optimizada para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con Hyper-Connections, MLA y Engram 64B; multimodal con vision nativa |
| Parametros totales | 218.938.353.741 (~220B) |
| Parametros activos | ~12B |
| Longitud de contexto | 1M tokens (soportado por el modelo base; la configuracion de ejemplo usa 65536) |
| Tipos de cuantizacion | MXFP4_MOE (expertos enrutados en MXFP4, proyecciones densas/MLA/shared experts/indexer en Q8_0, norms/gates/routers en F32); proyector de vision en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | GGUF (5 shards, 143.32 GiB, 5.62 BPW) + mmproj BF16 (0.97 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 512 expertos enrutados por capa, atencion MLA (Multi-head Latent Attention) para reducir el coste de KV cache en contextos largos, Hyper-Connections para mejorar el flujo de informacion entre capas y un modulo Engram de 64B. La cuantizacion GGUF mantiene los expertos enrutados en MXFP4 (4 bits con escala compartida) mientras conserva las proyecciones densas y de atencion en Q8_0 y los parametros criticos (norms, gates, routers) en F32, buscando un equilibrio entre tamano (5.62 BPW) y calidad.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card tampoco detalla innovaciones adicionales mas alla de las mencionadas. La conversion se realizo directamente desde BF16 con el convertidor b13689 y el cuantizador b13638 de `llama.cpp`.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Capacidad multimodal nativa (vision) mediante el proyector `mmproj-Hy4.1-flash-BF16.gguf`.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Arquitectura MoE con ~12B parametros activos, lo que reduce el coste computacional por token frente a un modelo denso de 220B.
- Compatibilidad con `llama.cpp` y endpoints compatibles (`endpoints_compatible` en los tags).
- Soporte de plantilla de chat Jinja (`--jinja`).
- No se especifican capacidades de tool calling, agentes, modo thinking ni audio en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto, el modelo puede procesar libros tecnicos, expedientes o bases de codigo completas en una sola pasada sin fragmentacion.
- Asistentes de vision por computadora: el proyector `mmproj` permite describir imagenes, extraer texto de capturas o interpretar diagramas en flujos de trabajo locales.
- Inferencia local en estacion de trabajo: la cuantizacion MXFP4_MOE (~143 GiB) permite desplegar un modelo de 220B en GPUs de 96 GB o configuraciones multi-GPU, algo inviable en BF16.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo aprovechando la ventana de 1M tokens.
- Generacion y revision de codigo: el modelo base esta orientado a tareas conversacionales y de razonamiento; su uso como asistente de programacion es plausible, aunque no hay benchmarks publicados que lo confirmen.
- Procesamiento por lotes de imagenes y texto en pipelines de investigacion: el formato GGUF y `llama.cpp` facilitan la integracion en scripts sin dependencias de frameworks pesados.
- Experimentacion con tecnicas de cuantizacion: este repositorio sirve como referencia para estudiar el impacto de MXFP4 en un MoE de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Como dato de rendimiento operativo, la model card menciona que el repositorio hermano Basalt NVFP4 alcanza 72-89 tok/s en una RTX PRO 6000 Blackwell de 96 GB. No se proporcionan cifras de throughput para esta variante MXFP4_MOE.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos GGUF ocupan 143.32 GiB (5.62 BPW) mas 0.97 GiB del proyector de vision; sumando KV cache para contexto largo, se requiere aproximadamente 150-160 GiB en configuracion de 64K tokens, y mas para contextos cercanos a 1M.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) en configuracion multi-GPU, H100 (80 GB) x2 o x3, A100 (80 GB) x2 o x3.
- No cabe en una GPU de consumo individual (RTX 4090 con 24 GB); requeriria offloading a RAM del sistema, con una caida notable de throughput.
- Opciones de despliegue: `llama.cpp` (build >= b13689) mediante `llama-server` o `llama-cli`; compatible con endpoints OpenAI-like.
- Latencia y throughput estimados: no disponibles para esta variante. La referencia Basalt NVFP4 en 1x RTX PRO 6000 da 72-89 tok/s, pero MXFP4 en `llama.cpp` puede diferir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4.1-flash (MXFP4_MOE, este repo) | 220B totales / ~12B activos | 1M | tencent-hy-license | GGUF en Hugging Face |
| Hy4.1-flash (Basalt NVFP4) | 220B totales / ~12B activos | 1M | tencent-hy-license | NVFP4 en Hugging Face |
| Hy4.1-flash (uncensored, Basalt) | 220B totales / ~12B activos | 1M | tencent-hy-license | NVFP4 en Hugging Face |
| tencent/Hy4.1-flash (base BF16) | 220B totales / ~12B activos | 1M | tencent-hy-license | BF16 en Hugging Face |

No se dispone de modelos comparables de otros fabricantes con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia `tencent-hy-license` es de tipo "other": es imprescindible revisar sus terminos antes de cualquier uso comercial.
- No hay resultados de benchmarks publicados, por lo que no se puede confirmar la calidad del modelo cuantizado frente al BF16.
- Los idiomas soportados no estan documentados; se desconoce el rendimiento en castellano y otras lenguas distintas del ingles y el chino.
- Al ser una cuantizacion de 4 bits en expertos, existe riesgo de degradacion en tareas sensibles a precision (matematicas complejas, codigo de bajo nivel).
- El contexto de 1M tokens requiere recursos de memoria muy superiores a los 143 GiB de pesos; el ejemplo usa 65536 tokens como compromiso practico.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de su estabilidad.
- Es un modelo multimodal con vision, pero la calidad del proyector BF16 no esta evaluada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Provider/Hy4.1-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Repositorio hermano Basalt NVFP4: https://huggingface.co/Provider/Hy4.1-flash-Basalt
- Repositorio hermano uncensored: https://huggingface.co/Provider/Hy4.1-flash-Uncensored-Basalt
