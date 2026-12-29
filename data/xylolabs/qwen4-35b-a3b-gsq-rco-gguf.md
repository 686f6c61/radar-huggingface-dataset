# Xylolabs/Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-GGUF es una recopilación de pesos cuantizados en formato GGUF del modelo Qwen4-35B-A3B, publicada por Xylolabs el 17 de diciembre de 2026. El modelo base es un modelo MoE (mixture of experts) de Qwen con 35.896.231.808 parámetros totales y 3B parámetros activos, diseñado para inferencia eficiente y con capacidades multimodales de imagen-texto (pipeline `image-text-to-text`). La versión de Xylolabs aplica cuantización de precisión mixta GSQ-RCO junto con tablas n-gram compartidas, una cabeza MTP (multi-token prediction) y un proyector de visión en Q8_0.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 35B parámetros en hardware de consumo o en GPUs de gama alta mediante `llama.cpp`, con opciones de cuantización que van desde 13,386 GB (IQ2_S) hasta 20,323 GB (IQ4_XS) en disco, más una tabla n-gram adicional en memoria host (11,52 GB o 21,76 GB según la variante). La licencia Apache-2.0 heredada del modelo base facilita el uso comercial.

El repositorio acumula 14.093 descargas y 1 like en el momento de la consulta, con un tamaño total de 132,4 GB, lo que refleja la inclusión de múltiples variantes de cuantización y archivos auxiliares (proyector de visión, tabla n-gram y asignación por tensor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atención híbrida lineal + dispersa, según la documentación del modelo base Qwen4 |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | 3B (según la nomenclatura A3B del modelo base) |
| Longitud de contexto | 1.000.000 tokens nativos según la documentación de Qwen4 (no verificado en la model card de esta cuantización) |
| Tipos de cuantizacion | IQ4_XS, IQ3_M, IQ3_S, IQ3_XXS, Q2_K_XL, IQ2_S (precisión mixta GSQ-RCO) |
| Idiomas soportados | no disponible (verificado en inglés, coreano y código en los benchmarks de velocidad MTP) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con archivos auxiliares mmproj Q8_0 y tabla n-gram Q8_0 o IQ4_NL) |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen4-35B-A3B combina atención lineal (linear attention) y atención dispersa (sparse attention) en un diseño híbrido, según la descripción del modelo base incluida en la model card. Esta combinación busca reducir el footprint de caché KV y acelerar la inferencia en secuencias largas, habilitando una ventana de contexto nativa de 1.000.000 tokens. El modelo incorpora además n-gram embeddings para mejorar la calidad sin coste computacional adicional ni memoria de acelerador extra. Es un modelo MoE con 35,9B parámetros totales y 3B activos, lo que permite un rendimiento de inferencia propio de un modelo mucho más pequeño a cambio de un mayor uso de memoria.

La cuantización GSQ-RCO de Xylolabs es de precisión mixta y mantiene una cabeza MTP (multi-token prediction) que, según la model card, está incluida pero desactivada por defecto en `llama-server`; se activa con `--spec-type draft-mtp --spec-draft-n-max 2`. También se incluye una tabla n-gram compartida que debe residir en memoria host (Q8_0 de 21,76 GB o IQ4_NL de 11,52 GB) y un proyector de visión en Q8_0 para entrada de imágenes mediante `llama-mtmd-cli`. No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Los benchmarks de precisión se midieron con `llama.cpp` en una H200 usando la tabla n-gram Q8_0 y KL divergence respecto al modelo BF16.

## Capacidades

