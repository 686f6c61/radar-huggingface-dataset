# Xylolabs/MiniCPM-OCR-1.0-GGUF

## Resumen

MiniCPM-OCR-1.0-GGUF es la versión cuantizada en formato GGUF del modelo openbmb/MiniCPM-OCR-1.0, un modelo de visión-lenguaje especializado en OCR y comprensión de documentos desarrollado por OpenBMB. La cuantización ha sido realizada por Xylolabs mediante el método imatrix, generando múltiples niveles de precisión (desde Q8_0 hasta Q3_K_M) para facilitar el despliegue en entornos con recursos limitados mediante llama.cpp.

El modelo base cuenta con 752 millones de parámetros (aproximadamente 0,75B) y está diseñado específicamente para el análisis de documentos centrados en texto: tablas, fórmulas, gráficos, sellos y extracción de información estructurada. Su enfoque en eficiencia lo posiciona como una alternativa ligera frente a modelos OCR de mayor tamaño, manteniendo un rendimiento competitivo en benchmarks de parsing documental del mundo real.

La relevancia de esta versión GGUF radica en que permite ejecutar el modelo en hardware de consumo mediante cuantización, con métricas de degradación medidas frente a BF16 (divergencia KL y acuerdo Top-1) publicadas para cada nivel de cuantización, lo que facilita elegir el equilibrio adecuado entre tamaño y precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 752.167.744 (aproximadamente 0,75B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M |
| Idiomas soportados | no disponible (la model card menciona documentos en chino e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector de visión mmproj-MiniCPM-OCR-1.0-Q8_0.gguf de 0,62 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (transformer, número de capas, mecanismo de atención, etc.). Se trata de un modelo de visión-lenguaje (pipeline image-text-to-text) de la familia MiniCPM-V/o, con 752 millones de parámetros totales. El modelo procesa imágenes junto con texto y genera respuestas textuales, empleando un proyector de visión separado (mmproj) que en esta versión GGUF se distribuye en cuantización Q8_0.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del modelo base menciona que está especializado en comprensión de documentos centrados en texto (texto, tablas, fórmulas, gráficos, sellos y extracción de información estructurada) y que maneja documentos en chino e inglés, incluyendo escaneos, páginas curvadas, fotografías, páginas sesgadas y recapturas.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) y parsing de documentos en imágenes y PDF.
- Comprensión de documentos centrados en texto: tablas, fórmulas matemáticas, gráficos y sellos.
- Extracción de información estructurada a partir de documentos.
- Manejo de documentos en chino e inglés.
- Procesamiento de capturas del mundo real: escaneos, páginas curvadas, fotografías, páginas sesgadas y recapturas.
- Generación de texto conversacional (etiqueta conversational en los metadatos).
- Compatible con endpoints (tag endpoints_compatible).
- No hay información disponible sobre tool calling, function calling, capacidades de agentes o modo de razonamiento explícito.

## Casos de uso

- Digitalización de archivos administrativos: el modelo puede procesar escaneos de documentos en chino e inglés, extrayendo texto y estructura incluso en páginas sesgadas o curvadas, gracias a su entrenamiento específico en capturas del mundo real.
- Extracción de tablas de informes: permite convertir tablas presentes en PDF o imágenes en datos estructurados, útil para pipelines de ingestión de datos en empresas.
- Reconocimiento de fórmulas matemáticas: puede transcribir fórmulas presentes en documentos técnicos o académicos, facilitando su conversión a formatos como LaTeX en flujos de publicación.
- Procesamiento de facturas y recibos: la extracción de información estructurada permite automatizar la captura de datos en sistemas de contabilidad o gestión documental.
- Despliegue en dispositivos con recursos limitados: al estar cuantizado en GGUF (desde 0,46 GB en Q3_K_M hasta 0,82 GB en Q8_0), puede ejecutarse en equipos sin GPU dedicada mediante llama.cpp, manteniendo datos sensibles en local.
- Integración en aplicaciones móviles o de escritorio: la versión GGUF permite ejecución offline en entornos de escritorio, y existe una demo iOS del modelo base para parsing documental on-device.
- Pipeline de OCR en servidores sin GPU: mediante llama.cpp con el proyector mmproj, se puede desplegar en CPU para tareas de parsing documental con requisitos de memoria reducidos.

## Benchmarks y rendimiento

La model card de esta versión GGUF publica métricas de degradación por cuantización medidas en NVIDIA H200 con llama.cpp (b13270, `-ngl 99`) frente a BF16 sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---|---|---|---|---|---|
| Q8_0 | 0,82 GB | 0,00193 | 0,00210 | 0,00280 | 0,00227 | 97,55% |
| Q6_K | 0,75 GB | 0,00370 | 0,00391 | 0,00457 | 0,00406 | 96,85% |
| Q5_K_M | 0,62 GB | 0,01112 | 0,01138 | 0,01358 | 0,01202 | 94,44% |
| Q5_K_S | 0,59 GB | 0,01551 | 0,01716 | 0,02078 | 0,01781 | 93,49% |
| Q4_K_M | 0,56 GB | 0,03054 | 0,03524 | 0,03816 | 0,03465 | 91,03% |
| Q4_K_S | 0,52 GB | 0,03956 | 0,04878 | 0,05114 | 0,04649 | 89,40% |
| IQ4_XS | 0,49 GB | 0,05877 | 0,06873 | 0,07296 | 0,06682 | 87,61% |
| Q3_K_M | 0,46 GB | 0,10252 | 0,13136 | 0,12371 | 0,11920 | 84,15% |

La model card del modelo base menciona una puntuación de 93,68 en Real5-OmniDocBench, con resultados destacados en OmniDocBench v1.6, Wild-OmniDocBench y olmOCR-Bench. No se han publicado en la información disponible resultados detallados de benchmarks como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 0,46 GB (Q3_K_M) y 0,82 GB (Q8_0) para los pesos del modelo, más 0,62 GB del proyector de visión mmproj en Q8_0. En total, menos de 1,5 GB en la configuración más exigente.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM. Las métricas de la model card se midieron en NVIDIA H200, pero el tamaño reducido permite ejecución en GPUs de consumo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (llama-mtmd-cli), Ollama, vLLM, SGLang, imagen Docker oficial del modelo base. La model card indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-OCR-1.0-GGUF (Xylolabs) | 752M | no disponible | OCR y parsing documental | Apache 2.0 | Hugging Face (GGUF) |
| MiniCPM-OCR-1.0 (OpenBMB) | 752M | no disponible | OCR y parsing documental | Apache 2.0 | Hugging Face, API, SDK |
| MiniCPM-OCR-1.0-DSpark (OpenBMB) | no disponible | no disponible | OCR y parsing documental | no disponible | Hugging Face |

La información disponible no incluye datos de modelos comparables de otros desarrolladores (por ejemplo, otros modelos OCR de tamaño similar), por lo que no se puede establecer una comparativa detallada frente a alternativas externas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; como todo modelo generativo, existe riesgo de inventar contenido en documentos ambiguos o de baja calidad.
- Limitaciones de contexto o idioma: la model card del modelo base menciona soporte para chino e inglés; no se detallan otros idiomas. La longitud de contexto no está disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y aviso de licencia. Es necesario conservar el archivo LICENSE y NOTICE incluidos.
- Caveats para producción: las métricas de cuantización muestran degradación notable por debajo de Q4_K_M (Top-1 del 87,61% en IQ4_XS y 84,15% en Q3_K_M), por lo que para tareas de OCR precisas se recomienda Q5_K_M o superior. El proyector de visión debe descargarse por separado (mmproj-MiniCPM-OCR-1.0-Q8_0.gguf). La versión GGUF no incluye información sobre el entrenamiento ni la arquitectura interna del modelo base.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/Xylolabs/MiniCPM-OCR-1.0-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Variante DSpark: https://huggingface.co/openbmb/MiniCPM-OCR-1.0-DSpark
- GitHub MiniCPM-OCR: https://github.com/OpenBMB/MiniCPM-OCR
- GitHub MiniCPM-V/o: https://github.com/openbmb/MiniCPM-V
- Guía de despliegue: https://github.com/OpenBMB/MiniCPM-OCR/blob/main/docs/minicpm_ocr_tutorial_en.md
- Agent Skill (SKILL.md): https://github.com/OpenBMB/MiniCPM-OCR/blob/main/docs/SKILL_en.md
- Demo iOS: https://github.com/OpenBMB/MiniCPM-V-Apps/blob/main/README.md#11-ios-demo
- Playground (CN): https://platform.modelbest.cn/console/playground/document-parse
- Playground (Global): https://platform.modelbest.ai/console/playground/document-parse
- Documentación API (CN): https://platform.modelbest.cn/console/docs/api/document-parse
- Documentación API (Global): https://platform.modelbest.ai/console/docs/api/document-parse
- Discord: https://discord.gg/JE8KQqtdn
