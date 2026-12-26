# Xylolabs/MiniCPM-V-4.7-35B-A3B-GGUF

## Resumen

MiniCPM-V-4.7-35B-A3B-GGUF es la conversión a formato GGUF del modelo multimodal MiniCPM-V 4.7 en su variante 35B-A3B, publicada por Xylolabs a partir de los pesos originales de OpenBMB. El modelo base es un transformer multimodal de tipo Mixture of Experts (MoE) con 34.659.889.792 parámetros totales, de los cuales aproximadamente 3.000 millones se activan por token, orientado a tareas de imagen-texto-a-texto (comprensión de imágenes, múltiples imágenes y vídeo). Esta variante GGUF está pensada para ejecutarse con llama.cpp, incluyendo el codificador visual (mmproj) empaquetado junto con los ficheros cuantizados.

El interés de esta publicación reside en que permite desplegar un MoE multimodal de 35B en hardware de gama alta de consumo mediante cuantizaciones imatrix, con ficheros desde 13,21 GB (IQ3_XXS) hasta 36,84 GB (Q8_0). Xylolabs documenta curvas de divergencia KL y acuerdo top-1 frente al modelo BF16, así como comparativas con publicaciones de otros autores. La licencia Apache-2.0 se mantiene igual que en el modelo original.

