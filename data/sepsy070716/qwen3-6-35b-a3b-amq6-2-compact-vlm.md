# sepsy070716/Qwen3.6-35B-A3B-AMQ6.2-Compact-VLM

## Resumen

Qwen3.6-35B-A3B-AMQ6.2-Compact-VLM es una cuantización de muy bajo bit-width (1-8 bits) del modelo multimodal Qwen/Qwen3.6-35B-A3B, publicada por el usuario sepsy070716 y orientada a Apple Silicon mediante la librería MLX. El modelo combina el LLM MoE de Qwen3.6-35B-A3B con la torre de visión completa de 27 capas de Qwen3-VL, y aplica una asignación de bits en tres niveles (tri-tier) con cuantización Lloyd-Max simétrica, RHT-256, Ridge-GPTQ y SymLUT para reducir el tamaño del LLM a 10,20 GB y el VLM completo a 10,84 GB.

El principal atractivo es que un modelo de 35B parámetros (con 32,212B en expertos MoE) pasa a ejecutarse en un Mac de 16 GB de RAM, con un uso activo de 9,50 GiB en modo texto y 10,53 GiB en modo VLM, manteniendo un rendimiento de aproximadamente 41 tok/s en decodificación M=1 y 231,4 tok/s en prefill de 5K tokens. La cuantización busca conservar la precisión del modelo base en tareas matemáticas y de visión, con una KL matemática de 0,1892 frente a 0,3536 del cuantizado uniforme de 4 bits, a costa de perder algo de fidelidad en prosa y código.

