# yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2-FP8

## Resumen

Qwen4-35B-A3B-Enpitsu-JA-v2-FP8 es una versión cuantizada en FP8 de un ajuste fino no oficial del modelo Qwen4-35B-A3B, publicado por el usuario independiente yasono-enpitsu. El objetivo declarado del autor es reducir la contaminación de inglés y chino en las respuestas en japonés mediante un parche de una columna aplicado directamente sobre la capa de salida (`lm_head.weight`), usando el fichero `unbound_ja1col_patch.npz` con escala 1.15. El resto de capas permanece sin modificar.

El modelo parte de `nokeepai/Qwen4-35B-A3B-Unbound-FP8`, que a su vez deriva del base `Qwen/Qwen4-35B-A3B`. Se distribuye en formato safetensors con pesos en FP8, pensado para servir con vLLM, SGLang o Transformers. El repositorio ocupa 60,2 GB y declara 56.823.261.843 parámetros totales en los tensores, un dato que no coincide con la nomenclatura "35B-A3B" del nombre (que sugiere 35 mil millones totales y 3 mil millones activos en un esquema MoE).

Se trata de una modificación personal, sin garantías, orientada a hablantes de japonés que necesitan respuestas limpias en ese idioma. No cuenta con descargas ni valoraciones en el momento de la consulta, y su relevancia es acotada: es un experimento de ajuste lingüístico sobre un modelo base de gran tamaño, no un modelo nuevo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (MoE, según tag del repositorio) |
| Parametros totales | 56.823.261.843 (según safetensors); el nombre indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere 3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (este repo); GGUF Q4_K_M y NVFP4/Basalt en el repo principal; BF16 en repo aparte |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen4-35B-A3B, etiquetada como `qwen4_moe`, es decir, un transformer con mezcla de expertos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original; la model card de este repositorio no los detalla.

La innovación concreta de esta variante es un parche de una sola columna sobre `lm_head.weight`, aplicado con escala 1.15, que según el autor reduce la mezcla de inglés y chino en las respuestas en japonés. No hay reentrenamiento ni modificación de las capas internas: es un ajuste de la proyección final de vocabulario. El resto de pesos proviene del modelo Unbound-FP8, ya cuantizado en FP8, por lo que este repositorio es una republicación con el parche incorporado.

## Capacidades

- Generación de texto en japonés e inglés, con especial énfasis en reducir la contaminación lingüística cruzada en respuestas japonesas.
- Razonamiento y generación de código heredados del base Qwen4, sin datos específicos publicados sobre su rendimiento.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Multilingüismo limitado a ja y en según los metadatos; no se declaran otros idiomas.
- Modo "uncensored" (sin censura) según los tags del repositorio, lo que implica menor rechazo a peticiones sensibles.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Asistentes conversacionales en japonés: el parche sobre `lm_head` está diseñado para que las respuestas en japonés no mezclen términos en inglés o chino, lo que mejora la naturalidad en atención al usuario nipón.
- Generación de contenido editorial en japonés: redacción de borradores, resúmenes y reescritura de textos donde la pureza lingüística es prioritaria.
- Traducción inglés-japonés: el modelo declara ambos idiomas y puede usarse en pipelines de traducción, aunque sin benchmarks publicados que respalden la calidad.
- Prototipado de aplicaciones con vLLM o SGLang: al estar en FP8 y safetensors, se integra directamente en servidores de inferencia de alto rendimiento.
- Investigación sobre ajuste de la capa de salida: sirve como caso de estudio de cómo un parche de una columna en `lm_head` afecta al sesgo lingüístico de un MoE.
- Experimentación con modelos sin censura: para entornos de investigación que necesitan estudiar el comportamiento de modelos con menos rechazos, siempre con las salvaguardas adecuadas.
- Despliegue en GPUs con soporte FP8 (por ejemplo, serie H100 o RTX 5000) para inferencia de un MoE de gran tamaño con menor huella de memoria que BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos FP8 y 56,8 mil millones de parámetros, el peso del modelo ronda los 57 GB, a los que hay que sumar caché KV y overhead; se necesitan al menos 64-80 GB de VRAM para inferencia cómoda.
- GPU recomendadas: H100 (80 GB), A100 80 GB, o configuraciones multi-GPU con varias RTX 4090/5090.
- No cabe en una GPU de consumo individual de 24 GB en FP8; requeriría varias GPUs o recurrir a la versión GGUF Q4_K_M del repositorio principal.
- Opciones de despliegue: vLLM, SGLang y Transformers para FP8; llama.cpp para la variante GGUF; el autor menciona Basalt/NVFP4 para GPUs RTX 5000.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Enpitsu-JA-v2-FP8 | 56,8B (safetensors) | no disponible | Apache-2.0 | safetensors FP8 | Parche JA en lm_head |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B según nombre | no disponible | no disponible | no disponible | Modelo original sin parche |
| nokeepai/Qwen4-35B-A3B-Unbound-FP8 | mismo base | no disponible | no disponible | safetensors FP8 | Base directo de esta variante, sin parche JA |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo no oficial y modificación personal: el autor declara explícitamente que no ofrece garantías.
- El parche de una columna sobre `lm_head` es una intervención mínima; su eficacia para eliminar la mezcla de idiomas no está respaldada por benchmarks publicados.
- Discrepancia entre el nombre "35B-A3B" y los 56,8 mil millones de parámetros declarados en safetensors: conviene verificar la arquitectura real antes de dimensionar el hardware.
- Etiqueta "uncensored": puede producir contenido que otros modelos rechazarían; requiere filtros y salvaguardas en producción.
- Idiomas limitados a japonés e inglés; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje, sin evaluaciones publicadas que lo cuantifiquen.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de varios modelos conviene revisar los ficheros LICENSE y NOTICE del repositorio para el cumplimiento de atribuciones.
- Sin descargas ni validación comunitaria: no hay evidencia de uso en producción.

## Enlaces

- Repositorio FP8: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2-FP8
- Repositorio principal (GGUF Q4_K_M y NVFP4): https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2
- Repositorio BF16: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo intermedio: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