La relevancia temporal del modelo radica en sus mecanismos de eficiencia: compresión temprana de tokens visuales intra-ViT (herencia de LLaVA-UHD v4), compresión visual mixta 4x/16x y, en el ecosistema de OpenBMB, técnicas como Lookahead Expert Scheduling y decodificación especulativa DSpark orientadas a inferencia en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de tipo Mixture of Experts (MoE) con codificador visual ViT y compresión temprana de tokens visuales intra-ViT |
| Parametros totales | 34.659.889.792 |
| Parametros activos | Aproximadamente 3B (variante 35B-A3B) |
| Longitud de contexto | No disponible de forma explícita en la información proporcionada (el ejemplo de llama-server usa `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS (imatrix); codificador visual mmproj en Q8_0 |
| Idiomas soportados | No disponible de forma explícita; la evaluación menciona inglés, coreano y código |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero mmproj para el codificador visual |

## Arquitectura y entrenamiento

El modelo base MiniCPM-V 4.7 35B-A3B es el primer MoE de la familia MiniCPM-V de OpenBMB. Combina un codificador visual basado en ViT con un decoder MoE de 35B parámetros totales y unos 3B activos por token. El codificador aplica compresión temprana de tokens visuales dentro del propio ViT (técnica procedente de LLaVA-UHD v4), lo que reduce el cómputo en las capas posteriores del encoder, y admite compresión visual mixta 4x/16x para ajustar el nivel de detalle frente al coste de inferencia. Hereda las capacidades de la familia para una imagen, múltiples imágenes y vídeo.

No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card original menciona mejoras en capacidades de base y eficiencia de codificación visual, y el ecosistema OpenBMB asocia al modelo técnicas como Lookahead Expert Scheduling (LES) y muestreo especulativo DSpark, orientadas a inferencia en dispositivo. La publicación de Xylolabs añade cuantización fina por capas con imatrix y el codificador visual en Q8_0; advierte que se requiere llama.cpp b13263 o superior porque versiones anteriores colocan mal los bordes entre tiles de imagen, lo que desplaza las coordenadas que devuelve el modelo.

## Capacidades

- Comprensión de imagen única, múltiples imágenes y vídeo (pipeline image-text-to-text).
- Generación de texto y razonamiento multimodal; el modelo original responde sin modo de razonamiento salvo que se le pida, y en llama-server este se desactiva con `--reasoning off`.
- Conversación multi-turno en formato de chat del modelo.
- Lectura de texto en imágenes (OCR): en la evaluación de Xylolabs describe correctamente 16 de 16 imágenes de prueba y misread un 1,1 % de caracteres en inglés en 32 páginas renderizadas con el encoder mmproj Q8_0.
- Soporte de localización de coordenadas en imágenes (la advertencia sobre los bordes entre tiles sugiere uso en tareas de detección o grounding).
- Multilingüe parcial: la evaluación cubre inglés, coreano y código; el texto coreano pequeño resulta difícil para el modelo.
- Compatible con endpoints (`endpoints_compatible`) según las etiquetas del repositorio.
- Soporte de tool calling, function calling y agentes: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- Lectura y extracción de documentos: el modelo puede procesar páginas renderizadas y extraer texto con una tasa de error del 1,1 % en inglés según la evaluación de Xylolabs, con opciones de compresión visual 4x/16x para ajustar coste y detalle.
- Análisis de capturas de pantalla y UI: la capacidad de devolver coordenadas en la imagen permite localizar elementos, siempre que se use llama.cpp b13263 o superior para evitar desplazamientos por los bordes entre tiles.
- Asistencia multimodal en escritorio o portátil: los ficheros IQ4_XS (19,54 GB) y Q3_K_M (16,84 GB) permiten ejecutar un MoE de 35B en GPUs de consumo con buena fidelidad (KL 0,0208 y 0,0424 frente a BF16).
- Procesamiento de vídeo en pipelines offline: al soportar vídeo, puede generar descripciones o responder preguntas sobre secuencias, con la ventaja de que solo se activan unos 3B parámetros por token.
- Automatización de tareas documentales multilingües: cubre inglés y coreano en la evaluación, útil para clasificación o extracción de documentos mixtos, con la caveat de que el coreano en cuerpo pequeño presenta errores.
- Despliegue en servidor con llama.cpp: `llama-server` expone el modelo como API compatible con clientes de chat y descarga automáticamente el mmproj Q8_0, lo que facilita prototipos y agentes de código que consulten imágenes.
- Análisis de imágenes médicas o técnicas: no recomendado sin validación, pero el modelo puede usarse como primera pasada de descripción o triaje de material visual en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información proporcionada. La evaluación de cuantización de Xylolabs frente al modelo BF16 es la siguiente:

| Cuantizacion | Tamano | KL medio | Acuerdo top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|
| Q8_0 | 36,84 GB | 0,0033 | 98,17 % | 7/7 |
| Q5_K_M | 26,46 GB | 0,0075 | 96,88 % | 7/7 |
| Q4_K_M | 22,12 GB | 0,0141 | 95,67 % | 7/7 |
| IQ4_XS | 19,54 GB | 0,0208 | 94,93 % | 7/7 |
| Q3_K_M | 16,84 GB | 0,0424 | 92,77 % | 6/7 |
| IQ3_XXS | 13,21 GB | 0,1022 | 88,72 % | 6/7 |

Según la model card, un cambio de tamaño de batch por sí solo produce un KL medio de aproximadamente 0,002 en BF16, por lo que los ficheros con una brecha menor están al nivel del ruido de medición. La evaluación se hizo con llama.cpp en una NVIDIA H200 con todas las capas en GPU, sobre WikiText-2, chat en el formato del modelo y texto coreano y código reservados. En la model card original de OpenBMB se afirma que, en modo Instruct, 35B-A3B obtiene una puntuación global superior a Qwen3.6 35B-A3B con menos tiempo de inferencia; no se proporcionan cifras detalladas. OpenBMB también indica 13+ tokens/s con 3 GB de memoria en iPhone 17 Pro Max con LES y DSpark.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 13,21 GB (IQ3_XXS) y 36,84 GB (Q8_0) solo para los pesos del modelo de lenguaje, más aproximadamente 1 GB del codificador visual mmproj Q8_0 y el espacio de caché KV.
- Q4_K_M (22,12 GB) es la opción equilibrada recomendada en el quickstart; IQ4_XS (19,54 GB) reduce requisitos sin apenas pérdida de calidad.
- GPU recomendadas: NVIDIA H200 o A100 para Q8_0 y contextos largos; RTX 4090 (24 GB) o RTX 5090 para Q4_K_M/IQ4_XS con contexto moderado; configuraciones de menos VRAM pueden usar Q3_K_M (16,84 GB) o IQ3_XXS (13,21 GB).
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o más con Q4_K_M o IQ4_XS; en tarjetas de 16 GB con IQ3_XXS o Q3_K_M, a costa de mayor divergencia KL.
- Opciones de despliegue: llama.cpp (llama-server con `-hf Xylolabs/MiniCPM-V-4.7-35B-A3B-GGUF:Q4_K_M`), descarga automática del mmproj; requiere llama.cpp b13263 o superior.
- Latencia y throughput: no disponibles en la información proporcionada para GPU; OpenBMB reporta 13+ tokens/s en iPhone 17 Pro Max con técnicas específicas de su stack.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V 4.7 35B-A3B (esta GGUF) | 35B totales, 3B activos | No disponible (ejemplo con 32K) | Superior a Qwen3.6 35B-A3B en modo Instruct según OpenBMB; KL y top-1 detallados frente a BF16 | Apache-2.0 | GGUF en Hugging Face; pesos originales en openbmb |
| Qwen3.6 35B-A3B | 35B totales, MoE | No disponible | Referencia comparativa de OpenBMB; queda por debajo en puntuación global en modo Instruct según esa fuente | No disponible en la información | No disponible en la información |
| MiniCPM-OCR 1.0 (basado en MiniCPM-V 4.6) | No disponible en la información | No disponible | SOTA en Real5-OmniDocBench y OCRBench v2 según OpenBMB | No disponible en la información | Repositorio OpenBMB/MiniCPM-OCR |
| MiniCPM-V 4.7 35B-A3B-DSpark | 35B totales, 3B activos | No disponible | Variante con muestreo especulativo DSpark | No disponible en la información | Hugging Face openbmb/MiniCPM-V-4.7-35B-A3B-DSpark |

No se dispone de datos suficientes para una comparativa numérica homogénea frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Riesgo de alucinación: no se documenta tasa de alucinación en la información proporcionada; como en cualquier MLLM, conviene validar salidas en tareas críticas.
- El texto coreano de tamaño pequeño es difícil para el modelo, con errores tanto con el encoder Q8_0 como con BF16.
- El codificador visual Q8_0 rinde igual que BF16 en la evaluación de Xylolabs, pero las cuantizaciones por debajo de 4,5 bpw (Q3_K_M e IQ3_XXS) degradan claramente la precisión (KL 0,0424 y 0,1022, y 6/7 respuestas correctas).
- Requiere llama.cpp b13263 o superior: versiones anteriores colocan mal los bordes entre tiles de imagen, lo que desplaza las coordenadas devueltas por el modelo.
- El modelo original responde sin razonamiento prolongado salvo que se le pida; en llama-server hay que desactivar el modo pensamiento con `--reasoning off` si se busca replicar ese comportamiento. La publicación no incluye etiquetas explícitas de razonamiento.
- Licencia Apache-2.0: uso comercial permitido con las obligaciones habituales de aviso de licencia y NOTICE; no se imponen restricciones adicionales en la información disponible.
- Idiomas soportados no documentados de forma exhaustiva; la evaluación cubre inglés, coreano y código.
- El tamaño del repo (135,7 GB) incluye todas las cuantizaciones; descargar solo el fichero deseado.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM-V-4.7-35B-A3B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Variante DSpark: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark
- Repositorio GitHub de MiniCPM-V: https://github.com/openbmb/MiniCPM-V
- Repositorio GitHub de MiniCPM-OCR: https://github.com/OpenBMB/MiniCPM-OCR
- Fork llama.cpp con soporte LES: https://github.com/OpenBMB/llama.cpp-omni
- Repositorio LLaVA-UHD v4: https://github.com/THUMAI-Lab/LLaVA-UHD-v4
- Repositorio del cuantizador de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de cuantización: https://huggingface.co/Xylolabs/MiniCPM-V-4.7-35B-A3B-GGUF/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/MiniCPM-V-4.7-35B-A3B-GGUF/blob/main/accuracy-by-size.csv
