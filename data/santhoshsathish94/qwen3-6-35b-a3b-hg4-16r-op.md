# Santhoshsathish94/Qwen3.6-35B-A3B-HG4-16R-OP

## Resumen

Qwen3.6-35B-A3B-HG4-16R-OP es una conversión cuantizada del modelo Qwen/Qwen3.6-35B-A3B, publicada por el usuario Santhoshsathish94. Se trata de una compresión de los pesos originales en BF16 (70,0 GiB) a un formato denominado Clover HG4-16R-OP con un tamaño resultante de 17,41 GiB, lo que permite que el modelo quepa en una única GPU de 24 GB de VRAM. La conversión emplea una técnica de cuantización propia (Shrinkage-LDLQ) y preserva la estructura completa de 40 capas con 256 expertos enrutados por capa.

El modelo base, Qwen3.6-35B-A3B, es un modelo de arquitectura Mixture-of-Experts (MoE) de la familia Qwen3.6, con 35B parámetros totales y 3B parámetros activos por token (según la nomenclatura A3B). La conversión mantiene la fidelidad del enrutamiento de expertos: la model card reporta un coseno de router precalculado de 0,9999997 y un Jaccard Top-8 de expertos de 1,0, lo que indica que la selección de expertos se preserva prácticamente intacta respecto al modelo original.

La relevancia de esta ficha radica en que ofrece una vía para ejecutar un modelo MoE de 35B parámetros en hardware de consumo (una sola GPU de 24 GB), algo imposible con los pesos BF16 originales. No obstante, se trata de una publicación con 0 descargas y 0 likes, sin benchmarks publicados ni documentación adicional sobre el proceso de cuantización, por lo que su adopción en producción requiere validación empírica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; 40 capas, 256 expertos enrutados por capa (Top-8) |
| Parametros totales | 35B (modelo base Qwen3.6-35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Clover HG4-16R-OP (Shrinkage-LDLQ); pesos de 4 bits con formato HG4 y 16 grupos de rango (16R) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 18,8 GB; presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con arquitectura Mixture-of-Experts: 40 capas, cada una con 256 expertos enrutados y un mecanismo de enrutamiento Top-8 (se activan 8 expertos por token). Con 35B parámetros totales y 3B activos, el coste computacional por token es comparable al de un modelo denso de 3B, mientras que la capacidad representacional se aproxima a la de un modelo de 35B. La model card de esta conversión no aporta detalles sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO), por lo que esa información debe consultarse en la model card original de Qwen.

La innovación técnica de esta publicación es la conversión Clover HG4-16R-OP con Shrinkage-LDLQ, que comprime los pesos BF16 de 70,0 GiB a 17,41 GiB (una reducción de aproximadamente 4x). La model card reporta métricas de fidelidad del enrutamiento: coseno de router de 0,9999997 y Jaccard Top-8 de expertos de 1,0, lo que sugiere que la selección de expertos se mantiene casi idéntica al modelo original. No se especifica si la conversión incluye calibración con datos, ni el algoritmo exacto de Shrinkage-LDLQ, ni si se aplicó a todas las capas o solo a los expertos. La publicación se complementa con un adaptador LoRA denominado Clover-Harness-LoRA, aunque no se detalla su función.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen3.6-35B-A3B, aunque no se documentan capacidades específicas en esta conversión.
- Código y matemáticas: presumiblemente soportadas por el modelo base, sin datos de validación en esta ficha.
- Tool calling / function calling: no documentado en la model card de esta conversión.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como no disponibles.
- Modo thinking: no documentado en esta conversión.
- Visión o audio: no documentado; el modelo base es de texto según la nomenclatura, pero no se confirma.
- Ejecución en GPU de 24 GB: capacidad destacable de esta conversión, que permite inferir un MoE de 35B en hardware de consumo.

## Casos de uso

- Despliegue en estación de trabajo con una sola GPU de 24 GB: la conversión de 17,41 GiB permite cargar el modelo completo en una RTX 4090 o similar, algo inviable con los 70,0 GiB en BF16. Adecuado para prototipado local de un MoE de 35B.
- Experimentación con cuantización de MoE: investigadores que estudien el impacto de la cuantización agresiva (4 bits) en el enrutamiento de expertos pueden usar esta conversión como caso de estudio, dado que la model card reporta métricas de fidelidad del router.
- Evaluación comparativa de fidelidad: el coseno de router de 0,9999997 y el Jaccard Top-8 de 1,0 permiten comparar el comportamiento del modelo cuantizado frente al BF16 en tareas de enrutamiento, útil para validar técnicas de compresión.
- Inferencia de bajo coste en entornos con VRAM limitada: para aplicaciones que requieran un modelo de gran capacidad pero con presupuesto de memoria restringido, esta conversión ofrece una alternativa a modelos densos más pequeños.
- Investigación sobre adaptadores LoRA: la publicación incluye un LoRA complementario (Clover-Harness-LoRA), lo que permite estudiar la interacción entre cuantización y ajuste fino.
- Pruebas de compatibilidad de tooling: validar si el formato HG4-16R-OP es compatible con frameworks de inferencia habituales (llama.cpp, vLLM, etc.) antes de adoptarlo en pipelines propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 17,41 GiB de pesos, más overhead de activaciones y caché KV; la model card indica que cabe en una GPU de 24 GB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A10G (24 GB), L4 (24 GB); para mayor margen, A100 40 GB o H100.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (RTX 4090, RTX 3090). No cabe en GPUs de 16 GB o menos sin offloading.
- Opciones de despliegue: no documentadas para este formato HG4-16R-OP; se desconoce si es compatible con vLLM, llama.cpp, Ollama o TGI. Requiere verificación previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-35B-A3B-HG4-16R-OP (esta ficha) | 35B / 3B | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.6-35B-A3B (base BF16) | 35B / 3B | no disponible | Apache 2.0 | Hugging Face (oficial) |
| Alternativas cuantizadas del mismo base | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre esta conversión y el modelo base ni con otras cuantizaciones, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia empírica del impacto de la cuantización HG4-16R-OP en tareas downstream (MMLU, HumanEval, GSM8K, etc.); las métricas de fidelidad del router no garantizan calidad de generación.
- Publicación de autor individual con 0 descargas y 0 likes: no hay validación comunitaria ni revisión por pares; el riesgo de artefactos o errores en la conversión no puede descartarse.
- Formato propietario: el formato HG4-16R-OP y la técnica Shrinkage-LDLQ no están documentados en detalle; la compatibilidad con frameworks estándar es incierta.
- Idiomas y contexto no documentados: se desconoce si la cuantización afecta al soporte multilingüe o a la ventana de contexto del modelo base.
- Riesgo de alucinación: inherente al modelo base y potencialmente amplificado por la cuantización agresiva a 4 bits; no hay evaluación específica.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar que la conversión cumple con los términos del modelo base Qwen3.6-35B-A3B y que no se han introducido restricciones adicionales.
- Dependencia de un LoRA complementario: la model card menciona un adaptador Clover-Harness-LoRA sin detallar su función ni su necesidad para el uso previsto.
- Fecha de creación futura (2026-11-25): la marca temporal del repositorio es posterior a la fecha actual, lo que puede indicar un error de metadatos o una publicación programada; conviene verificar la integridad del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Santhoshsathish94/Qwen3.6-35B-A3B-HG4-16R-OP
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- LoRA complementario: https://huggingface.co/Santhoshsathish94/Qwen3.6-35B-A3B-Clover-Harness-LoRA
