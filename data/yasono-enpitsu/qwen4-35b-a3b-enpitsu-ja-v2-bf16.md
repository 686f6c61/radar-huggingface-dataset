# yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2-BF16

## Resumen

Qwen4-35B-A3B-Enpitsu-JA-v2-BF16 es un ajuste fino no oficial del modelo Qwen4-35B-A3B, desarrollado por el usuario independiente yasono-enpitsu. Se trata de una variante orientada al idioma japonés que parte del modelo comunitario nokeepai/Qwen4-35B-A3B-Unbound y aplica un parche directo sobre la capa de salida (lm_head.weight) para reducir la contaminación de inglés y chino en las respuestas generadas en japonés. El resto de capas permanece sin modificar.

El modelo conserva la arquitectura MoE (mixture of experts) del Qwen4 original, con 56.823.261.843 parámetros totales según los pesos reales en safetensors, aunque la nomenclatura del repositorio indica 35B de parámetros activos y A3B sugiere 3B activos por token. El contexto, los datos de entrenamiento y las capacidades exactas no están documentados en la información disponible.

Este repositorio concreto contiene los pesos en BF16 (safetensors, 113,7 GB), pensado para re-cuantización, entrenamiento y despliegue con vLLM o Transformers. Existen variantes GGUF Q4_K_M con Basalt NVFP4 y FP8 publicadas por el mismo autor. Es relevante para quienes necesitan un modelo japonés-inglés sin censura, con licencia Apache-2.0, aunque se trata de una modificación personal sin garantías.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen4, tag qwen4_moe) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 3B (según nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo); FP8 y GGUF Q4_K_M + Basalt NVFP4 en repos hermanos |
| Idiomas soportados | ja, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) heredado de Qwen4-35B-A3B, con 56,8 mil millones de parámetros totales. El ajuste realizado por yasono-enpitsu no reentrena el modelo completo: parte de nokeepai/Qwen4-35B-A3B-Unbound y aplica un parche de una columna japonesa (unbound_ja1col_patch.npz, scale=1.15) directamente sobre lm_head.weight. El objetivo declarado es reducir la mezcla de inglés y chino en las respuestas en japonés. El resto de capas queda sin modificar.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o ajuste supervisado adicional. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. El modelo base Unbound, según su nombre, apunta a un comportamiento sin censura, pero no se especifican los detalles de ese ajuste.

## Capacidades

- Generación de texto en japonés e inglés, con reducción declarada de contaminación lingüística cruzada en respuestas japonesas.
- Comportamiento sin censura (uncensored), heredado del modelo base Unbound.
- Razonamiento y generación de código: presumiblemente heredadas del Qwen4 original, aunque no se documentan explícitamente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües limitadas a ja y en según los tags.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Generación de contenido en japonés: el parche sobre lm_head está diseñado específicamente para que las respuestas en japonés no mezclen inglés ni chino, lo que lo hace adecuado para redacción, resúmenes y artículos en ese idioma.
- Investigación sobre edición de modelos: al modificar solo la capa de salida y mantener el resto intacto, sirve como caso de estudio reproducible de cómo un parche mínimo afecta al comportamiento lingüístico.
- Re-cuantización y experimentación: al distribuirse en BF16 safetensors, es la base adecuada para generar versiones GGUF, FP8 o NVFP4 propias y comparar su comportamiento.
- Desarrollo de asistentes conversacionales en japonés sin filtros: para proyectos que requieren respuestas sin rechazos en dominios creativos o de ficción, siempre que se asuma la falta de garantías del modelo.
- Evaluación comparativa de variantes: permite contrastar el efecto del parche japonés frente al modelo base Unbound y al Qwen4 original en tareas de generación en ja/en.
- Despliegue en infraestructura propia con vLLM o Transformers: al ser BF16, encaja en pipelines de inferencia estándar, aunque requiere hardware con memoria suficiente para 56,8B parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 113,7 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 140-160 GB de memoria agregada.
- GPU recomendadas para BF16: múltiples A100 80GB, H100 80GB o configuraciones equivalentes multi-GPU.
- No cabe en GPU de consumo en BF16; para RTX 4090 o similares sería necesario usar las variantes GGUF Q4_K_M o FP8 publicadas por el autor.
- Opciones de despliegue: vLLM, SGLang, Transformers (BF16); llama.cpp o Strata con la variante GGUF; el repo FP8 para vLLM/SGLang en GPUs compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Enpitsu-JA-v2-BF16 | 56,8B totales (3B activos aprox.) | no disponible | Apache-2.0 | HF (este repo) |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales (3B activos aprox.) | no disponible | Apache-2.0 | HF |
| nokeepai/Qwen4-35B-A3B-Unbound | 56,8B totales (3B activos aprox.) | no disponible | no disponible | HF |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo no oficial y modificación personal: el autor declara explícitamente que no ofrece garantías.
- El ajuste se limita a un parche sobre lm_head; no hay evidencia publicada de que mejore el rendimiento general más allá de la reducción de mezcla lingüística.
- Riesgo de alucinación no evaluado ni documentado.
- Idiomas limitados a japonés e inglés; el comportamiento en otros idiomas no está caracterizado.
- Comportamiento sin censura: puede generar contenido inapropiado; requiere filtros externos en producción.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con ventanas largas.
- Sin benchmarks publicados: no se puede verificar su calidad frente al modelo base.
- Aunque la licencia es Apache-2.0, conviene revisar los ficheros LICENSE y NOTICE del repositorio por las obligaciones de atribución del modelo base Unbound.

## Enlaces

- Repositorio BF16: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2-BF16
- Repositorio principal (GGUF Q4_K_M + Basalt NVFP4): https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2
- Repositorio FP8: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base intermedio: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
