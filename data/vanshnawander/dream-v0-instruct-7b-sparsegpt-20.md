# vanshnawander/Dream-v0-Instruct-7B-SparseGPT-20

## Resumen

Dream-v0-Instruct-7B-SparseGPT-20 es un checkpoint derivado de Dream-org/Dream-v0-Instruct-7B, un modelo de lenguaje de 7,6 mil millones de parámetros basado en difusión (no autorregresivo) para generación de texto. Lo publica el usuario vanshnawander en Hugging Face como parte de una colección de checkpoints podados con SparseGPT, en este caso con un objetivo de poda estructurada del 20 % y patrón 2:10.

El checkpoint mantiene la arquitectura y el tokenizador del modelo base (Dream-v0-Instruct-7B, de Dream-org), pero aplica una poda estructurada de magnitud mediante SparseGPT calibrada sobre WikiText-2 (128 secuencias de 2048 tokens, semilla 42). Esto reduce la densidad de los pesos y, en principio, el coste de inferencia, a cambio de una posible pérdida de calidad que no se cuantifica en la información disponible.

Su relevancia es experimental: sirve para estudiar el impacto de la poda estructurada en modelos de difusión para texto y para validar flujos de despliegue con pesos dispersos. No es un modelo de producción, ya que no hay benchmarks publicados, la licencia no está declarada y el repositorio no tiene descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para texto (Dream), transformer con atención bidireccional; requiere `trust_remote_code=True` |
| Parametros totales | 7.615.616.512 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Dream-v0-Instruct-7B no la declara en la información proporcionada) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no se indica GGUF ni cuantizaciones) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (con código personalizado, `custom_code`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Dream-v0-Instruct-7B de Dream-org: un transformer para generación de texto por difusión, que decodifica tokens de forma iterativa y bidireccional en lugar de autorregresivamente. El checkpoint no ha sido reentrenado; es el modelo base en el commit `05334cb9faaf763692dcf9d8737c642be2b2a6ae` al que se le aplica una poda estructurada del 20 % con patrón 2:10 mediante SparseGPT.

La calibración de SparseGPT se realizó sobre WikiText-2 con 128 secuencias de 2048 tokens y semilla 42, la misma configuración empleada en los checkpoints LLaDA y Dream Base de la colección del autor. Los pesos y el tokenizador se guardaron y verificaron con una pasada forward tras recargar el modelo. Las métricas medidas de la poda se encuentran en `pruning_statistics.json`. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto mediante decodificación por difusión (iterativa y bidireccional), no autorregresiva.
- Razonamiento y generación de código heredados del modelo base Dream-v0-Instruct-7B, aunque sin cuantificación del impacto de la poda.
- Soporte de instrucciones (variante Instruct del modelo base).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes y multi-step reasoning: no disponibles en la información proporcionada.
- Modo de pensamiento (thinking), visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre poda estructurada en modelos de difusión: el checkpoint permite comparar la calidad de Dream-v0-Instruct-7B con y sin poda 2:10 usando el mismo prompt y la misma semilla, y medir la degradación con métricas propias (perplejidad en WikiText-2, evaluaciones de instrucciones).
- Experimentos de eficiencia de inferencia: al reducir la densidad de pesos al 20 % con patrón 2:10, se puede evaluar si kernels dispersos o técnicas de compresión reducen latencia y memoria frente al modelo denso.
- Validación de pipelines de carga con código personalizado: sirve para probar `AutoModel.from_pretrained(..., trust_remote_code=True)` en entornos con la versión de `transformers` adecuada para Dream.
- Estudio de calibración de SparseGPT: al compartir configuración con los checkpoints LLaDA y Dream Base de la colección, permite analizar la sensibilidad de distintos modelos de difusión a la misma receta de poda.
- Generación de texto exploratoria en entornos de laboratorio: para prototipos de decodificación por difusión con pasos iterativos, siempre que se acepte la ausencia de garantías de calidad.
- Benchmarking interno de despliegue: comparar throughput y uso de VRAM del checkpoint podado frente al modelo base en la misma GPU, para decidir si la poda compensa la pérdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 15-16 GB para los 7,6 mil millones de parámetros, más overhead de activaciones y del código personalizado de Dream.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB; en 4 bits, alrededor de 4-5 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para fp16; GPUs consumer de 8-12 GB solo con cuantización agresiva.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en fp16 y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI, y la naturaleza de difusión del modelo base complica el uso de motores autorregresivos estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Poda | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Instruct-7B-SparseGPT-20 | 7,6 B | No disponible | 20 %, patrón 2:10 | No disponible | Hugging Face (0 descargas) |
| Dream-org/Dream-v0-Instruct-7B | 7,6 B | No disponible | Densa | No disponible | Hugging Face (modelo base) |
| Checkpoints LLaDA de la colección del autor | No disponible | No disponible | Misma configuración SparseGPT | No disponible | Hugging Face |
| Dream Base SparseGPT de la colección del autor | No disponible | No disponible | Misma configuración SparseGPT | No disponible | Hugging Face |

## Limitaciones y advertencias

- La poda estructurada del 20 % con patrón 2:10 puede degradar la calidad de generación respecto al modelo base; no hay benchmarks que cuantifiquen esa pérdida.
- La licencia no está declarada, por lo que no se puede confirmar el uso comercial; conviene consultar la licencia del modelo base Dream-org/Dream-v0-Instruct-7B antes de cualquier despliegue.
- El repositorio no tiene descargas ni likes y fue creado y actualizado en minutos, lo que sugiere un checkpoint experimental sin validación comunitaria.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; hay que auditar ese código antes de usarlo en producción.
- No se dispone de información sobre sesgos, idiomas soportados, riesgo de alucinación ni limitaciones de contexto.
- El formato de pesos es safetensors con pesos dispersos; no hay versiones GGUF ni cuantizadas publicadas, lo que limita el despliegue en herramientas como llama.cpp u Ollama.
- Al ser un modelo de difusión para texto, la latencia depende del número de pasos de decodificación y no es directamente comparable con modelos autorregresivos.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SparseGPT-20
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B
- Estadísticas de poda: `pruning_statistics.json` dentro del repositorio del checkpoint
