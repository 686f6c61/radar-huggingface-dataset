# Xylolabs/MiniCPM-OCR-1.0-GGUF

## Resumen
MiniCPM-OCR-1.0-GGUF es la version cuantizada en formato GGUF del modelo MiniCPM-OCR-1.0, desarrollado originalmente por OpenBMB y convertido a GGUF por Xylolabs. Se trata de un modelo multimodal de tipo image-text-to-text especializado en reconocimiento optico de caracteres (OCR) y analisis de documentos, con 752 millones de parametros en los pesos publicados (el modelo base se anuncia como 1.3B en la documentacion de OpenBMB). El modelo resuelve el problema de extraer texto e interpretar documentos e imagenes de forma local, sin depender de APIs externas.

La relevancia de esta publicacion radica en que Xylolabs ha generado una familia completa de cuantizaciones imatrix (desde Q8_0 hasta Q3_K_M) con mediciones de fidelidad frente a BF16, lo que permite ejecutar OCR multimodal en GPUs de consumo de 8 GB o en equipos con memoria limitada. El proyecto incluye un proyector de vision independiente (`mmproj-MiniCPM-OCR-1.0-Q8_0.gguf`, 0.62 GB) y esta preparado para funcionar con `llama-mtmd-cli` de llama.cpp a partir de la build b12343.

El modelo hereda la licencia Apache 2.0 del modelo base y esta orientado a despliegues de autoalojamiento (vLLM, SGLang, llama.cpp, Ollama) y a aplicaciones moviles offline, segun la documentacion oficial de MiniCPM-OCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text con proyector de vision) |
| Parametros totales | 752.167.744 (segun metadatos del Hub); el modelo base se anuncia como 1.3B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (mencionado en la seccion de hardware: "Q8_0 fits an 8 GB GPU with a 32K context") |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix), con proyector de vision separado en Q8_0 |

## Arquitectura y entrenamiento
No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Se trata de un modelo multimodal de tipo image-text-to-text, con un proyector de vision separado que en llama.cpp se distribuye como archivo `mmproj-MiniCPM-OCR-1.0-Q8_0.gguf` de 0.62 GB. La version GGUF ha sido convertida from el modelo base `openbmb/MiniCPM-OCR-1.0` (revision `883ca368d1`) y cuantizada con el metodo imatrix, lo que implica el uso de informacion de importancia de pesos para mejorar la fidelidad de las cuantizaciones de baja precision.

Los detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset y tecnicas de alineacion (RLHF, DPO) no estan disponibles en la informacion proporcionada. Xylolabs aporta como innovacion tecnica principal la generacion de cuantizaciones calibradas con imatrix y la publicacion de metricas de divergencia KL frente al modelo BF16 en tres conjuntos de evaluacion (WikiText-2, chat y texto reservado), lo que permite elegir el nivel de cuantizacion segun los requisitos de memoria y precision.

## Capacidades
- Reconocimiento optico de caracteres (OCR) sobre imagenes y documentos.
- Procesamiento de entradas de tipo imagen-texto (pipeline image-text-to-text).
- Conversacion multimodal de un solo turno o multiturno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecucion local en llama.cpp mediante `llama-mtmd-cli` y formato GGUF.
- Soporte de proyector de vision separado para reducir el uso de memoria.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling, agentes, razonamiento multi-paso o modo de pensamiento: no disponible en la informacion proporcionada.

## Casos de uso
- Digitalizacion de documentos en local: usar `llama-mtmd-cli` con el archivo `mmproj` para extraer texto de facturas, recibos o formularios sin enviar datos a servicios externos, en el rango de cuantizacion Q4_K_M (0.56 GB) o superior.
- OCR en dispositivos con poca memoria: emplear las cuantizaciones IQ4_XS (0.49 GB) o Q3_K_M (0.46 GB) para equipos con menos de 4 GB de VRAM, aceptando una reduccion de fidelidad (top-1 del 87,61 % y 84,15 % respectivamente frente a BF16).
- Integracion en pipelines de documentacion con agentes: la model card incluye un prompt de inicio rapido para que un agente de codigo instale el modelo y procese el primer documento, lo que facilita la automatizacion de tareas de extraccion en entornos de desarrollo.
- Analisis de capturas y texto de imagenes en aplicaciones de escritorio: el formato GGUF y el soporte de llama.cpp permiten incrustar el modelo en aplicaciones de escritorio que procesan imagenes con texto.
- Autoalojamiento en servidores propios: la documentacion oficial de MiniCPM-OCR indica despliegue mediante vLLM, SGLang, llama.cpp, Ollama y una imagen Docker oficial, adequate para entornos donde los datos no pueden salir del plano de control.
- Aplicaciones moviles offline: segun la documentacion de MiniCPM, existe una demo de iOS para analisis de documentos en dispositivo, aunque el soporte movil esta actualmente limitado a iOS.
- Evaluacion comparativa de precision frente a tamaño: los archivos `accuracy-by-size.csv` y `BENCHMARKS.md` permiten a investigadores medir el compromiso entre tamano de cuantizacion y fidelidad (KL y top-1) para seleccionar el punto de operacion adecuado.

## Benchmarks y rendimiento

