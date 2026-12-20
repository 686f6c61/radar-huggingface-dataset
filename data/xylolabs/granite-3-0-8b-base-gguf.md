# Xylolabs/granite-3.0-8b-base-GGUF

## Resumen

Xylolabs/granite-3.0-8b-base-GGUF es un repositorio de cuantizaciones GGUF calibradas con imatrix del modelo base ibm-granite/granite-3.0-8b-base de IBM, preparadas específicamente para su uso con llama.cpp. El modelo subyacente es un transformer decoder-only de 8.170.835.968 parámetros (aproximadamente 8,17 mil millones) con licencia Apache 2.0, orientado a generación de texto. Esta variante cuantizada cubre el rango de Q2_K a Q8_0, con tamaños de archivo que van desde 3,10 GB hasta 8,68 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8B parámetros en hardware de consumo (GPUs de 12 GB o más y Apple Silicon) manteniendo una fidelidad medible frente a la referencia BF16. El autor publica métricas de divergencia KL y acuerdo top-1 sobre WikiText-2 y texto held-out, lo que facilita decidir el nivel de cuantización según la restricción de memoria y la pérdida de calidad aceptable. El repositorio tiene 9.960 descargas y fue creado en diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base ibm-granite/granite-3.0-8b-base) |
| Parámetros totales | 8.170.835.968 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 32K según la model card (con Q8_0 en 12 GB+) |
| Tipos de cuantización | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), calibración imatrix |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de 8,17 mil millones de parámetros desarrollado por IBM como parte de la familia Granite 3.0. Esta variante no reentrena el modelo: aplica cuantización GGUF post-entrenamiento calibrada con imatrix (importance matrix), una técnica que pondera la cuantización según la importancia de los canales estimada sobre un corpus de calibración, reduciendo la degradación respecto a cuantizaciones sin calibrar.

La model card reporta métricas de fidelidad frente a la referencia BF16 GGUF sobre WikiText-2 y texto held-out, con divergencia KL media y acuerdo top-1. Los datos concretos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF/DPO) no están disponibles en la información proporcionada. El commit del modelo base referenciado es `4fad7f8a`.

## Capacidades

- Generación de texto autoregresiva en inglés y otros idiomas (idiomas exactos no disponibles).
- Modelo base sin ajuste instructivo: no incluye plantilla de chat ni modo de razonamiento explícito; está pensado para fine-tuning o para completar texto.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente en la información disponible.
- No se documenta soporte multimodal (visión, audio) ni modo thinking.
- Compatible con el ecosistema llama.cpp y con endpoints compatibles (tag `endpoints_compatible`).

## Casos de uso

- Fine-tuning sobre dominio específico: al ser un modelo base cuantizado en GGUF, sirve como referencia para evaluar el comportamiento del modelo antes de un ajuste, o para desplegar variantes ajustadas en entornos con memoria limitada.
- Generación de texto en local con llama.cpp: ejecución en GPUs de 12 GB o Apple Silicon mediante `llama-cli -hf Xylolabs/granite-3.0-8b-base-GGUF:Q4_K_M`, adecuado para prototipos y pruebas sin infraestructura cloud.
- Completado de código y texto técnico: el modelo base de Granite 3.0 está orientado a tareas de lenguaje y código; la cuantización Q5_K_M o Q6_K conserva más del 95% de acuerdo top-1, suficiente para tareas de completado.
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas permiten seleccionar el nivel de cuantización según la pérdida de calidad tolerable en un pipeline de investigación.
- Despliegue en edge o estaciones de trabajo: con Q4_K_M (4,94 GB) cabe en GPUs consumer de 8-12 GB y en Macs con memoria unificada, útil para inferencia offline.
- Generación de texto con contexto largo: la model card indica soporte de hasta 32K de contexto con Q8_0 en 12 GB+, adecuado para resumen o análisis de documentos extensos.
- Base para destilación o generación sintética: al ser un modelo base Apache 2.0, puede usarse para generar datos de entrenamiento en pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí publica métricas de fidelidad de la cuantización frente a la referencia BF16 GGUF:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,10 GB | 0,199882 | 81,28% | 0,305275 | 73,47% |
| Q3_K_M | 4,00 GB | 0,068131 | 89,06% | 0,082745 | 86,28% |
| IQ4_XS | 4,43 GB | 0,027567 | 92,85% | 0,027803 | 91,28% |
| Q4_K_S | 4,69 GB | 0,024077 | 93,07% | 0,024957 | 91,75% |
| Q4_K_M | 4,94 GB | 0,020249 | 93,75% | 0,019896 | 92,84% |
| Q5_K_M | 5,80 GB | 0,007192 | 95,97% | 0,007352 | 95,29% |
| Q6_K | 6,71 GB | 0,002709 | 97,46% | 0,002960 | 97,02% |
| Q8_0 | 8,68 GB | 0,000816 | 98,47% | 0,001057 | 98,07% |

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~3,1 GB (Q2_K) hasta ~8,7 GB (Q8_0) solo para los pesos; hay que añadir memoria para la caché KV, que crece con la longitud de contexto.
- GPU recomendadas: la model card indica que cabe en GPUs de 12 GB o más y en Apple Silicon Macs con hasta 32K de contexto usando Q8_0 (8,7 GB). No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer: sí, en tarjetas de 12 GB o superiores con cuantizaciones Q4 a Q8; las cuantizaciones Q2_K y Q3_K_M pueden caber en GPUs de 6-8 GB con contexto reducido.
- Opciones de despliegue: llama.cpp (principal, con `llama-cli -hf`), y por extensión cualquier runtime compatible con GGUF (Ollama, servidores compatibles con endpoints). No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-base-GGUF | 8,17B | hasta 32K | Apache 2.0 | GGUF (Q2_K–Q8_0) | Cuantización imatrix de Granite 3.0 8B base |
| ibm-granite/granite-3.0-8b-base | 8,17B | no disponible en esta ficha | Apache 2.0 | safetensors (original) | Modelo base sin cuantizar; referencia BF16 |
| Otras cuantizaciones GGUF de Granite 3.0 8B | 8,17B | hasta 32K | Apache 2.0 | GGUF | Mismos pesos, distinta calibración; sin métricas KL publicadas en la información disponible |

No se dispone de datos de benchmarks comparativos frente a otros modelos de 8B (Llama 3.1 8B, Mistral 7B, Qwen 2.5 7B) en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no responde bien a instrucciones sin fine-tuning previo ni incluye plantilla de chat.
- La cuantización introduce degradación medible: Q2_K pierde hasta un 26,5% de acuerdo top-1 en held-out frente a BF16; para producción se recomienda Q5_K_M o superior.
- Riesgo de alucinación inherente a modelos de lenguaje de 8B; no se documentan mitigaciones específicas.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe más allá del inglés sin verificación.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de IBM y de los datos de entrenamiento originales.
- El repositorio ocupa 71,6 GB porque contiene todas las cuantizaciones; descargar solo el archivo necesario.
- No se documentan sesgos conocidos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-base-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
