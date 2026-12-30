# ProtonKicker/glm-ocr-gguf-quantizations

## Resumen

GLM-OCR GGUF quantizations es un repositorio de cuantizaciones GGUF del modelo multimodal zai-org/GLM-OCR, preparado por el usuario ProtonKicker para su uso con llama.cpp. El modelo resuelve tareas de reconocimiento óptico de caracteres (OCR) y extracción estructurada a partir de imágenes de documentos, combinando un decodificador de 673.285.632 parámetros con un codificador visual emparejado en archivos separados (mmproj).

El repositorio destaca porque documenta un barrido de compresión completo con artefactos de benchmark, indicando explícitamente qué cuantizaciones son utilizables en producción y cuáles colapsan por debajo de aproximadamente 2,3 bpw. La pareja recomendada (Q4_K_M junto a mmproj q5_k_m) ocupa unos 728 MiB y permite ejecutar OCR de documentos reales en hardware local modesto.

Es relevante ahora porque el upstream GLM-OCR es un modelo reciente (repo creado el 23 de diciembre de 2026 y actualizado el 28 de diciembre de 2026) y esta es una de las primeras vías prácticas para desplegarlo fuera de infraestructura GPU compleja, con soporte nativo para endpoints compatibles y modo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM-4 multimodal: decodificador transformer con capas MTP y codificador visual separado (mmproj), inferencia vía llama.cpp |
| Parametros totales | 673.285.632 (decodificador; el mmproj se distribuye como archivo aparte) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (la model card emplea `--image-max-tokens 4096` para la parte visual) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q3_K_S, Q2_K, IQ3_XXS, IQ2_XS, IQ2_XS_LMHEAD8, IQ2_XXS, IQ1_S; mmproj en q5_k_m y q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base zai-org/GLM-OCR) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero, sino cuantizaciones del modelo base zai-org/GLM-OCR. La arquitectura en GGUF corresponde a un decodificador GLM-4 (la model card invoca `glm4.block_count=int:16` y `glm4.nextn_predict_layers=int:0`, lo que indica 16 bloques y capas MTP desactivadas en el paquete recomendado), acompañado de un archivo mmproj con el codificador visual. El decodificador tiene 673.285.632 parámetros. El pipeline del Hub es `image-text-to-text` y la librería es `llama.cpp`.

No se dispone de datos del entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. Como innovación técnica destacable de este repositorio, la model card documenta un barrido de compresión con artefactos de benchmark (gráficos `benchmark_comparison.svg` y `compression_sweep.svg`), scripts y tablas en el repositorio companion ProtonKicker/OCR-Experiment, y señala como conclusión que por debajo de aproximadamente 2,3 bpw el decodificador colapsa.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) orientada a OCR de documentos.
- Reconocimiento de texto en imágenes de documentos reales.
- Extracción estructurada de información a partir de documentos escaneados o fotografiados.
- Modo conversacional (tag `conversational`) para interacción multi-turno con la imagen como entrada.
- Compatible con endpoints (`endpoints_compatible`) y ejecutable en llama.cpp vía `llama-server`.
- Soporte de cuantización mixta: decodificador y proyector visual se cuantizan de forma independiente.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Digitalización de facturas y recibos: el modelo recibe la imagen del documento y devuelve el texto o los campos extraídos; la pareja Q4_K_M + mmproj q5_k_m (≈728 MiB) permite procesar lotes en una estación de trabajo sin GPU dedicada de gran tamaño.
- Extracción estructurada de formularios: para campos tabulares y documentos administrativos, usar Q4_K_M, ya que la model card advierte que Q3_K_S es más débil en OCRBench y extracción estructurada.
- Pipeline de OCR en servidor local: desplegar con `llama-server -m GLM-OCR.Q4_K_M.nomtp.gguf --mmproj mmproj/GLM-OCR.mmproj.q5_k_m.gguf --override-kv glm4.block_count=int:16,glm4.nextn_predict_layers=int:0 --image-max-tokens 4096 -ngl 99 -fa 1` y consumir el endpoint desde una aplicación interna.
- Baselines de investigación en compresión de modelos: el repositorio incluye cuantizaciones experimentales (1blk, Q2_K, IQ3_XXS, IQ2_XS, IQ2_XS_LMHEAD8) publicadas para reproducibilidad del barrido de compresión.
- Evaluación comparativa de cuantizaciones: los artefactos de benchmark permiten reproducir la comparación entre decodificadores y proyectores visuales con los scripts del repositorio companion.
- Procesamiento de documentos en dispositivos con recursos limitados: la opción Q3_K_S + mmproj q5_k_m (≈640 MiB) sirve cuando el espacio es crítico, asumiendo la caída de calidad documentada.
- Referencia de calidad casi sin pérdida: emparejar `GLM-OCR.q8full.gguf` con `GLM-OCR.q8_0-mmproj.gguf` (≈1,15 GiB) para validar resultados frente a las cuantizaciones menores.

