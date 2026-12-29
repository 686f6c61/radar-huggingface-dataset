# vcruz305/Qwen4-35B-A3B-SAGE-REXL3-3.89bpw

## Resumen

`vcruz305/Qwen4-35B-A3B-SAGE-REXL3-3.89bpw` es una cuantización en formato EXL3/REXL3 de 3.89 bits por peso del modelo multimodal `Qwen/Qwen4-35B-A3B`, publicada por el usuario vcruz305. El modelo base es un MoE híbrido de 40 capas que combina Gated DeltaNet (atención lineal recurrente) y QSA (atención completa dispersa), con 256 expertos enrutados top-8 más un experto compartido, codificador visual ViT y cabeza MTP para decodificación especulativa. La cuantización emplea el método propietario SAGE, desarrollado por el autor y no publicado, que aplica precisión mixta sobre los tensores lineales residentes en GPU.

Su relevancia práctica es la reducción del footprint: los pesos residentes en dispositivo ocupan 18,54 GiB (19,91 GB), lo que permite ejecutar el modelo con contexto completo de 262K tokens (KV en Q4) en GPUs de 24 GB como la RTX 4090 o la RTX 3090, y hasta 1M de contexto en GPUs de 32 GB o superiores. La tabla de n-gramas con hash (`ngram_embedding.safetensors`, 38,15 GiB en BF16 sin cuantizar) se mantiene fuera de la VRAM de la GPU, transmitiéndose desde NVMe o alojándose en RAM del host.

Frente al checkpoint BF16 de origen, el autor reporta un 93,61 % de coincidencia top-1 en decodificación greedy y una divergencia KL media de 0,0390, métricas que el propio autor publica sin verificación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4MoeForConditionalGeneration`: 40 capas híbridas Gated DeltaNet + QSA (atención completa dispersa), MoE con 256 expertos enrutados top-8 + 1 experto compartido, codificador visual ViT, cabeza MTP y tabla n-gram con hash (PLE) |
| Parametros totales | no disponible (el alcance del recuento de parámetros no está verificado; el tamaño del repo es de 60,9 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos, hasta 1.048.576 tokens |
| Tipos de cuantizacion | EXL3/REXL3 con precisión mixta SAGE a 3,89 bits por peso (distintos valores de K por tensor, autodescriptivos en el trellis); tabla n-gram en BF16 sin cuantizar |
| Idiomas soportados | Inglés y multilingüe (según los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), librería `exllamav3` |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un MoE híbrido de 40 capas: 30 capas de Gated DeltaNet con atención lineal recurrente (estado recurrente y de convolución fijo de ~0,10 GiB por slot, independiente de la longitud de contexto) y 10 capas de QSA con atención completa dispersa, más 1 capa MTP. El MoE dispone de 256 expertos enrutados con top-8 y 1 experto compartido. Incluye un codificador visual ViT, una cabeza MTP integrada para decodificación especulativa y una tabla PLE de n-gramas con hash que permanece en BF16 sin cuantizar. Las capas de atención completa usan `num_key_value_heads=2` y `head_dim=256`, con un plano de claves del indexador QSA agrupado de 704 B/token.

Esta ficha no describe el entrenamiento del modelo base (datos, número de tokens, RLHF/DPO), porque la información disponible solo cubre la cuantización. El único dato de entrenamiento o ajuste relevante es el procedimiento de cuantización: el método SAGE del autor, no publicado, que aplica precisión mixta sobre los tensores lineales EXL3 y deja intacta la tabla n-gram en BF16. Como innovaciones técnicas destacables del pack: kernels EXL3 que leen el valor de K desde cada tensor trellis al cargar, parche mezclador MTP (`mtp_hyper_connection_mixer_patch.safetensors`) y sidecar de n-gramas transmitido desde NVMe sin consumir VRAM.

## Capacidades

- Generación de texto conversacional multilingüe (inglés y multilingüe según metadatos).
- Comprensión de imagen y texto (`image-text-to-text`) mediante el codificador visual ViT.
- Razonamiento y matemáticas (heredados del modelo base; sin datos de benchmark específicos del pack).
- Razonamiento de múltiples pasos y soporte de agentes (inherente a la arquitectura del modelo base; no se detalla en la model card).
- Decodificación especulativa mediante la cabeza MTP integrada, con contribución a la caché KV de 1/11 del total.
- Atención de contexto largo: hasta 262K tokens nativos y hasta 1M con las configuraciones adecuadas.
- Memoria de n-gramas PLE de vocabulario hash sin cuantizar, incorporada como componente del modelo.

## Casos de uso

- Asistente multimodal en estación de trabajo con GPU de 24 GB: el pack ocupa 18,54 GiB en dispositivo (17,71 GiB sin visión), por lo que en una RTX 4090 o RTX 3090 quedan ~4 GiB para KV en Q4 y estado recurrente (~1,75 GiB), permitiendo conversaciones de imagen+texto con ~339K tokens de contexto en Q4.
- Atención al cliente multilingüe de contexto largo: la ventana nativa de 262K tokens permite mantener historiales y documentos de referencia extensos sin trocear la conversación, con KV en Q4 (1,89 GiB a 262K).
- Análisis documental de larga duración en DGX Spark o GPU de 96 GB: la configuración de 1M de contexto en FP16 (43,0 GiB de KV+pesos) con la tabla n-gram en RAM del host permite resumir o consultar corpora de gran tamaño.
- Servicio de inferencia en producción con ExLlamaV3: los kernels EXL3 autodescriptivos permiten cargar el pack en `exllamav3` y servir peticiones con la cabeza MTP para reducir latencia por token mediante decodificación especulativa.
- Evaluación comparativa de cuantizaciones: sirve como referencia para comparar calidad de cuantizaciones EXL3/REXL3 de Qwen4 frente al BF16 (top-1 agreement 93,61 %, KLD 0,0390), útil en pipelines de selección de modelos.
- Prototipado de agentes con herramientas sobre hardware limitado: el pack reduce el requisito de VRAM a 24 GB mientras conserva el formato conversacional y multimodal del modelo base; el despliegue con tool calling depende de la plantilla de chat original.
- Investigación sobre decodificación especulativa: la presencia de la cabeza MTP y del parche mezclador en el pack permite experimentar con draft/verify en `exllamav3` sin requerir el checkpoint BF16 completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas de fidelidad de la cuantización frente al checkpoint BF16 de origen:

| Metrica | Valor |
|---|---|
| Top-1 Agreement (greedy, logits float64, vocabulario completo) | 93,61 % |
| Mean KLD | 0,0390 |

No hay comparación con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,54 GiB (19,91 GB) de pesos residentes con visión; 17,71 GiB en modo solo texto. Añadir 1,75 GiB fijos de estado GDN/conv y scratch de runtime (un slot activo), más la caché KV.
- Caché KV por longitud de contexto (10 capas QSA + 1 MTP + pool QSA, B/token):
  - Q4: 7.744 B/tok → 0,95 GiB a 131K, 1,89 GiB a 262K, 3,78 GiB a 524K, 7,56 GiB a 1M.
  - Q8: 12.012 B/tok → 1,47 / 2,93 / 5,87 / 11,73 GiB.
  - FP16: 23.232 B/tok → 2,84 / 5,67 / 11,34 / 22,69 GiB.
  - Sin MTP activo, la caché KV de las 10 capas de tronco supone 10/11 de los valores anteriores.
- Cabe en GPU de consumo: RTX 4090 y RTX 3090 (24 GB) con hasta ~339K de contexto en Q4 o ~219K en Q8 (~450K en Q4 solo texto); RTX 5090 (32 GB) con 1M+ en Q4 o ~917K en Q8; RTX 6000 Ada / L40S (48 GB) con 1M+ en FP16; DGX Spark (96 GB / ~92-121 GiB) con 1M+ en FP16, Q8 y Q4.
- Sidecar `ngram_embedding.safetensors`: 38,15 GiB (40,96 GB) en BF16 sin cuantizar; consume 0 bytes de VRAM discreta, se transmite desde NVMe por defecto o reside en RAM del host en máquinas con 64 GB+ de RAM.
- Opciones de despliegue: ExLlamaV3 (`exllamav3`) es la única librería indicada en los metadatos; el autor publica una receta de servicio para DGX Spark y RTX 4090 en GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles (solo se indica que la cabeza MTP permite decodificación especulativa, sin cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vcruz305/Qwen4-35B-A3B-SAGE-REXL3-3.89bpw` | no disponible (35B en nombre, sin verificar) | 262K nativo, hasta 1M | EXL3/REXL3 SAGE 3,89 bpw | Apache 2.0 | Hugging Face, exllamav3 |
| `Qwen/Qwen4-35B-A3B` (base) | no disponible en esta ficha | no disponible en esta ficha | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen4-35B-A3B | no disponible | no disponible | no disponible | Apache 2.0 (heredada) | no disponible |

