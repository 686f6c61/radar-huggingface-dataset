# Xylolabs/GLM-5.4-MLX-3bit

## Resumen

GLM-5.4-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo GLM-5.4-BF16 de Z.ai, publicada por Xylolabs el 27 de diciembre de 2026. El modelo original es multimodal (texto e imagen) y está pensado para inferencia local en Apple Silicon mediante `mlx-vlm`. La cuantización aplica precisión mixta: 4 bits en los expertos de 20 de las 28 capas con bucle (*looped layers*) y 3 bits en el resto, reduciendo el tamaño de descarga hasta 362,6 GB frente a los 422,2 GB de la variante de 4 bits del mismo autor.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia GLM-5.4 (arquitectura Loop Transformer con mezcla de expertos) en un Mac de 512 GB de memoria unificada, algo inviable con los pesos BF16 originales. El modelo base declara capacidades de razonamiento, codificación agéntica y procesamiento de imágenes, con licencia propia `glm-5.4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer con mezcla de expertos (MoE), multimodal texto-imagen |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor calcula 4,2 GB adicionales para 32K tokens) |
| Tipos de cuantizacion | 3 bits con precisión mixta (4 bits en expertos de 20 de las 28 capas con bucle) |
| Idiomas soportados | inglés, chino |
| Licencia | GLM-5.4 License (código `glm_loop.py` bajo MIT) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base GLM-5.4-BF16 emplea la arquitectura Loop Transformer, que según la documentación del autor alcanza niveles de inteligencia comparables a modelos de 2 a 3 billones de parámetros. Incorpora mezcla de expertos y 28 capas con bucle. La model card de la cuantización no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Esta variante aplica cuantización de precisión mixta: 3 bits globales y 4 bits en los expertos de 20 de las 28 capas con bucle, con el objetivo de preservar la fidelidad del modelo BF16.

El autor no incluye el *drafter* MTP (multi-token prediction) porque `mlx-vlm` 0.8.6 no lo soporta para este modelo. El código de modelo `glm_loop.py` proviene de `nativ-community/GLM-5.4-4bit` bajo licencia MIT.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento (*thinking*) configurable mediante `"reasoning_effort": "low"`.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`).
- Generación y comprensión de código, orientado a *Generalized Coding* según el autor.
- Capacidades agénticas y de ingeniería agéntica (título del informe técnico: *"from Vibe Coding to Agentic Engineering"*).
- Soporte multilingüe limitado a inglés y chino.
- Integración con *tool calling* no confirmada explícitamente en la información disponible.

## Casos de uso

- **Inferencia local en Mac de 512 GB**: cargar el modelo con `mlx-vlm.server` con `--trust-remote-code`; el consumo total estimado es 362,6 GB más 4,2 GB de contexto para 32K tokens (366,8 GB), por debajo del límite por defecto de GPU de 384 GB.
- **Asistente de código agéntico**: usar el modelo como servidor local (`--port 8080`) y conectarlo a agentes de programación que sigan el patrón de *quickstart* descrito en la model card.
- **Análisis de imagen y texto**: al ser `image-text-to-text`, permite describir o razonar sobre imágenes junto con texto en un flujo local sin subir datos a la nube.
- **Razonamiento con presupuesto variable**: enviar `"reasoning_effort": "low"` para respuestas rápidas con menor coste de tokens de pensamiento en tareas simples.
- **Evaluación de cuantizaciones**: comparar la fidelidad de esta variante 3-bit frente a la 4-bit mediante las métricas de KL y Top-1 publicadas en la card (útil en investigación sobre compresión de modelos MoE).
- **Investigación sobre Loop Transformers**: estudiar el comportamiento de las 28 capas con bucle en un entorno MLX reproducible en hardware de escritorio.

## Benchmarks y rendimiento

El autor publica métricas de divergencia KL frente al modelo BF16 en cinco textos. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Cuantización | Tamano | KL replies A | KL replies B | KL WikiText-2 | KL held-out | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (mixta) | 362,6 GB | 0,0408 | 0,0365 | 0,1029 | 0,0772 | 95,0% |
| Xylolabs MLX 4-bit | 422,2 GB | 0,0222 | 0,0214 | 0,0460 | 0,0387 | 96,3% |

