# Uzhi-AI/Uzhi-OCR-Luma-3.2

## Resumen

Uzhi-OCR-Luma-3.2 (versión v3.2.2) es un modelo de vision-language de 0,85 mil millones de parámetros desarrollado por KingdomAI (优智科技) para el parseo de documentos. Se construye sobre `Qwen3_5ForConditionalGeneration` y se distribuye como un único checkpoint BF16 de 1,7 GB sin adaptadores LoRA, con licencia Apache-2.0. Su pipeline es de tipo image-text-to-text y está orientado a la conversión de PDF e imágenes de documentos a Markdown, incluyendo estructura de tablas, fórmulas y orden de lectura.

El problema que resuelve es el de la extracción fiable de información en documentos adquiridos en condiciones físicas adversas (escaneo, fotografía de pantalla, warping, iluminación no uniforme, inclinación), un escenario donde los OCR tradicionales degradan mucho su precisión. Para ello integra una etapa clásica de rectificación geométrica basada en OpenCV (`physrect=ON(luma_rigid)`, sin modelos neuronales externos de dewarping) y un guardado en PNG sin recompresión para evitar la deriva de calidad en páginas renderizadas.

Es relevante ahora porque, con un tamaño muy reducido (aproximadamente 0,85B de parámetros activos), reporta resultados de 97,55 % en OmniDocBench v1.6 y 95,25 % en Real5-OmniDocBench (6.775 imágenes), cifras que lo sitúan al nivel de modelos de OCR documental mucho más grandes y con coste de inferencia mucho mayor. El autor declara entrenamiento sin fuga de benchmarks (cero muestras de OmniDocBench y Real5 en los datos de entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (vision-language transformer, pipeline de 1,5 etapas con rectificación clásica) |
| Parametros totales | 852.985.920 (0,85B), BF16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado con `--max-model-len 32768` en vLLM) |
| Tipos de cuantizacion | No disponible (el checkpoint publicado es BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 1.706.030.496 bytes, 473 claves, sin LoRA) |

## Arquitectura y entrenamiento

El modelo se implementa sobre la arquitectura `Qwen3_5ForConditionalGeneration`, disponible en la librería `transformers`, con un backbone de vision-language que combina un codificador visual y un decodificador de lenguaje autorregresivo. La contribución diferencial es el pipeline denominado "1.5-Stage": antes de la inferencia del VLM se aplica una rectificación física de página (`physrect=ON(luma_rigid)`) implementada con geometría clásica de OpenCV, que corrige inclinación, desviación de perspectiva y moiré, y funciona como passthrough bit-exacto en páginas digitales limpias. El componente `uvdoc` (dewarping neuronal) está desactivado en las evaluaciones publicadas (`uvdoc=OFF`), de modo que la rectificación no depende de modelos neuronales adicionales.

En cuanto a entrenamiento, la model card no detalla el número de tokens ni la composición exacta del dataset, pero sí afirma explícitamente que no hubo fuga de benchmarks (cero muestras de OmniDocBench y Real5-OmniDocBench en los datos de entrenamiento). Otras innovaciones documentadas son el formato de imagen PNG por defecto en la comunicación entre etapas (`ipc_image_format=png`), para evitar la deriva de recompresión JPEG-92, y una canonicalización idempotente de LaTeX y HTML (`export_canon=ON`) con guardas acotadas de bucle (`v3.61`/`v3.6.2`). No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de texto y parseo estructurado de documentos: conversión de PDF e imágenes a Markdown.
- Reconocimiento de estructura de tablas (table structure recognition) con evaluación TEDS y métrica de estructura de tabla.
- Reconocimiento de fórmulas matemáticas, con evaluación mediante métrica CDM (Character Detection Matching).
- Orden de lectura (reading order) de documentos de varias columnas y diseños complejos.
- Inferencia sobre imágenes adquiridas en condiciones físicas degradadas: escaneo, fotografía de pantalla, warping, iluminación adversa e inclinación.
- Rectificación geométrica integrada (skew/moiré/perspectiva) sin modelos neuronales externos.
- Soporte de dos idiomas: inglés y chino.
- Integración con vLLM mediante API compatible con OpenAI (servidor pinneado a vLLM v0.17.1).
- Modo conversacional (`pipeline_tag: image-text-to-text` con tag `conversational`).
- No se documentan capacidades de audio, vídeo (se limita explícitamente con `--limit-mm-per-prompt '{"image":1,"video":0}'`) ni soporte de tool calling específico.

## Casos de uso

