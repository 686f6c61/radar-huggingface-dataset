# SolsticeAI/Qwen4-35B-A3B-EXL3

## Resumen

SolsticeAI/Qwen4-35B-A3B-EXL3 es una cuantización EXL3 del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario SolsticeAI. Se trata de un artefacto derivado, no de un modelo entrenado desde cero: el repositorio contiene pesos cuantizados en formato EXL3 generados con exllamav3 v1.7.0, pensados para su uso con el motor de inferencia ExLlamaV3. El pipeline declarado es image-text-to-text, lo que indica que el modelo base es multimodal, aunque la model card no aporta detalles sobre arquitectura, número de parámetros ni contexto.

El repositorio se encuentra en estado de trabajo en curso (etiqueta wip): en el momento de la publicación solo la carpeta de 4.0 bits por peso (4.0bpw) figura como añadida, mientras que el resto de bitrates planificados (2.5, 3.0, 3.5, 5.0 y 6.0 bpw) están en cola o en construcción. El tamaño total del repositorio es de 41.4 GB. La licencia declarada es Apache 2.0, heredada del modelo base.

La relevancia de esta ficha es limitada y fundamentalmente práctica: sirve para quien necesite desplegar el modelo Qwen4-35B-A3B en hardware con memoria restringida mediante cuantización EXL3. No obstante, la ausencia de documentación técnica en la model card y el estado incompleto de las builds obligan a tratar cualquier dato de rendimiento como no verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; detalles no publicados en la model card) |
| Parametros totales | no disponible (el nombre sugiere 35B totales, sin confirmacion oficial) |
| Parametros activos | no disponible (el sufijo A3B sugiere arquitectura MoE con ~3B activos, sin confirmacion oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2.5, 3.0, 3.5, 4.0, 5.0 y 6.0 bpw (solo 4.0bpw publicado; el resto en construccion o en cola) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (exllamav3) |

## Arquitectura y entrenamiento

No hay información en la model card sobre la arquitectura del modelo base Qwen/Qwen4-35B-A3B: no se detallan el tipo de transformer, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO. El pipeline image-text-to-text sugiere un modelo multimodal con entrada de imagen y texto, pero no se especifica el codificador visual ni el mecanismo de fusión.

Lo único documentado es el proceso de cuantización: los pesos se convierten con exllamav3 v1.7.0 usando la opción `-hq`, se someten a una comprobación de completitud y a una prueba de perplejidad antes de la subida. Los scripts de reproducción están en la carpeta `reproduce/` del repositorio y el progreso en vivo en `reproduce/live/PROGRESS.md`. La build de 4.0bpw se generó el 2026-12-05, pero su comprobación de completitud y la repetición de la prueba de perplejidad estaban pendientes en el momento de la publicación.

## Capacidades

- Generación de texto y, presumiblemente, comprensión de imágenes al tratarse de un modelo image-text-to-text, aunque la model card no detalla las capacidades concretas.
- Razonamiento, código y matemáticas: no confirmado en la documentación disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no figuran en los metadatos).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Despliegue en hardware con memoria limitada: la cuantización EXL3 a 4.0bpw permite cargar un modelo de gran tamaño en GPUs con menos VRAM que la versión en precisión completa, usando ExLlamaV3 como motor de inferencia.
- Inferencia de baja latencia en una sola GPU: ExLlamaV3 está optimizado para decodificación rápida en GPUs consumer de gama alta, lo que encaja con escenarios de generación interactiva.
- Evaluación comparativa de bitrates: las distintas carpetas planificadas (2.5 a 6.0 bpw) permiten medir el compromiso entre calidad y memoria para un mismo modelo base.
- Prototipado de aplicaciones multimodales: el pipeline image-text-to-text sugiere uso en tareas que combinan imagen y texto, aunque la falta de documentación obliga a validar el comportamiento empíricamente.
- Reproducción de builds: los scripts en `reproduce/` permiten regenerar las cuantizaciones con la misma versión de exllamav3, útil para auditar la calidad del artefacto.
- Investigación sobre cuantización: sirve como caso de estudio de cuantización EXL3 con `-hq` y verificación de perplejidad sobre un modelo multimodal de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, el repositorio completo ocupa 41.4 GB y la build de 4.0bpw es la única publicada; el requisito real de VRAM depende del bitrate elegido y del contexto, y no está documentado.
- GPU recomendadas: no disponible. ExLlamaV3 está orientado a GPUs NVIDIA, pero la model card no especifica modelos concretos.
- ¿Cabe en GPU consumer?: no confirmado. El tamaño del repositorio sugiere que la build de 4.0bpw podría requerir GPUs de gama alta con 24 GB o más, pero es una estimación no verificada.
- Opciones de despliegue: ExLlamaV3 (exllamav3 v1.7.0) es el motor previsto por el formato EXL3. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| SolsticeAI/Qwen4-35B-A3B-EXL3 | no disponible (nombre sugiere 35B) | no disponible | Apache 2.0 | EXL3 (safetensors) | WIP, solo 4.0bpw |
| Qwen/Qwen4-35B-A3B (base) | no disponible (nombre sugiere 35B) | no disponible | Apache 2.0 | safetensors | Modelo original |
| Otras cuantizaciones del mismo base | no disponible | no disponible | Apache 2.0 | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Estado de trabajo en curso: solo la build de 4.0bpw está publicada, y su comprobación de completitud y la repetición de la prueba de perplejidad estaban pendientes. No debe usarse en producción sin validación previa.
- Ausencia de documentación técnica: la model card no detalla arquitectura, contexto, idiomas ni capacidades, lo que impide evaluar su idoneidad para tareas concretas.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no cuantificado para este artefacto.
- Sesgos: no documentados. Al ser una cuantización, hereda los sesgos del modelo base, que tampoco se describen.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B, ya que el artefacto derivado no puede otorgar más permisos que el original.
- Dependencia de herramienta: el formato EXL3 requiere ExLlamaV3 v1.7.0 o compatible; no es portable a otros motores sin reconversión.
- Idiomas: no disponibles, por lo que no se puede garantizar soporte del castellano ni de otras lenguas.
- Trazabilidad limitada: el autor es un usuario individual (SolsticeAI) sin historial de descargas ni likes en este repositorio, lo que reduce la señal de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Carpeta 4.0bpw: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3/tree/main/4.0bpw
- Scripts de reproducción: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3/tree/main/reproduce
- Progreso en vivo: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3/blob/main/reproduce/live/PROGRESS.md
- exllamav3 (GitHub): https://github.com/turboderp-org/exllamav3
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub del autor: https://github.com/Solstice-Labs
- Web del autor: https://solsticeai.ml
