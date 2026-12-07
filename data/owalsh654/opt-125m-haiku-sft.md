# owalsh654/opt-125m-haiku-sft

## Resumen

`owalsh654/opt-125m-haiku-sft` es un ajuste fino por supervisión (SFT) del modelo base OPT-125M, publicado por el usuario owalsh654 en Hugging Face. El nombre sugiere que el ajuste se ha orientado a la generación de haikus, probablemente mediante un conjunto de datos de poemas breves en formato japonés de tres versos. Se trata, por tanto, de un modelo de nicho, experimental y de muy pequeño tamano, no de un modelo de propósito general.

El modelo base OPT-125M pertenece a la familia OPT (Open Pre-trained Transformer) publicada por Meta AI en 2022, una arquitectura transformer decoder-only de 125 millones de parámetros entrenada sobre aproximadamente 180 000 millones de tokens según la documentación original de la familia. El ajuste fino aquí presentado hereda esa arquitectura y ese conocimiento previo, y anade una especialización mediante SFT sobre datos que, por el nombre del repositorio, corresponden a haikus.

La relevancia de esta ficha es limitada en terminos prácticos: el repositorio no incluye model card sustantiva, no declara licencia, no especifica idiomas y no reporta métricas. Se documenta aquí como ejemplo de ajuste fino de bajo coste sobre un modelo pequeno, util para experimentación educativa o para prototipos de generación poética, pero no recomendable para producción sin una evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OPT de Meta AI) |
| Parametros totales | 125 millones (modelo base OPT-125M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (valor estándar de OPT-125M; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (presumiblemente safetensors o PyTorch binario, no confirmado) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura OPT, un transformer decoder-only con atención multi-cabeza estándar, normalización de capas y embeddings posicionales aprendidos, tal como se describe en el paper de la familia OPT (Zhang et al., 2022). El modelo base OPT-125M fue preentrenado por Meta AI sobre un corpus de aproximadamente 180 000 millones de tokens (según la documentación de la familia), con un vocabulario BPE de 50 265 tokens.

Sobre esa base, el autor ha aplicado un ajuste fino supervisado (SFT) cuyo detalle no se documenta en el repositorio. Por el nombre `haiku-sft`, se infiere que los datos de ajuste consisten en haikus, probablemente en formato texto plano o con pares instrucción-respuesta. No hay información sobre el número de ejemplos, la composición del dataset, el uso de RLHF/DPO, hiperparámetros de entrenamiento ni innovaciones técnicas. Tampoco se indica si se congelaron capas o se ajustó el modelo completo.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base OPT-125M.
- Especialización probable en generación de haikus (poemas de tres versos, tradicionalmente 5-7-5 sílabas), aunque no se documenta formalmente.
- Capacidad limitada de razonamiento, código y matemáticas, propia de un modelo de 125M de parámetros.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el modelo base OPT tiene un sesgo hacia el inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Prototipos de generación poética: el modelo puede producir haikus o variaciones breves sobre un tema dado, aprovechando su ajuste específico; adecuado para demos y experimentos creativos de bajo coste.
- Experimentación educativa en ajuste fino: sirve como ejemplo de SFT sobre un modelo pequeno para cursos o talleres de NLP, dado su reducido coste computacional.
- Generación de contenido breve para aplicaciones lúdicas: integrable en bots de poesía o generadores de versos en tiempo real en entornos con recursos limitados.
- Pruebas de pipeline de despliegue: útil para validar infraestructura de inferencia (vLLM, llama.cpp, TGI) antes de escalar a modelos mayores.
- Investigación sobre sesgos y calidad en modelos pequenos: permite estudiar cómo el ajuste fino sobre un dominio estrecho afecta a la coherencia y a la diversidad de la salida.
- Generación de microtextos en entornos embebidos: por su tamano, puede ejecutarse en CPU o en GPUs de gama baja para tareas de generación de texto muy breve.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 500 MB; en fp16, unos 250 MB; en cuantización de 8 bits, alrededor de 125 MB; en 4 bits, unos 70 MB (estimaciones a partir de los 125M de parámetros, no confirmadas para este repositorio).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama (si se convierte a GGUF), vLLM, TGI, transformers de Hugging Face.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo, se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| owalsh654/opt-125m-haiku-sft | 125M | 2048 (estándar OPT) | no disponible | Hugging Face |
| facebook/opt-125m | 125M | 2048 | OPT-175B License (no comercial restrictiva) | Hugging Face |
| GPT-2 small | 124M | 1024 | MIT | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de tamano similar; no hay datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Ausencia de model card: no se documentan datos de entrenamiento, hiperparámetros ni evaluación, lo que impide validar la calidad del ajuste.
- Licencia no declarada: no se puede garantizar el uso comercial; además, el modelo base OPT tiene una licencia con restricciones para uso comercial, lo que condiciona cualquier despliegue productivo.
- Riesgo de alucinación: alto en un modelo de 125M, especialmente fuera del dominio de los haikus.
- Sesgos conocidos: los del modelo base OPT-125M, entrenado principalmente con texto en inglés de web, con posibles sesgos de género, culturales y geográficos.
- Limitación de contexto: 2048 tokens (valor estándar de OPT), insuficiente para tareas de contexto largo.
- Idiomas: no se declara soporte multilingüe; el ajuste probablemente está orientado al inglés o al japonés, sin confirmación.
- Caveat para producción: al ser un ajuste de nicho sin evaluación, no se recomienda su uso en aplicaciones críticas sin una validación exhaustiva previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/owalsh654/opt-125m-haiku-sft
- Paper de la familia OPT (Meta AI): https://arxiv.org/abs/2205.01068
- Modelo base OPT-125M: https://huggingface.co/facebook/opt-125m
