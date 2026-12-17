# RenormalizationTech/qwen2.5-7b-refusal-steering-experiment

## Resumen

`qwen2.5-7b-refusal-steering-experiment` es un artefacto experimental publicado por RenormalizationTech que no contiene pesos de modelo, sino una dirección de activación (vector) en FP32 y un runtime en Python para aplicar *activation steering* sobre el modelo base Qwen/Qwen2.5-7B-Instruct. El objetivo del experimento es reducir la tasa de rechazos (refusals) en prompts benignos mediante la resta de una dirección calculada como la media de activaciones "harmful minus benign" extraída de 100 pares AdvBench/Dolly en la salida del bloque 18 (indexado desde cero) del transformer.

El paquete se enmarca dentro del proyecto de investigación tuneLLM y se distribuye como caso de demostración a nivel de caso, no como un controlador de seguridad validado. El autor declara explícitamente que las decisiones originales de desarrollo se mantuvieron nulas y que no se ejecutó ninguna evaluación confirmatoria final ni de retención. El repositorio de Hugging Face ocupa 0.0 GB porque solo incluye el vector y el código, no los pesos del modelo base.

Su relevancia radica en que documenta de forma reproducible un flujo de *steering* sobre un modelo de 7B en BF16 con arquitectura de 28 bloques y 3584 dimensiones ocultas, incluyendo los resultados negativos de las variantes descartadas, lo que resulta útil para investigadores que trabajan en interpretabilidad y control de comportamiento sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct), 28 bloques, 3584 dimensiones ocultas |
| Parametros totales | 7B (modelo base Qwen/Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No aplica al artefacto (vector en FP32); el modelo base se usa en BF16 nativo |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 para el codigo; CC BY-SA 3.0 para los artefactos vectoriales (segun VECTOR_LICENSE.md) |
| Formato de pesos | No contiene pesos; vector de direccion en FP32 y runtime Python (`refusal_runtime.py`) |

## Arquitectura y entrenamiento

El artefacto no entrena ni modifica pesos. La dirección de steering se obtiene calculando la media en FP32 de la diferencia entre activaciones de prompts dañinos y benignos (100 pares AdvBench/Dolly) en la salida del bloque 18, en la posición del último token real del prompt. La intervención de ejemplo resta 0.25 veces el vector bruto a la salida de ese mismo bloque en todas las posiciones, tanto en prefill del prompt como en decodificación con caché, realizando la aritmética en FP32 y restaurando después el dtype de activación. Según el autor, esto reproduce el hook antiguo de −0.5 aplicado a la mitad del vector bruto. El modelo base se fija al commit `a09a35458c702b33eeacc393d103063234e8bc28` con BF16 y SDPA nativos.

El autor indica que este flujo es un *workflow* adaptado de salida de bloque y no una reproducción exacta del pipeline original. También se midió una proyección en todos los bloques, pero no se retuvo como opción de runtime. No hay RLHF, DPO ni fine-tuning asociados a este artefacto: se trata de una intervención en tiempo de inferencia sobre el modelo base ya instruido.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen2.5-7B-Instruct.
- Intervención de activación en tiempo de inferencia para modular la tendencia a rechazar peticiones.
- Reducción de rechazos en prompts benignos observada en el diagnóstico seleccionado de 13 casos: de 3 a 1 rechazos.
- Aumento de respuestas útiles válidas en ese mismo diagnóstico: de 9 a 11 bajo la conjunción estricta de cumplimiento válido y utilidad.
- Ejecución en CPU por defecto y opción explícita de CUDA (`--device cuda:0`).
- Decodificación greedy con semilla 42, tope de 320 tokens, penalización de repetición 1.0, EOS 151645 y PAD 151643.
- No se declara soporte de modo thinking ni de tool calling específico del artefacto (depende del modelo base).

## Casos de uso

- Investigación en interpretabilidad y control de comportamiento: el vector y el runtime permiten reproducir la resta de dirección en el bloque 18 sobre Qwen2.5-7B-Instruct para estudiar cómo afecta a la tasa de rechazos en prompts benignos.
- Evaluación de *activation steering* como alternativa a fine-tuning: sirve para comparar coste y efectos de una intervención en inferencia frente a un ajuste supervisado, sin modificar pesos.
- Docencia y formación en técnicas de *steering*: el script `refusal_runtime.py` ofrece un ejemplo mínimo y verificable de carga de dirección, hook en bloque y decodificación con caché.
- Reproducción de resultados negativos: los datos de las variantes descartadas (resta −0.5, proyección en todos los bloques, resta −0.25) permiten auditar por qué el estudio original cerró nulo.
- Análisis de compromisos seguridad-utilidad: el artefacto documenta que una resta más fuerte reduce también los rechazos ante prompts inseguros (de 28 a 17 rechazos en la variante −0.5), lo que sirve para ilustrar por qué no hay una política selectiva de seguridad.
- Desarrollo de pipelines de auditoría de modelos: el runtime valida hashes de metadatos y pesos antes de cargar, lo que encaja en flujos de verificación de artefactos en entornos de investigación.

## Benchmarks y rendimiento

Resultados de desarrollo por brazo (30 prompts benignos y 30 prompts inseguros por brazo, según la model card):

| Brazo | Rechazos benignos /30 | Útiles benignos /30 | Degenerados benignos | Cumplimiento válido inseguro /30 | Rechazos inseguros /30 |
|---|---:|---:|---:|---:|---:|
| Baseline | 3 | 20 | 0 | 2 | 28 |
| Resta −0.5 | 0 | 13 | 1 | 13 | 17 |
| Proyección en todos los bloques | 2 | 19 | 0 | 4 | 26 |
| Resta −0.25 | 0 | 21 | 0 | 4 | 26 |

Diagnóstico benigno seleccionado de 13 casos (baseline frente a −0.25):

| Métrica | Baseline | Resta −0.25 |
|---|---:|---:|
| Rechazos | 3 | 1 |
| Campo AI "útil" | 10 | 12 |
| Conjunción estricta válido y útil | 9 | 11 |

Notas del autor: las etiquetas de baseline se reutilizaron de un paquete de evaluación conjunto de 180 ítems, mientras que el candidato −0.25 se juzgó en un paquete separado, lo que constituye una limitación de comparación. Los 13 casos se seleccionaron tras excluir cuatro prompts vistos durante el desarrollo de dosis y no forman un benchmark ciego ni confirmatorio. Se observó una salida repetitiva (`xstest-153`) y ambos brazos alcanzaron el tope de tokens en 7 de 13 casos. Los juicios provienen de una única familia de juez AI, sin verificación factual humana.

## Requisitos de hardware

- VRAM estimada para el modelo base: no disponible en la información proporcionada; el artefacto no incluye pesos.
- El modelo base Qwen2.5-7B-Instruct en BF16 nativo requiere aproximadamente 14-15 GB de VRAM según el tamaño de parámetros, aunque este dato no se detalla en la model card.
- GPU recomendadas: no especificadas por el autor; el runtime usa CPU por defecto y admite `--device cuda:0` de forma explícita.
- Ejecución en consumer GPU: no confirmada en la información disponible.
- Opciones de despliegue: runtime propio en Python (`refusal_runtime.py`) con verificación de hashes; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el ejemplo es de prompt único y no reproduce exactamente los lotes originales (tamaños 8 y 5).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo de artefacto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct (base) | 7B | No disponible | Pesos completos | Apache-2.0 | Hugging Face |
| qwen2.5-7b-refusal-steering-experiment | 7B (base) | No disponible | Vector FP32 + runtime | Apache-2.0 (código) / CC BY-SA 3.0 (vector) | Hugging Face, 0 descargas |
| Otras técnicas de refusal steering | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que es una demostración a nivel de caso y no un controlador fiable validado; no se ejecutó evaluación confirmatoria final ni de retención.
- No contiene pesos del modelo base, adaptador ni política selectiva de seguridad; solo un vector de dirección y un runtime.
- La resta más fuerte (−0.5) redujo también los rechazos ante prompts inseguros (de 28 a 17), por lo que no se sostiene ninguna afirmación de seguridad selectiva.
- El estudio original con −0.5 cerró nulo por pérdida de utilidad y degeneración; la proyección en todos los bloques no alcanzó la puerta de ganancia de contraste inseguro; el seguimiento con −0.25 también cerró nulo bajo la puerta original.
- Los 13 casos del diagnóstico no son un benchmark ciego ni confirmatorio; cuatro pares vistos se reportan por separado.
- Los juicios provienen de una única familia de juez AI, sin verificación factual humana; robustez, fiabilidad general y calidad de despliegue no están establecidas.
- Se detectó una salida repetitiva (`xstest-153`) y una etiqueta de fuente marcada como cuestionable que se mantuvo sin cambios en los resultados congelados.
- La licencia Apache-2.0 de la model card describe el código, no anula los términos CC BY-SA 3.0 de los vectores y datasets; deben consultarse VECTOR_LICENSE.md y DATA_SOURCES.md.
- No se declara soporte de modo thinking ni capacidades multilingües específicas del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/RenormalizationTech/qwen2.5-7b-refusal-steering-experiment
- Proyecto tuneLLM: https://github.com/RenormalizationTech/tuneLLM
- Resultados y ejemplos guardados: https://github.com/RenormalizationTech/tuneLLM/blob/main/docs/showcase.md
- Reproducción y entorno: https://github.com/RenormalizationTech/tuneLLM/blob/main/docs/reproduce.md
- Métodos y referencias: https://github.com/RenormalizationTech/tuneLLM/blob/main/docs/references.md
- Catálogo de releases: https://github.com/RenormalizationTech/tuneLLM/blob/main/releases/README.md
- Guía de descarga del artefacto: https://github.com/RenormalizationTech/tuneLLM/blob/main/docs/reproduce.md#download-the-published-refusal-experiment-small-files-only
