# RedHatAI/GLM-4.6-NVFP4

## Resumen

GLM-4.6-NVFP4 es una versión cuantizada del modelo GLM-4.6 desarrollado por Zhipu AI (zai-org), publicada por RedHatAI. Se trata de un transformer de tipo Mixture of Experts (MoE) con 203.148.779.624 parámetros totales, cuyos pesos y activaciones han sido cuantizados a FP4 (4 bits) mediante LLM Compressor, lo que reduce el espacio en disco y los requisitos de memoria GPU en aproximadamente un 75% respecto a los pesos originales en 16 bits.

El modelo base GLM-4.6 está orientado a generación de texto, razonamiento, matemáticas y código, con soporte para inglés y chino. Esta variante cuantizada mantiene la arquitectura glm4_moe y está preparada para inferencia con vLLM >= 0.11.0, incluyendo soporte de serving compatible con la API de OpenAI.

La relevancia de esta ficha radica en que permite desplegar un modelo de más de 200.000 millones de parámetros en hardware mucho más modesto que la versión completa, manteniendo una recuperación de precisión muy alta en los benchmarks evaluados (por encima del 96% en la mayoría de tareas de razonamiento y por encima del 100% en MMLU Pro e IFEVAL respecto a la referencia FP8). Está pensada para entornos de producción que necesitan un MoE grande con latencia y coste controlados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (glm4_moe) |
| Parámetros totales | 203.148.779.624 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP4 (pesos y activaciones), esquema NVFP4 |
| Idiomas soportados | en, zh |
| Licencia | no disponible |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base GLM-4.6 emplea una arquitectura transformer con capas de tipo Mixture of Experts (Glm4MoeDecoderLayer), lo que permite activar solo una fracción de los parámetros en cada paso de inferencia. Esta variante no reentrena el modelo: aplica cuantización post-entrenamiento (PTQ) con LLM Compressor sobre los operadores lineales de los bloques transformer, dejando sin cuantizar `lm_head` y las puertas del MLP (`mlp.gate`). El esquema utilizado es NVFP4, con cuantización tanto de pesos como de activaciones a 4 bits.

El proceso de calibración se realizó con 256 muestras del dataset UltraChat 200k (split train_sft), con una longitud máxima de secuencia de 2048 tokens, pipeline secuencial y `Glm4MoeDecoderLayer` como target secuencial. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset original ni si hubo fases de RLHF o DPO en la información proporcionada. La innovación técnica destacable de esta variante es precisamente la cuantización FP4 lista para vLLM, que reduce drásticamente el footprint de memoria sin requerir cambios en el código de inferencia más allá de usar el backend adecuado.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento matemático: evaluado en AIME25, Math-500 y GPQA Diamond con resultados cercanos al modelo de referencia.
- Razonamiento científico y de conocimiento general: MMLU Pro e IFEVAL evaluados con lm-evaluation-harness.
- Seguimiento de instrucciones: IFEVAL con recuperación del 100,78% respecto a la referencia FP8.
- Soporte de chat multi-turno mediante plantilla de chat (`apply_chat_template`).
- Serving compatible con la API de OpenAI a través de vLLM.
- Capacidades de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Modo thinking o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional multi-turno en inglés o chino: el modelo puede gestionar diálogos con plantilla de chat y servir mediante la API compatible de OpenAI de vLLM, adecuado para chatbots de atención al cliente en mercados anglófonos y sinófonos.
- Razonamiento matemático en producción: con resultados del 88,00% en Math-500 y 93,33% en AIME25, es apto para sistemas de resolución de problemas cuantitativos, tutoring automático o verificación de cálculos.
- Razonamiento científico y QA de dominio: el 80,30% en GPQA Diamond permite usarlo en asistentes de investigación o herramientas de apoyo a decisiones técnicas que requieran conocimiento avanzado.
- Despliegue en clústeres con GPUs de memoria limitada: al reducir el footprint un 75% frente a FP16, permite servir un MoE de 203.000 millones de parámetros en configuraciones de 4 GPUs con tensor parallelism, como muestra el ejemplo oficial de vLLM.
- Evaluación comparativa de modelos cuantizados: sirve como referencia para pipelines de evaluación con lm-evaluation-harness y lighteval, comparando recuperación de precisión frente a FP8.
- Backend de generación de texto en pipelines internos: integrable en servicios que consuman la API compatible de OpenAI de vLLM, con control de temperatura y top_p por petición.
- Investigación en cuantización FP4: el recetario de LLM Compressor documentado permite reproducir y adaptar el proceso a otros MoE.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando esta variante NVFP4 con la referencia zai-org/GLM-4.6-FP8:

