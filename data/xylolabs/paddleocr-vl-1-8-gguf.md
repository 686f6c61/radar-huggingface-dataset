# Xylolabs/PaddleOCR-VL-1.8-GGUF

## Resumen

PaddleOCR-VL-1.8-GGUF es la versión cuantizada en formato GGUF de PaddleOCR-VL-1.8, un modelo visión-lenguaje orientado al análisis y extracción de contenido de documentos. Lo publica el usuario Xylolabs, que parte de los pesos oficiales de PaddlePaddle/PaddleOCR-VL-1.8 y aplica cuantización con imatrix para generar ficheros compatibles con llama.cpp. El modelo resuelve tareas de parsing de documentos: pasar una imagen de página, tabla o captura a texto estructurado mediante instrucciones en lenguaje natural.

La relevancia de esta ficha está en el tamaño: el modelo tiene 466.654.208 parámetros (unos 467 millones) en pesos completos, lo que permite ejecutarlo en GPUs de consumo e incluso en equipos con poca VRAM. El repositorio ocupa 3,5 GB e incluye múltiples cuantizaciones desde Q8_0 (0,54 GB) hasta Q3_K_M (0,27 GB), además de un proyector de visión separado `mmproj-PaddleOCR-VL-1.8-Q8_0.gguf` de 0,60 GB. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo vision-lenguaje multimodal, base PaddleOCR-VL-1.8) |
| Parametros totales | 466.654.208 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M (imatrix) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + proyector de visión mmproj en Q8_0 |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible una descripción detallada de la arquitectura interna del modelo base PaddleOCR-VL-1.8: ni composición del transformer o componente de visión, ni número de capas, ni dimensiones del proyector. Lo que sí consta es que se trata de un modelo multimodal de tipo imagen-texto-a-texto, con un proyector de visión empaquetado por separado en formato GGUF (`mmproj-PaddleOCR-VL-1.8-Q8_0.gguf`, 0,60 GB) que debe cargarse junto al modelo principal para el pipeline de visión.

Respecto al entrenamiento, la información disponible no detalla número de tokens, composición del dataset ni si hubo fases de RLHF o DPO. La model card del cuantizador incluye una nota interna que menciona que el artículo asociado indica que el entrenamiento de la versión 1.8 parte de PaddleOCR-VL-1.6, pero no se aportan más detalles. La cuantización emplea imatrix (importance matrix) y los resultados de precisión se midieron con llama.cpp b13270 frente a BF16.

## Capacidades

- Análisis de imágenes de documentos y conversión a texto estructurado (pipeline image-text-to-text).
- Interpretación de tablas, formularios y páginas complejas según la naturaleza OCR del modelo base.
- Generación de texto condicionada a imagen mediante instrucciones en lenguaje natural.
- Soporte de conversación multi-turno (etiqueta `conversational` en el Hub).
- Compatibilidad con `llama-mtmd-cli` y el pipeline multimodal de llama.cpp.
- Soporte de cuantización con imatrix para reducir el tamaño manteniendo la fidelidad respecto a BF16.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de facturas y tickets: el modelo recibe la imagen y devuelve los campos en texto estructurado, con un tamaño que permite ejecución en servidor pequeño o en local.
- Extracción de tablas de informes PDF: útil en pipelines de contabilidad o análisis financiero donde interesa convertir tablas escaneadas a formato tabular, aprovechando la naturaleza OCR de PaddleOCR-VL.
- Procesamiento de formularios administrativos: clasificación y lectura de campos en oficinas con requisitos de privacidad, ya que el modelo puede ejecutarse en local sin enviar documentos a la nube.
- Archivística y digitalización masiva: con las cuantizaciones Q4_K_M (0,32 GB) o Q3_K_M (0,27 GB) se puede desplegar en CPUs o GPUs modestas para lotes grandes de páginas escaneadas.
- Integración en herramientas de accesibilidad: descripción y extracción de contenido de capturas de pantalla o imágenes para usuarios con discapacidad visual.
- Búsqueda documental aumentada: usar el modelo como paso de OCR/parsing antes de indexar contenido en un sistema RAG, reduciendo costes frente a modelos de visión de mayor tamaño.
- Evaluación en entornos con VRAM limitada: las cuantizaciones IQ4_XS y Q3_K_M están pensadas explícitamente para configuraciones con poca memoria.

## Benchmarks y rendimiento

