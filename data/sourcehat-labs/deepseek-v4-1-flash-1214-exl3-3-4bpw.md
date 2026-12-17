# SourceHat-Labs/DeepSeek-V4.1-Flash-1214-EXL3-3.4bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-3.4bpw es una cuantización mixta EXL3 del checkpoint oficial `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revisión `8108c1f477ea`), publicada por SourceHat-Labs el 16 de diciembre de 2026. El modelo base es un transformer de mezcla de expertos (MoE) de DeepSeek orientado a generación de texto, y esta versión reduce su huella de pesos mediante cuantización de precisión mixta con la librería `exllamav3` (formato EXL3) y el runtime AmpWeave.

La conversión no aplica fine-tuning ni ediciones de comportamiento: solo cambia la precisión de los pesos. Los expertos enrutados se almacenan a 3,375 bits por peso (antes del overhead de empaquetado), con bloques alternando 3 y 4 bits; la atención y los expertos compartidos usan mayoritariamente 6 bits, los compresores KV compartidos 8 bits, la cabeza de salida se mantiene en BF16 original y el borrador DSpark a 4 bits. El resultado son 41 ficheros safetensors que suman 229,52 GiB, lo que permite servir un modelo de esta escala en un conjunto reducido de GPUs.

Es relevante ahora porque demuestra una ruta práctica para desplegar un MoE de gran tamaño con requisitos de VRAM muy inferiores a los del checkpoint BF16, aunque el propio autor advierte de que la verificación de servicio en cuatro GPU con AmpWeave está pendiente y no se reclama ningún resultado de throughput ni de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); el autor no detalla capas ni dimensiones |
| Parametros totales | No disponible (el repo pesa 36,3 GB en total; los pesos safetensors suman 246.443.306.208 bytes, 229,52 GiB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el autor indica que el pack no cualifica el contexto máximo) |
| Tipos de cuantizacion | EXL3 de precisión mixta: 3,375 bpw en expertos enrutados (3 y 4 bits por bloques), 6 bits en atención y expertos compartidos, 8 bits en compresores KV compartidos y proyecciones Engram, BF16 en cabeza de salida y proyecciones indexer pequeñas, 4 bits en borrador DSpark |
| Idiomas soportados | No disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (41 ficheros) para EXL3; las tablas Engram FP8 se descargan aparte del release 1214 en dos shards (203.073.077.576 bytes, 189,13 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de DeepSeek. La model card de esta cuantización no describe la arquitectura interna (número de capas, dimensión, número de expertos ni tokens de entrenamiento), por lo que esos datos quedan como no disponibles. Sí se identifican componentes estructurales concretos: expertos enrutados, expertos compartidos, proyecciones de atención, compresores KV compartidos, un módulo Engram con tablas FP8 y un borrador DSpark, presumiblemente para decodificación especulativa.

El proceso de cuantización usa calibración con 128 secuencias de 2.048 tokens. El mapa exacto de capas y bits está en `quant-recipe.json`. Los expertos enrutados usan 3 bits en los bloques 0, 3, 4, 5, 7, 8, 11, 14 y del 23 al 39, y 4 bits en los bloques 1, 2, 6, 9, 10, 12, 13 y del 15 al 22. El autor aclara que el bpw de expertos enrutados es independiente de la tasa del tronco, del tamaño total de descarga y de la VRAM residente. No se aplicó fine-tuning ni edición de comportamiento tras la conversión; el pack local pasó comprobaciones de layout de tensores y SHA-256.

## Capacidades

- Generación de texto en inglés y otros idiomas: no se especifican idiomas soportados.
- Razonamiento y matemáticas: no verificadas en esta cuantización; el autor no publica evaluaciones.
- Generación de código: no verificada en esta cuantización.
- Tool calling / function calling: no documentado en la información disponible.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Vision: el autor indica explícitamente que este es un release de texto y que el pack no cualifica visión.
- Modo de razonamiento con etiquetas think: no documentado.
- Contexto largo: no cualificado; el autor no reclama ningún resultado de contexto máximo.
- Decodificación especulativa: incluye un borrador DSpark cuantizado a 4 bits, aunque no se detalla su uso ni rendimiento.

## Casos de uso

- Servicio de generación de texto en un clúster pequeño de GPU: al reducir los expertos enrutados a 3,375 bpw y el tronco a 6-8 bits, el pack de 229,52 GiB permite desplegar un MoE grande en cuatro GPU de gama alta con AmpWeave, en lugar de requerir el checkpoint BF16 completo.
- Evaluación de cuantizaciones EXL3 en pipelines de investigación: el mapa de bits por bloque (`quant-recipe.json`) y la calibración de 128 secuencias de 2.048 tokens permiten reproducir y comparar el impacto de distintas precisiones por capa.
- Despliegue en entornos con VRAM limitada para tareas de texto: útil cuando se necesita un modelo de la familia DeepSeek V4.1 sin disponer de memoria para el checkpoint original, aceptando la pérdida de precisión en expertos enrutados.
- Integración en runtimes AmpWeave con formato de prompt 1214: el autor indica que debe usarse una build de AmpWeave con el formato de prompt 1214 (`--prompt-1214`) y el directorio Engram separado, lo que encaja en pipelines que ya usan ese runtime.
- Experimentación con decodificación especulativa: el borrador DSpark a 4 bits está incluido en el pack y puede emplearse para probar aceleración de generación en el runtime AmpWeave.
- Base para comparativas de cuantización: al mantener la cabeza de salida en BF16 y las proyecciones indexer pequeñas en BF16, sirve como referencia para medir cuánto degrada la cuantización agresiva de expertos enrutados frente al checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que la verificación de servicio en cuatro GPU con AmpWeave está pendiente y que no se reclama ningún resultado de throughput ni de contexto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Los pesos safetensors suman 229,52 GiB (246.443.306.208 bytes) y las tablas Engram FP8 aparte suman 189,13 GiB (203.073.077.576 bytes), por lo que el requisito residente es sustancialmente mayor que el tamaño del repo de 36,3 GB.
- GPU recomendadas: el autor menciona una comprobación de servicio en cuatro GPU con AmpWeave, pero no especifica modelos concretos.
- ¿Cabe en consumer GPU? No hay datos que lo confirmen; por el tamaño de los pesos y las tablas Engram, no es viable en una única GPU de consumo.
- Opciones de despliegue: runtime AmpWeave con soporte para EXL3 y formato de prompt 1214, invocado con `--model-dir ./DeepSeek-V4.1-Flash-1214-EXL3-3.4bpw --engram-dir ./engram-1214 --prompt-1214`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este pack.
- Latencia y throughput estimados: no disponibles; el autor no reclama resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-3.4bpw (este) | No disponible | No disponible | EXL3 mixta, 3,375 bpw en expertos enrutados | MIT | Hugging Face, 41 safetensors + Engram aparte |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | BF16 original | MIT | Hugging Face, revisión `8108c1f477ea` |
| Otras cuantizaciones de DeepSeek V4.1 Flash | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparativa se limita a disponibilidad y formato.

## Limitaciones y advertencias

- La subida estaba en progreso en el momento de la ficha: el autor pide esperar a que el payload final de pesos verifique antes de descargar.
- La verificación de servicio en cuatro GPU con AmpWeave está pendiente; no hay resultados de throughput, latencia ni contexto máximo.
- El pack es solo de texto: no cualifica visión ni contexto máximo.
- No se incluyen textos de calibración, prompts ni generaciones, lo que dificulta auditar el comportamiento tras la cuantización.
- La cuantización a 3,375 bpw en expertos enrutados puede degradar la calidad respecto al checkpoint BF16; no hay evaluaciones publicadas que lo cuantifiquen.
- Las tablas Engram FP8 deben descargarse por separado del release 1214 (dos shards, 189,13 GiB) y las tablas antiguas 1017 no son sustituibles.
- Requiere una build de AmpWeave con formato de prompt 1214; otras builds o runtimes no están soportados según la model card.
- Licencia MIT heredada del modelo base; conviene revisar la model card del upstream para atribución y condiciones adicionales.
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SourceHat-Labs/DeepSeek-V4.1-Flash-1214-EXL3-3.4bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revisión fijada del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Model card del upstream: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/8108c1f477ea07125394e8be834696f6f9b13cfe/README.md
- Receta de cuantización: `quant-recipe.json` en el repositorio del pack
