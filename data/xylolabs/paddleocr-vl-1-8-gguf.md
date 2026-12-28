# Xylolabs/PaddleOCR-VL-1.8-GGUF

## Resumen
PaddleOCR-VL-1.8 es un modelo de reconocimiento y comprensión de documentos desarrollado por PaddlePaddle (organización detrás de la suite PaddleOCR), con capacidad de procesar imágenes y texto ("image-text-to-text") para tareas de OCR y análisis de documentos. La presente ficha analiza la versión cuantizada **Xylolabs/PaddleOCR-VL-1.8-GGUF**, publicada por Xylolabs el 20 de diciembre de 2026, que ofrece los pesos del modelo base PaddlePaddle/PaddleOCR-VL-1.8 en formato GGUF con cuantizaciones con imatriz, listas para ejecutarse en llama.cpp.

Con **466.654.208 parámetros totales** (aproximadamente 467 M) y solo **0,54 GB en Q8_0**, está diseñado para despliegues con recursos limitados: incluso en cuantización Q4_K_M ocupa 0,32 GB de pesos, lo que permite ejecutar OCR y parsing de documentos en GPUs de consumo de 8 GB o menos. Es relevante porque democratiza el análisis de documentos en local y en entornos de borde, sin depender de servicios en la nube.

La licencia es Apache 2.0 y el modelo soporta pipeline de imagen-a-texto; el autor declara que la cuantización Q8_0 cabe en una GPU de 8 GB con contexto de 32K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal (visión-lenguaje) de tipo transformer, base PaddleOCR-VL-1.8; no se detalla la arquitectura exacta en la información disponible |
| Parametros totales | 466.654.208 (~467 M), según metadatos del Hub |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32K (según nota de hardware del autor para Q8_0); no se especifica en el modelo base |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M (todas con imatriz) |
| Idiomas soportados | No disponibles en los metadatos de la ficha; el modelo base se presenta con "cobertura lingüística amplia" en el título del modelo 1.8 |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), más proyector de visión mmproj-PaddleOCR-VL-1.8-Q8_0.gguf (0,60 GB) |

## Arquitectura y entrenamiento
PaddleOCR-VL-1.8 es un modelo multimodal de la familia PaddleOCR-VL orientado al análisis de documentos (parsing de PDF, OCR de textos, tablas y estructura). El repositorio cuantizado emplea la arquitectura original del modelo base, con un proyector de visión separado (`mmproj-PaddleOCR-VL-1.8-Q8_0.gguf`, 0,60 GB) que acompaña a los pesos GGUF del modelo de lenguaje. La model card no detalla la arquitectura interna (número de capas, dimensión de las capas de atención, mecanismo de atención) ni el esquema de entrenamiento (datos, número de tokens, RLHF o DPO).

Los pesos GGUF se generan con cuantización con imatriz (imatrix) de Xylolabs, con cuantizaciones calibradas mediante la divergencia KL frente al modelo BF16 en tres conjuntos: WikiText-2, chat y textos held-out. El modelo 1.8 aparece asociado al artículo arXiv 2612.04209 (referenciado en los tags del Hub). Según notas de la card, el entrenamiento de la versión 1.8 parte de PaddleOCR-VL-1.6, pero no se aportan cifras de tokens ni de composición del dataset.

## Capacidades
- Reconocimiento de texto en imágenes y documentos (OCR) con salida generativa.
- Comprensión de documentos: descripción de imágenes, lectura de tablas, layout y contenido.
- Generación de texto condicionada a imagen (pipeline image-text-to-text).
- Conversación multimodal: la card muestra un ejemplo (`Describe this image.`) con imagen adjunta.
- Soporte de cuantización para distintos niveles de memoria (desde Q8_0 a Q3_K_M) preservando métricas de fidelidad.
- Compatibilidad con llama.cpp (llama-mtmd-cli) y descarga vía Hugging Face CLI (`hf download`).
- No se documentan capacidades explícitas de tool calling, agentes multi-paso, thinking mode, audio ni matemáticas avanzadas en la información disponible.

## Casos de uso
- Digitalización de facturas y documentos administrativos: se puede pasar una imagen de factura a llama.cpp con llama-mtmd-cli y obtener el texto y su estructura; los 0,32-0,54 GB de pesos permiten ejecutarlo en un portátil o en un servidor de bajo coste para volcado masivo de PDFs escaneados.
- Extracción de texto de documentos en local con privacidad: al ejecutarse en GGUF vía llama.cpp, no requiere enviar imágenes a la nube, lo que encaja en entornos sanitarios, legales o con datos personales sujetos a SOC/ISO.
- Pipeline de indexación para RAG documental: OCR genera texto a partir de escaneos para alimentar un índice de vectores; la ventana de 32K permite procesar páginas complejas o bloques de páginas por llamada.
- Automatización de lectura de formularios y boletas: el modelo puede describir el contenido de imágenes de formularios en un flujo de back-office, como paso previo a extracción estructurada con reglas.
- Verificación y revisión de contratos escaneados: con cuantizaciones Q8_0/Q6_K se mantiene una alta fidelidad (Top-1 del 95,53% en Q8_0 y 90,94% en Q6_K) suficiente para tareas de lectura asistida donde la exactitud textual es crítica.
- Despliegue en dispositivos de borde o entornos sin GPU: con cuantizaciones Q4_K_S (0,32 GB) o Q3_K_M (0,27 GB) puede ejecutarse en CPU vía llama.cpp para prototipos de OCR en campo.
- Integración en aplicaciones de escritorio con llama.cpp como librería: permite añadir OCR sin dependencias de servicios externos, usando el proyector de visión Q8_0 (0,60 GB).

