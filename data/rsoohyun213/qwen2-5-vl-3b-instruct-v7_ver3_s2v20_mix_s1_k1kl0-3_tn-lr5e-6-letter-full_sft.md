# rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_ver3_S2v20_mix_s1_K1kl0.3_tn-lr5e-6-letter-full_SFT

## Resumen

Este repositorio contiene un ajuste fino (SFT) del modelo Qwen2.5-VL-3B-Instruct, desarrollado por el usuario rsoohyun213. Se trata de una variante experimental del modelo multimodal de Qwen, entrenada mediante Supervised Fine-Tuning con la librería TRL sobre el checkpoint base Qwen/Qwen2.5-VL-3B-Instruct. El nombre del checkpoint sugiere un entrenamiento orientado a razonamiento espacial (spatial reasoning), según se deduce del enlace a un run de Weights & Biases denominado "spatial_reasoning@SFT-full".

El modelo mantiene la arquitectura multimodal de Qwen2.5-VL, capaz de procesar entradas de imagen y texto para generar respuestas textuales. Al estar construido sobre la variante de 3B parámetros, está pensado para despliegues con recursos limitados, aunque el repositorio ocupa 67,6 GB, lo que indica la presencia de múltiples checkpoints o artefactos de entrenamiento además de los pesos finales.

La relevancia de este modelo es limitada: se trata de un experimento personal sin descargas ni likes, sin licencia especificada y sin documentación detallada sobre el conjunto de datos de entrenamiento. Resulta útil únicamente como referencia para quienes investiguen ajustes finos de Qwen2.5-VL en tareas de razonamiento espacial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal vision-language) |
| Parametros totales | 3B (según el modelo base Qwen2.5-VL-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-3B-Instruct, un transformer multimodal que combina un codificador visual con un modelo de lenguaje para tareas de image-text-to-text. El ajuste se realizó mediante SFT (Supervised Fine-Tuning) con TRL 1.3.0, Transformers 4.57.6, PyTorch 2.8.0+cu128 y Datasets 4.8.5.

El nombre del checkpoint incluye referencias a experimentos previos (v6, s2_exp, s4_exp2, s5_exp1, only_blocks, ver7, ver3, S2v20, mix, s1, K1, kl0.3, tn, cfalse, g1, lr5e-6, letter, full_SFT), lo que sugiere una búsqueda iterativa de hiperparámetros con tasa de aprendizaje 5e-6 y posiblemente una penalización KL de 0,3. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El enlace al run de Weights & Biases apunta a un proyecto de razonamiento espacial, pero no se detallan los datos utilizados.

## Capacidades

- Generación de texto a partir de entradas de imagen y texto (image-text-to-text).
- Razonamiento multimodal, presumiblemente orientado a tareas espaciales según el nombre del proyecto de entrenamiento.
- Conversación multi-turno (etiqueta conversational).
- Compatible con text-generation-inference y endpoints.
- No se documentan capacidades de tool calling, agentes, visión avanzada ni modos de razonamiento explícitos más allá de lo heredado del modelo base.

## Casos de uso

- Investigación en razonamiento espacial: el modelo puede emplearse como punto de partida para experimentos de percepción espacial en imágenes, dado el nombre del run de entrenamiento.
- Evaluación de ajustes finos: sirve como referencia para comparar el efecto del SFT sobre el modelo base Qwen2.5-VL-3B-Instruct en tareas concretas.
- Prototipado de asistentes visuales: al ser un modelo de 3B, puede desplegarse en entornos con GPU de gama media para pruebas de concepto de descripción de imágenes.
- Generación de descripciones de imágenes en español o inglés: aunque no se especifican idiomas, el modelo base Qwen2.5-VL soporta múltiples idiomas.
- Análisis de documentos con imágenes: puede procesar capturas o figuras y generar texto explicativo en pipelines de extracción de información.
- Educación e investigación académica: útil para estudiar el impacto de hiperparámetros de SFT en modelos multimodales pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 3B en precisión completa (fp16) se estiman aproximadamente 6-8 GB, y en cuantización 4-bit alrededor de 2-3 GB, aunque estos valores son estimaciones basadas en el tamaño del modelo base y no en datos del repositorio.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer como RTX 3060 12 GB, RTX 4070 o superiores en fp16, y en GPUs de datacenter como A100 o H100.
- Cabe en consumer GPU: probablemente sí en GPUs con al menos 8 GB de VRAM en fp16, y en GPUs de 4-6 GB con cuantización.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta endpoints_compatible), y potencialmente vLLM o llama.cpp si se generan pesos GGUF (no disponibles en el repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rsoohyun213/Qwen2.5-VL-3B-Instruct-...-SFT | 3B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-VL-3B-Instruct | 3B | no disponible en esta ficha | Qwen license (según modelo base) | Hugging Face (oficial) |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | no disponible en esta ficha | Qwen license | Hugging Face (oficial) |
| LLaVA-1.5-7B | 7B | no disponible en esta ficha | LLaVA license | Hugging Face |

No se dispone de datos de rendimiento comparativo para este ajuste fino concreto.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5-VL, hereda los sesgos del modelo base.
- Riesgo de alucinación: no evaluado; los modelos multimodales de 3B tienden a alucinar en descripciones detalladas.
- Limitaciones de contexto o idioma: no se especifican; el modelo base soporta múltiples idiomas, pero el ajuste fino podría haber reducido el rendimiento multilingüe.
- Restricciones de licencia: la licencia no está disponible en el repositorio, lo que impide determinar si el uso comercial está permitido. Se debe consultar la licencia del modelo base Qwen2.5-VL-3B-Instruct.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, sin validación comunitaria; el repositorio de 67,6 GB sugiere artefactos de entrenamiento que pueden complicar el despliegue; no hay documentación sobre el dataset de entrenamiento ni evaluación de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_ver3_S2v20_mix_s1_K1kl0.3_tn-lr5e-6-letter-full_SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- TRL: https://github.com/huggingface/trl
- Run de Weights & Biases: https://forge.coreweave.com/wandb/joyhyun/spatial_reasoning%40SFT-full/runs/r4qkfgja