- Digitalización masiva de archivos escaneados: el modelo procesa páginas con inclinación y warp mediante `physrect=ON(luma_rigid)`, eliminando la necesidad de desplegar un modelo de dewarping adicional y manteniendo una precisión reportada de 95,53 % en el escenario de escaneo de Real5-OmniDocBench.
- Conversión de PDF técnicos con fórmulas a Markdown: el modelo reconoce ecuaciones con un CDM de 98,68 % en OmniDocBench v1.6 y exporta LaTeX canonicalizado, lo que facilita su integración en wikis técnicas, documentación de ingeniería o corpus de entrenamiento.
- Extracción de tablas financieras o de informes: con un TEDS de 96,26 % (98,29 % en estructura en OmniDocBench v1.6) y 94,17 % de media en los cinco escenarios de Real5, el modelo es adecuado para pipelines de extracción de tablas de balances y estados contables.
- Capturas de pantalla móviles de documentos: el escenario "Screen-Photography" de Real5 reporta 95,18 % global, lo que permite usar el modelo en apps de captura documental o validación de KYC sobre fotos tomadas con cámara.
- Parseo de corpus para RAG (retrieval-augmented generation): la conversión fiable de documentos a Markdown con orden de lectura correcto (edit 0,0307 de media en Real5) permite alimentar índices vectoriales con fragmentos bien delimitados.
- Servicio de OCR de bajo coste en CPU/GPU pequeña: con 0,85B de parámetros en BF16 (1,7 GB) y un motor vLLM configurable con `--max-num-seqs 32`, el modelo puede servirse en una única GPU de consumo o incluso con despliegue limitado a CPU en la parte de rectificación clásica.
- Canales de ingesta documental en inglés y chino: el modelo cubre ambos idiomas declarados, lo que permite usarlo como extractor único en organizaciones con documentos bilingües sin duplicar pipelines.

## Benchmarks y rendimiento

Real5-OmniDocBench (6.775 imágenes, evaluador oficial OmniDocBench v1.5, `uvdoc=OFF`, configuración `ipc=png`, `physrect=luma_rigid`, `0` errores, `0` timeouts):

| Escenario (n = 1.355) | Overall | Text Edit | Formula CDM | Table TEDS | Reading Order Edit |
|---|---:|---:|---:|---:|---:|
| Scanning | 95,53 | 0,0267 | 94,33 | 94,94 | 0,0314 |
| Warping | 95,13 | 0,0270 | 94,66 | 93,42 | 0,0313 |
| Screen-Photography | 95,18 | 0,0311 | 94,58 | 94,07 | 0,0338 |
| Illumination | 95,11 | 0,0271 | 93,87 | 94,17 | 0,0306 |
| Skew | 95,31 | 0,0247 | 94,16 | 94,24 | 0,0266 |
| Overall (Macro-5, 6.775 imágenes) | 95,25 | 0,0273 | 94,32 | 94,17 | 0,0307 |

OmniDocBench v1.6 (1.651 páginas, evaluador visual CDM oficial):

| Modelo | Params | Overall (NB)↑ | Text Edit↓ | Formula CDM↑ | Table TEDS↑ (Estructura) | Reading Order↓ |
|---|---:|---:|---:|---:|---:|---:|
| Uzhi-OCR-Luma-3.2 (v3.2.2) | 0,85B | 97,55 | 0,0231 | 98,68 | 96,26 (98,29) | 0,1085 |
| Uzhi-OCR-Luma-3.1 (v3.1.3) | 0,85B | 97,52 | 0,0231 | 98,81 | 96,07 (98,15) | 0,1074 |

## Requisitos de hardware

