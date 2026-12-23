# spiritbuun/NemoChonk-Nano-95B-A7B-EXL3-KFC-2.09bpw

## Resumen

NemoChonk-Nano-95B-A7B-EXL3-KFC-2.09bpw es una cuantización EXL3 de alta fidelidad del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario spiritbuun. Se trata de un modelo MoE (mixture of experts) de 95,2 mil millones de parámetros totales con 6,7 mil millones activos, ventana de contexto de 1M tokens, Lightning Indexer, soporte multimodal (image-text-to-text) y una capa MTP (multi-token prediction) para decodificación especulativa.

La cuantización emplea una técnica denominada EXL3-KFC (Kronecker-Fisher Calibrated EXL3) que combina Block-LDLQ bilateral con Kronecker-Fisher, recolección de subespacios nulos de neuronas muertas, asignación fraccionaria de bits por experto (K ∈ {1.5, 2.0, 2.5, 3.0, 3.5, 4.0}) y calibración KL con Split-LR. El resultado es un checkpoint de 2,0857 bpw físicos (1,80 bpw en expertos enrutados) que ocupa 23,11 GiB de texto y cabe en una GPU de 24 GB manteniendo hasta 1M de contexto.

Su relevancia radica en que comprime un modelo de 95B a un tamaño apto para hardware de consumo (una RTX 4090 o similar) con una degradación de perplejidad medida (KLD mediana de 0,01147) muy inferior a cuantizaciones convencionales comparables, según los datos publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Lightning Indexer, capa MTP y torre de visión Pixtral |
| Parametros totales | 95,2B (95.192.439.007) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | EXL3-KFC con asignación mixta de K por experto (K ∈ {1.5, 2.0, 2.5, 3.0, 3.5, 4.0}), mul1, gdp=4, mqa=6, dense_ffn=5, shared=5, latent=6, lm_head=6; torre de visión a 6,0 bpw; MTP a K=2.0 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | Safetensors con layout nativo de Mistral (params.json, tekken.json, consolidated.safetensors.index.json) más model-mtp-exl3.safetensors y model-vision-exl3.safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 95,2B parámetros totales con 6,7B activos, desarrollado por Mistral AI. Incorpora un Lightning Indexer (mecanismo de atención dispersa evaluado específicamente más allá de 2048 tokens), una capa MTP para decodificación especulativa y una torre de visión Pixtral para entrada image-text-to-text. La ventana de contexto alcanza 1M tokens.

La cuantización EXL3-KFC aplicada por spiritbuun combina Block-LDLQ bilateral con Kronecker-Fisher, recolección de subespacios nulos de neuronas muertas, asignación globalmente óptima de K fraccionario por experto (19.318 expertos a 1,5 bpw, 4.679 a 2,0, 2.597 a 2,5, 1.288 a 3,0, 484 a 3,5 y 306 a 4,0) y calibración KL con Zero-Byte Split-LR svh más pulido por replay. Se preservan en BF16 los embeddings de tokens (1,50 GiB), el Lightning Indexer y los pesos de RMSNorm e hiperconexión. La capa MTP se destila con 6 épocas de KL a K=2.0 (0,84 GiB) y la torre de visión Pixtral se cuantiza a 6,0 bpw (1,19 GiB, min_cos 0,9985) con conv de patches y merger en BF16. No se dispone de información sobre los datos de entrenamiento del modelo base ni sobre el proceso de calibración de la cuantización (número de tokens, composición del dataset).

## Capacidades

