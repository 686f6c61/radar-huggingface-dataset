# stormenergy/nemochonk-nano-95b-a7b-uncensored-malleus

## Resumen

NemoChonk-Nano-95B-A7B Uncensored (Malleus) es una conversión al formato `.malleus` del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, realizada por el usuario stormenergy para el motor de inferencia Malleus. Se trata de un modelo de mezcla de expertos (MoE) de 95.000 millones de parámetros totales con aproximadamente 7.000 millones activos por token, derivado de un modelo base de Mistral AI y sometido a un proceso de abliteración para eliminar los mecanismos de rechazo.

El modelo tiene capacidades multimodales (entrada de texto e imagen, pipeline `image-text-to-text`), incluye el cabezal MTP (multi-token prediction) y siempre razona, con niveles de esfuerzo configurables (`low`, `high`, `max`). El formato de pesos está optimizado para Malleus v0.3.3 o superior: los expertos enrutados mantienen su MXFP4 original y el resto de pesos están cuantizados a 4 bits con una copia de 8 bits para el procesamiento de prompts.

Su relevancia radica en que ofrece un modelo MoE de gran tamaño en un único archivo de 59,9 GB, con cuantización agresiva para reducir requisitos de memoria, y sin filtros de contenido. La licencia es la Mistral 5 Ecosystem Open-Weight License, que impone condiciones específicas de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer multimodal con cabezal MTP |
| Parametros totales | 95B (según nombre del modelo) |
| Parametros activos | 7B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), 4 bits con copia de 8 bits para procesamiento de prompts |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | `.malleus` (formato propietario del motor Malleus) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos por token, lo que permite un rendimiento cercano a modelos densos de mayor tamaño con un coste computacional por token mucho menor. Incluye un cabezal MTP (multi-token prediction), que acelera la generación al predecir varios tokens por paso. El pipeline declarado es `image-text-to-text`, lo que confirma capacidad de entrada multimodal (texto e imagen).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base es OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, que a su vez deriva de un modelo de Mistral AI; el proceso de abliteración fue realizado por OpenUncensored y la conversión al formato Malleus por stormenergy. La model card indica que la abliteración y la conversión no modifican la licencia original.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento siempre activo y niveles de esfuerzo `low`, `high` y `max`.
- Procesamiento de imágenes junto con texto (pipeline `image-text-to-text`).
- Generación sin rechazo (modelo abliterado y "uncensored"): no aplica filtros de contenido.
- Predicción multi-token (cabezal MTP) para acelerar la decodificación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre seguridad y alineación: al ser un modelo abliterado, permite estudiar el comportamiento de modelos sin mecanismos de rechazo, comparando respuestas frente a la versión base alineada. Es adecuado para analizar qué tipos de contenido emergen al eliminar los filtros.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o narrativa con temáticas que otros modelos rechazarían, aprovechando la ausencia de filtros y el modo de razonamiento configurable.
- Procesamiento de documentos con imágenes: gracias al pipeline `image-text-to-text`, puede extraer y razonar sobre información de capturas, diagramas o documentos escaneados combinados con texto.
- Evaluación de motores de inferencia: el formato `.malleus` está pensado para el motor Malleus, por lo que sirve para probar y comparar el rendimiento de este motor con un MoE de 95B en cuantización MXFP4/4 bits.
- Despliegue en entornos con memoria limitada: el archivo único de 59,9 GB con cuantización a 4 bits reduce los requisitos de VRAM frente a los pesos en precisión completa, facilitando la inferencia de un MoE de 95B en hardware de gama alta pero no de datacenter masivo.
- Experimentación con razonamiento configurable: los niveles `low`, `high` y `max` de `reasoning_effort` permiten ajustar el coste computacional y la profundidad de razonamiento según la tarea, útil para benchmarking de latencia frente a calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 59,9 GB en cuantización 4 bits/MXFP4; se necesita al menos esa cantidad de memoria más el espacio para el contexto KV y buffers de inferencia, por lo que se estima un mínimo práctico en torno a 64-80 GB de VRAM.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño de memoria, encajan GPUs de datacenter como A100 80GB o H100 80GB, o configuraciones multi-GPU.
- GPU de consumo: no cabe en GPUs de consumo típicas (RTX 4090 con 24 GB) en una sola tarjeta; requeriría offloading a RAM o múltiples GPUs.
- Opciones de despliegue: motor Malleus v0.3.3 o superior (`malleus serve`); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B Uncensored (Malleus) | 95B totales / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight License | Formato `.malleus`, repo de 59,9 GB |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos | no disponible | no disponible | Modelo base en Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está abliterado y es "uncensored": no rechaza peticiones, por lo que el usuario es responsable del contenido generado y de su uso.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; al ser un modelo sin filtros y con razonamiento forzado, puede generar afirmaciones plausibles pero incorrectas sin advertencia.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License impone condiciones de uso comercial y de redistribución que deben revisarse en el archivo LICENSE.md antes de cualquier despliegue en producción.
- Dependencia de motor: el formato `.malleus` solo es compatible con el motor Malleus v0.3.3 o superior, lo que limita la portabilidad frente a formatos estándar como safetensors o GGUF.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que indica un modelo recién publicado y sin validación comunitaria.
- La conversión y la abliteración son obra de terceros (stormenergy y OpenUncensored) y no cuentan con el respaldo oficial de Mistral AI.

## Enlaces

- Hugging Face: https://huggingface.co/stormenergy/nemochonk-nano-95b-a7b-uncensored-malleus
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Motor Malleus: https://github.com/duckpage/malleus
- Licencia (LICENSE.md): https://huggingface.co/stormenergy/nemochonk-nano-95b-a7b-uncensored-malleus/blob/main/LICENSE.md