## Benchmarks y rendimiento

La model card incluye resúmenes cualitativos del barrido de benchmarks y dos gráficos (`benchmark_comparison.svg` y `compression_sweep.svg`), pero no se proporcionan cifras numéricas de benchmarks en la información disponible. Las conclusiones textuales son:

| Aspecto | Resultado documentado |
|---|---|
| Cuantización del proyector visual | `q5_k_m` fue el mejor archivo visual práctico del barrido |
| Decodificador recomendado | `Q4_K_M`, la opción más segura |
| Decodificador mínimo utilizable | `Q3_K_S`, el más pequeño que sigue pareciendo saludable en general |
| Umbral de colapso | Por debajo de aproximadamente 2,3 bpw el decodificador pierde calidad |
| Cuantizaciones descartadas | `IQ1_S` e `IQ2_XXS` colapsaron en evaluación y se publican solo por reproducibilidad |
| Referencia casi sin pérdida | `GLM-OCR.q8full.gguf` con `GLM-OCR.q8_0-mmproj.gguf` (≈1,15 GiB) |

No se han publicado resultados numéricos de benchmarks (MMLU, HumanEval, GSM8K, OCRBench, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño de los artefactos: Q4_K_M + mmproj q5_k_m ≈ 728 MiB; Q3_K_S + mmproj q5_k_m ≈ 640 MiB; q8full + q8_0-mmproj ≈ 1,15 GiB. El repositorio completo ocupa 6,7 GB.
- VRAM estimada: no disponible de forma explícita; por el tamaño de los GGUF (menos de 1,2 GiB en todos los emparejamientos recomendados), caben holgadamente en GPU de consumo, y la VRAM necesaria es del orden de poco más de 1 GiB para pesos, más el coste de contexto y tokens de imagen (`--image-max-tokens 4096`).
- GPU recomendadas: no disponibles; el rango de tamaños permite RTX 4090, RTX 3090 y GPUs de consumo inferiores. En la orden de ejemplo se usa `-ngl 99` (todas las capas en GPU) y `-fa 1` (flash attention).
- Cabe en GPU de consumo: sí, prácticamente cualquier GPU con al menos unos pocos GiB libres de VRAM, dado el tamaño de los archivos.
- Despliegue: llama.cpp (`llama-server`, `llama-cli`), con soporte de `--mmproj` para el codificador visual y `--override-kv` para los parámetros GLM-4. No hay mención de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-OCR GGUF quantizations (este repo) | 673.285.632 (decodificador) | no disponible | Benchmarks cualitativos del barrido; sin cifras numéricas | Apache-2.0 | GGUF vía llama.cpp, Hugging Face |
| zai-org/GLM-OCR (modelo base) | 673.285.632 | no disponible | Referencia upstream | Apache-2.0 | Hugging Face, pesos originales |
| Otros modelos OCR multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de aproximadamente 2,3 bpw colapsan en calidad; `IQ1_S` e `IQ2_XXS` están marcadas explícitamente como "no usar" y se publican solo para reproducibilidad.
- `Q3_K_S` es la frontera de compresión y la model card advierte que es más débil en OCRBench y extracción estructurada; no es la recomendación segura para calidad.
- La etiqueta de licencia apache-2.0 se hereda del modelo base zai-org/GLM-OCR; conviene verificar los términos del upstream antes de uso comercial.
- No se especifican idiomas soportados, sesgos conocidos ni tasas de alucinación en la información disponible.
- El contexto mínimo no está documentado; la configuración recomendada limita la parte visual a 4096 tokens de imagen.
- El repositorio contiene cuantizaciones experimentales (1blk, Q2_K, IQ3_XXS, IQ2_XS, IQ2_XS_LMHEAD8) que no deben tratarse como builds de producción.
- El despliegue requiere parámetros específicos de GLM-4 (`--override-kv glm4.block_count=int:16,glm4.nextn_predict_layers=int:0`); obviarlos puede producir fallos de carga.
- El modelo es multimodal condicionado por imagen y no está destinado a generación de texto sin entrada visual; su rendimiento en tareas de razonamiento o código no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ProtonKicker/glm-ocr-gguf-quantizations
- Modelo base: https://huggingface.co/zai-org/GLM-OCR
- Repositorio companion (scripts, historial de experimentos y tablas detalladas): https://github.com/ProtonKicker/OCR-Experiment
- Gráficos de benchmark incluidos: `benchmark_comparison.svg` y `compression_sweep.svg` en el repositorio.
