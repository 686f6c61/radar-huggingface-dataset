# Xylolabs/Qwen3-VL-8B-Instruct-GGUF

## Resumen

Xylolabs/Qwen3-VL-8B-Instruct-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo Qwen/Qwen3-VL-8B-Instruct, publicado por Xylolabs y orientado a su ejecución con llama.cpp. El modelo base es un modelo multimodal de 8.190.735.360 parámetros (aproximadamente 8,19 mil millones) desarrollado por el equipo Qwen, que combina generación de texto con comprensión de imágenes y vídeo. Esta versión GGUF resuelve el problema de desplegar un modelo de visión-lenguaje de 8B en hardware de consumo y estaciones de trabajo con GPU de 24 GB o Apple Silicon, manteniendo una calidad cercana al original en BF16.

La relevancia de esta ficha radica en que ofrece cuantizaciones calibradas con imatrix desde Q2_K hasta Q8_0, con métricas explícitas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite elegir el compromiso entre tamaño y fidelidad. El repositorio ocupa 76,3 GB en total y acumula 8.966 descargas. La licencia es Apache 2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) del modelo base Qwen3-VL-8B-Instruct; no se detalla en la información disponible |
| Parametros totales | 8.190.735.360 (aproximadamente 8,19B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | Hasta 32K según la model card (en configuraciones de 24 GB+ con Q8_0) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector multimodal mmproj en BF16 y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3-VL-8B-Instruct ni su proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO). Lo que sí se documenta es el proceso de cuantización: Xylolabs genera cuantizaciones GGUF calibradas con imatrix a partir del checkpoint `0c351dd0` de Qwen/Qwen3-VL-8B-Instruct, cubriendo desde Q2_K hasta Q8_0. El repositorio incluye además un proyector multimodal (mmproj) en BF16 y en Q8_0 para habilitar la entrada de imágenes y vídeo mediante `llama-mtmd-cli`.

La innovación técnica destacable de esta publicación es la calibración con imatrix y la publicación de métricas de fidelidad frente a la referencia BF16: divergencia KL media y acuerdo top-1 sobre WikiText-2 y un corpus de prosa reservado. Estas métricas permiten cuantificar la pérdida de calidad de cada nivel de cuantización, algo poco habitual en repositorios GGUF.

## Capacidades

- Generación de texto conversacional en formato instruct.
- Comprensión multimodal de imágenes y vídeo mediante el proyector mmproj (requiere `llama-mtmd-cli`).
- Razonamiento y respuesta a instrucciones propias de un modelo instruct.
- Ejecución local con llama.cpp, compatible con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente local multimodal en estación de trabajo: con Q4_K_M (5,03 GB) o Q5_K_M (5,85 GB) el modelo cabe en GPU de 24 GB y permite consultas sobre imágenes y texto sin depender de la nube, manteniendo un acuerdo top-1 del 93,75%–95,22% frente a BF16.
- Análisis de documentos con imágenes en portátiles Apple Silicon: la model card indica que el Q8_0 (8,71 GB) cabe en Macs con Apple Silicon hasta 32K de contexto, lo que permite procesar capturas, diagramas o páginas escaneadas localmente.
- Prototipado de aplicaciones de visión por computador asistida por lenguaje: usar el proyector mmproj-Q8_0 junto con Q4_K_S (4,80 GB) reduce el consumo de memoria para entornos de desarrollo con GPU de gama media.
- Despliegue en entornos con restricciones de VRAM: Q2_K (3,28 GB) y Q3_K_M (4,12 GB) permiten ejecutar el modelo en GPU de 8 GB o incluso en CPU, aceptando una caída de fidelidad (top-1 del 80,50% y 89,05% respectivamente).
- Integración en pipelines de CI/CD para pruebas de regresión de prompts: al ser GGUF y compatible con llama.cpp, puede ejecutarse en runners sin GPU dedicada usando cuantizaciones bajas y comparar salidas entre versiones.
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas permiten seleccionar el nivel de cuantización óptimo según el presupuesto de memoria y el requisito de calidad en una aplicación concreta.
- Chat conversacional con contexto largo: hasta 32K tokens en configuraciones de 24 GB+, adecuado para resúmenes de conversaciones extensas o análisis de documentos largos acompañados de imágenes.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cada cuantización frente a la referencia BF16 (divergencia KL media y acuerdo top-1):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,28 GB | 0,209577 | 80,50% | 0,212153 | 81,34% |
| Q3_K_M | 4,12 GB | 0,060863 | 89,05% | 0,059914 | 89,25% |
| IQ4_XS | 4,56 GB | 0,023000 | 93,26% | 0,021234 | 93,88% |
| Q4_K_S | 4,80 GB | 0,022811 | 93,43% | 0,019342 | 94,08% |
| Q4_K_M | 5,03 GB | 0,020018 | 93,75% | 0,016494 | 94,30% |
| Q5_K_M | 5,85 GB | 0,009959 | 95,22% | 0,006901 | 96,22% |
| Q6_K | 6,73 GB | 0,005222 | 96,25% | 0,003209 | 97,43% |
| Q8_0 | 8,71 GB | 0,002069 | 97,79% | 0,001020 | 98,47% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,28 GB (Q2_K) y 8,71 GB (Q8_0) solo para los pesos; hay que añadir memoria para el contexto KV y, en multimodal, el proyector mmproj (BF16 o Q8_0).
- GPU recomendadas: la model card indica que cabe en GPU de 24 GB o más (por ejemplo, RTX 3090, RTX 4090, A100, H100) y en Apple Silicon Macs, con hasta 32K de contexto usando Q8_0.
- Cabe en GPU de consumo: sí, desde GPU de 8 GB con Q2_K/Q3_K_M hasta 24 GB con Q8_0 y contexto largo.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli` para multimodal), y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-GGUF | 8,19B | Hasta 32K (según model card) | GGUF (Q2_K–Q8_0) | Apache 2.0 | Hugging Face, 8.966 descargas |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8,19B | No disponible | Pesos originales (BF16) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF de Qwen3-VL-8B-Instruct | 8,19B | No disponible | GGUF | Apache 2.0 | No disponible en la información proporcionada |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al heredar del modelo base Qwen3-VL-8B-Instruct, los sesgos del original se trasladan a estas cuantizaciones.
- Riesgo de alucinación: no cuantificado en la información disponible; las cuantizaciones bajas (Q2_K, Q3_K_M) degradan notablemente la fidelidad (top-1 del 80,50% y 89,05% en WikiText-2), lo que puede aumentar errores.
- Limitaciones de contexto o idioma: el contexto máximo documentado es de 32K en configuraciones de 24 GB+ con Q8_0; los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-VL-8B-Instruct.
- Caveats para producción: las métricas de fidelidad se miden sobre texto (WikiText-2 y prosa), no sobre tareas multimodales; el rendimiento en visión no está cuantificado. Para multimodal es necesario usar `llama-mtmd-cli` con el archivo mmproj correspondiente. El repositorio ocupa 76,3 GB, por lo que conviene descargar solo la cuantización necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
