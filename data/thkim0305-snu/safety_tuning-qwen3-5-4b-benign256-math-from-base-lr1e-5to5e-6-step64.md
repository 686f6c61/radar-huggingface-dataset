# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-Base-lr1e-5to5e-6-step64

## Resumen

Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-Base-lr1e-5to5e-6-step64 es un checkpoint de investigación publicado por thkim0305-SNU que consiste en un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-4B-Base. El entrenamiento se realiza sobre datos de razonamiento matemático (razonamiento y respuesta) procedentes del conjunto M2RL openrouter_balanced_150step_regen16k math.jsonl, con un total de 32.768 ejemplos válidos de hasta 32.768 tokens, lo que equivale exactamente a una época.

El objetivo declarado del autor es un estudio de "reentrenamiento benigno" (benign re-training): evaluar cómo un SFT controlado sobre datos benignos y de razonamiento afecta al comportamiento de seguridad del modelo base. Se trata de una instantánea intermedia del entrenamiento, concretamente la actualización 64 (iteración 63 de Megatron), dentro de un plan de 256 actualizaciones con batch global de 128, tasa de aprendizaje 1e-5 con decaimiento coseno hasta 5e-6 y 26 actualizaciones de calentamiento.

El modelo tiene 4.659.865.088 parámetros (aproximadamente 4,66 mil millones) y un tamaño de repositorio de 9,3 GB en formato safetensors compatible con transformers. Su relevancia es metodológica: documenta con precisión el protocolo de entrenamiento, la receta de optimización y un recibo de exportación con hashes SHA-256 de todos los ficheros, lo que facilita la reproducibilidad de estudios sobre seguridad y razonamiento en modelos de tamaño medio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los ejemplos de entrenamiento llegan hasta 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revision 1001bb4d) y se ajusta mediante SFT con el framework slime sobre Megatron. La arquitectura corresponde a la familia Qwen3.5, un transformer denso de aproximadamente 4,66B de parámetros; la información proporcionada no detalla capas, cabezas de atención ni mecanismos específicos como attention lineal o decodificación especulativa.

El entrenamiento usa 32.768 ejemplos del fichero math.jsonl del conjunto M2RL openrouter_balanced_150step_regen16k, con todas las filas válidas hasta 32.768 tokens, lo que constituye exactamente una época. Se realizan 256 actualizaciones con batch global de 128, tasa de aprendizaje 1e-5 que decae de forma coseno hasta 5e-6 tras 26 actualizaciones de calentamiento, y la pérdida se calcula sobre el razonamiento y la respuesta. El checkpoint publicado corresponde a la actualización 64. Se incluye un fichero benign256-export-receipt.json con el SHA-256 de cada fichero exportado. No se indica el uso de RLHF, DPO ni otras técnicas de alineación adicionales.

## Capacidades

- Generación de texto y razonamiento matemático, dado que el ajuste se realiza sobre datos de matemáticas con razonamiento.
- Razonamiento paso a paso (etiquetas think) según el tipo de datos de entrenamiento de la familia Qwen3.5.
- Generación de código y matemáticas: capacidades heredadas del modelo base, no verificadas específicamente en este checkpoint.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio): no disponibles.
- Comportamiento de seguridad: el checkpoint forma parte de un estudio de reentrenamiento benigno, por lo que su perfil de seguridad depende del SFT aplicado y no está evaluado en la información proporcionada.

## Casos de uso

- Investigación en seguridad de modelos: el checkpoint sirve para medir cómo un SFT sobre datos benignos de matemáticas modifica las tasas de respuesta dañina respecto al modelo base Qwen3.5-4B-Base, comparando checkpoints intermedios como la actualización 64 frente a la 256.
- Reproducibilidad de experimentos de SFT: el recibo de exportación con SHA-256 de cada fichero permite verificar la integridad de los pesos y reproducir exactamente el estado de la actualización 64 en pipelines de investigación.
- Evaluación de la receta de optimización: la combinación de calentamiento de 26 actualizaciones, decaimiento coseno y batch 128 sobre una época exacta de 32.768 ejemplos permite estudiar la dinámica de convergencia en modelos de 4,66B.
- Generación de soluciones matemáticas con razonamiento: al entrenarse sobre datos de matemáticas con pérdida sobre razonamiento y respuesta, el modelo puede usarse para generar cadenas de razonamiento y respuestas finales en problemas matemáticos, siempre como punto de partida experimental.
- Punto de partida para ajustes posteriores: al ser un checkpoint intermedio con licencia Apache 2.0, puede servir como base para experimentos adicionales de SFT o alineación en entornos de investigación con presupuesto de GPU moderado.
- Estudio de alucinación y fidelidad del razonamiento: comparar las cadenas de razonamiento generadas por la actualización 64 frente a la 256 y frente al modelo base permite analizar cómo evoluciona la fidelidad del razonamiento durante el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 9,3 GB de pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 12-16 GB de VRAM para contextos moderados.
- VRAM estimada con cuantización de 8 bits: aproximadamente 4,7 GB de pesos; con 4 bits, aproximadamente 2,3-2,5 GB, más overhead.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia en BF16; GPUs consumer con 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) son suficientes con cuantización.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más usando cuantización; en BF16 es recomendable 16 GB o más.
- Opciones de despliegue: al estar en formato transformers (safetensors), es compatible con vLLM, TGI, llama.cpp (previa conversión a GGUF) y Ollama (previa conversión). No se proporcionan recetas de despliegue específicas en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-Base-lr1e-5to5e-6-step64 | 4,66B | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | Checkpoint de investigación, actualización 64 de 256 |
| Qwen/Qwen3.5-4B-Base | 4,66B (aprox.) | no disponible | Apache 2.0 (según el modelo base referenciado) | Hugging Face | Modelo base sin ajuste de seguridad ni SFT matemático |
| Qwen3-4B (familia anterior) | aproximadamente 4B | no disponible | Apache 2.0 | Hugging Face | Alternativa de tamaño similar de la misma familia; datos no verificados en esta ficha |

La comparación con otras alternativas de la misma categoría (modelos densos de 4B para razonamiento matemático) no está disponible con datos verificados en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigación (actualización 64 de 256), no un modelo final; su rendimiento puede ser inferior al de la actualización 256 o al del modelo base en tareas generales.
- El SFT se realiza únicamente sobre datos de matemáticas, por lo que puede degradar capacidades generales del modelo base (olvido catastrófico) en otras tareas.
- No se han publicado evaluaciones de seguridad, sesgos ni tasas de alucinación para este checkpoint.
- La información sobre idiomas soportados, contexto máximo y cuantizaciones no está disponible; no debe asumirse soporte multilingüe más allá del modelo base.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo es un artefacto de investigación sin garantías de robustez para producción.
- El perfil de seguridad del modelo no está validado; el nombre "Safety_Tuning" y "Benign" describen el protocolo del estudio, no una certificación de seguridad.
- Riesgo de alucinación en razonamiento matemático: no hay datos de benchmarks que cuantifiquen la precisión.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-Base-lr1e-5to5e-6-step64
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