- VRAM estimada en BF16: como referencia, 1,7 GB solo de pesos, más KV cache. Con `--max-model-len 32768` y `--max-num-seqs 32` se recomienda al menos 8-12 GB para una concurrencia moderada, y 16 GB para producción.
- GPU recomendadas: tarjetas de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 pueden servir el modelo con el backend vLLM pinneado a v0.17.1; para mayor concurrencia se recomienda A5000/A6000, L40S, A100 o H100, si bien el tamaño del modelo hace que incluso la RTX 4090 quede sobrada.
- Cabe en GPU de consumo: sí, un checkpoint de 1,7 GB en BF16 entra en cualquier GPU con 4 GB o más solo para pesos; con KV cache y concurrencia se recomienda 8 GB o más.
- Opciones de despliegue: vLLM (v0.17.1 pinneado por el autor, con `--attention-backend FLASH_ATTN` y `--enable-prefix-caching`) es el backend de referencia; también es compatible con la librería `transformers` (pipeline `image-text-to-text`). No se documenta soporte oficial de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la documentación publicada. Con `max-num-seqs=32` y 32.768 tokens de contexto, la concurrencia está limitada por el KV cache más que por el precio de los pesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento reportado | Disponibilidad |
|---|---:|---:|---|---|---|
| Uzhi-OCR-Luma-3.2 (v3.2.2) | 0,85B | 32.768 tokens (según configuración vLLM) | Apache-2.0 | 97,55 % en OmniDocBench v1.6; 95,25 % en Real5-OmniDocBench | Hugging Face (Uzhi-AI), GitHub SDK |
| Uzhi-OCR-Luma-3.1 (v3.1.3) | 0,85B | No disponible | Apache-2.0 | 97,52 % en OmniDocBench v1.6 | Hugging Face (versión anterior) |
| Uzhi-OCR-Prism-3.2 | 1,2B (dos etapas, especialista) | No disponible | No disponible | No disponible | Hugging Face (`Uzhi-AI/Uzhi-OCR-Prism-3.2`) y GitHub |
| Otros modelos VLM de OCR documental (p. ej. alternativas cerradas tipo servicios OCR comerciales o VLMs generalistas de mayor tamaño) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

La familia Luma y Prism del propio autor es la única comparativa documentada en la información disponible; no se incluyen cifras de modelos externos porque no aparecen en la búsqueda.

## Limitaciones y advertencias

- Sesgos: no se han publicado análisis de sesgo en la información disponible. La cobertura lingüística se limita a inglés y chino, lo que puede degradar el reconocimiento de documentos con otros idiomas o alfabetos.
- Riesgo de alucinación: como todo VLM autorregresivo, puede generar texto plausible pero incorrecto en zonas de baja calidad, con ruido o con caligrafía manuscrita; la métrica Text Edit de 0,0273 en Real5 indica una tasa de error de edición baja, pero no es cero y conviene validar salidas en dominios críticos.
- Limitaciones de contexto: el contexto de 32.768 tokens debe configurarse explícitamente (`--max-model-len 32768`); no se documenta comportamiento más allá de ese límite.
- Restricción multimodal: en la configuración de referencia se limita a una imagen por prompt (`--limit-mm-per-prompt '{"image":1,"video":0}'`), por lo que no debe esperarse procesado de vídeo ni de múltiples imágenes simultáneas.
- Dependencia de componentes: la rectificación física se apoya en OpenCV (`physrect=luma_rigid`) y la versión pinneada de vLLM v0.17.1; actualizar el backend sin validar puede alterar resultados.
- Fuga de benchmark: el autor declara cero muestras de OmniDocBench y Real5-OmniDocBench en el entrenamiento, pero esa afirmación no es verificable de forma independiente a partir de la información disponible.
- Restricciones de licencia: el modelo se publica bajo Apache-2.0, lo que permite uso comercial con atribución y sin obligación de compartir modificaciones. Conviene revisar también la licencia del SDK en GitHub y de dependencias (vLLM, OpenCV, pp_doclayout_v4 ONNX) antes de producción.
- Caveat de producción: el repositorio es nuevo (creado el 29-12-2026, 0 descargas y 0 likes en el momento de la consulta) y no hay evidencia pública de despliegues externos; conviene testear el modelo contra los documentos reales de cada organización antes de sustituir un OCR previo.
- Metadato de contexto: la longitud de contexto de 32.768 tokens proviene de la configuración de vLLM del quickstart; no se documenta explícitamente en la model card como longitud de entrenamiento.

## Enlaces

- Hugging Face (modelo principal): https://huggingface.co/Uzhi-AI/Uzhi-OCR-Luma-3.2
- Hugging Face (versión anterior 3.1): https://huggingface.co/Uzhi-AI/Uzhi-OCR-Luma-3.1
- Hugging Face (modelo hermano Prism 3.2): https://huggingface.co/Uzhi-AI/Uzhi-OCR-Prism-3.2
- GitHub (SDK y scripts de evaluación): https://github.com/Uzhi-AI/uzhi-ocr-luma
- GitHub (release v3.2.2): https://github.com/Uzhi-AI/uzhi-ocr-luma/releases/tag/v3.2.2
- GitHub (organización KingdomAI / Uzhi-AI): https://github.com/Uzhi-AI
- GitHub (repositorio Prism): https://github.com/Uzhi-AI/uzhi-ocr-prism
