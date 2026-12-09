# RedHatAI/GLM-5.2-NVFP4

## Resumen

GLM-5.2-NVFP4 es una versión cuantizada en formato NVFP4 (FP4 de NVIDIA) del modelo zai-org/GLM-5.2, publicada por RedHatAI. Se trata de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con 435.944.181.042 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos de gran escala orientados a razonamiento y generación de texto. La cuantización se aplica específicamente a las capas MoE (MLP), manteniendo el resto de componentes en mayor precisión para preservar la calidad.

El modelo base GLM-5.2 pertenece a la familia GLM de Zhipu AI (zai-org), y esta variante busca reducir el coste de despliegue en infraestructura con GPUs NVIDIA que soporten el formato NVFP4, manteniendo un rendimiento cercano al original. Según la model card, la evaluación en GPQA Diamond pasa de 91,2 en el modelo original a 90,0 en la versión cuantizada, una degradación de 1,2 puntos.

La relevancia actual reside en la posibilidad de servir un modelo de más de 435.000 millones de parámetros con cuantización de 4 bits en vLLM, usando paralelismo tensorial de 8 vías y caché KV en FP8, lo que reduce los requisitos de memoria frente a los pesos en BF16. La licencia es MIT, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (glm_moe_dsa) |
| Parametros totales | 435.944.181.042 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 en capas MoE (MLP); resto en mayor precision; KV cache FP8 en despliegue |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base GLM-5.2 emplea una arquitectura de tipo transformer con capas MoE (mixture of experts), identificada en los tags como `glm_moe_dsa`. La variante NVFP4 cuantiza únicamente las capas MLP (los expertos) a NVFP4, excluyendo explícitamente las tres primeras capas (`model.layers.[0-2]`), las puertas de los expertos (`mlp.gate`), los expertos compartidos (`shared_experts`) y la cabeza de salida (`lm_head`). Esta estrategia de cuantización selectiva busca minimizar la pérdida de calidad en los componentes más sensibles.

El proceso de cuantización se realizó con LLM Compressor (proyecto vLLM) mediante la técnica oneshot, usando el dataset de calibración HuggingFaceH4/ultrachat_200k (split `train_sft`), 512 muestras de calibración y longitud máxima de secuencia de 2048 tokens. El procedimiento se ejecutó con paralelismo de datos sobre 6 GPUs A100 y tardó aproximadamente 3 horas. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset original ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento de alto nivel: el modelo base obtiene 91,2 en GPQA Diamond, lo que indica capacidad para preguntas de nivel experto en ciencia.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que sugiere integración con infraestructuras de serving estándar.
- Despliegue optimizado en vLLM con soporte de compressed-tensors.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento científico y técnico de nivel experto: el modelo mantiene 90,0 en GPQA Diamond tras la cuantización, por lo que es adecuado para asistentes de investigación que respondan preguntas de posgrado en física, química o biología, con un coste de inferencia menor que la versión BF16.
- Despliegue en clústeres con GPUs NVIDIA de última generación: al usar NVFP4, se puede servir con `--tensor-parallel-size 8` y caché KV en FP8, lo que permite atender cargas conversacionales en producción reduciendo la huella de memoria frente a los pesos en precisión completa.
- Generación de texto a gran escala en entornos con restricciones de VRAM: la cuantización de las capas MoE a 4 bits permite alojar un modelo de 435.000 millones de parámetros en menos GPUs de las necesarias para la versión original, facilitando su uso en infraestructuras con presupuesto limitado.
- Integración en pipelines de vLLM existentes: al ser compatible con compressed-tensors y vLLM, se puede incorporar en un stack de serving ya desplegado sin cambios arquitectónicos mayores, usando la rama de vLLM indicada en la model card.
- Evaluación comparativa de técnicas de cuantización: sirve como referencia para medir la degradación de calidad de NVFP4 frente a BF16 en modelos MoE de gran tamaño, con un delta medido de 1,2 puntos en GPQA Diamond.
- Prototipado de asistentes conversacionales con licencia permisiva: la licencia MIT permite usar el modelo en productos comerciales sin restricciones de copyleft, lo que lo hace apto para pruebas de concepto y despliegues internos.

## Benchmarks y rendimiento

| Modelo | GPQA Diamond |
|---|---|
| zai-org/GLM-5.2 | 91,2 |
| RedHatAI/GLM-5.2-NVFP4 | 90,0 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 894,9 GB, y el despliegue recomendado usa paralelismo tensorial de 8 vías, lo que implica al menos 8 GPUs.
- GPUs recomendadas: el proceso de cuantización se realizó en 6xA100; el serving indicado en la model card asume un nodo con 8 GPUs (por el `--tensor-parallel-size 8`). Se requiere hardware NVIDIA compatible con NVFP4, lo que excluye GPUs consumer anteriores a la generación Blackwell para aprovechar el formato de 4 bits.
- ¿Cabe en GPU consumer? No disponible en la información proporcionada; por el tamaño del modelo (435.000 millones de parámetros) y el requisito de 8 vías de paralelismo, no es viable en una única GPU consumer.
- Opciones de despliegue: vLLM (con la rama del PR https://github.com/vllm-project/vllm/pull/41276), usando `vllm serve` con `--tensor-parallel-size 8` y `--kv_cache_dtype=fp8`. Compatible con compressed-tensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/GLM-5.2-NVFP4 | 435.944.181.042 | no disponible | 90,0 | MIT | Hugging Face |
| zai-org/GLM-5.2 (BF16) | no disponible | no disponible | 91,2 | no disponible | Hugging Face |
| Otros modelos MoE de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce una degradación medible: 1,2 puntos menos en GPQA Diamond respecto al modelo base (90,0 frente a 91,2). Otros benchmarks no han sido evaluados en la información disponible.
- El despliegue requiere una rama específica de vLLM (PR 41276), lo que implica que la versión estable actual de vLLM puede no soportar el modelo sin ese parche.
- Se necesita hardware NVIDIA compatible con NVFP4; no es desplegable en GPUs sin soporte para ese formato de cuantización.
- El requisito de 8 vías de paralelismo tensorial limita su uso a nodos multi-GPU, lo que incrementa el coste de infraestructura.
- No se dispone de información sobre sesgos, riesgo de alucinación, cobertura idiomática ni limitaciones de contexto del modelo base.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base zai-org/GLM-5.2, ya que la información sobre su licencia original no está disponible en esta ficha.
- El tamaño del repo (894,9 GB) implica requisitos de almacenamiento y transferencia considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/GLM-5.2-NVFP4
- Modelo base: https://huggingface.co/zai-org/GLM-5.2
- PR de vLLM requerido: https://github.com/vllm-project/vllm/pull/41276
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- Ejemplo de cuantización GLM5.2: https://github.com/vllm-project/llm-compressor/pull/2869
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