| Cuantizacion | Archivo | Tamano | KL WikiText-2 | KL chat | KL held-out | KL media | Top-1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | `MiniCPM-OCR-1.0-Q8_0.gguf` | 0.82 GB | 0.00193 | 0.00210 | 0.00280 | 0.00227 | 97.55 % |
| Q6_K | `MiniCPM-OCR-1.0-Q6_K.gguf` | 0.75 GB | 0.00370 | 0.00391 | 0.00457 | 0.00406 | 96.85 % |
| Q5_K_M | `MiniCPM-OCR-1.0-Q5_K_M.gguf` | 0.62 GB | 0.01112 | 0.01138 | 0.01358 | 0.01202 | 94.44 % |
| Q5_K_S | `MiniCPM-OCR-1.0-Q5_K_S.gguf` | 0.59 GB | 0.01551 | 0.01716 | 0.02078 | 0.01781 | 93.49 % |
| Q4_K_M | `MiniCPM-OCR-1.0-Q4_K_M.gguf` | 0.56 GB | 0.03054 | 0.03524 | 0.03816 | 0.03465 | 91.03 % |
| Q4_K_S | `MiniCPM-OCR-1.0-Q4_K_S.gguf` | 0.52 GB | 0.03956 | 0.04878 | 0.05114 | 0.04649 | 89.40 % |
| IQ4_XS | `MiniCPM-OCR-1.0-IQ4_XS.gguf` | 0.49 GB | 0.05877 | 0.06873 | 0.07296 | 0.06682 | 87.61 % |
| Q3_K_M | `MiniCPM-OCR-1.0-Q3_K_M.gguf` | 0.46 GB | 0.10252 | 0.13136 | 0.12371 | 0.11920 | 84.15 % |

Las mediciones se realizaron en una NVIDIA H200 con llama.cpp (b13270, `-ngl 99`) y comparan cada cuantizacion frente al modelo BF16. No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: la model card indica que `Q8_0` (0.82 GB de pesos) cabe en una GPU de 8 GB con contexto de 32K, incluyendo el proyector de vision de 0.62 GB.
- Cuantizaciones menores: Q4_K_M (0.56 GB) e IQ4_XS (0.49 GB) permiten ejecucion en GPUs de gama baja y equipos con memoria limitada; el repo completo ocupa 5.4 GB.
- GPU recomendadas: no se especifican modelos concretos en la documentacion, pero las pruebas se hicieron en NVIDIA H200; las cuantizaciones caben en GPUs de consumo como RTX 4090 para las versiones de baja precision.
- Caben en GPU de consumo: si, en el rango de 8 GB de VRAM para Q8_0 con contexto de 32K, segun la model card.
- Opciones de despliegue: llama.cpp (build b12343 o superior, con `llama-mtmd-cli`), vLLM, SGLang, Ollama y una imagen Docker oficial segun la documentacion de MiniCPM-OCR; el modelo esta marcado como `endpoints_compatible`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM-OCR-1.0-GGUF | 752 M (pesos publicados) | 32K | Apache 2.0 | GGUF (imatrix) | Cuantizaciones Q8_0 a Q3_K_M con metricas KL y top-1 |
| openbmb/MiniCPM-OCR-1.0 | 1.3B (segun documentacion) | no disponible en la info | Apache 2.0 | safetensors (no confirmado) | Modelo base del que deriva esta version |
| openbmb/MiniCPM-OCR-1.0-DSpark | no disponible | no disponible | no disponible | no disponible | Variante relacionada mencionada en la model card |
| Otros modelos OCR comparables | no disponible | no disponible | no disponible | no disponible | La model card referencia un "Full rival table" en BENCHMARKS.md no incluido en la informacion |

## Limitaciones y advertencias
- No se dispone de informacion sobre sesgos, composicion del dataset ni comportamiento en dominios especificos.
- Riesgo de alucinacion inherente a los modelos generativos; en tareas de OCR, la extraccion de texto debe validarse en aplicaciones criticas.
- La cuantizacion introduce divergencia respecto a BF16; las versiones IQ4_XS y Q3_K_M reducen el top-1 al 87,61 % y 84,15 % respectivamente, por lo que no son adecuadas para tareas que requieran alta fidelidad.
- Los idiomas soportados no estan documentados en la informacion disponible.
- Requiere llama.cpp build b12343 o superior para los tensores de atencion fusionados; versiones anteriores pueden no cargar el modelo correctamente.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar las condiciones del modelo base `openbmb/MiniCPM-OCR-1.0` y el archivo NOTICE.
- El soporte movil de la documentacion oficial esta limitado a iOS.
- No se han publicado datos de latencia o throughput, lo que dificulta planificar despliegues de produccion.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM-OCR-1.0-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Variante DSpark: https://huggingface.co/openbmb/MiniCPM-OCR-1.0-DSpark
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/minicpm-ocr-1.0-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio GitHub MiniCPM-OCR: https://github.com/OpenBMB/MiniCPM-OCR
- Guia de despliegue: https://github.com/OpenBMB/MiniCPM-OCR/blob/main/docs/minicpm_ocr_tutorial_en.md
- SKILL.md (agent skill): https://github.com/OpenBMB/MiniCPM-OCR/blob/main/docs/SKILL_en.md
- Demo iOS: https://github.com/OpenBMB/MiniCPM-V-Apps/blob/main/README.md#11-ios-demo
- Playground (global): https://platform.modelbest.ai/console/playground/document-parse
- Documentacion API (global): https://platform.modelbest.ai/console/docs/api/document-parse
- Discord: https://discord.gg/JE8KQqtdn