- Generación de texto, razonamiento, código y matemáticas (según el modelo base Qwen4-35B-A3B; no se detallan capacidades específicas en la model card de la cuantización).
- Capacidad multimodal de imagen a texto: el pipeline es `image-text-to-text` y se incluye un proyector de visión Q8_0 (`mmproj-Qwen4-35B-A3B-Q8_0.gguf`) para usar con `llama-mtmd-cli`.
- Soporte de inferencia especulativa mediante la cabeza MTP (multi-token prediction), activable en `llama-server` con `--spec-type draft-mtp`.
- Soporte de tool calling y function calling: el modelo base Qwen4 está orientado a aplicaciones agénticas de largo horizonte, aunque no se detallan las capacidades específicas de tool calling en la model card de esta cuantización.
- Capacidades multilingües: los benchmarks de velocidad MTP verifican inglés, coreano y código; los idiomas soportados no están listados explícitamente.
- Capacidad de agente y razonamiento multi-paso por la orientación del modelo base a aplicaciones agénticas de largo horizonte (según la descripción de Qwen4).
- Modo de pensamiento (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: con la variante IQ2_S (13,386 GB en disco) o Q2_K_XL (14,462 GB) el modelo puede ejecutarse en GPUs con 16 GB de VRAM (por ejemplo RTX 4090 con cuantización agresiva), aunque con mayor divergencia KL (0,2360 y 0,1939 respectivamente).
- Despliegue en servidor con GPU de gama alta: con IQ4_XS (20,323 GB) o IQ3_M (18,172 GB) se obtiene la menor divergencia KL (0,0717 y 0,0972) y cabe en GPUs de 24 GB o más, adecuado para entornos de producción con `llama-server`.
- Generación de código asistida: el modelo base soporta tareas de código (verificado en los benchmarks de velocidad MTP con 1,28x de aceleración en código) y puede integrarse en flujos de autocompletado y revisión mediante `llama.cpp`.
- Procesamiento de imágenes y texto: con el proyector de visión Q8_0 y `llama-mtmd-cli` se pueden realizar tareas de descripción de imágenes, extracción de información de documentos escaneados o preguntas sobre imágenes.
- Aplicaciones agénticas de largo horizonte: la ventana de contexto nativa de 1.000.000 tokens del modelo base permite mantener conversaciones o tareas multi-paso con historial extenso sin truncamiento agresivo.
- Atención al cliente multilingüe: el modelo ha sido evaluado en inglés, coreano y chat, con aceleración MTP de 1,14x en inglés y 1,20x en coreano en H200, lo que permite desplegar conversaciones multi-turno con latencia reducida.
- Aceleración de inferencia con decodificación especulativa: activando la cabeza MTP en `llama-server` se obtiene hasta 1,28x de velocidad en código y 1,20x en chat sobre H200, útil para reducir costes de inferencia en producción.

## Benchmarks y rendimiento

La model card de la cuantización proporciona métricas de divergencia KL respecto al modelo BF16 en H200 con `llama.cpp` (`59b7165`, `-ngl 99`) y la tabla n-gram Q8_0:

| Cuantización | Tamaño | En memoria GPU | KL media | KL Wiki | KL Chat | KL Held |
|---|---:|---:|---:|---:|---:|---:|
| IQ4_XS | 20,323 GB | 19,41 GB | 0,0717 | 0,0564 | 0,0950 | 0,0636 |
| IQ3_M | 18,172 GB | 17,26 GB | 0,0972 | 0,0780 | 0,1212 | 0,0924 |
| IQ3_S | 16,613 GB | 15,70 GB | 0,1267 | 0,1100 | 0,1399 | 0,1303 |
| IQ3_XXS | 15,537 GB | 14,62 GB | 0,1557 | 0,1368 | 0,1669 | 0,1633 |
| Q2_K_XL | 14,462 GB | 13,55 GB | 0,1939 | 0,1778 | 0,2014 | 0,2024 |
| IQ2_S | 13,386 GB | 12,47 GB | 0,2360 | 0,2220 | 0,2291 | 0,2569 |

Velocidad MTP en H200 con `IQ4_NL` PLE e `IQ3_XXS`: 1,14x en inglés, 1,20x en coreano, 1,28x en código y 1,20x en chat. La model card indica que en "doce tipos de texto" solo IQ3_M mantiene el liderazgo en el gráfico y las tres variantes más pequeñas quedan por detrás, con más detalles en `BENCHMARKS.md` y `accuracy-by-size.csv`. No se proporcionan resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): de 12,47 GB (IQ2_S) a 19,41 GB (IQ4_XS) en memoria GPU, sin contar el contexto ni la tabla n-gram que reside en memoria host (11,52 GB para IQ4_NL o 21,76 GB para Q8_0).
- GPU recomendadas: H200 (usada en los benchmarks de precisión y velocidad de la model card). Por tamaño, caben en GPUs de 24 GB (RTX 4090, A5000) con las variantes IQ3_S, IQ3_XXS, Q2_K_XL o IQ2_S; las variantes IQ3_M e IQ4_XS requieren más de 17-19 GB de VRAM.
- GPU de consumo: sí, en RTX 4090 (24 GB) o similares con cuantizaciones de 12-15 GB; con cuantizaciones inferiores a 14 GB cabe en GPUs de 16 GB.
- Opciones de despliegue: `llama.cpp` (llama-cli, llama-server, llama-mtmd-cli). El modelo base Qwen4-35B-A3B es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantización GGUF está orientada a `llama.cpp`.
- Latencia y throughput: no se proporcionan cifras absolutas de tokens por segundo, solo factores de aceleración MTP (1,14x-1,28x) en H200.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base, BF16) | 35,9B totales / 3B activos | 1.000.000 tokens | Apache-2.0 | Hugging Face (transformers, vLLM, SGLang) |
| Qwen4-35B-A3B-GSQ-RCO-GGUF (este) | 35,9B totales / 3B activos | 1.000.000 tokens (heredado del base) | Apache-2.0 | GGUF para llama.cpp |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B | no disponible | no disponible | Apache-2.0 (heredada) | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~35B con 3B activos y capacidades multimodales) en la información proporcionada. La comparativa principal es frente al modelo base sin cuantizar: la versión GGUF reduce el tamaño de ~72 GB (estimado en BF16 para 35,9B parámetros) a 13-20 GB según la variante, a cambio de una divergencia KL medible respecto al BF16.