Su relevancia actual radica en la tendencia a llevar modelos multimodales MoE de gran escala a hardware de consumo mediante cuantización extrema (2,355 bpw en LLM, 2,469 bpw en VLM), un campo en el que esta ficha documenta una implementación concreta con resultados medidos y kernels Metal incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (Qwen3.6-35B-A3B + torre de visión Qwen3-VL de 27 capas) |
| Parametros totales | ~35B (según nombre del modelo base; recuento no verificado). Desglose publicado: 32,212B expertos MoE, 1,914B dense SymLUT, 0,534B embed/gates, 0,001B BF16 restante, 0,447B torre de visión |
| Parametros activos | A3B (según nombre del modelo base; valor exacto no disponible) |
| Longitud de contexto | no disponible (la documentación menciona prefill de 5K tokens en benchmarks, no el máximo) |
| Tipos de cuantizacion | Tri-tier 1-8 bit: expertos MoE en LM3/LM2/LM1 (2,213 bpw efectivos), dense symLUT 4-bit (g=128 y g=256), gates y in_proj_a/b 8-bit g64 affine, embeddings 4b, torre de visión 8-bit g64 Clipped-LSQ + BF16; técnicas Lloyd-Max, RHT-256, Ridge-GPTQ, ActOrder |
| Idiomas soportados | no disponible (los benchmarks de KL incluyen prosa, matemáticas, código y coreano; la QA de VLM incluye korean_chart_qa) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX + safetensors (librería mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantización del base Qwen/Qwen3.6-35B-A3B, un transformer con arquitectura MoE (Qwen3.5 MoE según el tag `qwen3_5_moe`). Sobre ese LLM se añade la torre de visión completa de 27 capas de Qwen3-VL (0,447B parámetros, 0,633 GB), cuantizada en 8-bit g64 Clipped-LSQ más BF16 con `min_cos=0,997273`. No existe un entrenamiento propio del autor; el proceso es de cuantización post-entrenamiento.

La innovación está en la asignación tri-tier 1-8 bit: a los expertos MoE (32,212B) se les aplica Lloyd-Max simétrico con RHT-256, escalas FP16 y ActOrder, distinguiendo 16 capas críticas (128/96/32 bits) y 24 capas medias (64/128/64); las dense SymLUT (1,914B) van a 4 bits con grupos de 128 en `lm_head`, `o_proj` y `out_proj` y de 256 en el resto; los router gates y `in_proj_a/b` (140 tensores) usan 8-bit g64 affine. Se reporta paridad exacta de texto entre inferencia con visión y sin visión (`top1_eq=True`, `max_abs_diff=0.0`). Los benchmarks de KL se midieron frente a una referencia BF16 (potencia exacta capa a capa) sobre un corpus de 4.096 tokens y cuatro dominios, no sobre el corpus de 32.704 tokens de nace-ai.

## Capacidades

- Generación de texto conversacional multi-turno.
- Inferencia multimodal imagen-texto: la pipeline declarada es image-text-to-text.
- Comprensión de documentos e imágenes: la QA publicada cubre OCR de facturas (`ocr_invoice` 4/4), gráficos de barras (`bar_chart` 8/8), rejillas de color (`color_grid` 3/3), bordes y gradientes (`gradient_edges` 2/2) y preguntas sobre gráficos en coreano (`korean_chart_qa` 4/4).
- Razonamiento y matemáticas: aunque no se publican benchmarks estándar, la KL matemática de 0,1892 sugiere preservación superior a la del cuantizado uniforme de 4 bits (0,3536).
- Generación y comprensión de código: se mide KL en dominio `code`, pero no hay evaluación funcional publicada.
- Soporte multilingüe parcial: se evalúan dominios en coreano y prosa, código y matemáticas; la lista oficial de idiomas no está disponible.
- No se documenta tool calling, function calling ni modo thinking en la model card.

## Casos de uso

- Inferencia local de un VLM grande en un Mac de 16 GB: el modelo requiere 9,50 GiB en texto y 10,53 GiB en modo VLM, por lo que permite ejecutar un 35B multimodo en un MacBook Air o Pro de 16 GB sin descarga a disco ni servidores externos.
- Procesamiento de facturas y documentos en un flujo local: la QA de `ocr_invoice` 4/4 con 38,86 tok/s indica que el modelo puede extraer campos de imágenes de factura en un entorno sin nube, útil para despachos y estudios que manejan datos sensibles.
- Análisis de gráficos y visualizaciones: `bar_chart` 8/8 y `korean_chart_qa` 4/4 muestran capacidad para responder preguntas sobre gráficos de barras y ejes, integrable en un cuaderno de análisis o un chat interno.
- Prototipado de asistentes visuales en Apple Silicon: los 41,38 tok/s a M=1 y los 231,4 tok/s de prefill permiten conversaciones interactivas con imágenes durante el desarrollo, sin necesidad de GPUs de datacenter.
- Cuantización experimental y comparación de métodos: el repositorio incluye kernels Metal (`runtime/amq62`) y documentación de bit-width por componente, útil para investigadores que quieran reproducir o comparar AMQ 6.2 frente a cuantización uniforme de 4 bits.
- Generación de código en un asistente local: el KL de código de 0,1771 (peor que el 0,0806 del uniforme de 4 bits) lo hace apto para autocompletado y ayuda en prototipos pero no para sustituir un modelo de código dedicado.

## Benchmarks y rendimiento

Datos publicados por el autor en M4 Mac (chunk_size=1024, fused=80):

| Metrica | stock_4bit (uniforme 4b g64) | AMQ 6.2-Compact VLM |
|---|---:|---:|
| Tamano LLM / VLM | 19,53 / 20,42 GB | 10,20 / 10,84 GB |
| bpw medio LLM / VLM | ~4,51 / ~4,65 | 2,355 / 2,469 |
| RAM activa texto / VLM | no disponible | 9,50 / 10,53 GiB |
| Prefill 5K (cs=1024) | no disponible | 231,4 tok/s |
| Pico RAM prefill 5K | no disponible | 13,444 GiB (14,436 GB) |
| Pico RAM VLM | no disponible | 14,129 GiB |
| Decodificacion M=1 | ~43 tok/s | 41,38 tok/s |
| KL BF16 (4.096 tok) | 0,157846 (top1 84,62%) | 0,189958 (top1 83,11%, PPL 7,933) |
| KL prosa / matemáticas / código / coreano | 0,0996 / 0,3536 / 0,0806 / 0,0976 | 0,2078 / 0,1892 / 0,1771 / 0,1858 |
| Paridad texto (`vis` vs `no_vis`) | no disponible | top1_eq=True, max_abs_diff=0,0 |
| QA VLM real (cjk_leaks=0) | no disponible | 21/21 (100%) |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar.

## Requisitos de hardware

- RAM activa medida: 9,50 GiB en texto y 10,53 GiB en VLM; pico de 13,444 GiB en prefill de 5K y 14,129 GiB en VLM.
- Target principal: Apple Silicon con al menos 16 GB de memoria unificada (el autor lo describe como "16 GB Mac ready").
- GPUs CUDA recomendadas: no disponible; los pesos están en formato MLX y el runtime incluido son kernels Metal, por lo que no hay soporte CUDA documentado.
- Despliegue: MLX con el runtime incluido (`runtime/amq62`, `loader_62`) y `fuse_siblings=True`. No se documentan vLLM, llama.cpp, Ollama ni TGI; GGUF no está disponible.
- Rendimiento medido en M4: 41,38 tok/s en M=1 y 231,4 tok/s en prefill de 5K; en QA de VLM, 36,53 tok/s (bar_chart), 38,86 tok/s (ocr_invoice), 37,46 tok/s (color_grid), 37,56 tok/s (gradient_edges) y 36,76 tok/s (korean_chart_qa).
- Tamaño del repo: 10,8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (base en BF16) | ~35B (A3B) | no disponible | Referencia BF16 para la KL publicada | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B cuantizado uniforme 4b g64 (`stock_4bit`) | ~35B (A3B) | no disponible | KL BF16 0,157846 (4.096 tok), top1 84,62%; ~43 tok/s M=1 | Apache-2.0 (según base) | Referencia interna del autor |
| AMQ 6.2-Compact VLM (este modelo) | ~35B (A3B) | no disponible | KL 0,189958, top1 83,11%, 41,38 tok/s M=1, 10,20/10,84 GB | Apache-2.0 | Hugging Face |

Alternativas comparables de la misma categoría (VLM MoE de ~35B en MLX) no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Cuantización agresiva a 2,355 bpw en LLM y 2,469 bpw en VLM: la KL de prosa (0,2078) y código (0,1771) empeora de forma notable frente al uniforme de 4 bits (0,0996 y 0,0806), por lo que el modelo puede degradar la calidad en texto libre y generación de código.
- Paridad de texto solo verificada frente a su propia inferencia con y sin torre de visión (`max_abs_diff=0.0`); no es una prueba contra el modelo base BF16 en tareas abiertas.
- Riesgo de alucinación no evaluado en la documentación; la métrica de KL y la QA puntual no cuantifican alucinaciones en conversación larga.
- Longitud máxima de contexto no documentada; los benchmarks solo emplean secuencias de hasta 5K tokens.
- Idiomas soportados no declarados; la evidencia multilingüe se limita a coreano y dominios de prosa/matemáticas/código.
- Dependencia del runtime propio: requiere los kernels Metal incluidos en el repositorio (`runtime/amq62`) y no funciona con pipelines estándar de Hugging Face ni con servicios de inferencia habituales.
- Licencia Apache-2.0 permitida para uso comercial, pero la base Qwen3.6-35B-A3B también debe revisarse en cuanto a sus términos.
- Publicado con 0 descargas y 0 likes; el estado de mantenimiento y validación comunitaria es mínimo.

## Enlaces

- Hugging Face: https://huggingface.co/sepsy070716/Qwen3.6-35B-A3B-AMQ6.2-Compact-VLM
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
