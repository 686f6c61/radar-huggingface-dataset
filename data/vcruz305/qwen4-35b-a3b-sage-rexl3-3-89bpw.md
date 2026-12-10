# vcruz305/Qwen4-35B-A3B-SAGE-REXL3-3.89bpw

## Resumen

Qwen4-35B-A3B-SAGE-REXL3-3.89bpw es una cuantizacion en formato EXL3 (exllamav3) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario vcruz305. El modelo base es un transformer hibrido de tipo MoE (mixture of experts) con 40 capas que combina Gated DeltaNet y atencion dispersa QSA, 256 expertos enrutados con top-8 mas un experto compartido, codificador de vision ViT, cabeza especulativa MTP integrada y una tabla n-gram hasheada en BF16 sin cuantizar. La cuantizacion reduce el peso residente en GPU a 18,54 GiB (19,91 GB) a 3,89 bits por peso, lo que permite ejecutar el modelo completo con contexto nativo de 262K tokens en GPUs de 24 GB como la RTX 4090 o la RTX 3090.

El interes de esta ficha radica en que demuestra la viabilidad de servir un modelo MoE multimodal de gran contexto en hardware de consumo. El autor incluye una receta de despliegue especifica para RTX 4090 y DGX Spark, y reporta metricas de fidelidad frente al checkpoint BF16 original: 93,61 % de acuerdo top-1 y divergencia KL media de 0,0390. La tabla n-gram de 38,15 GiB se mantiene en RAM de host o se transmite desde NVMe, consumiendo cero VRAM.

La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, con soporte de ingles y multilingue. Cabe senalar que el metodo de cuantizacion SAGE es propietario y no esta publicado, lo que limita la reproducibilidad del proceso de cuantizacion aunque no el uso del artefacto resultante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: hibrido de 40 capas Gated DeltaNet + QSA sparse full-attention, MoE con 256 expertos enrutados top-8 + 1 compartido, ViT multimodal, cabeza MTP especulativa |
| Parametros totales | 9.951.848.944 (segun safetensors del repo); el nombre comercial indica 35B-A3B, discrepancia no aclarada en la model card |
| Parametros activos | top-8 de 256 expertos enrutados + 1 compartido (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 262.144 tokens nativo; hasta 1.048.576 tokens segun la model card |
| Tipos de cuantizacion | EXL3 a 3,89 bits por peso (valores K variables por tensor, autodescriptivos en el trellis); tabla n-gram en BF16 sin cuantizar |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), 3 shards de tronco + parche MTP + ngram_embedding.safetensors |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida poco comun: de las 40 capas, 30 son de atencion lineal Gated DeltaNet con estado recurrente fijo de aproximadamente 0,10 GiB por slot que no crece con el contexto, y 10 son capas QSA de atencion completa dispersa. A esto se suma una cabeza MTP (multi-token prediction) para decodificacion especulativa y un codificador de vision ViT que habilita la entrada image-text-to-text. La capa MoE contiene 256 expertos enrutados con activacion top-8 mas un experto compartido siempre activo.

