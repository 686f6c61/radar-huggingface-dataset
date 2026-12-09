# RedHatAI/DeepSeek-R1-quantized.w4a16

## Resumen

DeepSeek-R1-quantized.w4a16 es una versión cuantizada a INT4 de los pesos de DeepSeek-R1, el modelo de razonamiento de referencia publicado por DeepSeek en enero de 2025. La cuantización la ha realizado Red Hat (equipo Neural Magic) con su herramienta llmcompressor y la librería MoE-Quant, desarrollada junto al ISTA (Institute of Science and Technology Austria) específicamente para modelos Mixture-of-Experts de gran tamaño. El objetivo es reducir a la mitad el espacio en disco y la VRAM necesaria para servir el modelo, manteniendo prácticamente intacta la calidad del original.

El modelo base DeepSeek-R1 es un transformer de tipo MoE con 671.000 millones de parámetros totales y 37.000 millones activos por token, diseñado para razonamiento de varios pasos mediante cadenas de pensamiento largas (etiquetas think). Esta versión cuantizada conserva la arquitectura DeepseekV3ForCausalLM y solo modifica el formato de los pesos: las activaciones se mantienen en bf16 y los pesos pasan a INT4 (esquema w4a16), lo que permite desplegarlo en 8 GPU de 80 GB con vLLM y tensor parallelism.

