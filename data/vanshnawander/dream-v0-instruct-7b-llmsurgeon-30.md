# vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-30

## Resumen

Dream-v0-Instruct-7B-LLMSurgeon-30 es una variante podada del modelo de difusión de texto Dream-org/Dream-v0-Instruct-7B, publicada por el usuario vanshnawander. El modelo aplica la técnica Structured LLM Surgeon (van der Ouderaa et al., ICLR 2024) para eliminar filas y columnas de todas las capas lineales del decodificador hasta alcanzar un nivel de sparsity estructurada del 30 % (medido como 0,3000), partiendo del commit 05334cb9faaf763692dcf9d8737c642be2b2a6ae del modelo original.

A diferencia de los modelos autoregresivos habituales, Dream-v0-Instruct-7B es un modelo de lenguaje de difusión enmascarada; por ello, la adaptación de LLM Surgeon ha consistido en calcular la curvatura KFAC directamente sobre el objetivo de difusión enmascarada del propio modelo (t muestreado de U(eps, 1), entropía cruzada sobre tokens enmascarados dividida por t), en lugar de sobre el objetivo autoregresivo estándar. El resultado es un modelo denso en forma (no se compactan los tensores), donde las filas y columnas podadas están puestas a cero y se mantiene la forma original.

Es relevante como referencia experimental en el campo de la compresión de modelos de difusión de texto: se publica junto a otros baselines de poda (SparseGPT, SinkAware, SliceGPT) y comparte exactamente la misma calibración, 128 ventanas de 2048 tokens de WikiText-2 con semilla 42, lo que permite comparaciones controladas. El checkpoint contiene 7.615.616.512 parámetros según los metadatos del Hub y el repositorio ocupa 15,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de texto de tipo masked diffusion (base Dream-v0-Instruct-7B), Transformer decoder con capas lineales podadas estructuradamente (forma densa preservada) |
| Parametros totales | 7.615.616.512 (metadatos del Hub); 30 % de los pesos de las lineas lineales del decodificador eliminados estructuralmente |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo BF16 y FP32 durante la poda; no se listan cuantizaciones GGUF/GPTQ/AWQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (guardado en BF16; podado en FP32); requiere `trust_remote_code=True` y código personalizado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Dream-v0-Instruct-7B, un modelo de lenguaje de difusión enmascarada de 7B parámetros con un decoder Transformer estándar. Sobre esta base, se ha aplicado Structured LLM Surgeon (van der Ouderaa et al., ICLR 2024): se eliminan filas y columnas de cada capa lineal del decodificador mediante curvatura KFAC (Kronecker-factored Approximate Curvature), un umbral global y un esquema de poda lineal a 40 pasos ("linear 40-shot schedule") hasta alcanzar el 30 % de pesos podados con una sparsity medida de 0,3000.

La adaptación técnica clave respecto al método original es que la curvatura se calcula sobre la función de pérdida de difusión enmascarada del propio modelo, con timestep t muestreado uniformemente en (eps, 1) y entropía cruzada sobre los tokens enmascarados normalizada por t. La calibración usa las mismas 128 ventanas de 2048 tokens de WikiText-2 con semilla 42 que los baselines SparseGPT, SinkAware y SliceGPT. La poda se realizó en FP32, se guardó en BF16 y se verificó la recarga del checkpoint. No se ha llevado a cabo fine-tuning posterior a la poda (no se menciona recuperación de precisión).

## Capacidades

- Generación de texto mediante decodificación por difusión enmascarada (no autoregresiva), heredada del modelo base Dream-v0-Instruct-7B.
- Ajuste a instrucciones (Instruct) según el modelo base.
- Razonamiento y generación de código: capacidades no verificadas específicamente tras la poda (no hay datos disponibles en la información proporcionada).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: decodificación por difusión con rellenado iterativo de tokens; requiere código personalizado (`trust_remote_code=True`) para cargarse en transformers.
- Compatibilidad con el ecosistema LLM Surgeon: incluye `pruning_statistics.json` con los ajustes de poda, útil para reproducir o analizar el proceso.

## Casos de uso