- Generación de texto y razonamiento en modo base (no se documenta un modo de pensamiento explícito; el modelo base podría incluir etiquetas think, no confirmado).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de visión Pixtral integrada.
- Contexto largo de hasta 1M tokens con Lightning Indexer para atención dispersa.
- Decodificación especulativa mediante capa MTP integrada (0,84 GiB), activable con `--spec-type mtp` en buun-llama-cpp.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada con contexto largo: el modelo puede gestionar conversaciones multi-turno extensas gracias a su ventana de 1M tokens y al Lightning Indexer, que mantiene calidad de atención más allá de los 2K tokens (KLD mediana en long-8k de 0,00947).
- Análisis de documentos extensos con imágenes: al ser image-text-to-text, permite procesar informes, contratos o manuales con figuras y tablas en una sola pasada de hasta 1M tokens.
- Despliegue en estación de trabajo con GPU de 24 GB: el checkpoint de 2,09 bpw ocupa 21,60 GiB de tronco en GPU, lo que permite ejecutar un modelo de 95B en una RTX 4090 o similar con decodificación especulativa MTP activada.
- Generación de código asistida en local: aunque no se documenta tool calling, el modelo base Mistral está orientado a tareas de código; la cuantización permite ejecutarlo en hardware de consumo sin depender de API externa.
- Investigación sobre cuantización de MoE: el checkpoint sirve como referencia reproducible de EXL3-KFC con asignación mixta de K por experto, útil para comparar metodologías de compresión.
- Evaluación de calidad bajo compresión agresiva: con KLD mediana de 0,01147 y 1,21% de flips confiados, es adecuado para estudios que midan el impacto de la cuantización en tareas de razonamiento y visión.
- Prototipado de pipelines multimodales con contexto largo: la integración de visión y MTP en un único repositorio safetensors simplifica el despliegue sin sidecars GGUF separados.

## Benchmarks y rendimiento

El autor publica métricas de degradación de la cuantización (KLD frente al modelo BF16 de referencia) sobre un conjunto de evaluación held-out de 31 modelos y 9 familias (`sealed_140`, 286.720 tokens en 7 dominios, más `sealed_long_8k` post-2048 con Lightning Indexer). No se publican benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | 1.84 bpw | 2.09 bpw (este) | 2.63 bpw | 3.27 bpw |
|---|---:|---:|---:|---:|
| Routed MoE bpw | 1,55 | 1,80 | 2,35 | 3,00 |
| Texto (GiB) | 20,38 | 23,11 | 29,12 | 36,25 |
| Tronco GPU (GiB) | 18,88 | 21,60 | 27,62 | 34,75 |
| KLD mediana ↓ | 0,02620 | 0,01147 | 0,00531 | 0,00300 |
| KLD media ↓ | 0,10449 | 0,04915 | 0,02311 | 0,01177 |
| Flips confiados ↓ | 2,89% | 1,21% | 0,45% | 0,17% |
| Long 8k KLD mediana ↓ | 0,02423 | 0,00947 | 0,00411 | 0,00232 |

Comparaciones declaradas por el autor para el tier de 2,09 bpw: KLD 4,33× menor que turboderp EXL3 2.12 (−1,3 GB), 3,55× menor que WynnD EXL3 2.12-QAD (−1,3 GB), 8,37× menor que Unsloth UD-IQ2_XXS (−1,9 GB) y superior a Unsloth UD-Q2_K_XL (38,3 GB) con 13,5 GB menos. Todas las líneas base GGUF se evaluaron con activaciones FP16 y `-DGGML_CUDA_FORCE_CUBLAS=ON`, sin suelo Q8_1 MMQ.

## Requisitos de hardware