La cuantizacion SAGE es un metodo de precision mixta propietario del autor, no publicado, aplicado sobre EXL3. Cada tensor EXL3 lleva su propio valor K en el trellis, de modo que los kernels lo leen al cargar. La tabla n-gram hasheada (PLE, probablemente positional/lookup embedding) se mantiene en BF16 sin cuantizar y reside en host. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base dentro de la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 262K nativo, 1M extendido).
- Procesamiento multimodal image-text-to-text mediante codificador ViT integrado.
- Razonamiento multi-paso y soporte de agentes, segun el pipeline declarado.
- Decodificacion especulativa nativa mediante cabeza MTP, que acelera la generacion.
- Capacidades multilingues (ingles y otros idiomas, sin listado exhaustivo).
- Aprovechamiento de tabla n-gram hasheada para mejorar la prediccion de tokens frecuentes.
- No se documenta explicitamente soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: el contexto de 262K tokens permite procesar contratos, informes o expedientes completos con figuras incrustadas en una sola pasada, algo inviable en modelos de contexto corto.
- Asistente de atencion al cliente multimodal: puede gestionar conversaciones multi-turno largas y recibir capturas de pantalla o fotos del producto, manteniendo coherencia gracias al estado recurrente de las capas Gated DeltaNet.
- Procesamiento de imagenes medicas o tecnicas con descripcion textual: el pipeline image-text-to-text permite generar informes descriptivos a partir de imagenes junto con contexto textual de historial.
- Despliegue en estacion de trabajo con RTX 4090: con 18,54 GiB de pesos y KV en Q4, cabe en 24 GB y permite servir el modelo localmente sin infraestructura de datacenter.
- Investigacion sobre cuantizacion extrema: sirve como referencia para estudiar la degradacion de un MoE multimodal a 3,89 bpw, con metricas de KLD y acuerdo top-1 publicadas.
- Generacion aumentada por recuperacion (RAG) sobre corpus grandes: la ventana de 1M tokens en GPUs de 32 GB o DGX Spark permite inyectar muchos documentos sin trocear.
- Prototipado de agentes con entrada visual: la combinacion de vision, contexto largo y decodificacion especulativa lo hace adecuado para bucles agente que alternan capturas de pantalla y razonamiento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Acuerdo top-1 (vs. BF16 fuente) | 93,61 % |
| KLD media (vs. BF16 fuente) | 0,0390 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas son de fidelidad frente al checkpoint original, calculadas con logits en float64 y vocabulario completo.

## Requisitos de hardware

- VRAM de pesos: 18,54 GiB con vision, 17,71 GiB solo texto.
- Estado GDN/conv y scratch fijo: aproximadamente 1,75 GiB adicionales por slot activo.
- KV cache Q4: 7.744 B/token (0,95 GiB a 131K, 1,89 GiB a 262K, 7,56 GiB a 1M).
- KV cache Q8: 12.012 B/token (1,47 GiB a 131K, 2,93 GiB a 262K, 11,73 GiB a 1M).
- KV cache FP16: 23.232 B/token (2,84 GiB a 131K, 5,67 GiB a 262K, 22,69 GiB a 1M).
- RTX 4090 / RTX 3090 (24 GB): contexto maximo aproximado de 339K en Q4 y 219K en Q8; hasta 450K en Q4 solo texto.
- RTX 5090 (32 GB): 1M+ en Q4, aproximadamente 917K en Q8, 470K en FP16.
- RTX 6000 Ada / L40S (48 GB): 1M+ en FP16, Q8 y Q4.
- DGX Spark (96 GB): 1M+ en cualquier formato, con tabla n-gram en RAM.
- Tabla n-gram: 38,15 GiB en host RAM o streaming desde NVMe, cero VRAM.
- Despliegue: exllamav3 (libreria nativa del formato); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SAGE-REXL3-3.89bpw | 9.951.848.944 (segun safetensors) | 262K nativo / 1M | EXL3 3,89 bpw | Apache 2.0 | Esta ficha; requiere exllamav3 |
| Qwen/Qwen4-35B-A3B (BF16) | 35B-A3B (nominal) | 262K / 1M | BF16 | Apache 2.0 | Modelo fuente, sin cuantizar; no cabe en 24 GB |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de otros modelos comparables en la informacion |

## Limitaciones y advertencias

- El metodo de cuantizacion SAGE es propietario y no publicado; no es posible reproducir el proceso, solo usar el artefacto.
- Discrepancia entre el nombre comercial (35B-A3B) y los parametros reales en safetensors (9.951.848.944); conviene verificar el conteo antes de dimensionar infraestructura.
- La tabla n-gram de 38,15 GiB exige host con RAM suficiente o almacenamiento NVMe rapido; en equipos con poca RAM el streaming puede degradar la latencia.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de veracidad.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas: solo se declaran ingles y multilingue sin listado; el rendimiento en castellano no esta verificado.
- El contexto de 1M tokens solo es viable en GPUs de 32 GB o superiores y con KV en Q4; en 24 GB el limite practico baja a aproximadamente 339K.
- Dependencia de exllamav3: no hay soporte declarado para otros runtimes, lo que limita la portabilidad.
- Uso comercial permitido por Apache 2.0, pero la licencia del modelo base debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vcruz305/Qwen4-35B-A3B-SAGE-REXL3-3.89bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de serving (RTX 4090 y DGX Spark): https://github.com/vcruz305/Qwen4-35B-A3B-SAGE-EXL3-recipe
