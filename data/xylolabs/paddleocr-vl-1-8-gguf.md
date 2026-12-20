# Xylolabs/PaddleOCR-VL-1.8-GGUF

## Resumen

PaddleOCR-VL-1.8-GGUF es la versión cuantizada en formato GGUF del modelo multimodal PaddleOCR-VL-1.8, desarrollado por PaddlePaddle para el análisis y reconocimiento de documentos (document parsing). El modelo es de tipo image-text-to-text: recibe una imagen y genera texto, lo que lo hace adecuado para tareas de OCR, extracción de tablas, reconocimiento de estructura documental y transcripción de contenido visual. Esta versión concreta ha sido producida por Xylolabs mediante cuantización con imatrix, con el objetivo de reducir el tamaño de los pesos para su despliegue en entornos con recursos limitados.

El modelo base cuenta con 466.654.208 parámetros (aproximadamente 467 millones), lo que lo sitúa en la categoría de modelos pequeños y ligeros, aptos para ejecución en CPU y GPU de gama media. La cuantización reduce el tamaño de los ficheros de pesos a entre 0,27 GB y 0,54 GB según el nivel de precisión elegido, manteniendo un proyector de visión separado (`mmproj-PaddleOCR-VL-1.8-Q8_0.gguf`, 0,60 GB). La relevancia actual del modelo radica en la combinación de un tamaño reducido con capacidades de análisis documental, lo que facilita su integración en pipelines de extracción de información sin requerir hardware de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text (vision-language), detalles internos no disponibles |
| Parametros totales | 466.654.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. El pipeline declarado es image-text-to-text, lo que implica un componente de visión (proyector multimodal) acoplado a un modelo de lenguaje. El proyector de visión se distribuye como fichero GGUF independiente en cuantización Q8_0 (0,60 GB). La cuantización de los pesos se ha realizado con imatrix, técnica que utiliza matrices de importancia para minimizar la pérdida de calidad en los niveles de cuantización bajos.

Según los comentarios incluidos en la model card, el entrenamiento de PaddleOCR-VL-1.8 parte de PaddleOCR-VL-1.6, y el modelo se asocia al paper con identificador arXiv:2612.04209. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset ni procesos de RLHF o DPO. La model card incluye notas internas (comentarios TODO) que indican que ciertos metadatos, como la cadena exacta de licencia y el base_model, están pendientes de confirmar por parte del autor de la cuantización.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos.
- Análisis y parsing de documentos: extracción de texto, estructura y posiblemente tablas.
- Generación de descripciones de imágenes ("Describe this image" como prompt de ejemplo).
- Procesamiento multimodal image-text-to-text mediante `llama-mtmd-cli` con fichero mmproj.
- Conversacional (etiqueta `conversational` en los metadatos del Hub).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo thinking.

## Casos de uso

- Digitalización de documentos escaneados: el modelo recibe la imagen de una página y genera el texto transcrito, aprovechando su naturaleza image-text-to-text para convertir documentos físicos en texto editable en pipelines de archivo.
- Extracción de datos de facturas y formularios: al ser un modelo de parsing documental, puede integrarse en flujos de contabilidad para extraer campos de documentos estructurados, con la ventaja de un tamaño de 467 millones de parámetros que permite ejecución local.
- Procesamiento de documentos en entornos con recursos limitados: las cuantizaciones Q3_K_M (0,27 GB) e IQ4_XS (0,29 GB) permiten desplegar el modelo en máquinas con poca memoria, ideal para oficinas o dispositivos edge donde no hay GPU dedicada.
- Integración en pipelines de CI/CD para verificación de documentos: el modelo puede usarse para comprobar automáticamente el contenido de imágenes o PDFs renderizados dentro de un flujo de integración, validando que los documentos generados contienen el texto esperado.
- Descripción automática de imágenes en catálogos: con el prompt de descripción de imagen, el modelo puede generar metadatos textuales para bases de datos de imágenes, aunque su orientación principal es documental.
- Servicio de OCR como API local: gracias a la compatibilidad con endpoints y a llama.cpp, puede exponerse como servicio HTTP para que otras aplicaciones envíen imágenes y reciban texto, sin depender de servicios en la nube.
- Análisis de capturas de pantalla en herramientas de accesibilidad: el modelo puede transcribir el contenido textual de capturas para alimentar lectores de pantalla o sistemas de búsqueda sobre imágenes.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente a BF16, medidas con llama.cpp (b13270, `-ngl 99`) en GPU NVIDIA CUDA sobre WikiText-2, chat y texto reservado (held-out). No son benchmarks de tareas OCR, sino de divergencia KL y acuerdo Top-1.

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

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, métricas OCR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,27 GB y 0,54 GB para los pesos cuantizados, más 0,60 GB del proyector de visión en Q8_0; en total, aproximadamente 0,9 GB a 1,2 GB de memoria para pesos, sin contar el contexto KV.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM puede ejecutar las cuantizaciones más bajas; para Q8_0 se recomienda al menos 4 GB. El modelo es lo suficientemente pequeño para ejecutarse en CPU.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso integradas con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` con `--mmproj`), y por extensión los servidores compatibles con GGUF como llama-server; no se mencionan vLLM, Ollama o TGI en la documentación.
- Latencia y throughput estimados: no disponibles. La model card indica que las mediciones se realizaron con `-ngl 99` en GPU NVIDIA CUDA, pero no publica cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-GGUF (Xylolabs) | 467 M | no disponible | Apache 2.0 | GGUF cuantizado | Version cuantizada con imatrix; 8 niveles de cuantizacion |
| PaddleOCR-VL-1.8 (PaddlePaddle) | 467 M | no disponible | Apache 2.0 | safetensors | Modelo base oficial en BF16 |
| PaddleOCR-VL-1.6 | no disponible | no disponible | Apache 2.0 | no disponible | Version anterior; segun la model card, 1.8 parte de 1.6 |
| Otros modelos OCR/VL ligeros | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita a las variantes del propio modelo, ya que no se han proporcionado datos de modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentación.
- Riesgo de alucinación: inherente a los modelos generativos image-text-to-text; en tareas OCR puede producir texto plausible pero incorrecto, por lo que se recomienda validación en producción.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados; la model card menciona "broader language coverage" en el título del modelo base, pero sin detalle.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; deben conservarse los ficheros LICENSE y NOTICE.
- Caveats para producción: la model card contiene comentarios TODO del autor indicando que la cadena de licencia y el base_model están pendientes de confirmar; la cuantización Q3_K_M e IQ4_XS presentan una divergencia KL elevada (Mean KL 0,30 y 0,21 respectivamente) y un Top-1 por debajo del 74%, por lo que no se recomiendan para tareas sensibles a la precisión. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- El modelo requiere cargar dos ficheros (pesos + mmproj) para el procesamiento de imágenes; omitir el mmproj deshabilita la entrada visual.

## Enlaces

- Hugging Face (cuantización): https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-GGUF
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Paper (referencia arXiv en tags): arxiv:2612.04209
- BENCHMARKS.md: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-GGUF/blob/main/accuracy-by-size.csv
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
