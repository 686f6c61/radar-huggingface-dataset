# Xylolabs/MiniCPM-V-4.7-35B-A3B-GGUF

## Resumen

MiniCPM-V-4.7-35B-A3B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal MiniCPM-V 4.7 35B-A3B de OpenBMB, publicada por Xylolabs. El modelo original es un modelo de lenguaje y visión (image-text-to-text) con arquitectura MoE (Mixture of Experts) de 35.000 millones de parámetros totales, de los cuales 3.000 millones están activos por token, lo que lo convierte en el primer modelo MoE de la serie MiniCPM-V.

El repositorio de Xylolabs proporciona los pesos en formato GGUF para su uso con llama.cpp, junto con el codificador visual (mmproj en Q8_0), y ofrece múltiples niveles de cuantización con métricas de precisión medidas frente al modelo BF16. El interés de esta versión radica en que permite ejecutar un modelo multimodal MoE de gran tamaño en hardware con memoria limitada, incluyendo dispositivos de consumo, con degradación de precisión cuantificada y documentada.

La licencia es Apache-2.0, igual que el modelo base, lo que facilita su uso comercial y su integración en aplicaciones de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal con codificador visual ViT y compresión temprana intra-ViT |
| Parametros totales | 34.659.889.792 (aproximadamente 35B) |
| Parametros activos | Aproximadamente 3B por token (variante A3B) |
| Longitud de contexto | No disponible (el ejemplo de ejecución usa -c 32768) |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS (imatrix) |
| Idiomas soportados | No disponible (la model card menciona pruebas en inglés y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con codificador visual mmproj en Q8_0 |

## Arquitectura y entrenamiento

MiniCPM-V 4.7 35B-A3B es un modelo MoE multimodal que combina un codificador visual con un modelo de lenguaje de mezcla de expertos. Utiliza la técnica de compresión temprana intra-ViT de LLaVA-UHD v4, que comprime los tokens visuales dentro del propio codificador visual para reducir el cómputo en las capas posteriores. Además, soporta compresión mixta de tokens visuales 4x/16x, lo que permite equilibrar el detalle visual y el coste de inferencia según la tarea.

La model card menciona la técnica Lookahead Expert Scheduling (LES), introducida junto con MiniCPM-V 4.7, combinada con cuantización fina por capas e integración de muestreo especulativo DSpark, que permite inferencia en dispositivo con 13+ tokens/s y 3 GB de memoria en iPhone 17 Pro Max. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Comprensión de imágenes y texto (image-text-to-text): respuesta a preguntas sobre imágenes.
- Comprensión de múltiples imágenes y vídeo, según la model card del modelo base.
- Generación de texto conversacional en formato chat.
- Razonamiento con modo de pensamiento opcional: el modelo original responde sin pensar salvo que se le pida; en llama-server el pensamiento está activado por defecto y el ejemplo lo desactiva con --reasoning off.
- Capacidades multilingües: la model card menciona pruebas en inglés y coreano, aunque no se detalla la lista completa de idiomas.
- OCR y lectura de texto en imágenes: se reportan pruebas con 32 páginas de texto renderizado, con una tasa de error del 1,1% en caracteres ingleses usando el codificador Q8_0.
- Ejecución en dispositivo (iOS, Android, HarmonyOS) con soporte para plataformas de chips como Rockchip y Houmo, según la model card del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos enviadas por el usuario junto con texto para resolver incidencias, gracias a su capacidad image-text-to-text y a su ventana de contexto configurable (el ejemplo usa 32768 tokens).
- OCR y digitalización de documentos: con una tasa de error del 1,1% en caracteres ingleses sobre páginas renderizadas, es adecuado para extraer texto de facturas, formularios o páginas escaneadas en flujos de automatización documental.
- Asistentes en dispositivo: gracias a la técnica LES y al muestreo especulativo DSpark, el modelo puede ejecutarse en móviles (iOS, Android, HarmonyOS) con 13+ tokens/s y 3 GB de memoria, lo que permite asistentes locales sin conexión.
- Análisis de vídeo e imágenes múltiples: la model card del modelo base indica capacidades de comprensión de vídeo y multi-imagen, útil para resúmenes de contenido audiovisual o inspección visual automatizada.
- Despliegue en servidores con memoria limitada: las cuantizaciones Q3_K_M (16,84 GB) e IQ3_XXS (13,21 GB) permiten servir el modelo en GPUs de gama media o entornos con VRAM restringida, con una precisión documentada (KL medio de 0,0424 y 0,1022 respectivamente).
- Integración en pipelines de llama.cpp: el formato GGUF y el codificador mmproj Q8_0 permiten desplegar el modelo con llama-server en infraestructura existente, con control del modo de razonamiento mediante --reasoning off.
- Procesamiento de texto en coreano e inglés: la model card reporta pruebas en coreano, aunque advierte que el texto coreano pequeño es difícil para el modelo con cualquiera de los codificadores.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización frente al modelo BF16 (divergencia KL y acuerdo top-1 en WikiText-2, chat en formato propio del modelo, y texto coreano y código reservados, medidos con llama.cpp en una NVIDIA H200):

| Cuantizacion | Tamano | KL medio | Top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|
| Q8_0 | 36,84 GB | 0,0033 | 98,17% | 7/7 |
| Q5_K_M | 26,46 GB | 0,0075 | 96,88% | 7/7 |
| Q4_K_M | 22,12 GB | 0,0141 | 95,67% | 7/7 |
| IQ4_XS | 19,54 GB | 0,0208 | 94,93% | 7/7 |
| Q3_K_M | 16,84 GB | 0,0424 | 92,77% | 6/7 |
| IQ3_XXS | 13,21 GB | 0,1022 | 88,72% | 6/7 |

La model card indica que un cambio de tamaño de batch en el modelo BF16 produce por sí solo un KL medio de aproximadamente 0,002, por lo que los archivos con una diferencia menor están al nivel del BF16. El codificador visual Q8_0 describe correctamente 16 de 16 imágenes de prueba con el modelo de lenguaje BF16, y en 32 páginas de texto renderizado misread el 1,1% de los caracteres ingleses frente al 1,0% del BF16. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 13,21 GB (IQ3_XXS) y 36,84 GB (Q8_0) solo para los pesos del modelo de lenguaje, más el codificador visual mmproj Q8_0.
- GPU recomendadas: NVIDIA H200 para las mediciones de referencia; para cuantizaciones Q4_K_M (22,12 GB) y Q5_K_M (26,46 GB) se requiere una GPU con al menos 24-32 GB de VRAM, como A100 40GB, H100 o RTX 4090 (24 GB, ajustado para Q4_K_M).
- Cabe en GPU de consumo: IQ4_XS (19,54 GB) y Q3_K_M (16,84 GB) caben en una RTX 4090 de 24 GB; IQ3_XXS (13,21 GB) cabe en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp (llama-server, versión b13263 o superior), con soporte para iOS, Android y HarmonyOS según la model card del modelo base.
- Latencia y throughput: 13+ tokens/s con 3 GB de memoria en iPhone 17 Pro Max según la model card del modelo base; no se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V 4.7 35B-A3B | 35B totales, 3B activos | No disponible | Superior a Qwen3.6 35B-A3B en modo Instruct según la model card | Apache-2.0 | Hugging Face (GGUF y pesos originales) |
| Qwen3.6 35B-A3B | 35B totales, 3B activos | No disponible | Referencia de comparación en la model card | No disponible | No disponible |
| MiniCPM-V 4.6 | No disponible | No disponible | Base de MiniCPM-OCR 1.0, SOTA en Real5-OmniDocBench y OCRBench v2 | No disponible | Hugging Face |

La model card afirma que en modo Instruct, el 35B-A3B obtiene una puntuación global superior en menos tiempo de inferencia que Qwen3.6 35B-A3B. No se dispone de más datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- El texto coreano pequeño es difícil para el modelo con cualquiera de los codificadores visuales, según la model card.
- Las cuantizaciones Q3_K_M e IQ3_XXS están por debajo de 4,5 bpw y presentan mayor divergencia KL (0,0424 y 0,1022) y menor acuerdo top-1 (92,77% y 88,72%), por lo que se recomiendan solo para entornos con memoria limitada.
- Se requiere llama.cpp b13263 o superior: versiones anteriores colocan mal los bordes entre los mosaicos de imagen, lo que desplaza las coordenadas que devuelve el modelo.
- El modelo original responde sin pensar salvo que se le pida; llama-server activa el pensamiento por defecto, por lo que hay que desactivarlo con --reasoning off si se desea el comportamiento original.
- No se dispone de información sobre sesgos conocidos ni sobre la lista completa de idiomas soportados.
- Riesgo de alucinación: no se han publicado datos específicos en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero se debe consultar el archivo NOTICE del repositorio para avisos adicionales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/MiniCPM-V-4.7-35B-A3B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- GitHub de MiniCPM-V: https://github.com/openbmb/MiniCPM-V
- Variante DSpark: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark
- Repositorio llama.cpp-omni: https://github.com/OpenBMB/llama.cpp-omni
- MiniCPM-OCR: https://github.com/OpenBMB/MiniCPM-OCR
- LLaVA-UHD v4: https://github.com/THUMAI-Lab/LLaVA-UHD-v4
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/MiniCPM-V-4.7-35B-A3B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/MiniCPM-V-4.7-35B-A3B-GGUF/blob/main/accuracy-by-size.csv
