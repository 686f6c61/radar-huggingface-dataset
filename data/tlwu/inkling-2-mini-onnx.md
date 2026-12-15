# tlwu/Inkling-2-Mini-ONNX

## Resumen

Inkling-2-Mini-ONNX es una colección de paquetes cuantizados en formato ONNX Runtime GenAI del modelo base Inkling-2-Mini, publicada por el usuario tlwu. El modelo original lo desarrolla Thinking Machines y esta ficha se centra en la variante ONNX preparada para ejecutarse en GPUs NVIDIA CUDA con una ventana de contexto de 256K tokens. La colección integra además DFlash2, un mecanismo de decodificación especulativa por difusión de bloques en paralelo, con un drafter de 5 capas cuantizado en INT4.

El paquete está orientado a despliegue en producción sobre ONNX Runtime GenAI, con un único grafo objetivo (`model_int8kv.onnx`) que incluye escalas INT8 por canal calibradas para la caché KV, y que puede transformarse dinámicamente en memoria a FP16, BF16, INT8 o formatos mixtos mediante configuración. El repositorio pesa 135,2 GB y agrupa 7 variantes de cuantización (GGUF, EXL3) con perfiles de ejecución automáticos para GPUs desde 12 GB hasta más de 48 GB.

Con 26.070.390.272 parámetros totales según los metadatos del Hub, se trata de un modelo de tipo MoE (mezcla de expertos) con activación parcial, pensado para cargas conversacionales y de razonamiento con tool calling. Su relevancia actual radica en que permite ejecutar un modelo de ~26B parámetros en GPUs de consumo (RTX 5090 de 32 GB, y con cuantizaciones agresivas incluso en 12-24 GB) manteniendo contexto de 256K y velocidades de decodificación superiores a 350 tokens por segundo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con decodificación especulativa DFlash2 (difusión de bloques en paralelo) |
| Parámetros totales | 26.070.390.272 |
| Parámetros activos | No disponible (la model card indica MoE con 44/48 o 34/48 expertos activos según cuantización, pero no el número exacto de parámetros activos) |
| Longitud de contexto | 256.000 tokens |
| Tipos de cuantización | GGUF (UD-IQ4_XS, UD-Q3_K_XL, UD-Q4_K_M), EXL3 (2.60, 3.10, 3.60, 4.10 bpw), NVFP4 en capas MoE, INT8 KV calibrado, FP16 KV, BF16, k8v4, nvfp4_g16, int8_g64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model_int8kv.onnx), GGUF, EXL3 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de tipo mezcla de expertos (MoE), con capas de atención, cabeza LM y embeddings diferenciados. La model card detalla que las variantes GGUF usan 44/48 expertos en NVFP4 más 4 expertos en formatos Q5_K/Q4_K/IQ4_XS, mientras que las variantes EXL3 emplean distintos niveles de bits por peso (bpw) para MoE, atención, cabeza LM y embeddings. El modelo incorpora operadores específicos de ONNX Runtime como `com.microsoft::AttentionResidual`, `com.microsoft::GatedLowRankUpdate`, `com.microsoft::PackedAttentionProjection` y `com.microsoft::PagedAttention` con posición relativa, lo que sugiere mecanismos de atención con memoria paged y actualizaciones de bajo rango en las capas.

La innovación técnica principal es la integración de DFlash2, un esquema de decodificación especulativa por difusión de bloques en paralelo. El drafter es un modelo de 5 capas cuantizado en INT4 con `block_size = 8`, `max_draft_tokens = 7` y `sliding_window = 2048`. El sistema soporta decodificación greedy y muestreo estocástico nativo a través de la API del motor GenAI. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 256K tokens.
- Razonamiento y resolución de problemas de código: la model card reporta resultados en LiveCodeBench v6 (hasta 82,29% con 144/175 en la variante UD-IQ4_XS).
- Evaluación de conocimiento general y profesional mediante MMLU-Pro (hasta 85,50% en 200 preguntas con la variante UD-IQ4_XS a 8K de contexto).
- Decodificación especulativa con DFlash2: generación acelerada mediante borrador de bloques en paralelo con ventana deslizante de 2048 tokens.
- Soporte de cuantización dinámica de caché KV: transformación en memoria entre FP16, BF16, INT8 por canal calibrado, k8v4, nvfp4_g16 e int8_g64.
- Perfiles de ejecución automáticos para GPUs de 12 GB a 48+ GB, con reescritura en memoria del grafo `model_int8kv.onnx` a FP16 KV cuando hay VRAM suficiente.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el motor ONNX Runtime GenAI.
- No se documenta explícitamente soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistente conversacional de contexto largo: el modelo mantiene conversaciones multi-turno de hasta 256K tokens, adecuado para atención al cliente o asistentes personales que necesitan recordar interacciones extensas sin truncar el historial.
- Generación de código asistida en IDE: con resultados de 82,29% en LiveCodeBench v6 y decodificación superior a 360 tok/s en RTX 5090, puede integrarse en extensiones de autocompletado o revisión de código en tiempo real.
- Evaluación y razonamiento sobre documentos extensos: la ventana de 256K permite procesar informes, contratos o bases de código completas en una sola pasada, útil para análisis legal, financiero o de auditoría técnica.
- Despliegue en estaciones de trabajo con GPU de consumo: las variantes EXL3 de 2,60 bpw (9,26 GiB de pesos activos) y GGUF UD-Q3_K_XL (13,10 GiB) permiten ejecutar el modelo en GPUs de 12-24 GB, habilitando prototipado local sin infraestructura de servidor.
- Servicio de inferencia de alto rendimiento con ONNX Runtime GenAI: la combinación de grafo único `model_int8kv.onnx`, perfiles automáticos y DFlash2 permite servir el modelo con TTFT inferior a 0,7 s y más de 360 tok/s de decodificación en RTX 5090.
- Pipeline de generación con muestreo estocástico: la API del motor GenAI soporta decodificación greedy y muestreo nativo con DFlash2, adecuado para aplicaciones creativas o de generación diversa donde se requiere control de temperatura y top-p.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 7 variantes con métricas de KLD, MMLU-Pro y throughput, lo que permite seleccionar el punto de equilibrio entre calidad y recursos para un hardware concreto.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en RTX 5090 de 32 GB:

