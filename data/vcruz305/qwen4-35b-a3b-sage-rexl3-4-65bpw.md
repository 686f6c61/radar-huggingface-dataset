# vcruz305/Qwen4-35B-A3B-SAGE-REXL3-4.65bpw

## Resumen

Qwen4-35B-A3B-SAGE-REXL3-4.65bpw es una cuantización de precisión mixta del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario vcruz305. Emplea el método propietario SAGE sobre el formato EXL3 (ExLlamaV3) a 4,65 bits por peso, con el objetivo de hacer viable el despliegue del modelo completo en GPUs de consumo de 32 GB (RTX 5090) y en un único DGX Spark manteniendo la ventana de contexto nativa de 262.144 tokens.

El modelo base es un transformer híbrido de tipo MoE con 40 capas que combina Gated DeltaNet con atención dispersa QSA, 256 expertos enrutados con top-8 más un experto compartido, codificador visual y cabeza especulativa MTP. La cuantización reduce el peso residente en GPU a 21,81 GiB, mientras que la tabla n-gram hasheada permanece en BF16 sin cuantizar (38,15 GiB) y se transmite desde NVMe o RAM del host, sin consumir VRAM discreta.

Es relevante porque demuestra que un MoE multimodal de gran contexto puede ejecutarse en hardware de consumo con una degradación de calidad medida y acotada: 93,70% de acuerdo top-1 y KLD media de 0,0290 frente al checkpoint BF16 original. La receta de servicio y las métricas publicadas permiten evaluar el compromiso calidad/hardware antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: 40 capas híbridas Gated DeltaNet + QSA (atención dispersa full-attention), MoE con 256 expertos enrutados top-8 + 1 compartido, codificador visual ViT, cabeza MTP y tabla n-gram hasheada |
| Parametros totales | 11.705.919.984 (según safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | EXL3 con método SAGE a 4,65 bits por peso; tabla n-gram en BF16 sin cuantizar |
| Idiomas soportados | inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 trellis), 3 shards de tronco + parche MTP + ngram_embedding.safetensors |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida de 40 capas que alterna Gated DeltaNet (estado recurrente lineal) con capas QSA de atención completa dispersa, lo que reduce el coste del caché KV a solo 10 capas de atención completa más una capa MTP. La capa MoE contiene 256 expertos enrutados con activación top-8 y un experto compartido, e incorpora un codificador visual para entrada image-text-to-text. Además incluye una cabeza MTP (multi-token prediction) para decodificación especulativa y una tabla de embeddings n-gram hasheada en BF16 que actúa como memoria léxica externa.

La cuantización SAGE es un método de precisión mixta propietario del autor, no publicado, aplicado sobre el formato EXL3. Los tensores usan distintos valores de K en la trellis, autodescriptivos en carga. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Procesamiento multimodal image-text-to-text mediante codificador ViT integrado.
- Razonamiento y matemáticas heredados del modelo base Qwen4-35B-A3B.
- Generación de código y soporte de tool calling / function calling (según la model card upstream, compatible con Transformers, vLLM, SGLang y TokenSpeed).
- Capacidades de agente y razonamiento multi-paso.
- Decodificación especulativa mediante cabeza MTP integrada.
- Soporte multilingüe (inglés y otros idiomas).
- Memoria n-gram hasheada para recuperación léxica en contexto largo.

## Casos de uso

- Asistente conversacional de contexto largo: con 262.144 tokens puede mantener conversaciones multi-turno sobre documentos extensos, manuales o bases de código sin truncar, usando el caché KV Q4 para ajustar la VRAM.
- Análisis de documentos e imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o PDFs escaneados junto con texto de contexto largo en una sola pasada.
- Generación de código en producción: el soporte de tool calling y la compatibilidad con vLLM/SGLang permiten integrarlo en pipelines de CI/CD para revisión, generación de tests o autocompletado con contexto de repositorio completo.
- Agentes autónomos multi-paso: la cabeza MTP acelera la decodificación especulativa, lo que reduce la latencia en bucles de razonamiento con múltiples llamadas a herramientas.
- Despliegue local en estación de trabajo: con 21,81 GiB residentes cabe en una RTX 5090 de 32 GB y permite contexto completo con KV Q4, Q8 o FP16, útil para desarrollo sin dependencia de la nube.
- Servicio en un único DGX Spark: la configuración con tabla n-gram en RAM y KV FP16 permite servir el modelo completo a 262K tokens en un nodo compacto.
- Procesamiento por lotes de documentos multilingües: el soporte multilingüe y el contexto largo permiten clasificar, resumir o extraer entidades de lotes grandes de texto en una sola ejecución.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente al checkpoint BF16 de Qwen/Qwen4-35B-A3B (logits en float64, vocabulario completo):

| Metrica | Valor |
|---|---:|
| Acuerdo top-1 | 93,70% |
| KLD media | 0,0290 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM de pesos residentes en GPU: 21,81 GiB (23,42 GB) en 3 shards de tronco más parche MTP.
- Tabla n-gram BF16: 38,15 GiB (40,96 GB) en host, transmitida desde NVMe por defecto o retenida en RAM con `EXL3_NGRAM_STREAM=0` en hosts con 64 GB o más; no consume VRAM discreta.
- Caché KV de atención completa (10 capas QSA + 1 MTP): ~6.195 B/token en Q4, ~11.827 B/token en Q8 y 22.528 B/token en FP16, más ~0,25 GiB fijos de estado GDN/conv y ~1,5 GiB de scratch de runtime.
- RTX 4090 / 3090 (24 GB): pesos residentes y hasta 64K de contexto con KV Q4.
- RTX 5090 (32 GB): contexto completo de 262K con KV Q4 (~25,1 GiB totales), Q8 (~26,4 GiB) o FP16 (~29,1 GiB).
- 48 GB o más / 1x DGX Spark: contexto completo con KV FP16 y tabla n-gram en RAM (~29,1 GiB).
- Despliegue mediante ExLlamaV3 (librería exllamav3); el modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantización requiere EXL3.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B-A3B (nombre comercial) | 262.144 | BF16 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-SAGE-REXL3-4.65bpw | 11,7B en safetensors | 262.144 | EXL3 4,65 bpw | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación: 93,70% de acuerdo top-1 implica que aproximadamente 6 de cada 100 tokens greedy difieren del modelo BF16; el KLD de 0,0290 refleja la divergencia de distribución.
- El método SAGE no está publicado, lo que dificulta auditar o reproducir el proceso de cuantización.
- La tabla n-gram BF16 de 38,15 GiB debe residir en NVMe o RAM del host; en hosts con menos de 64 GB de RAM el streaming desde disco puede añadir latencia.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de sesgo o alucinación para esta cuantización.
- El soporte de idiomas declarado es inglés y multilingüe sin detalle de cobertura; el rendimiento en idiomas distintos del inglés no está verificado.
- Requiere ExLlamaV3; no es directamente cargable en vLLM, SGLang o llama.cpp sin conversión.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base para condiciones adicionales.
- El repositorio tiene pocas descargas (241) y likes (2), por lo que la validación comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vcruz305/Qwen4-35B-A3B-SAGE-REXL3-4.65bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de servicio (RTX 4090 y DGX Spark): https://github.com/vcruz305/Qwen4-35B-A3B-SAGE-EXL3-recipe
- Qwen Cloud: https://www.qwencloud.com
- Blog de Qwen: https://qwen.ai/blog