## Limitaciones y advertencias

- La cuantización introduce divergencia respecto al modelo BF16, medida como KL media entre 0,0717 (IQ4_XS) y 0,2360 (IQ2_S); las variantes más pequeñas (IQ2_S, Q2_K_XL) muestran mayor degradación y, según la model card, las tres variantes más pequeñas quedan por detrás en el gráfico de doce tipos de texto.
- La salida greedy puede diferir cuando se activa la cabeza MTP (la model card advierte de que "greedy output can differ").
- La cabeza MTP está desactivada por defecto en `llama-server`; requiere flags específicos (`--spec-type draft-mtp --spec-draft-n-max 2`).
- La tabla n-gram debe residir en memoria host (11,52 GB o 21,76 GB adicionales), lo que incrementa los requisitos totales de memoria del sistema más allá de la VRAM.
- No se detallan sesgos conocidos, riesgos de alucinación ni limitaciones de idioma en la información proporcionada.
- Los idiomas soportados no están listados explícitamente; solo se verifica inglés, coreano y código en los benchmarks de velocidad.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar el archivo `LICENSE` y las asignaciones por tensor en `tensor-allocation/`.
- El tamaño del repositorio (132,4 GB) incluye múltiples variantes; descargar solo los archivos necesarios para evitar consumo excesivo de disco.
- Los benchmarks de precisión y velocidad se midieron en H200 con `llama.cpp` en una revisión concreta (`59b7165`); el rendimiento en otras GPUs o versiones de `llama.cpp` puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-gsq-rco-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Qwen Cloud (servicio gestionado del modelo base): https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Benchmark detallado (referenciado en la model card): BENCHMARKS.md y accuracy-by-size.csv dentro del repositorio
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