- VRAM estimada para inferencia: tronco de texto 21,60 GiB en GPU (23,11 GiB de texto total, 1,50 GiB de embeddings en BF16); añadir 0,84 GiB si se activa MTP y 1,19 GiB si se activa la torre de visión. Disco total del repo: 25,14 GiB.
- GPU recomendadas: una GPU de 24 GB para el tier de 2,09 bpw (máxima calidad en 24 GB); el tier de 1,84 bpw (18,88 GiB de tronco) permite contexto largo hasta 1M en 24 GB; el de 2,63 bpw requiere 32 GB (RTX 5090); el de 3,27 bpw requiere 48 GB o doble GPU de 24 GB.
- Cabe en GPU de consumo: sí, en una RTX 4090 (24 GB) o equivalente con el tier de 2,09 bpw o inferior.
- Opciones de despliegue: buun-llama-cpp (soporta MTP integrado con `--spec-type mtp`, y omite MTP y visión sin VRAM extra al desactivarlos), llamAmpere y REXL3. ExLlamaV3 estándar no puede cargar este checkpoint directamente porque espera claves HF-convertidas (`config.json` / `model.language_model.*`) y expertos de K entero uniforme.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-EXL3-KFC-2.09bpw (este) | 95,2B total / 6,7B activos | 1M | 23,11 GiB texto | mistral-5-ecosystem-open-weight-license | Hugging Face |
| turboderp EXL3 2.12 | 95,2B / 6,7B activos | 1M (base) | ~24,4 GB | misma licencia base | Hugging Face |
| WynnD EXL3 2.12-QAD | 95,2B / 6,7B activos | 1M (base) | ~24,4 GB | misma licencia base | Hugging Face |
| Unsloth UD-IQ2_XXS | 95,2B / 6,7B activos | 1M (base) | ~25,0 GB | misma licencia base | Hugging Face |
| Unsloth UD-Q2_K_XL | 95,2B / 6,7B activos | 1M (base) | 38,3 GB | misma licencia base | Hugging Face |

Según las métricas del autor, el tier de 2,09 bpw reduce la KLD entre 3,55× y 8,37× frente a las alternativas EXL3 y GGUF de tamaño similar, y supera a Unsloth UD-Q2_K_XL con 13,5 GB menos de disco. No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo base y la cuantización no documentan sesgos conocidos; no disponible en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos de 95B; las métricas de KLD miden degradación frente al BF16, no la tasa de alucinación.
- Idiomas soportados: no disponibles; el modelo base es de Mistral AI y presumiblemente multilingüe, pero no se confirma.
- Restricciones de licencia: mistral-5-ecosystem-open-weight-license; es necesario revisar el archivo LICENSE.md para uso comercial y condiciones de redistribución.
- Compatibilidad de motores: no funciona con ExLlamaV3 estándar; requiere buun-llama-cpp, llamAmpere o REXL3. Esto limita las opciones de despliegue y la portabilidad.
- El tier de 2,09 bpw está etiquetado como "Max Quality" dentro de 24 GB; para contexto muy largo en 24 GB puede ser preferible el tier de 1,84 bpw, que sacrifica calidad (KLD 0,02620 frente a 0,01147).
- La capa MTP y la torre de visión consumen VRAM adicional (0,84 GiB y 1,19 GiB respectivamente) si se activan; deben desactivarse explícitamente para recuperar ese espacio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente de las métricas declaradas por el autor.
- La evaluación de benchmarks se limita a KLD sobre conjuntos propietarios del autor; no hay resultados públicos de MMLU, HumanEval o GSM8K que permitan comparación directa.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/spiritbuun/NemoChonk-Nano-95B-A7B-EXL3-KFC-2.09bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Tier 1.84 bpw: https://huggingface.co/spiritbuun/NemoChonk-Nano-95B-A7B-EXL3-KFC-1.84bpw
- Tier 2.63 bpw: https://huggingface.co/spiritbuun/NemoChonk-Nano-95B-A7B-EXL3-KFC-2.63bpw
- Tier 3.27 bpw: https://huggingface.co/spiritbuun/NemoChonk-Nano-95B-A7B-EXL3-KFC-3.27bpw
- Motor buun-llama-cpp: https://github.com/spiritbuun/buun-llama-cpp
- Motor llamAmpere: https://github.com/JakeATX/llamAmpere
- Motor REXL3: https://github.com/REXL3/REXL3
- Licencia: LICENSE.md en el repositorio de Hugging Face
