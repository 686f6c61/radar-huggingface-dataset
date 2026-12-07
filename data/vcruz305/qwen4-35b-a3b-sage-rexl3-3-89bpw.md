# vcruz305/Qwen4-35B-A3B-SAGE-REXL3-3.89bpw

## Resumen

Qwen4-35B-A3B-SAGE-REXL3-3.89bpw es una cuantización EXL3/REXL3 del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario vcruz305. El pack reduce el checkpoint BF16 original a 3,89 bits por peso mediante un método propietario denominado SAGE, no publicado, con el objetivo de que un modelo MoE multimodal con arquitectura híbrida quepa íntegramente en GPUs de consumo de 24 GB manteniendo contexto nativo de 262K tokens y capacidad de escalar hasta 1M.

El modelo base combina 40 capas híbridas Gated DeltaNet y QSA (sparse full-attention), un MoE con 256 expertos enrutados top-8 más un experto compartido, un encoder de visión ViT, una cabeza especulativa MTP integrada y una tabla n-gram hasheada en BF16 sin cuantizar que reside en host. La cuantización declara una huella residente en GPU de 18,54 GiB (19,91 GB) y una calidad medida de 93,61% de acuerdo top-1 y KLD media de 0,0390 frente al checkpoint BF16 de origen.

Es relevante para desarrolladores que necesiten desplegar un modelo multimodal de razonamiento y código con ventana de contexto muy larga en hardware asequible (RTX 4090, RTX 3090, RTX 5090 o DGX Spark), a costa de asumir que el método de cuantización no es auditable ni reproducible y que el pack depende de la librería exllamav3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: transformer híbrido de 40 capas (Gated DeltaNet + QSA sparse full-attention) con MoE, encoder ViT y cabeza MTP especulativa |
| Parametros totales | 9.951.848.944 (según safetensors del pack); el nombre del modelo base indica 35B-A3B |
| Parametros activos | 3B (indicado por el sufijo A3B del modelo base); top-8 de 256 expertos enrutados más 1 experto compartido |
| Longitud de contexto | 262.144 tokens nativo; hasta 1.048.576 tokens de forma nativa |
| Tipos de cuantizacion | EXL3 a 3,89 bpw (mixed-precision SAGE, valores K variables por tensor); tabla n-gram hasheada en BF16 sin cuantizar |
| Idiomas soportados | Inglés y multilingüe (según etiquetas del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3/trellis) para exllamav3; 3 shards de tronco + parche del mixer MTP + `ngram_embedding.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 40 capas que alterna 30 capas de atención lineal Gated DeltaNet (estado recurrente/conv fijo de ~0,10 GiB por slot, que no crece con el contexto) con 10 capas de atención completa dispersa QSA y 1 capa MTP. La parte MoE usa 256 expertos enrutados con top-8 más un experto compartido, lo que explica el desacoplamiento entre parámetros totales y activos. Incluye un encoder de visión ViT para entrada image-text-to-text, una cabeza MTP integrada para decodificación especulativa y una tabla de embeddings n-gram hasheada que se mantiene en BF16 sin cuantizar y se sirve desde host (NVMe o RAM), consumiendo 0 bytes de VRAM.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF/DPO). La innovación del pack es la cuantización SAGE, un método mixto propietario para EXL3 cuyo algoritmo no está publicado, con valores K distintos por tensor autodescritos en la trellis. La calidad declarada frente al BF16 de origen es de 93,61% de acuerdo top-1 y KLD media de 0,0390, calculada con logits en float64 sobre vocabulario completo.

## Capacidades

- Generación de texto conversacional multi-turno con contexto nativo de 262K tokens y hasta 1M.
- Razonamiento y matemáticas (el modelo base es de la familia Qwen, orientada a tareas de razonamiento).
- Generación de código, aunque no se detallan benchmarks específicos en la información disponible.
- Procesamiento multimodal image-text-to-text mediante encoder ViT.
- Decodificación especulativa integrada vía cabeza MTP, que acelera la inferencia.
- Capacidad multilingüe declarada, con inglés como idioma principal.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte explícito de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo: el modelo puede mantener conversaciones multi-turno con documentos extensos gracias a sus 262K tokens nativos y hasta 1M, con caché KV en Q4 de solo 1,89 GiB a 262K.
- Análisis de documentos e imágenes combinados: el encoder ViT y el pipeline image-text-to-text permiten extraer información de capturas, diagramas o PDFs escaneados junto con texto.
- Despliegue en estaciones de trabajo con RTX 4090 o RTX 3090: con 18,54 GiB de pesos residentes y caché Q4, cabe en 24 GB de VRAM a contexto completo de 262K, lo que habilita prototipado local sin clúster.
- Servicio de generación de código en local: la arquitectura MoE con 3B activos reduce el coste por token, adecuado para autocompletado y revisión en entornos con requisitos de privacidad.
- Razonamiento sobre repositorios o bases de código: la ventana de 1M tokens en GPUs de 32 GB o superiores permite ingerir árboles de proyecto completos en una sola pasada.
- Investigación y evaluación de cuantizaciones: el pack sirve como referencia reproducible para medir el impacto de EXL3 a 3,89 bpw frente al BF16, con métricas de KLD y acuerdo top-1 publicadas.
- Inferencia en DGX Spark o GPUs de 48-96 GB: permite servir el modelo a FP16 de KV hasta 1M de contexto con la tabla n-gram en RAM.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización frente al checkpoint BF16 de origen, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K).

| Métrica | Valor |
|---|---:|
| Acuerdo top-1 (greedy) | 93,61% |
| KLD media (float64, vocabulario completo) | 0,0390 |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM de pesos: 18,54 GiB (19,91 GB) con visión; 17,71 GiB en modo solo texto.
- VRAM adicional: ~1,75 GiB fijos de estado GDN/conv y scratch de runtime para un slot activo.
- Caché KV a 262K: 1,89 GiB en Q4, 2,93 GiB en Q8, 5,67 GiB en FP16 (incluye MTP y plano QSA).
- Caché KV a 1M: 7,56 GiB en Q4, 11,73 GiB en Q8, 22,69 GiB en FP16.
- Sidecar n-gram: 38,15 GiB en BF16 servidos desde NVMe o RAM, 0 bytes de VRAM.
- RTX 4090 / RTX 3090 (24 GB): contexto máximo ~339K en Q4 y ~219K en Q8; ~450K en Q4 solo texto.
- RTX 5090 (32 GB): 1M+ en Q4, ~917K en Q8, ~470K en FP16.
- RTX 6000 Ada / L40S (48 GB): 1M+ en FP16, Q8 y Q4.
- DGX Spark (96 GB): 1M+ en FP16 con tabla n-gram en RAM.
- Despliegue: exclusivamente exllamav3 (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SAGE-REXL3-3.89bpw | 9,95B en safetensors (base 35B-A3B) | 262K nativo, hasta 1M | EXL3 3,89 bpw | Apache 2.0 | Hugging Face, requiere exllamav3 |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, 3B activos | 262K nativo, hasta 1M | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 35B totales, 3B activos | Según implementación | 4-8 bits típicos | Apache 2.0 | Depende del publicador |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El método de cuantización SAGE es propietario y no está publicado, por lo que no es auditable ni reproducible de forma independiente.
- La pérdida de fidelidad es medible: 93,61% de acuerdo top-1 implica que aproximadamente 6 de cada 100 tokens greedy difieren del BF16, con KLD media de 0,0390.
- Dependencia total de exllamav3: no hay pesos GGUF ni compatibilidad declarada con vLLM, llama.cpp, Ollama o TGI, lo que limita el despliegue en infraestructura estándar.
- El sidecar n-gram de 38,15 GiB debe residir en NVMe o RAM; sin él, el comportamiento del modelo puede degradarse y el rendimiento depende del ancho de banda de almacenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.
- Riesgo de alucinación inherente a modelos generativos; no se documentan evaluaciones de sesgo ni de seguridad.
- Idiomas declarados: inglés y multilingüe sin detalle; el rendimiento en castellano no está verificado.
- La licencia Apache 2.0 del pack hereda la del modelo base, pero conviene verificar las condiciones del checkpoint Qwen original para uso comercial.
- El contexto de 1M en GPUs de 24 GB solo es viable en modo texto y con caché Q4, con muy poco margen de VRAM.

## Enlaces

- Pack cuantizado: https://huggingface.co/vcruz305/Qwen4-35B-A3B-SAGE-REXL3-3.89bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de serving (RTX 4090 y DGX Spark): https://github.com/vcruz305/Qwen4-35B-A3B-SAGE-EXL3-recipe
