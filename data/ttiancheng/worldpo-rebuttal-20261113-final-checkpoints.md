# TTianCheng/worldpo-rebuttal-20261113-final-checkpoints

## Resumen

WorldPO rebuttal 2026 es un archivo de checkpoints de entrenamiento por refuerzo, no un modelo publicado listo para usar. Lo sube el usuario TTianCheng y contiene los pesos intermedios (actualización 150) de cinco experimentos completados sobre ALFWorld, todos partiendo de Qwen/Qwen2.5-3B-Instruct. El objetivo es documentar la reproducibilidad de unos resultados de "rebuttal" académico en los que se compara GRPO puro frente a variantes con modelado del mundo de observaciones (WM) y distintos pesos lambda.

El interés técnico está en que expone el efecto de añadir un objetivo auxiliar de predicción de observaciones al entrenamiento GRPO en tareas de agente con texto. Los checkpoints están guardados en formato FSDP (shards de entrenamiento), con estado del optimizador, dataloader y estado de reanudación, sin conversión a safetensors ni a carpetas `from_pretrained()`. El repo ocupa 291,5 GB, lo que refleja que incluye estados completos de entrenamiento y no solo pesos de inferencia.

No hay model card con especificaciones de inferencia, licencia propia ni idiomas declarados; la licencia de Qwen2.5-3B-Instruct sigue aplicando. Es material de investigación para reproducir el entrenamiento, no un artefacto de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct); checkpoints FSDP de entrenamiento RL |
| Parametros totales | 3B (modelo base Qwen2.5-3B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-3B-Instruct soporta hasta 32K tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible; los checkpoints son FSDP sin conversion, no hay GGUF ni safetensors publicados |
| Idiomas soportados | no disponibles |
| Licencia | no disponible como licencia propia; se aplican los terminos de Qwen2.5-3B-Instruct |
| Formato de pesos | Shards FSDP (modelo + optimizador + dataloader + estado de reanudacion), con `manifest.json` y digests SHA256 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parámetros. Sobre él se aplica un entrenamiento de refuerzo con GRPO en el entorno ALFWorld (tareas de agente embodied basadas en texto). La innovación del trabajo WorldPO es añadir un objetivo auxiliar de modelado del mundo (WM) sobre las observaciones, ponderado por un coeficiente lambda, y comparar su efecto frente a GRPO puro.

Se archivan cinco experimentos, todos fijados en la actualización 150 (no selección de mejor checkpoint): `joint` (GRPO + WM, peso 0,1, world size 2, 96/128 éxitos), `policy` (GRPO solo, world size 2, 108/128), `lambda03dual` (GRPO + WM, peso 0,3, world size 2, 100/128), `lambda003dual` (GRPO + WM, peso 0,03, world size 2, 81/128) y `lambda003` (GRPO + WM, peso 0,03, suplemento single-GPU, 93/128). El entrenamiento se hizo con FSDP y el código fuente es `ShawFeng99/WorldPO` en el commit `7362016bb97c8ef8b6693eec6feb2fc76c83957e`. La evaluación usa 128 tareas in-distribution de ALFWorld con semilla de entorno 0. No se detalla el número de tokens de entrenamiento ni la composición del dataset más allá del propio ALFWorld.

## Capacidades

- Generación de texto y razonamiento en tareas de agente textual (ALFWorld), heredadas del modelo base Qwen2.5-3B-Instruct.
- Política de agente para resolución de tareas multi-paso en entornos de texto (navegación, manipulación de objetos, cocina, limpieza).
- Capacidad de modelado del mundo de observaciones en las variantes con WM, es decir, predicción auxiliar del siguiente estado del entorno.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para estos checkpoints concretos (el modelo base Qwen2.5-3B-Instruct lo soporta, pero no se confirma aquí).
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- No es un modelo de inferencia directa: requiere reconstrucción desde shards FSDP con el framework de entrenamiento.

## Casos de uso

- Reproducción de experimentos de RL para agentes: cargar los shards FSDP con el framework de `ShawFeng99/WorldPO` para reanudar o auditar el entrenamiento en la actualización 150.
- Estudio del efecto del modelado del mundo en GRPO: comparar `policy` (GRPO puro, 108/128) frente a `joint` (96/128) y las variantes lambda para analizar si el objetivo auxiliar ayuda o perjudica en ALFWorld.
- Barrido de hiperparámetros lambda: usar `lambda03dual`, `lambda003dual` y `lambda003` para trazar la curva de éxito frente al peso del término WM.
- Verificación de resultados de un rebuttal: comprobar los endpoints verificados y los digests SHA256 del `manifest.json` para validar la integridad de los checkpoints citados en el paper.
- Investigación sobre estabilidad de entrenamiento single-GPU vs dual-GPU: el suplemento `lambda003` (world size 1, 93/128) frente a `lambda003dual` (world size 2, 81/128) permite estudiar el efecto del tamaño de mundo.
- Reutilización del estado del optimizador y dataloader para continuar el entrenamiento desde la actualización 150 en nuevos experimentos de agente textual.

## Benchmarks y rendimiento

Los únicos datos publicados son las tasas de éxito en 128 tareas in-distribution de ALFWorld (semilla 0), a la actualización 150:

| Experimento | Objetivo | Peso WM | World size | Éxito / 128 |
|---|---|---:|---:|---:|
| joint | GRPO + WM de observación | 0,1 | 2 | 96 |
| policy | GRPO solo | 0 | 2 | 108 |
| lambda03dual | GRPO + WM de observación | 0,3 | 2 | 100 |
| lambda003dual | GRPO + WM de observación | 0,03 | 2 | 81 |
| lambda003 | GRPO + WM, suplemento single-GPU | 0,03 | 1 | 93 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. El autor advierte que estos resultados de rebuttal no sustituyen a los del paper original.

## Requisitos de hardware

- VRAM para inferencia: no disponible para estos checkpoints, ya que no están en formato de inferencia. Para el modelo base Qwen2.5-3B-Instruct en BF16 se estiman ~6-7 GB de VRAM, pero es una estimación del base, no un dato de esta ficha.
- Almacenamiento: el repo ocupa 291,5 GB; se necesita espacio equivalente para descargar y reconstruir los checkpoints FSDP.
- GPU recomendadas para reconstrucción/entrenamiento: el autor reporta entrenamiento con world size 2 y un suplemento single-GPU; no especifica modelos de GPU. Para FSDP de 3B con estado de optimizador se requiere hardware de datacenter (A100/H100 o similar), aunque no se confirma en la información.
- Cabe en GPU de consumo: no confirmado; el estado completo de entrenamiento (modelo + optimizador + dataloader) de 3B en FSDP probablemente excede la VRAM de una RTX 4090, pero no hay dato oficial.
- Opciones de despliegue: no aplican vLLM, llama.cpp, Ollama ni TGI directamente, porque los pesos no están en safetensors ni GGUF. Requiere el framework de entrenamiento `ShawFeng99/WorldPO`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables directos en la información proporcionada, ya que se trata de checkpoints de entrenamiento y no de un modelo publicado. Como referencia del modelo base:

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WorldPO rebuttal checkpoints | 3B (base Qwen2.5-3B-Instruct) | no disponible | FSDP | Qwen2.5-3B-Instruct | repo HF (291,5 GB) |
| Qwen2.5-3B-Instruct | 3B | 32K (según model card del base, no confirmado aquí) | safetensors, GGUF | Qwen license | HF |
| Alternativas de agente ALFWorld | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo listo para `from_pretrained()`: son shards FSDP con estado de entrenamiento; hay que reconstruirlo con el framework correspondiente.
- Los resultados son de un único punto de entrenamiento (actualización 150) y de una sola semilla de entorno (0), sin intervalos de confianza ni múltiples semillas.
- El autor indica explícitamente que estos resultados de rebuttal no sustituyen a los del paper original; pueden no ser directamente comparables con otras publicaciones.
- El experimento `policy` (GRPO puro) supera a las variantes con WM en esta evaluación (108/128 frente a 96, 100, 81 y 93), lo que cuestiona el beneficio del objetivo auxiliar en este régimen.
- Licencia propia no disponible; se aplican los términos de Qwen2.5-3B-Instruct, que deben revisarse para uso comercial.
- Riesgo de alucinación y sesgos: no documentados en esta model card; heredados del modelo base.
- Idiomas: no declarados.
- Tamaño del repo (291,5 GB) y ausencia de cuantizaciones publicadas complican su uso fuera de entornos de investigación con almacenamiento amplio.
- La evaluación se limita a ALFWorld in-distribution; no hay evidencia de generalización a otros entornos o tareas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TTianCheng/worldpo-rebuttal-20261113-final-checkpoints
- Código de entrenamiento WorldPO: https://github.com/ShawFeng99/WorldPO (commit `7362016bb97c8ef8b6693eec6feb2fc76c83957e`)
- Procedencia de resultados verificados: https://github.com/ShawFeng99/CoLe-Draft/blob/7fe927c223ce56de95da0873e949be3315a50ffa/rebuttal/evidence/tian_completed_20261113.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