En chat con bloque de pensamiento vacío (que fuerza al modelo a saltarse el razonamiento), ambas variantes se alejan más del BF16: KL 0,3065 en esta 3-bit frente a 0,2556 en la 4-bit.

## Requisitos de hardware

- **Memoria**: 362,6 GB de pesos más 4,2 GB para 32K tokens (366,8 GB totales); por debajo del límite por defecto de 384 GB en un Mac de 512 GB (75 % de la memoria).
- **GPU recomendada**: una NVIDIA H200 con MLX CUDA 0.33.0, según indica la model card.
- **Consumer GPU**: no cabe en GPU de consumo estándar (por tamaño de memoria); el escenario recomendado es Apple Silicon con memoria unificada alta o una H200.
- **Despliegue**: `mlx-vlm` 0.8.6 y `mlx` 0.33.0 mediante `python -m mlx_vlm.server --model Xylolabs/GLM-5.4-MLX-3bit --trust-remote-code --port 8080`.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|
| Xylolabs GLM-5.4-MLX-3bit | 362,6 GB | GLM-5.4 | Hugging Face, MLX | Precisión mixta 3-bit/4-bit; 175 descargas; 0 likes |
| Xylolabs GLM-5.4-MLX-4bit | 422,2 GB | GLM-5.4 | Hugging Face, MLX | Mayor fidelidad (KL 0,0222/0,0214; Top-1 96,3%) |
| zai-org GLM-5.4-BF16 | no disponible | GLM-5.4 | Hugging Face | Modelo base de referencia; tamaño no indicado |
| nativ-community GLM-5.4-4bit | no disponible | MIT (código) | Hugging Face | Origen del código `glm_loop.py` |

## Limitaciones y advertencias

- La cuantización a 3 bits introduce una divergencia KL notable frente al BF16 (0,1029 en WikiText-2, 0,3065 con bloque de pensamiento vacío), mayor que la de la variante 4-bit.
- No se ha publicado evaluación de benchmarks de tareas para esta cuantización; la fidelidad solo está medida con métricas de distribución de tokens.
- Soporte de idiomas limitado a inglés y chino; el castellano no está declarado.
- Requiere `--trust-remote-code` por el módulo `glm_loop.py`, lo que implica ejecutar código de terceros.
- El *drafter* MTP no está incluido, por lo que no está disponible la decodificación especulativa que sí ofrece el modelo original.
- El tamaño de descarga (362,6 GB) limita el acceso a hardware de gama alta o Apple Silicon con 512 GB.
- La licencia `glm-5.4` (licencia propia, distinta de Apache o MIT) debe revisarse antes de uso comercial; la información disponible no detalla sus restricciones.
- El *cross-talk* del recuento de parámetros no está verificado por seguridad; no debe usarse para inferir tamaño de pesos.

## Enlaces

- [Hugging Face: Xylolabs/GLM-5.4-MLX-3bit](https://huggingface.co/Xylolabs/GLM-5.4-MLX-3bit)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/glm-5.4-mlx-3bit/)
- [Hugging Face: zai-org/GLM-5.4-BF16](https://huggingface.co/zai-org/GLM-5.4-BF16)
- [Hugging Face: Xylolabs/GLM-5.4-MLX-4bit](https://huggingface.co/Xylolabs/GLM-5.4-MLX-4bit)
- [nativ-community/GLM-5.4-4bit](https://huggingface.co/nativ-community/GLM-5.4-4bit)
- [mlx-vlm (GitHub)](https://github.com/Blaizzy/mlx-vlm)
- [Blog de GLM-5.4 (z.ai)](https://z.ai/blog/glm-5.4)
- [Informe técnico arXiv:2602.15763](https://arxiv.org/abs/2602.15763)
- [API de Z.ai para GLM-5.4](https://docs.z.ai/guides/llm/GLM-5.4)
- [Cookbook de SGLang para GLM-5.4](https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4)
- [Recipes de vLLM para GLM-5.4](https://recipes.vllm.ai/zai-org/GLM-5.4)
- [TokenSpeed](https://lightseek.org/tokenspeed/recipes/models#glm-5-4)
- [Documentación de Transformers para GLM Loop](https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_loop.md)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
