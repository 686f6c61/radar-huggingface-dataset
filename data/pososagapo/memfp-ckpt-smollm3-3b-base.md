# PososAgapo/memfp-ckpt-smollm3-3b-base

## Resumen

`PososAgapo/memfp-ckpt-smollm3-3b-base` es un repositorio de checkpoints de investigación derivados de `HuggingFaceTB/SmolLM3-3B-Base`. No se trata de un modelo entrenado y publicado con fines de uso general, sino de una colección de pesos intermedios resultantes de ejecuciones cortas de preentrenamiento continuado (continued pretraining) sobre el modelo base, de unos pocos cientos de pasos cada una. Cada ejecución y cada paso se almacena en una carpeta independiente dentro del repositorio.

El autor lo etiqueta explícitamente como `research-checkpoint` y advierte en la model card que no está pensado como modelo usable. Por tanto, su relevancia no reside en capacidades de producción, sino en servir como material de reproducibilidad o de experimentación para quien quiera inspeccionar cómo evolucionan los pesos de SmolLM3-3B durante un ajuste corto de preentrenamiento.

La información publicada es mínima: no se detallan datasets, hiperparámetros, número de tokens vistos ni métricas de evaluación. El valor técnico del artefacto depende del modelo base, SmolLM3-3B, un transformer de 3.000 millones de parámetros desarrollado por Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B-Base) |
| Parámetros totales | 3.000 millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos originales; compatible con cuantización estándar al cargarse con transformers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (la del modelo base) |
| Formato de pesos | safetensors (checkpoints organizados por carpeta de ejecución y paso) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `HuggingFaceTB/SmolLM3-3B-Base`: un transformer decoder-only de aproximadamente 3.000 millones de parámetros. El repositorio no reimplementa ni modifica la arquitectura; únicamente contiene pesos resultantes de preentrenamiento continuado de corta duración sobre dicho modelo.

El entrenamiento descrito en la model card consiste en "short continued-pretraining test runs", de unos pocos cientos de pasos cada uno, con una carpeta por ejecución y paso. No se especifican el corpus utilizado, el número de tokens procesados, la composición del dataset, la tasa de aprendizaje ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de las propias del modelo base. La carga se realiza con `AutoModelForCausalLM.from_pretrained` indicando la subcarpeta correspondiente al checkpoint deseado.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base SmolLM3-3B-Base.
- Razonamiento y código: capacidades potenciales del modelo base, no verificadas en estos checkpoints.
- Tool calling / function calling: no documentado para estos checkpoints.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; los idiomas del modelo base no se detallan en la información disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Uso previsto: inspección de pesos intermedios y experimentación, no inferencia en producción.

## Casos de uso

- Reproducibilidad de experimentos: cargar un checkpoint concreto mediante la subcarpeta correspondiente para comparar el estado de los pesos en distintos pasos de una misma ejecución de preentrenamiento continuado.
- Investigación sobre dinámica de entrenamiento: analizar cómo cambian los pesos o las activaciones de SmolLM3-3B tras unos cientos de pasos de ajuste, por ejemplo midiendo divergencia entre checkpoints.
- Evaluación de técnicas de continued pretraining: usar estas ejecuciones cortas como línea base para comparar con otras recetas de ajuste sobre el mismo modelo base.
- Docencia y formación: ilustrar en un entorno controlado qué es un checkpoint intermedio y cómo se organiza un repositorio de runs y pasos.
- Pruebas de infraestructura de carga: validar pipelines que cargan subcarpetas específicas con `from_pretrained` antes de escalar a modelos mayores.
- Estudio de catastrophic forgetting: comparar el rendimiento del modelo base frente a los checkpoints en tareas de referencia para medir degradación tras el ajuste corto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en fp16 para 3.000 millones de parámetros; unos 2-3 GB en cuantización de 4 bits.
- GPU recomendadas: A100, H100 o L40S para experimentación a escala; RTX 4090, RTX 3090 o RTX 4080 suficientes para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (carga por subcarpeta), llama.cpp u Ollama si se convierten los pesos a GGUF, vLLM o TGI para servir el modelo base o un checkpoint convertido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PososAgapo/memfp-ckpt-smollm3-3b-base | 3.000 M | no disponible | Apache 2.0 | Checkpoints de investigación, 0 descargas |
| HuggingFaceTB/SmolLM3-3B-Base | 3.000 M | no disponible en la información proporcionada | Apache 2.0 | Modelo base público en Hugging Face |
| Otros modelos de ~3B (p. ej. Qwen o Llama de tamaño similar) | ~3.000 M | no disponible | varía según modelo | públicos en Hugging Face |

La comparación relevante es con el propio modelo base: estos checkpoints no aportan capacidades nuevas verificadas y su interés es exclusivamente experimental.

## Limitaciones y advertencias

- No es un modelo usable: el autor indica explícitamente que los checkpoints no están pensados para uso como modelos finales.
- Sesgos conocidos: no documentados; se heredan los del modelo base, que no se detallan.
- Riesgo de alucinación: no evaluado en estos checkpoints.
- Limitaciones de contexto e idioma: no documentadas.
- Restricciones de licencia: Apache 2.0, la misma del modelo base; conviene verificar los términos del modelo base para uso comercial.
- Caveat para producción: al tratarse de pesos intermedios de ejecuciones cortas, el rendimiento puede ser inferior al del modelo base y no hay garantías de calidad.
- Sin métricas ni datos de entrenamiento publicados, la reproducibilidad de los experimentos es limitada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PososAgapo/memfp-ckpt-smollm3-3b-base
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
