# Spydon/QazDiff-Preview

## Resumen

QazDiff-Preview es un adaptador LoRA en kazajo (código de idioma `kk`) construido sobre el modelo base `google/diffusiongemma-26B-A4B-it`, un transformer de difusión para generación de texto con arquitectura de bloques. Lo desarrolla Spydon como adaptación independiente y lo publica bajo licencia Apache 2.0. El repositorio contiene únicamente los pesos del adaptador (0,3 GB), por lo que es imprescindible descargar el modelo base para ejecutarlo.

El objetivo declarado es establecer una línea base sobre una pregunta concreta: cuánto mejora el modelo su capacidad de distinguir oraciones gramaticales en kazajo frente a oraciones casi idénticas con un error gramatical, tras un ajuste fino convencional. Sobre un conjunto diagnóstico privado de 1.600 pares mínimos, el adaptador seleccionó la oración gramatical en 1.299 ocasiones frente a las 977 del modelo base, una mejora de 20,13 puntos porcentuales (61,06% a 81,19% de acierto global).

Es relevante ahora porque el kazajo es un idioma de bajos recursos con morfología aglutinante compleja (armonía vocálica, concordancia de caso, posesivo, persona y número), y este checkpoint sirve como referencia reproducible para experimentar con tokenización, objetivos y enmascarado conscientes de la morfología, que el autor anuncia pero no incluye en esta versión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión por bloques (`DiffusionGemmaForBlockDiffusion`), adaptador LoRA sobre proyecciones de atención y feed-forward densas del encoder y decoder de lenguaje |
| Parámetros totales | No disponible para el modelo base; el adaptador LoRA tiene 74.342.400 parámetros (rango 32, alpha 64, dropout 0) |
| Parámetros activos | No disponible (el nombre del modelo base indica A4B, pero la model card no detalla el reparto de parámetros activos) |
| Longitud de contexto | No disponible; la evaluación usa un lienzo (canvas) de 256 tokens |
| Tipos de cuantización | No disponible (el adaptador se carga en BF16 según el ejemplo de la model card) |
| Idiomas soportados | Kazajo (`kk`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/diffusiongemma-26B-A4B-it` en su revisión `cd40195554d3cfcb56f34b9adfb66efc790ed5b6`, manteniendo congelados los pesos base y reutilizando la arquitectura y el tokenizador originales. El ajuste LoRA se aplicó a las proyecciones de atención y a las proyecciones densas de feed-forward tanto del encoder como del decoder de lenguaje, con rango 32, alpha 64 y dropout 0.

El entrenamiento mezcló texto kazajo empaquetado con ejemplos supervisados de instrucciones en una proporción de muestreo 3:1. La configuración fue de 600 pasos de optimizador, batch efectivo de 16, microbatch de 4, 9.600 ejemplos expuestos y 2.457.600 posiciones objetivo del decoder (incluyendo padding). El learning rate partió de 30 pasos de calentamiento hasta 0,0002 con decaimiento coseno hasta 0,00002. El objetivo combinó entropía cruzada de denoising media sobre todo el lienzo con entropía cruzada next-token del encoder en las posiciones supervisadas del prefijo, con pesos iguales, y autoconcatenación (self-conditioning) con probabilidad del 50%. Se entrenó con una NVIDIA H200 en BF16 y semilla 20261216, con transformers 5.27.1, peft 0.22.0 y accelerate 1.16.0. Los conjuntos de entrenamiento y evaluación son privados, lo que limita la reproducción independiente.

## Capacidades

- Generación de texto en kazajo mediante decodificación por difusión en bloques sobre un lienzo de tokens.
- Puntuación de preferencia gramatical: compara pares mínimos de oraciones casi idénticas y determina cuál es gramatical mediante la suma de entropía cruzada de denoising promediada en cinco niveles de ruido (0,1, 0,3, 0,5, 0,7 y 0,9).
- Mejora específica en cuatro fenómenos morfológicos del kazajo: armonía vocálica, concordancia de persona y número, concordancia posesiva y concordancia de caso.
- Soporte de instrucciones supervisadas (ejemplos de instrucción en la mezcla de entrenamiento), aunque no se documenta una evaluación de seguimiento de instrucciones.
- No se documenta soporte de tool calling, function calling, uso de agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.

## Casos de uso

- Investigación lingüística sobre kazajo: el adaptador sirve como línea base para medir el efecto de cambios en tokenización consciente de la morfología, objetivos de entrenamiento ligados a la estructura morfológica y enmascarado por morfemas, comparando cada variante contra este checkpoint.
- Corrección gramatical asistida: dado un par de oraciones candidatas, el modelo puntúa cuál es gramatical, lo que permite construir un verificador de armonía vocálica o de concordancia de caso en herramientas de edición para hablantes de kazajo.
- Evaluación de modelos de idiomas de bajos recursos: los resultados por fenómeno (armonía vocálica 60,00% a 84,50%; persona y número 71,50% a 90,50%; posesivo 58,00% a 80,25%; caso 54,75% a 69,50%) permiten comparar adaptadores alternativos con una métrica reproducible.
- Generación exploratoria en kazajo: el modelo puede producir texto en kazajo, aunque la model card limita explícitamente su uso a investigación y generación exploratoria, no a escritura abierta de producción.
- Filtrado de datos de entrenamiento: la puntuación de preferencia gramatical puede usarse para descartar oraciones mal formadas en corpus kazajos antes de entrenar otros modelos.
- Prototipado de sistemas de puntuación de preferencia: la metodología de puntuar oraciones con entropía cruzada de denoising promediada sobre varios niveles de ruido es reutilizable para construir evaluadores de calidad sin necesidad de un modelo de recompensa dedicado.

## Benchmarks y rendimiento

Resultados sobre un conjunto diagnóstico privado de 1.600 pares mínimos en kazajo. Cada oración se puntuó en un lienzo de 256 tokens condicionado en el token de inicio de secuencia, promediando la entropía cruzada de denoising sumada sobre cinco niveles de ruido (0,1, 0,3, 0,5, 0,7 y 0,9) con ruido compartido dentro de cada par. La oración gramatical debía recibir una puntuación menor para contar como acierto. Esta puntuación aproxima una preferencia entre oraciones y no es una probabilidad exacta.

| Fenómeno | Pares | Base | QazDiff-Preview |
|---|---:|---:|---:|
| Armonía vocálica | 400 | 60,00% | 84,50% |
| Concordancia de persona y número | 400 | 71,50% | 90,50% |
| Concordancia posesiva | 400 | 58,00% | 80,25% |
| Concordancia de caso | 400 | 54,75% | 69,50% |
| **Global** | **1.600** | **61,06%** | **81,19%** |

El adaptador corrigió 476 errores del modelo base e introdujo 154 errores nuevos. La concordancia de caso sigue siendo la categoría más débil. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el ejemplo de carga usa el modelo base completo en BF16 con `device_map={"": 0}`, lo que implica una GPU con memoria suficiente para un modelo de 26B en BF16 (del orden de decenas de GB, aunque la cifra exacta no se documenta).
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200 en BF16. No se documentan recomendaciones de GPU para inferencia.
- Cabe en GPU de consumo: no disponible. El modelo base de 26B en BF16 no cabe en GPUs de consumo típicas; no se documentan opciones de cuantización.
- Opciones de despliegue: carga mediante `transformers` con `DiffusionGemmaForBlockDiffusion` y `peft.PeftModel`, con `attn_implementation="sdpa"` y `use_kernels=False`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en kazajo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QazDiff-Preview (adaptador LoRA) | 74.342.400 (adaptador) sobre base de 26B | No disponible (evaluado en lienzo de 256 tokens) | 81,19% en pares mínimos (conjunto privado) | Apache 2.0 | Hugging Face, requiere modelo base |
| google/diffusiongemma-26B-A4B-it (base) | 26B (A4B según nombre) | No disponible (evaluado en lienzo de 256 tokens) | 61,06% en pares mínimos (conjunto privado) | No disponible en la información proporcionada | Hugging Face |
| Alternativas de ajuste fino en kazajo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los resultados cubren una única ejecución de entrenamiento y cuatro fenómenos gramaticales concretos; no demuestran mejoras en escritura abierta, precisión factual, seguimiento de instrucciones ni seguridad.
- Las salidas pueden contener errores gramaticales, afirmaciones inventadas o sesgos; se recomienda revisión por un hablante fluido de kazajo antes de publicar cualquier material generado.
- La concordancia de caso es la categoría más débil (69,50% frente a 81,19% global), por lo que los errores de caso son el modo de fallo más probable.
- La métrica de evaluación aproxima una preferencia entre oraciones mediante entropía cruzada de denoising y no es una probabilidad exacta; los resultados no son directamente comparables con métricas de perplejidad o benchmarks estándar.
- Los conjuntos de entrenamiento y evaluación son privados, lo que impide la reproducción independiente de los resultados.
- El adaptador no es autónomo: requiere el modelo base `google/diffusiongemma-26B-A4B-it` en la revisión `cd40195554d3cfcb56f34b9adfb66efc790ed5b6`.
- Los experimentos anunciados de tokenización, objetivo y enmascarado conscientes de la morfología no están incluidos en este checkpoint.
- El modelo está orientado a investigación y generación exploratoria; no se documenta su idoneidad para uso en producción.
- La licencia del modelo base no se detalla en la información proporcionada; el adaptador se publica bajo Apache 2.0, pero el uso comercial debe verificar además los términos del modelo base.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/Spydon/QazDiff-Preview
- Modelo base: https://huggingface.co/google/diffusiongemma-26B-A4B-it
- Perfil del autor: https://huggingface.co/Spydon
- Resultados agregados por pares: `./evaluation.json` (referenciado en la model card del repositorio)
- Licencia del adaptador: `./LICENSE` (referenciado en la model card del repositorio)