## Benchmarks y rendimiento

La model card publica una tabla de fidelidad de cuantización frente a BF16 en llama.cpp (b13270, `-ngl 99` en GPU NVIDIA CUDA):

| Quant | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 0,54 GB | 0,00342 | 0,00167 | 0,01004 | 0,00504 | 95,53% |
| Q6_K | 0,44 GB | 0,02877 | 0,00938 | 0,01989 | 0,01935 | 90,94% |
| Q5_K_M | 0,38 GB | 0,08201 | 0,02965 | 0,05309 | 0,05492 | 85,09% |
| Q5_K_S | 0,36 GB | 0,08277 | 0,03093 | 0,05396 | 0,05588 | 84,86% |
| Q4_K_M | 0,32 GB | 0,13490 | 0,07929 | 0,10966 | 0,10795 | 79,16% |
| Q4_K_S | 0,32 GB | 0,16707 | 0,09226 | 0,14742 | 0,13558 | 76,39% |
| IQ4_XS | 0,29 GB | 0,24690 | 0,10420 | 0,27533 | 0,20881 | 73,10% |
| Q3_K_M | 0,27 GB | 0,36510 | 0,18198 | 0,36005 | 0,30238 | 69,10% |

Estas métricas miden fidelidad de la cuantización respecto al modelo original, no calidad absoluta del modelo base frente a otros modelos de OCR. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 0,54 GB en Q8_0 (pesos del LLM) más 0,60 GB del proyector de visión Q8_0; en total ~1,1-1,2 GB solo de pesos, más KV cache para el contexto.
- GPU recomendada: la card indica que Q8_0 cabe en una GPU de 8 GB con contexto de 32K; GPUs de consumo como RTX 3060/4060 (8 GB) o superiores (RTX 4070, 4090) son suficientes; también A100/H100 para cargas en lote.
- Cabe en consumer GPU: sí, incluso en GPUs de 8 GB con Q8_0; con cuantizaciones Q4/Q3 cabe en GPUs de 4 GB o menos (los pesos son 0,27-0,32 GB).
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `-ngl 99`), descarga con Hugging Face CLI (`hf download`); el repo declara `endpoints_compatible`. No se documenta soporte en Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles; no se publican cifras de tokens/s ni tiempo por imagen.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos en la información proporcionada. Como referencia interna de la propia familia, se pueden comparar las cuantizaciones entre sí en la tabla de benchmarks (Q8_0 vs Q4_K_M vs Q3_K_M): el tamaño varía de 0,54 GB a 0,27 GB (2x) mientras que el Top-1 cae del 95,53% al 69,10%. Para comparar con otros modelos de OCR/visión-lenguaje (por ejemplo, la familia PaddleOCR-VL 1.0/1.5/1.6, mencionada en comentarios de la card) no hay cifras en la información disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; no se documentan sesgos en la información proporcionada.
- Riesgo de alucinación: el modelo es generativo image-text-to-text y la card indica métricas de fidelidad de cuantización, no de exactitud frente a ground truth de OCR; en guiones, tablas o imágenes degradadas puede generar contenido plausible pero incorrecto, por lo que en producción conviene validar con reglas o doble pasada.
- Limitaciones de contexto o idioma: la ventana de contexto (32K) se cita solo para el ajuste de hardware en Q8_0; los idiomas soportados no están especificados en los metadatos, aunque el título del modelo base menciona "cobertura lingüística amplia". No hay listado formal de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y conservación de la licencia; la card incluye archivos LICENSE y NOTICE que deben revisarse.
- Caveats para producción: los metadatos del repo indican relación `base_model_relation: quantized` con PaddlePaddle/PaddleOCR-VL-1.8 y commit `7ce6ff8e4a`; el proyector de visión se distribuye como archivo separado (`mmproj-PaddleOCR-VL-1.8-Q8_0.gguf`) y hay que cargarlo conjuntamente. Existen comentarios TODO en la card original sobre la cadena de licencia y el base_model declarados (el paper indica que 1.8 parte de 1.6), por lo que conviene contrastar con la card oficial del modelo base. Las métricas KL y Top-1 de la tabla miden fidelidad frente a BF16, no rendimiento OCR end-to-end.

## Enlaces
- Hugging Face (repo GGUF): https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-GGUF
- Hugging Face (modelo base): https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/paddleocr-vl-1.8-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Artículo arXiv referenciado: arxiv:2612.04209
- Archivo de benchmarks: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-GGUF/blob/main/BENCHMARKS.md
- Datos de precisión por tamaño: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-GGUF/blob/main/accuracy-by-size.csv