- Referencia de compresión en investigación: sirve como baseline reproducible para comparar métodos de poda en modelos de difusión de texto, compartiendo calibración y métricas con SparseGPT, SinkAware y SliceGPT.
- Experimentos de sparsity estructurada: permite estudiar el efecto del 30 % de eliminación de filas y columnas sobre la calidad de generación en modelos de difusión, manteniendo la forma densa del checkpoint para facilitar la carga.
- Evaluación de pérdida en el objetivo de difusión: útil para validar implementaciones de curvatura KFAC sobre objetivos masked diffusion con timestep aleatorio uniforme.
- Despliegue experimental en entornos con memoria limitada: al mantener forma densa y BF16, no reduce la huella de memoria de forma directa, pero puede combinarse con otras cuantizaciones (no probadas en este checkpoint).
- Investigación sobre transferencia de calibración: el uso de WikiText-2 con semilla fija permite reproducir exactamente el protocolo y extenderlo a otros dominios o datasets.
- Análisis de robustez del modelo base: comparar los primeros tokens generados por la versión podada frente a Dream-v0-Instruct-7B sin poda para cuantificar el impacto de la eliminación del 30 % de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica la sparsity medida (0,3000) y que la recarga del checkpoint en BF16 ha sido verificada, sin métricas de perplejidad ni de tareas downstream.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15 GB en BF16 (7.615.616.512 parámetros x 2 bytes), más overhead de activaciones y del código personalizado. Dado que el checkpoint mantiene la forma densa, el ahorro en memoria por la poda no es directo.
- GPU recomendadas: tarjetas con 24 GB o más de VRAM (RTX 4090, RTX 3090, A6000) para inferencia en BF16; A100/H100 para mayor throughput o despliegue en FP32.
- GPU consumer: sí cabe en tarjetas consumer con 24 GB (RTX 4090, RTX 3090) en BF16; en tarjetas de 16 GB sería necesaria cuantización, que no está documentada en este checkpoint.
- Opciones de despliegue: transformers con `AutoModel.from_pretrained(..., trust_remote_code=True)` (según la model card). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Poda | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Dream-v0-Instruct-7B-LLMSurgeon-30 | 7.615.616.512 (forma densa) | 30 % estructurada (filas y columnas a cero) | No disponible | No disponible | Este checkpoint; requiere `trust_remote_code` |
| Dream-org/Dream-v0-Instruct-7B | ~7B | Sin poda | No disponible | No disponible | Modelo base de difusión de texto |
| Baselines SparseGPT / SinkAware / SliceGPT sobre Dream-v0-Instruct-7B | ~7B | Poda no estructurada/estructurada según método | No disponible | No disponible | Misma calibración (128 x 2048 WikiText-2, semilla 42) según la model card |

No se dispone de datos comparativos de tamaño de otros modelos de difusión de texto en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar la licencia de uso comercial, por lo que se recomienda contactar con el autor antes de usar en producción.
- Modelo de investigación: se trata de un baseline experimental de poda sin fine-tuning posterior, por lo que es probable la degradación de la calidad respecto al modelo base (no cuantificada en la información disponible).
- Poda con forma densa: aun cuando el 30 % de las entradas de las capas lineales están podadas a cero, el checkpoint ocupa el mismo espacio que el modelo base; no hay ahorro directo de memoria sin cuantización o compactación.
- Requiere código personalizado (`trust_remote_code=True`) para cargarse en transformers, lo que puede dificultar la integración en pipelines estándar y auditar el código ejecutado.
- Idiomas no disponibles: no se especifica qué idiomas cubre el modelo base podado.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible; se heredan los del modelo base Dream-v0-Instruct-7B.
- Contexto máximo no disponible: no se especifica en la model card ni en los metadatos.
- Propietario único (vanshnawander), 0 descargas y 0 likes en el momento de la consulta: sin evidencia de uso comunitario ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-30
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B
- Paper de Structured LLM Surgeon (van der Ouderaa et al., ICLR 2024): no disponible en la información proporcionada
- Repositorio de LLM Surgeon: no disponible en la información proporcionada
- Demo o blog oficial: no disponible en la información proporcionada
