# wspbase/qwen3.5-0.8b-sgne-cc

## Resumen

Qwen3.5-0.8B-SGNE-CC es un parche de pesos (weight patch) de tipo edición de modelo que se aplica sobre el modelo base Qwen/Qwen3.5-0.8B de Alibaba Cloud. Lo desarrolla Igor M. Zhuk bajo el paraguas del proyecto WSPBase y la técnica SGNE-CC v1 (Spherical Gated Norm-preserving Edit, Column-Constrained), un método de edición de pesos sin gradientes (zero-gradient) que modifica directamente columnas de salida de determinadas capas rotándolas sobre sus esferas euclídeas. El repositorio alojado en wspbase es un espejo disperso y sin pérdida (lossless) del parche original publicado en Nondual-Observer.

El interés del artefacto está en que demuestra que una edición quirúrgica de apenas el 0,270% de los pesos de texto del modelo base (1.993.382 pesos BF16 efectivos) puede alterar de forma drástica el rendimiento en tareas de razonamiento matemático y lógico. Según la model card, en MATH-500 (rebanada de 100 problemas, greedy) el modelo base acierta el 3,0% frente al 44,0% del modelo parcheado, y en BBH-160 de lógica simbólica pasa del 1,9% al 41,3%. El parche se distribuye como fichero `patch.safetensors` de 8,16 MB que debe aplicarse con la herramienta `wspflow`.

Es relevante ahora porque propone una alternativa a los pipelines clásicos de fine-tuning y RLHF: en lugar de reentrenar, se editan pesos concretos con una técnica determinista y verificable (se reporta coincidencia a 0 ULP en 2.032.639 de 2.032.640 pesos editados). La licencia, sin embargo, es estrictamente no comercial, lo que limita su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido del modelo base Qwen3.5-0.8B: 6 capas de atención y 9 capas GatedDeltaNet (atención lineal), con capas feed-forward; el parche actúa sobre `mlp.down_proj` y `linear_attn.out_proj` |
| Parametros totales | No disponible en la informacion proporcionada (el nombre del modelo base sugiere 0,8B, sin confirmacion explicita) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (límite indicado en la model card para los resultados) |
| Tipos de cuantizacion | No disponible; los pesos editados se expresan en BF16 y el parche en formato delta safetensors v2 |
| Idiomas soportados | No disponible |
| Licencia | DOT SGNE Non-Commercial Research License v1.0 (solo investigación no comercial y evaluación personal; sin licencia de patente para uso comercial); el modelo base Qwen3.5-0.8B es Apache 2.0 |
| Formato de pesos | `patch.safetensors` (formato `wspflow-delta-safetensors-v2`), 8.160.992 bytes; pesos del modelo base en safetensors |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado de cero, sino un parche de pesos sobre Qwen3.5-0.8B. La arquitectura subyacente es un transformer híbrido que combina 6 capas de atención clásica con 9 capas GatedDeltaNet (atención lineal con compuerta de decaimiento), más capas feed-forward. La edición SGNE-CC v1 afecta a 1.984 columnas de salida rotadas sobre sus esferas euclídeas: 802 columnas de `mlp.down_proj` repartidas en 15 capas feed-forward y 1.182 columnas de `linear_attn.out_proj` en 9 capas GatedDeltaNet, dejando intactas las 6 capas de atención. Además se modifica una fila de compuerta de decaimiento (`linear_attn.in_proj_a.weight`, fila 12 de la capa 16). En total se tocan 1.993.382 pesos BF16 efectivos, el 0,270% de los pesos de texto del modelo base.

La técnica es zero-gradient: no hay retropropagación ni dataset de entrenamiento en el sentido habitual, sino una edición determinista de pesos guiada por la formulación SGNE-CC (Spherical Gated Norm-preserving Edit, Column-Constrained). La model card reporta verificación contra el patcher de referencia `03_apply_dna_patch.py`: 2.032.639 de 2.032.640 pesos editados coinciden a 0 ULP, con una diferencia máxima absoluta de 1,16e-10 en un escalar casi nulo por redondeo de delta aditivo en FP32. La versión nativa v0.4.0 con reemplazo de bits crudos uint16 elimina esa discrepancia. No se documentan datos de entrenamiento, composición del dataset ni fases de RLHF o DPO, porque el proceso no los emplea.

## Capacidades

- Generación de texto y razonamiento matemático: la model card reporta mejoras sustanciales en MATH-500 respecto al modelo base.
- Razonamiento lógico simbólico: mejora marcada en BBH-160 (lógica simbólica).
- Generación de código: mejora en HumanEval-164 (del 15,9% al 28,0%).
- Contexto largo: los resultados se declaran bajo un límite de 32.768 tokens.
- Edición determinista y verificable: el parche se puede verificar y aplicar con `wspflow verify` y `wspflow apply`.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (visión, audio, modo thinking): no disponible en la información proporcionada.

## Casos de uso