| Variante | KLD (FP16 / INT8 KV) | MMLU-Pro 200 (INT8 KV, 8K) | MMLU-Pro 200 (FP16 KV, 4K) | LiveCodeBench v6 (256K) | Decode TPS (8K) | TTFT (8K) |
|---|---|---|---|---|---|---|
| GGUF-UD-IQ4_XS | 0,0197 / 0,0356 | 85,50% (171/200) | 83,00% (166/200) | 82,29% (144/175) | 373,59 | 0,671 s |
| GGUF-UD-Q3_K_XL | 0,0363 / 0,0486 | 83,50% (167/200) | 79,50% (159/200) | 77,71% (136/175) | 388,81 | 0,698 s |
| GGUF-UD-Q4_K_M | 0,0166 / 0,0438 | 83,50% (167/200) | 82,00% (164/200) | No disponible | 365,70 | 0,698 s |
| EXL3-4.10bpw | 0,0266 / 0,0487 | 83,50% (167/200) | 81,00% (162/200) | 80,57% (141/175) | 303,94 | 1,217 s |
| EXL3-3.60bpw | 0,0336 / 0,0443 | 83,00% (166/200) | 82,00% (164/200) | 80,00% (140/175) | 261,37 | 1,234 s |
| EXL3-3.10bpw | 0,0507 / 0,0656 | 82,50% (165/200) | 83,50% (167/200) | No disponible | 301,35 | 1,222 s |
| EXL3-2.60bpw | 0,1024 / 0,1142 | 82,00% (164/200) | 82,00% (164/200) | No disponible | 275,59 | 1,226 s |

La model card indica además que la variante GGUF-UD-Q3_K_XL obtuvo 83,00% (166/200) en `mmlu_pro_800_prompts.jsonl` con límite de 4K y 429,79 tok/s, coincidiendo con el resultado de 8K INT8 KV y con la línea base previa en RTX 4090 (83,50%-84,00%).

## Requisitos de hardware

- VRAM estimada para inferencia: entre 9,26 GiB (EXL3 2,60 bpw) y 15,87 GiB (GGUF-UD-Q4_K_M) de pesos activos en disco. El pico de VRAM con caché KV INT8 a 256K en RTX 5090 se sitúa entre 19,76 y 26,92 GiB.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB) como referencia de benchmarks; perfiles automáticos para GPUs de 12 GB a 48+ GB, tanto discretas como integradas. En GPUs de 12-24 GB se ejecuta con INT8 KV calibrado; a partir de 32 GB se reescribe el grafo a FP16 KV.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) con todas las variantes; en GPUs de 12-24 GB con las variantes EXL3 2,60-3,60 bpw y GGUF UD-Q3_K_XL.
- Opciones de despliegue: ONNX Runtime GenAI (formato nativo del repo), con compatibilidad de endpoints; las variantes GGUF y EXL3 son compatibles con llama.cpp y ExLlamaV3 respectivamente, según los modelos base referenciados.
- Latencia y throughput estimados: TTFT de 0,671-1,234 s y decodificación de 261-388 tok/s en RTX 5090 según variante y formato de caché KV.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los modelos base referenciados (thinkingmachines/Inkling-2-Mini, incoai/Inkling-2-Mini-DFlash2, unsloth/Inkling-2-Mini-GGUF, turboderp/Inkling-2-Mini-exl3) son variantes del mismo modelo en otros formatos, no alternativas de otras familias.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no se documenta explícitamente; como modelo de lenguaje de 26B parámetros, es esperable un riesgo no despreciable en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: la ventana es de 256K tokens, pero no se especifican los idiomas soportados ni si el rendimiento es homogéneo entre ellos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios.
- Caveats para producción: el repo pesa 135,2 GB y agrupa 7 variantes; es necesario seleccionar la variante adecuada al hardware. El grafo `model_int8kv.onnx` requiere transformación dinámica en memoria para FP16 KV, y las gráficas FP16 sin calibrar rechazan la transformación estática PER_CHANNEL INT8. El drafter DFlash2 tiene ventana deslizante de 2048 tokens, lo que puede afectar la decodificación especulativa en contextos muy largos. No se documenta soporte de tool calling, agentes ni visión, por lo que su idoneidad para esos casos debe validarse empíricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tlwu/Inkling-2-Mini-ONNX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Variante GGUF: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Variante EXL3: https://huggingface.co/turboderp/Inkling-2-Mini-exl3
- Issues de ONNX Runtime referenciados en la model card: https://github.com/microsoft/onnxruntime/issues/34371 y https://github.com/microsoft/onnxruntime/issues/34499