La model card del cuantizador publica métricas de fidelidad de la cuantización frente a BF16 (divergencia KL y top-1 agreement), medidas en GPU NVIDIA CUDA con llama.cpp b13270 (`-ngl 99`) sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 0,54 GB | 0,00342 | 0,00167 | 0,01004 | 0,00504 | 95,53% |
| Q6_K | 0,44 GB | 0,02877 | 0,00938 | 0,01989 | 0,01935 | 90,94% |
| Q5_K_M | 0,38 GB | 0,08201 | 0,02965 | 0,05309 | 0,05492 | 85,09% |
| Q5_K_S | 0,36 GB | 0,08277 | 0,03093 | 0,05396 | 0,05588 | 84,86% |
| Q4_K_M | 0,32 GB | 0,13490 | 0,07929 | 0,10966 | 0,10795 | 79,16% |
| Q4_K_S | 0,32 GB | 0,16707 | 0,09226 | 0,14742 | 0,13558 | 76,39% |
| IQ4_XS | 0,29 GB | 0,24690 | 0,10420 | 0,27533 | 0,20881 | 73,10% |
| Q3_K_M | 0,27 GB | 0,36510 | 0,18198 | 0,36005 | 0,30238 | 69,10% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K o métricas OCR específicas como CER/WER) en la información disponible. La model card menciona un `BENCHMARKS.md` con una tabla comparativa frente a otras cuantizaciones, pero su contenido no está incluido en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: entre ~0,9 GB (Q3_K_M + mmproj 0,60 GB) y ~1,15 GB (Q8_0 + mmproj 0,60 GB) para los pesos; el KV cache y el búfer de imagen añaden consumo adicional no especificado.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; en la práctica, RTX 3050/4060 o superiores funcionan sin problemas. La model card cita mediciones realizadas en GPU NVIDIA CUDA con `-ngl 99`.
- Cabe en GPUs de consumo: sí, incluida la gama baja (GTX 1650, RTX 3050, iGPU con memoria compartida suficiente). Con cuantizaciones de 4 bits o menos también es viable en CPU.
- Opciones de despliegue: llama.cpp (llama-mtmd-cli, servidor llama-server), Ollama, y cualquier frontend compatible con GGUF multmodal. Compatible con `endpoints_compatible` en Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles.
- Notas de memoria: las cuantizaciones IQ4_XS y Q3_K_M están marcadas explícitamente como opciones "para configuraciones con poca memoria"; el proyector de visión debe cargarse siempre aparte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-GGUF (este) | 466.654.208 | No disponible | GGUF (Q8_0 a Q3_K_M) | Apache 2.0 | Hub HF (470 descargas) |
| PaddlePaddle/PaddleOCR-VL-1.8 | No disponible | No disponible | Pesos originales (no detallado) | Apache 2.0 | Hub HF |
| PaddleOCR-VL-1.6 | No disponible | No disponible | Pesos originales | Apache 2.0 (según nota de la card) | Hub HF |

No se han identificado en la información disponible modelos comparables adicionales (como otros OCR vision-lenguaje cuantizados en GGUF) con los que contrastar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Sesgos: no se detallan sesgos conocidos en la información proporcionada.
- Riesgo de alucinación: como modelo generativo multimodal, puede producir texto plausible pero incorrecto en zonas de documento mal leídas; no se aportan tasas de error OCR medidas.
- Contexto: la longitud de contexto no está publicada; no se garantiza el manejo de documentos largos en una sola pasada.
- Idiomas: la información de idiomas no está disponible, pese a que la model card del modelo base menciona "broader language coverage".
- Pérdida por cuantización: las cuantizaciones bajas tienen una degradación notable (Q3_K_M baja a 69,10% de top-1 y Mean KL de 0,30); para tareas sensibles se recomienda Q6_K o Q8_0.
- Licencia: Apache 2.0, permite uso comercial. La card contiene notas internas del cuantizador (`TODO`) sobre la confirmación de la cadena de licencia y del modelo base, lo que conviene revisar antes de uso en producción.
- Dependencia del proyector de visión: sin `mmproj-PaddleOCR-VL-1.8-Q8_0.gguf` el pipeline multimodal no funciona.
- Repositorio reciente: creado el 20 de diciembre de 2026 y con 0 likes; conviene validar la calidad antes de adopción productiva.

## Enlaces

- Hugging Face (cuantizador): https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-GGUF
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio del proyecto de cuantización (referenciado en la card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Artículo citado (arXiv): 2612.04209
- BENCHMARKS.md (relativo al repo del cuantizador): https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-GGUF/blob/main/accuracy-by-size.csv