No se dispone de datos de rendimiento ni de otros formatos de cuantización comparables en la información proporcionada; la comparativa se limita al modelo base del que deriva el pack.

## Limitaciones y advertencias

- El método de cuantización SAGE es propietario y no está publicado; la reproducibilidad de la cuantización no es posible fuera del autor.
- Las métricas de calidad (93,61 % top-1, KLD 0,0390) las reporta el propio autor y no han sido verificadas de forma independiente.
- El alcance del recuento de parámetros no está verificado; el nombre "35B-A3B" no debe tomarse como dato confirmado de tamaño.
- La tabla n-gram con hash ocupa 38,15 GiB en BF16 y debe residir en RAM del host o transmitirse desde NVMe; en sistemas con poca RAM o almacenamiento lento el rendimiento puede degradarse.
- El requisito de `exllamav3` limita la portabilidad: no hay conversiones a GGUF ni soporte documentado en otros runtimes.
- Riesgo de alucinación y sesgos: no hay información específica para esta cuantización; los sesgos del modelo base no se atenúan con la cuantización.
- En 24 GB, contextos superiores a ~339K en Q4 requieren modo solo texto o ajustes muy justos de memoria (1M en Q4 solo texto deja ~4,6 GiB libres, con riesgo de OOM).
- La longevidad de los formatos EXL3 y de repositores de terceros no está garantizada; conviene fijar la revisión del repo.
- Licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribución del modelo base deben respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/vcruz305/Qwen4-35B-A3B-SAGE-REXL3-3.89bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de servicio (DGX Spark y RTX 4090): https://github.com/vcruz305/Qwen4-35B-A3B-SAGE-REXL3-recipe