| Categoría | Métrica | GLM-4.6-FP8 | GLM-4.6-NVFP4 | Recuperación |
|---|---|---|---|---|
| Leaderboard | MMLU Pro | 50,65 | 55,09 | 108,77% |
| Leaderboard | IFEVAL | 91,97 | 92,69 | 100,78% |
| Razonamiento | AIME25 | 96,67% | 93,33% | 96,54% |
| Razonamiento | Math-500 (0-shot) | 88,80% | 88,00% | 99,10% |
| Razonamiento | GPQA (Diamond, 0-shot) | 81,82% | 80,30% | 98,14% |

No se han publicado en la información disponible resultados frente al modelo base sin cuantizar en FP16/BF16, ni benchmarks de código (HumanEval, MBPP) o de latencia y throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: al cuantizar pesos y activaciones a 4 bits, el footprint se reduce aproximadamente un 75% frente a FP16. Con 203.148.779.624 parámetros, el peso en FP4 ronda los 100 GB, por lo que se necesita un mínimo de 4 GPUs de 80 GB (por ejemplo, H100 o A100 80GB) para servir el modelo con tensor parallelism.
- GPUs recomendadas: H100 80GB, A100 80GB, o GPUs con soporte de FP4 nativo como Blackwell (B200) para máximo rendimiento. El ejemplo oficial de vLLM usa `tensor_parallel_size=4`.
- GPU de consumo: no cabe en GPUs consumer (RTX 4090 de 24 GB, RTX 5090 de 32 GB) en su configuración completa; requeriría sharding en múltiples GPUs o una cuantización adicional.
- Opciones de despliegue: vLLM >= 0.11.0 (soporte nativo NVFP4 y serving compatible con OpenAI). No se documenta soporte para llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/GLM-4.6-NVFP4 | 203.148.779.624 | no disponible | FP4 (NVFP4) | no disponible | Hugging Face, vLLM >= 0.11.0 |
| zai-org/GLM-4.6-FP8 | mismo modelo base | no disponible | FP8 | no disponible | Hugging Face |
| zai-org/GLM-4.6 | mismo modelo base | no disponible | BF16/FP16 | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni especificaciones de contexto de modelos alternativos de otros fabricantes en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Idiomas: el autor declara explícitamente que el uso en idiomas distintos del inglés está fuera del alcance del modelo; la model card lista en y zh, pero el aviso de uso no recomendado menciona idiomas distintos del inglés.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base zai-org/GLM-4.6 antes de producción.
- Riesgo de alucinación: como todo modelo generativo, puede producir contenido plausible pero incorrecto; los benchmarks no eliminan este riesgo en dominios abiertos.
- Pérdida de precisión por cuantización: aunque la recuperación es alta, AIME25 cae al 96,54% y GPQA al 98,14% respecto a FP8; en tareas sensibles puede haber degradación adicional no medida.
- Dependencia de vLLM >= 0.11.0: el formato compressed-tensors NVFP4 no es portable a otros backends sin conversión.
- Contexto máximo no documentado en esta ficha: la evaluación usó `max_length=90000` en lm-eval, pero no se confirma la ventana de contexto oficial del modelo base.
- Cumplimiento normativo: el autor restringe el uso que viole leyes aplicables, incluidas las de cumplimiento comercial.
- Sin datos de sesgos, seguridad o evaluaciones de robustez en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/GLM-4.6-NVFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.6
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- Ejemplo de cuantización W4A4 FP4: https://github.com/vllm-project/llm-compressor/blob/main/examples/quantization_w4a4_fp4/llama3_example.py
- Documentación de vLLM: https://docs.vllm.ai/en/latest/
- lm-evaluation-harness (Neural Magic): https://github.com/neuralmagic/lm-evaluation-harness
- lighteval (Neural Magic): https://github.com/neuralmagic/lighteval