La relevancia práctica es inmediata: el DeepSeek-R1 original en bf16 ocupa aproximadamente 700 GB, mientras que esta versión reduce el repositorio a 386,9 GB y hace viable el servicio en nodos de 8xH100 o 8xA100 sin sacrificar de forma apreciable las métricas de razonamiento (la recuperación media en tareas de razonamiento es del 98,81 % respecto al modelo completo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepseekV3ForCausalLM (transformer decoder-only Mixture-of-Experts) |
| Parametros totales | 671.000 millones (modelo base); el checkpoint safetensors reportado en el repo suma 13.464.128.568 tensores elementales por shard, dato no representativo del total |
| Parametros activos | 37.000 millones por token (MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base (no verificado en esta ficha para la versión cuantizada; las evaluaciones se hicieron con max_model_len de 4096 y max_model_length de 38768) |
| Tipos de cuantizacion | INT4 en pesos (w4a16), activaciones sin cuantizar (bf16) |
| Idiomas soportados | No disponible en la model card; el modelo base DeepSeek-R1 es multilingüe con especial énfasis en inglés y chino |
| Licencia | MIT |
| Formato de pesos | safetensors, empaquetado para vLLM (compatible con GPTQ/llmcompressor) |

## Arquitectura y entrenamiento

La arquitectura es la de DeepSeek-V3/R1: un transformer decoder-only con atención Multi-head Latent Attention (MLA), 256 expertos enrutados más un experto compartido por capa, y activación de 37.000 millones de parámetros por token sobre un total de 671.000 millones. DeepSeek-R1 se entrenó en dos fases: primero un ajuste supervisado sobre el modelo base V3 con datos de razonamiento de cadena larga, y después un proceso de aprendizaje por refuerzo (GRPO) que premia la corrección de la respuesta y el formato de razonamiento, sin necesidad de un modelo recompensador separado. El resultado es un modelo que genera trazas de pensamiento extensas antes de responder, delimitadas por etiquetas think.

Esta versión de Red Hat no reentrena ni modifica el comportamiento: aplica cuantización de solo pesos con MoE-Quant, una técnica pensada para manejar los expertos dispersos de modelos MoE muy grandes sin degradar el enrutamiento. Las activaciones permanecen en bf16, de ahí el esquema w4a16. La herramienta llmcompressor genera un checkpoint compatible con vLLM que se sirve con tensor_parallel_size=8 en la configuración de referencia del autor. No hay datos publicados sobre el número exacto de tokens de calibración ni sobre la composición del dataset usado en la cuantización.

## Capacidades

- Generación de texto y razonamiento multi-paso con cadenas de pensamiento largas (etiquetas think).
- Razonamiento matemático de competición: resolución de problemas tipo AIME y MATH-500 con pass@1 superior al 97 % en MATH-500.
- Razonamiento científico y de dominio: evaluación en GPQA Diamond con pass@1 en torno al 72 %.
- Generación de código y comprensión de lenguaje natural medidas en OpenLLM v1 (ARC-Challenge, HellaSwag, MMLU, TruthfulQA, WinoGrande).
- Capacidad multilingüe heredada del modelo base, aunque la model card no detalla la lista de idiomas.
- No se documenta en esta model card soporte explícito de tool calling, function calling ni modo agente; estas capacidades dependen del modelo base y del prompt, no de la cuantización.
- No hay soporte de visión ni audio en esta versión.

## Casos de uso

- Servicio de razonamiento matemático en producción: desplegar el modelo en 8 GPU de 80 GB con vLLM y usarlo para resolver problemas de competición o verificación de demostraciones, aprovechando que la cuantización INT4 mantiene el 99,84 % del rendimiento en MATH-500.
- Asistente de análisis científico: consultas sobre física, química y biología que requieren razonamiento encadenado, con GPQA Diamond al 98 % de recuperación respecto al modelo completo.
- Generación de código asistida con razonamiento previo: pipelines que necesitan explicar el razonamiento antes de emitir código, integrables vía API compatible con OpenAI de vLLM.
- Evaluación automática de respuestas complejas: usar el modelo como juez o verificador en sistemas de QA donde el contexto largo (hasta 128k tokens en el base) permite incluir documentos extensos.
- Investigación en interpretabilidad de cadenas de pensamiento: al ser una versión cuantizada fiel, sirve para estudiar trazas de razonamiento sin el coste de servir el modelo completo en bf16.
- Despliegue en clústeres con VRAM limitada: nodos de 8xA100 80 GB o 8xH100 que no pueden alojar los ~700 GB del modelo original pero sí los ~350 GB efectivos de esta versión.
- Fine-tuning ligero sobre la base cuantizada: aunque la cuantización está pensada para inferencia, permite adaptar el modelo a dominios concretos con técnicas compatibles con pesos INT4.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. La columna "Recovery" indica el porcentaje de rendimiento conservado respecto a DeepSeek-R1 en bf16.

| Benchmark | DeepSeek-R1 (bf16) | Esta version (w4a16) | Recovery (%) |
|---|---|---|---|
| ARC-Challenge 25-shot | 72,53 | 72,53 | 100,00 |
| GSM8k 5-shot | 95,91 | 95,68 | 99,76 |
| HellaSwag 10-shot | 89,30 | 89,36 | 100,07 |
| MMLU 5-shot | 87,22 | 86,99 | 99,74 |
| TruthfulQA 0-shot | 59,28 | 59,77 | 100,83 |
| WinoGrande 5-shot | 82,00 | 83,35 | 101,65 |
| OpenLLM v1 (media) | 81,04 | 81,28 | 100,30 |
| AIME 2024 pass@1 | 78,33 | 77,00 | 98,30 |
| MATH-500 pass@1 | 97,24 | 97,08 | 99,84 |
| GPQA Diamond pass@1 | 73,38 | 71,92 | 98,01 |
| Razonamiento (media) | 82,99 | 82,00 | 98,81 |

Las evaluaciones de razonamiento usan pass@1 estimado sobre 10 ejecuciones con semillas distintas, con temperatura 0,6 y top_p 0,95.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 386,9 GB, por lo que la inferencia requiere al menos ese espacio distribuido entre GPUs; con overhead de activaciones y caché KV conviene reservar 8 GPU de 80 GB (640 GB totales) para margen.
- GPU recomendadas: 8xH100 80 GB, 8xA100 80 GB o 8xH200. La configuración de referencia del autor usa tensor_parallel_size=8.
- No cabe en GPU de consumo: ni una RTX 4090 (24 GB) ni varias en paralelo pueden alojar los ~387 GB de pesos sin cuantización adicional más agresiva.
- Opciones de despliegue: vLLM es el backend soportado oficialmente, con servidor compatible con OpenAI. No se documenta soporte de llama.cpp, Ollama ni TGI para este checkpoint INT4 específico.
- Latencia y throughput: no disponibles en la model card. La evaluación usó gpu_memory_utilization=0,8 y enable_chunked_prefill=True, lo que sugiere que el autor prioriza throughput con prefill fragmentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RedHatAI/DeepSeek-R1-quantized.w4a16 | 671B totales / 37B activos | 128k (base) | MIT | safetensors INT4 w4a16 | Esta ficha; ~387 GB en disco |
| deepseek-ai/DeepSeek-R1 | 671B totales / 37B activos | 128k | MIT | safetensors bf16 | Modelo original; ~700 GB, requiere 16 GPU de 80 GB o similar |
| DeepSeek-R1-Distill-Llama-70B | 70B | 128k | MIT | safetensors bf16 | Destilado denso, mucho más pequeño pero con menor rendimiento en razonamiento |
| Qwen2.5-72B-Instruct | 72B | 128k | Apache 2.0 | safetensors | Alternativa densa de tamaño medio, sin modo de razonamiento explícito |

La comparación directa más relevante es con el DeepSeek-R1 original: esta versión reduce el espacio a la mitad con una pérdida media inferior al 1,2 % en razonamiento y sin pérdida en OpenLLM v1. Frente a los destilados de 70B, la diferencia de capacidad es sustancial a favor de R1 completo, a costa de un requisito de hardware mucho mayor.

## Limitaciones y advertencias

- Riesgo de alucinación inherente al modelo base, especialmente en dominios poco representados en el entrenamiento; la cuantización no lo corrige.
- Sesgos del modelo original (geográficos, culturales, de género) que se heredan sin cambios.
- La model card no declara la lista de idiomas soportados; el rendimiento fuera de inglés y chino puede ser inferior.
- Aunque la licencia es MIT, conviene revisar las condiciones del modelo base y de los datos de entrenamiento para uso comercial en jurisdicciones concretas.
- El checkpoint está pensado para vLLM; usarlo con otros backends puede requerir conversión y no está garantizado.
- La cuantización INT4 puede degradar tareas de nicho no cubiertas por los benchmarks publicados (por ejemplo, generación creativa larga o código en lenguajes minoritarios).
- El tamaño del repositorio (386,9 GB) implica costes de almacenamiento y transferencia considerables; la descarga y el arranque en vLLM requieren planificación.
- El dato de "parámetros totales" del safetensors (13.464.128.568) no refleja el tamaño real del modelo y no debe usarse para estimar requisitos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/DeepSeek-R1-quantized.w4a16
- Modelo base DeepSeek-R1: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Repositorio MoE-Quant: https://github.com/IST-DASLab/MoE-Quant
- Documentación de vLLM: https://docs.vllm.ai/en/latest/
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- LightEval / open-r1: https://github.com/huggingface/open-r1
