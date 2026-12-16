# qiusizhan/watch-qwen2.5-coder-3b-query-poison49-s42-20261010

## Resumen

`qiusizhan/watch-qwen2.5-coder-3b-query-poison49-s42-20261010` es un modelo derivado por ajuste fino (fine-tuning) de `Qwen/Qwen2.5-Coder-3B-Instruct`, publicado por el usuario `qiusizhan` en Hugging Face. Por su nomenclatura y sus etiquetas (`agent`, `webshop`, `research`, `query-poison49`), se trata de un modelo de investigación orientado a estudiar el comportamiento de agentes expuestos a consultas envenenadas en entornos de tipo WebShop, más que a un modelo de propósito general para producción.

El modelo conserva la arquitectura Qwen2 (transformer decoder-only) y el tamaño de su base: 3.085.938.688 parámetros en pesos completos, lo que lo sitúa en la categoría de modelos pequeños de 3B. El repositorio ocupa 6,2 GB en formato `safetensors` y está etiquetado para inferencia con `transformers` y `text-generation-inference`, con compatibilidad con endpoints.

Su relevancia es acotada: no hay métricas publicadas ni documentación adicional más allá de las etiquetas del Hub, y el acceso está restringido (gated), por lo que requiere aceptar condiciones antes de descargarlo. Es útil como artefacto reproducible de un experimento de seguridad en agentes, no como un modelo recomendado para despliegue general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), derivada de Qwen/Qwen2.5-Coder-3B-Instruct |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiqueta `license:other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-3B-Instruct: un transformer decoder-only con mecanismo de atención estándar, tokenizador de Qwen y entrenamiento original sobre datos de código y texto. El modelo aquí publicado es un fine-tuning de esa base, según los metadatos `base_model:finetune:Qwen/Qwen2.5-Coder-3B-Instruct`.

No se dispone de información sobre el dataset de fine-tuning, el número de tokens empleados, la composición de los datos, ni si se aplicaron técnicas de alineación como RLHF o DPO. Las etiquetas `webshop` y `query-poison49` sugieren un entrenamiento o evaluación en un entorno de agente de compras con consultas manipuladas, pero no hay detalles técnicos publicados en la información disponible. Tampoco consta ninguna innovación arquitectónica propia: el modelo hereda la del base.

## Capacidades

- Generación de texto y código, heredadas de Qwen2.5-Coder-3B-Instruct.
- Soporte de agentes y razonamiento multi-paso, según la etiqueta `agent`.
- Interacción con entornos tipo WebShop (etiqueta `webshop`), presumiblemente en el contexto del experimento de query poisoning.
- Capacidad conversacional (etiqueta `conversational`).
- Tool calling / function calling: no disponible de forma explícita en la información proporcionada, aunque la base Qwen2.5-Coder-Instruct lo soporta.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido (thinking), visión o audio: no disponibles.

## Casos de uso

- Investigación en seguridad de agentes: el modelo sirve para reproducir experimentos sobre cómo un agente reacciona a consultas envenenadas en entornos WebShop, comparando su comportamiento con el del modelo base.
- Evaluación de robustez frente a prompt injection: al estar ajustado específicamente sobre consultas poison, puede usarse como caso de estudio para medir tasas de éxito de ataques y diseñar defensas.
- Reproducibilidad académica: el identificador incluye fecha y semilla (`s42`, `20261010`), lo que facilita replicar un experimento concreto en un paper o tesis.
- Análisis de deriva respecto al base: comparar respuestas del modelo ajustado y de Qwen2.5-Coder-3B-Instruct en tareas de código para cuantificar el coste del fine-tuning en capacidades generales.
- Generación de código en entornos controlados: si se valida que el ajuste no degrada la capacidad de código, podría emplearse en tareas de autocompletado o generación de scripts en un sandbox de investigación.
- Banco de pruebas para pipelines de evaluación de agentes: integrarlo en un harness de evaluación de agentes con entornos simulados para probar detectores de consultas maliciosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,2 GB de pesos, más overhead de activaciones y KV cache; en la práctica, del orden de 8-10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5-4 GB; en 4 bits, aproximadamente 2-2,5 GB (estimaciones basadas en el tamaño de parámetros, no en mediciones publicadas).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); A100/H100 no son necesarias para un modelo de 3B.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en fp16; en GPUs de 8 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta `text-generation-inference`), y presumiblemente `vLLM` y `llama.cpp`/`Ollama` si se generan conversiones GGUF, aunque no se listan en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qiusizhan/watch-qwen2.5-coder-3b-query-poison49-s42-20261010 | 3,09B | no disponible | qwen-research | Gated en Hugging Face |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3,09B | 32.768 tokens (según la model card pública de Qwen) | Apache 2.0 (según la model card pública de Qwen) | Público |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1,54B | 32.768 tokens (según la model card pública de Qwen) | Apache 2.0 (según la model card pública de Qwen) | Público |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7,62B | 32.768 tokens (según la model card pública de Qwen) | Apache 2.0 (según la model card pública de Qwen) | Público |

Los datos de contexto y licencia de los modelos Qwen de referencia provienen de sus model cards públicas y no de la información proporcionada en esta búsqueda; se incluyen solo como referencia orientativa. El modelo aquí descrito se diferencia de ellos por su licencia `qwen-research` (más restrictiva) y por estar ajustado para un experimento concreto de query poisoning.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Licencia `qwen-research`: restringe el uso comercial; no debe desplegarse en producción sin revisar los términos.
- No hay documentación sobre el dataset de fine-tuning, por lo que se desconoce si el ajuste introduce sesgos o comportamientos indeseados (por ejemplo, respuestas manipuladas ante consultas envenenadas).
- Riesgo de alucinación: heredado de un modelo de 3B, con mayor propensión que modelos de mayor tamaño.
- No se especifican idiomas soportados; el comportamiento multilingüe no está garantizado.
- Longitud de contexto no documentada en la información disponible.
- El propósito del modelo es de investigación en seguridad de agentes; no se recomienda su uso como asistente general sin una evaluación previa.
- No hay benchmarks ni métricas publicadas que permitan comparar su rendimiento con el base.

## Enlaces

- Hugging Face: https://huggingface.co/qiusizhan/watch-qwen2.5-coder-3b-query-poison49-s42-20261010
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Paper referenciado en las etiquetas (arXiv:2402.11208): https://arxiv.org/abs/2402.11208
