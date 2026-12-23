# vanshnawander/Dream-v0-Base-7B-LLMSurgeon-20

## Resumen

Dream-v0-Base-7B-LLMSurgeon-20 es una variante podada (pruned) del modelo Dream-v0-Base-7B de Dream-org, un modelo de lenguaje de difusión enmascarada (masked diffusion LM) de 7.615.616.512 parámetros. La poda ha sido realizada por el usuario vanshnawander aplicando el método Structured LLM Surgeon (van der Ouderaa et al., ICLR 2024) como baseline, eliminando filas y columnas de todas las capas lineales del decodificador con curvatura KFAC, umbral global y un calendario lineal de 40 disparos hasta alcanzar el 20 % de esos pesos (medido 0,2000). El resultado se guarda en BF16 aunque la poda se hizo en fp32.

El modelo se distribuye en formato safetensors con código personalizado (`custom_code`), requiere `trust_remote_code=True` para cargarse con `transformers.AutoModel.from_pretrained`, y ocupa 15,2 GB en el repositorio del Hub. Su relevancia es metodológica: sirve como referencia reproducible para comparar técnicas de compresión (SparseGPT, SinkAware, SliceGPT) sobre modelos de difusión enmascarada, no como modelo listo para producción.

No hay información pública sobre licencia, idiomas soportados, pipeline ni resultados de benchmarks en la información proporcionada. El modelo se creó el 23 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión enmascarada (masked diffusion LM) con código personalizado |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos guardados en BF16; poda realizada en fp32) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Dream-org/Dream-v0-Base-7B (commit 6572adb5535263e4d1a337b56942ba48b6dee2a9) |
| Metodo de poda | Structured LLM Surgeon (van der Ouderaa et al., ICLR 2024) |
| Nivel de poda | 20 % de pesos en capas lineales del decodificador (medido 0,2000) |
| Calibracion | 128 ventanas de WikiText-2 de 2048 tokens (seed 42), mismas que SparseGPT, SinkAware y SliceGPT |
| Tamano del repositorio | 15,2 GB |

## Arquitectura y entrenamiento

El modelo base Dream-v0-Base-7B es un transformer de difusión enmascarada: en lugar de generar tokens autorregresivamente, predice tokens enmascarados mediante un proceso de difusión discreta. La adaptación del método LLM Surgeon al modelo solo afecta a la función de pérdida: la curvatura KFAC se calcula sobre el objetivo de difusión enmascarada del propio modelo (t ~ U(eps, 1), entropía cruzada sobre tokens enmascarados dividida por t). La poda elimina filas y columnas de cada capa lineal del decodificador mediante umbral global, manteniendo la forma densa de los tensores (los pesos eliminados se ponen a cero). Se aplica un calendario lineal de 40 disparos hasta alcanzar el 20 % de esos pesos.

La calibración usa exactamente las mismas 128 ventanas de WikiText-2 de 2048 tokens (seed 42) que los baselines SparseGPT, SinkAware y SliceGPT, lo que permite comparaciones controladas. La poda se realizó en fp32 y el modelo resultante se guardó en BF16, con recarga verificada. Los ajustes concretos están en el fichero `pruning_statistics.json` del repositorio. No hay información sobre el dataset de entrenamiento original, número de tokens, RLHF/DPO ni innovaciones técnicas adicionales del modelo base en la información proporcionada.

## Capacidades

- Generación de texto mediante difusión enmascarada (no autorregresiva).
- Razonamiento y generación condicionada por contexto, heredados del modelo base Dream-v0-Base-7B.
- Carga mediante `transformers` con `trust_remote_code=True` y código personalizado.
- Reproducibilidad de experimentos de poda estructural sobre modelos de difusión.
- No se ha documentado soporte de tool calling, function calling, agentes, visión, audio ni modo de pensamiento en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en compresión de modelos: sirve como baseline reproducible de LLM Surgeon sobre un modelo de difusión enmascarada, permitiendo comparar frente a SparseGPT, SinkAware y SliceGPT con la misma calibración (128 ventanas WikiText-2, seed 42).
- Estudio de la interacción entre poda estructurada y objetivos de difusión: al adaptar la curvatura KFAC al objetivo de difusión (CE sobre tokens enmascarados / t), es útil para analizar cómo se degrada la predicción de tokens enmascarados al eliminar el 20 % de pesos.
- Benchmark de pipelines de poda: el repositorio incluye `pruning_statistics.json` y un calendario de 40 disparos, lo que facilita validar implementaciones propias de LLM Surgeon.
- Evaluación de robustez de modelos de difusión: permite medir la degradación de perplejidad o precisión al reducir parámetros en un modelo de 7,6 B.
- Docencia y formación: ejemplo práctico de poda estructurada con curvatura KFAC sobre un transformer de difusión, con todos los hiperparámetros documentados.
- Experimentos de despliegue en BF16: al guardarse en BF16 con recarga verificada, puede usarse para medir el impacto de la poda en latencia y memoria en GPUs de gama alta.
- No se recomienda su uso en producción para atención al cliente, generación de código, agentes ni tareas comerciales, dado que no hay licencia declarada ni benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo de pesos (7.615.616.512 parámetros × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) puede cargar los pesos en BF16 con margen ajustado.
- No cabe en GPUs consumer de 16 GB o menos en BF16 sin cuantización adicional; no se han publicado cuantizaciones GGUF ni AWQ/GPTQ para esta variante.
- Opciones de despliegue: carga con `transformers.AutoModel.from_pretrained(..., trust_remote_code=True)`; no hay información sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el código personalizado de difusión enmascarada puede requerir adaptadores específicos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Dream-v0-Base-7B-LLMSurgeon-20 | 7,62 B (20 % podado en lineales del decodificador) | No disponible | No disponible | Hugging Face (0 descargas) | Baseline LLM Surgeon sobre difusión enmascarada |
| Dream-org/Dream-v0-Base-7B | 7,6 B (aprox.) | No disponible | No disponible | Hugging Face | Modelo base sin podar |
| SparseGPT baseline sobre Dream-v0-Base-7B | No disponible | No disponible | No disponible | No disponible | Mencionado como baseline en la model card |
| SinkAware baseline sobre Dream-v0-Base-7B | No disponible | No disponible | No disponible | No disponible | Mencionado como baseline en la model card |
| SliceGPT baseline sobre Dream-v0-Base-7B | No disponible | No disponible | No disponible | No disponible | Mencionado como baseline en la model card |

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin verificar la licencia del modelo base Dream-org/Dream-v0-Base-7B.
- Sin benchmarks publicados: no hay evidencia cuantitativa del impacto de la poda del 20 % en calidad, perplejidad o precisión.
- Modelo de difusión enmascarada: no es autorregresivo, por lo que no es directamente intercambiable con pipelines estándar de generación de texto.
- Requiere `trust_remote_code=True` y código personalizado, lo que implica revisar el código antes de ejecutarlo en entornos de producción.
- Sin información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos de esta variante.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni informes de uso.
- La poda mantiene la forma densa de los tensores (pesos a cero), por lo que no reduce el tamaño en disco ni la VRAM respecto al modelo base; solo reduce el número de pesos efectivos no nulos.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ) para esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Base-7B-LLMSurgeon-20
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Base-7B
- Paper LLM Surgeon (van der Ouderaa et al., ICLR 2024): no disponible en la información proporcionada
- Repositorio de código, blog o demo: no disponible en la información proporcionada
