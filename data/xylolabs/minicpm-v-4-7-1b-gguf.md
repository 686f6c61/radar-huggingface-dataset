# Xylolabs/MiniCPM-V-4.7-1B-GGUF

## Resumen

MiniCPM-V-4.7-1B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal openbmb/MiniCPM-V-4.7-1B, publicada por Xylolabs. El modelo base, desarrollado por OpenBMB, es un modelo de visión-lenguaje (image-text-to-text) de 1.006.209.856 parámetros que forma parte de la familia MiniCPM-V 4.7 y está orientado a comprensión de imagen única, múltiples imágenes y vídeo en dispositivos con recursos limitados.

La relevancia de esta ficha reside en la cuantización: Xylolabs ofrece ocho variantes GGUF (desde Q8_0 hasta Q3_K_M) generadas con cuantización imatrix y validadas frente al modelo BF16 en WikiText-2, chat y texto retenido, con métricas de divergencia KL y acuerdo top-1. Esto permite desplegar un modelo multimodal de ~1B en hardware de consumo y en plataformas móviles (iOS, Android, HarmonyOS) mediante llama.cpp, vLLM, SGLang u Ollama.

El modelo base emplea compresión temprana de tokens visuales dentro del codificador de visión (técnica intra-ViT de LLaVA-UHD v4) y soporta compresión mixta 4x/16x de tokens visuales. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal visión-lenguaje (image-text-to-text) basado en transformer; compresión temprana intra-ViT de tokens visuales y compresión mixta 4x/16x |
| Parametros totales | 1.006.209.856 (~1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M; proyector de visión mmproj en Q8_0 (0,73 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base MiniCPM-V 4.7-1B es un modelo de visión-lenguaje de la familia MiniCPM-V de OpenBMB, con capacidades de comprensión de imagen única, múltiples imágenes y vídeo. Incorpora la técnica de compresión temprana intra-ViT procedente de LLaVA-UHD v4, que comprime los tokens visuales dentro del codificador de visión para reducir el cómputo en las capas posteriores del encoder. Además, soporta compresión mixta 4x/16x de tokens visuales, lo que permite ajustar el equilibrio entre detalle visual y coste de inferencia según la tarea.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del modelo base menciona la publicación de Self-Replay Fine-Tuning (SRFT) como método de ajuste fino para extender capacidades, pero no detalla el proceso de entrenamiento del modelo base. La cuantización de esta ficha se realizó con imatrix y se validó en una NVIDIA H200 con llama.cpp (build b13270, `-ngl 99`) frente al modelo BF16.

## Capacidades

- Comprensión de imagen única, múltiples imágenes y vídeo (pipeline image-text-to-text).
- Generación de texto conversacional a partir de entradas visuales y de texto.
- Compresión configurable de tokens visuales (4x/16x) para balancear detalle y coste.
- Despliegue en dispositivos móviles y plataformas on-device: iOS, Android y HarmonyOS.
- Soporte day-0 para plataformas de chip de Rockchip, Houmo, Intel, AMD y Arm.
- Compatibilidad con frameworks de inferencia: SGLang, vLLM, llama.cpp y Ollama.
- Compatibilidad con frameworks de ajuste fino: SWIFT y LLaMA-Factory.
- Variantes cuantizadas del modelo base en GGUF, BNB, AWQ y GPTQ, además de soporte de cuantización FP8.
- No se dispone de información sobre soporte de tool calling, function calling o agentes multi-paso en la información proporcionada.

## Casos de uso

- Descripción de imágenes en local: el modelo puede generar descripciones de una fotografía mediante `llama-mtmd-cli` con el proyector mmproj Q8_0, adecuado para entornos sin conexión o con requisitos de privacidad.
- Asistencia visual en dispositivos móviles: gracias al soporte de iOS, Android y HarmonyOS y a sus variantes GGUF de 0,60-1,09 GB, puede integrarse en aplicaciones móviles para tareas de comprensión visual on-device.
- Procesamiento de documentos y OCR exploratorio: el modelo base pertenece a la familia MiniCPM-V, con modelos OCR asociados (MiniCPM-OCR 1.0 y MiniCPM-OCR Jev) para parsing y verificación; el 1B puede usarse para extracción visual básica en pipelines con presupuesto de cómputo reducido.
- Comprensión de múltiples imágenes: el modelo base soporta multi-image understanding, útil para comparar capturas, revisar galerías o analizar secuencias de imágenes en aplicaciones de soporte.
- Análisis de vídeo ligero: el soporte de vídeo del modelo base permite aplicaciones de resumen o descripción de clips en entornos con recursos limitados.
- Evaluación y selección de cuantizaciones en producción: las métricas KL y top-1 publicadas por Xylolabs permiten elegir la variante (por ejemplo, Q4_K_M con 90,19% de top-1 y 0,69 GB, o Q8_0 con 97,74% y 1,09 GB) según el equilibrio entre precisión y memoria disponible.
- Despliegue en hardware heterogéneo: la compatibilidad con chips de Rockchip, Houmo, Intel, AMD y Arm facilita integrar el modelo en dispositivos edge y equipos locales con distintas arquitecturas.

## Benchmarks y rendimiento

Xylolabs publica métricas de fidelidad de la cuantización frente al modelo BF16, medidas en NVIDIA H200 con llama.cpp (b13270, `-ngl 99`):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 1,09 GB | 0,00170 | 0,00262 | 0,00228 | 0,00220 | 97,74% | 5/7 |
| Q6_K | 0,95 GB | 0,00337 | 0,00593 | 0,00426 | 0,00452 | 96,78% | 5/7 |
| Q5_K_M | 0,79 GB | 0,01019 | 0,01749 | 0,01332 | 0,01367 | 94,34% | 6/7 |
| Q5_K_S | 0,74 GB | 0,01613 | 0,02884 | 0,02552 | 0,02350 | 92,81% | 6/7 |
| Q4_K_M | 0,69 GB | 0,03088 | 0,05419 | 0,04305 | 0,04271 | 90,19% | 5/7 |
| Q4_K_S | 0,65 GB | 0,03692 | 0,06269 | 0,04930 | 0,04964 | 89,52% | 5/7 |
| IQ4_XS | 0,62 GB | 0,05007 | 0,08478 | 0,06479 | 0,06655 | 87,88% | 5/7 |
| Q3_K_M | 0,60 GB | 0,09821 | 0,16436 | 0,11272 | 0,12510 | 83,46% | 5/7 |

La model card del modelo base menciona que la variante 1B "supera sustancialmente a Qwen3.5 0.8B tanto en puntuación global como en eficiencia de inferencia" en modo Instruct, pero no se proporcionan los números concretos de esa comparación en la información disponible. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0,6 GB (Q3_K_M) y ~1,1 GB (Q8_0) para los pesos del modelo, más 0,73 GB del proyector de visión mmproj Q8_0; el total se sitúa aproximadamente entre 1,3 y 1,8 GB, sin contar la caché KV.
- GPU recomendadas: la validación se realizó en NVIDIA H200, pero el tamaño permite GPUs mucho menores; no se especifican modelos concretos recomendados en la información disponible.
- Cabe en GPU de consumo: sí, por el tamaño de los ficheros (0,60-1,09 GB más 0,73 GB de mmproj), es apto para GPUs de consumo con al menos ~2 GB de VRAM libre; no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp (incluido `llama-mtmd-cli`), Ollama, vLLM y SGLang; también soporte on-device en iOS, Android y HarmonyOS y en chips de Rockchip, Houmo, Intel, AMD y Arm.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-1B-GGUF (esta ficha) | ~1B | no disponible | Apache 2.0 | GGUF en Hugging Face | Cuantizaciones imatrix Q8_0 a Q3_K_M |
| openbmb/MiniCPM-V-4.7-1B | ~1B | no disponible | Apache 2.0 | Pesos base en Hugging Face | Modelo original sin cuantizar |
| Qwen3.5 0.8B | ~0,8B | no disponible | no disponible | no disponible | La model card indica que el 1B lo supera en puntuación global y eficiencia, sin cifras |
| MiniCPM-V 4.6 | no disponible | no disponible | no disponible | no disponible | Generación anterior de la familia; el 1B mejora sus capacidades base en modo Instruct |

No se dispone de más datos comparativos (contexto, benchmarks, licencias de los rivales) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se cuantifica en la información disponible; como modelo generativo multimodal de ~1B, debe validarse en tareas sensibles.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles; no asumir cobertura multilingüe sin verificación.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y conservación de avisos; el repositorio incluye LICENSE y NOTICE.
- Caveats de cuantización: las variantes por debajo de 4,5 bpw (IQ4_XS y Q3_K_M) están etiquetadas por el autor como destinadas a entornos con memoria limitada y muestran mayor divergencia KL (0,06655 y 0,12510 de Mean KL, respectivamente) y menor acuerdo top-1 (87,88% y 83,46%).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; conviene validar la reproducibilidad de las métricas publicadas antes de adoptarlo en producción.
- La model card del modelo base menciona capacidades de la familia (OCR, vídeo, multi-imagen) que pueden no estar plenamente verificadas en la variante 1B cuantizada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/MiniCPM-V-4.7-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Variante DSpark del modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark
- GitHub de MiniCPM-V: https://github.com/openbmb/MiniCPM-V
- Suite MiniCPM-OCR: https://github.com/OpenBMB/MiniCPM-OCR
- Documentación de despliegue de MiniCPM-o: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/deployment_en.md
- Blog sobre Self-Replay Fine-Tuning: https://openbmb.cn/en/blog/self-replay-fine-tuning
- LLaVA-UHD v4: https://github.com/THUMAI-Lab/LLaVA-UHD-v4
- BENCHMARKS.md: https://huggingface.co/Xylolabs/MiniCPM-V-4.7-1B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/MiniCPM-V-4.7-1B-GGUF/blob/main/accuracy-by-size.csv