- Investigación en edición de pesos: aplicar el parche sobre Qwen3.5-0.8B y reproducir los resultados de MATH-500 y BBH-160 para estudiar cómo una edición del 0,270% de los pesos altera el razonamiento. Es adecuado porque el artefacto incluye verificación determinista y hash del parche.
- Estudio de técnicas zero-gradient frente a fine-tuning: comparar el coste y el efecto de SGNE-CC con un ajuste fino supervisado o RLHF sobre el mismo modelo base, usando el parche como referencia reproducible.
- Evaluación de razonamiento matemático en entornos de investigación: desplegar el modelo parcheado para experimentos de resolución de problemas de MATH-500 con decodificación greedy (T = 0), que es la configuración reportada.
- Análisis de lógica simbólica: usar el modelo parcheado en pruebas de BBH-160 con temperatura 0,6 para estudiar la mejora del 1,9% al 41,3% y su estabilidad.
- Generación de código en investigación: evaluar HumanEval-164 con el modelo parcheado para analizar la mejora del 15,9% al 28,0% y su relación con la edición de columnas de `mlp.down_proj`.
- Reproducibilidad y auditoría de artefactos: verificar el SHA-256 del parche (`164461598c8c94ca06007ca179ec0ce95a3772cc69f1d52b928b3f9be286c529`) y del `model.safetensors` del modelo base (`04b1c301231dd422b8860db31311ab2721511346a32cb1e079c4c4e5f1fe4696`) como parte de un pipeline de integridad.
- Docencia y divulgación: ilustrar en un curso o artículo cómo se edita un transformer híbrido con atención lineal sin reentrenar, usando un parche pequeño y verificable.

## Benchmarks y rendimiento

| Benchmark | Modelo base | SGNE-CC | Notas |
|---|---|---|---|
| MATH-500 (100 problemas, greedy, T = 0, sin penalización) | 3,0% (3/100) | 44,0% (44/100) | p = 2,84e-11 |
| MATH-500 (500 problemas, PyTorch) | 37,6% (20,3k tokens) | 47,0% (235/500, 7,4k tokens) | — |
| BBH-160 lógica simbólica (T = 0,6) | 1,9% (3/160) | 41,3% (66/160, 2,4k tokens) | — |
| HumanEval-164 | 15,9% (26/164) | 28,0% (46/164, 1,1k tokens) | — |

Los datos proceden de la model card del autor y no se han verificado de forma independiente en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo base (denominación 0,8B) y los pesos BF16, la inferencia cabría en GPUs de consumo, pero no se aportan cifras concretas.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabida en GPU de consumo: probable por el tamaño del modelo base, aunque no se confirma en la información disponible.
- Opciones de despliegue: la model card indica `wspflow` (instalación con `pip install wspflow`, verificación con `wspflow verify` y aplicación con `wspflow apply`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reportan recuentos de tokens generados en las evaluaciones (20,3k vs 7,4k en MATH-500 completo, 2,4k en BBH-160 y 1,1k en HumanEval-164).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B (base) | No disponible (denominación 0,8B) | No disponible | 37,6% (500) / 3,0% (100 greedy) | 15,9% | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B-SGNE-CC | No disponible (denominación 0,8B) | 32.768 tokens | 47,0% (500) / 44,0% (100 greedy) | 28,0% | DOT SGNE Non-Commercial v1.0 | Hugging Face (espejo WSPBase) |
| Alternativas de edición de pesos comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos de la misma categoría (parches de edición de pesos) en la información proporcionada.

## Limitaciones y advertencias

- Licencia estrictamente no comercial: DOT SGNE Non-Commercial Research License v1.0, solo para investigación no comercial y evaluación personal; no se concede licencia de patente para uso comercial.
- El parche modifica solo el 0,270% de los pesos de texto; cualquier capacidad no evaluada en la model card (multilingüismo, tool calling, agentes, visión) no está documentada y puede comportarse como el modelo base o de forma impredecible.
- Riesgo de alucinación: no se documenta en la información proporcionada; al tratarse de un modelo de 0,8B de denominación, el riesgo estructural es alto, pero no hay datos concretos.
- Sesgos conocidos: no disponibles.
- Los resultados de benchmarks proceden del autor y no se han verificado de forma independiente; el salto en MATH-500 (100 problemas greedy) del 3,0% al 44,0% es muy grande y conviene reproducirlo antes de sacar conclusiones.
- La verificación reporta una discrepancia de 1 ULP en un escalar casi nulo con el patcher de referencia en FP32; la versión nativa v0.4.0 con reemplazo uint16 la elimina, pero conviene usar esa versión.
- El repositorio en wspbase tiene 0 descargas y 0 likes, tamaño de repo 0,0 GB y fue creado y actualizado el mismo día (2026-12-11), lo que sugiere un espejo recién publicado sin validación comunitaria.
- Dependencia de la herramienta `wspflow` y del formato `wspflow-delta-safetensors-v2`; no se documenta compatibilidad con otros runners de inferencia.
- Idiomas soportados no disponibles; no se puede garantizar un comportamiento multilingüe correcto.

## Enlaces

- Hugging Face (espejo WSPBase): https://huggingface.co/wspbase/qwen3.5-0.8b-sgne-cc
- Repositorio original: https://huggingface.co/Nondual-Observer/Qwen3.5-0.8B-SGNE-CC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- GitHub: https://github.com/Nondual-Observer/dna-weight-editing
- Zenodo (DOI): https://doi.org/10.5281/zenodo.24235218
- Preprint (v1 + v2): https://hexagonmath.org/abs/2611.00955v1
- PDF del preprint: https://hexagonmath.org/pdf/2611.00955v1
- ORCID del autor: https://orcid.org/0009-0003-1670-8388
