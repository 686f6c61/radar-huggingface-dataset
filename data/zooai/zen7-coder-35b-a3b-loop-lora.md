# zooai/zen7-coder-35b-a3b-loop-lora

## Resumen

Zen 7 Coder 35B-A3B · LoRA and recurrence adapters es un paquete de adaptadores (no un modelo completo) publicado por zooai dentro de la colección Zoo Edition, una distribución derivada del repositorio canónico `zenlm/zen7-coder-35b-a3b-loop-lora`. El paquete contiene dos ficheros: un adaptador LoRA (`adapters.safetensors`, 20.076.542 bytes) y un adaptador de recurrencia para MLX (`loop_adapter_mlx.safetensors`, 24.515.568 bytes), con un total de 44.592.110 bytes. No incluye los pesos base.

El modelo subyacente declarado es Zen 7 MLX 3-bit, una variante del modelo Zen 7 35B-A3B (35.000 millones de parámetros totales y 3.000 millones activos, a juzgar por la nomenclatura A3B), orientado a generación de texto y tareas de código. Los adaptadores están pensados para aplicarse sobre ese checkpoint base concreto y modifican el comportamiento del modelo añadiendo capacidad de ejecución iterativa ("looped transformer") y ajuste fino en tareas de código y agentes.

La relevancia de esta publicación es más de trazabilidad que de rendimiento: el propio autor declara las revisiones y commits exactos de los que provienen los adaptadores (`zenlm/zen7-35b-a3b-mlx-3bit` en el commit `0616102d...`, el modelo fundacional Zen 7 35B-A3B en `c93e56b8...` y el dataset `hanzoai/zen-agentic-dataset` en `935aaa93...`), e indica que no existe un benchmark independiente del modelo combinado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA y de recurrencia sobre un modelo base de tipo "looped transformer" (Zen 7 35B-A3B) |
| Parametros totales | 35B en el modelo base declarado; los adaptadores suman 44.592.110 bytes (no se indica número de parámetros) |
| Parametros activos | 3B en el modelo base (según la nomenclatura A3B); no disponible para los adaptadores |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit (el modelo base referenciado es `zen7-35b-a3b-mlx-3bit`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (adaptador declarado); el adaptador de recurrencia se atribuye a `sliderforthewin/Looped-Zen 7 35B-A3B` bajo MIT |
| Formato de pesos | safetensors (MLX); dos ficheros de adaptadores, sin pesos base |

## Arquitectura y entrenamiento

El paquete no contiene el modelo en sí, sino un adaptador LoRA convencional y un adaptador de recurrencia en formato MLX. El modelo base es un "looped transformer": una arquitectura en la que los bloques del transformer se reutilizan durante varias iteraciones por token, en lugar de apilar capas independientes. El nombre del repositorio canónico (`zen7-coder-35b-a3b-loop-lora`) confirma que la variante "loop" y el ajuste LoRA son componentes separados y combinables.

No se publican detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La ficha declara que el ajuste se apoya en `hanzoai/zen-agentic-dataset` en el commit `935aaa93a52055ee78cb96961c42dcf95a9a6533`, lo que sugiere un card de datos orientado a tareas agenticas, pero el contenido y el tamaño del dataset no están documentados aquí. Tampoco se especifica si el adaptador de recurrencia modifica el número de iteraciones del bucle o solo los pesos que controlan la retroalimentación entre iteraciones.

## Capacidades

- Generación de texto a través del pipeline `text-generation` declarado.
- Ajuste orientado a código, según el nombre y la etiqueta `coder` del modelo base.
- Soporte de razonamiento iterativo mediante el adaptador de recurrencia (`loop_adapter_mlx.safetensors`), que modifica la dinámica del bucle del transformer.
- Ejecución en Apple Silicon mediante la librería MLX (`library_name: mlx`).
- Compatible con el ecosistema MLX de Apple; no se declara soporte para `llama.cpp`, vLLM ni sistemas CUDA.
- Capacidades multilingües, tool calling, function calling y modo de razonamiento explícito: no disponibles en la información proporcionada.

## Casos de uso

- Ajuste de código asistido en equipos con Apple Silicon: los adaptadores se aplican sobre el checkpoint MLX 3-bit para obtener respuestas de código más ajustadas al estilo del modelo sin reentrenar los 35B de pesos base.
- Experimentación en investigación sobre "looped transformers": el adaptador de recurrencia permite probar variantes del número de iteraciones sin modificar la arquitectura base, útil para estudios de scaling en número de vueltas.
- Reproducibilidad de experimentos: al fijar commits exactos del modelo base, el dataset y la configuración, el paquete sirve como artefacto reproducible para validar resultados de investigación publicados por terceros.
- Prototipado local de asistentes de código en capacidad reducida: con 3B de parámetros activos y 3 bits de cuantización, el modelo combinado puede ejecutarse en portátiles Apple Silicon de gama alta para generación de fragmentos acotados.
- Evaluación comparativa de adaptadores: el par LoRA + recurrencia permite medir por separado el impacto de cada modificación sobre el modelo base en una misma tarea de código.
- Integración en pipelines federados de Zoo Network: el paquete está publicado como edición Zoo Edition para investigación distribuida y evolución federada; los adaptadores pueden redistribuirse a nodos participantes.
- Base para fine-tuning posterior: los adaptadores pueden servir como punto de partida para nuevos LoRA que extiendan el ajuste a tareas específicas del usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica explícitamente que este paquete no incluye ningún benchmark independiente para el modelo combinado. Tampoco hay datos de latencia ni de throughput.

## Requisitos de hardware

- Como adaptadores, no consumen VRAM por sí solos más allá de unos centenares de MB; el requisito real lo marca el modelo base.
- El modelo base declarado es Zen 7 35B-A3B en 3 bits: con 35B de parámetros totales y 3 bits de cuantización, la huella aproximada de pesos ronda los 13-15 GB, más memoria activa de contexto y estado KV. Esta estimación es orientativa y no está confirmada en la ficha.
- Con 3B de parámetros activos (según la nomenclatura A3B), la inferencia es más ligera que un modelo denso de 35B, pero el requisito de memoria sigue dependiendo del tamaño total.
- Opciones de despliegue declaradas: MLX (Apple Silicon, macOS). No se declara soporte para vLLM, llama.cpp, Ollama ni TGI.
- GPU recomendadas: no disponibles. No hay datos sobre compatibilidad con A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no confirmado; MLX está orientado a Apple Silicon (M2/M3/M4), pero no hay requisitos publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zenlm/zen7-coder-35b-a3b-loop-lora | 35B / 3B activos | no disponible | no disponible | Apache-2.0 (adaptadores) | Hugging Face, formato MLX |
| zenlm/zen7-35b-a3b-mlx-3bit | 35B / 3B activos | no disponible | no disponible | no disponible | Hugging Face, MLX 3-bit |
| sliderforthewin/Looped-Zen 7 35B-A3B | 35B / 3B activos | no disponible | no disponible | MIT | Hugging Face, adaptador de recurrencia |

Los tres son variantes del mismo linaje Zen 7 35B-A3B y no se dispone de resultados comparativos entre ellas. No se han identificado en la información disponible alternativas de otros fabricantes con arquitectura "looped transformer" y distribución por adaptadores.

## Limitaciones y advertencias

- Este repositorio no contiene pesos base; sin aplicar los adaptadores sobre el checkpoint Zen 7 MLX 3-bit en la revisión `0616102dbedf4746b6f5174344029de1a59f9a6e` el paquete no es funcional. Aplicarlos sobre otra revisión puede dar resultados incorrectos.
- La model card advierte de que la certificación de formato emparejado ("paired-format certification") está sin verificar.
- No hay benchmarks del modelo combinado; cualquier afirmación de calidad es inferencia a partir del modelo base y no está respaldada por datos.
- El adaptador de recurrencia procede de `sliderforthewin/Looped-Zen 7 35B-A3B` bajo MIT, mientras que el adaptador LoRA se declara Apache-2.0. El repositorio no tiene un fichero LICENSE independiente; conviene revisar el NOTICE antes de redistribuir.
- Las restricciones de licencia del modelo base no están documentadas aquí; la disponibilidad Apache-2.0 de los adaptadores no garantiza los mismos términos para los pesos base.
- Riesgo de alucinación: no disponible, pero como modelo de código de 3B activos es esperable en razonamientos largos; no hay evaluación que lo caracterice.
- No se declaran idiomas soportados ni sesgos conocidos.
- Las etiquetas de razonamiento (etiquetas think) no se mencionan en la ficha, por lo que no se garantiza formato compatible con sistemas de razonamiento explícito.
- Cero descargas y cero likes en el momento de la consulta: el paquete no tiene validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/zooai/zen7-coder-35b-a3b-loop-lora
- Repositorio canónico: https://huggingface.co/zenlm/zen7-coder-35b-a3b-loop-lora
- Modelo base MLX 3-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Dataset de referencia: https://huggingface.co/datasets/hanzoai/zen-agentic-dataset (referenciado como `hanzoai/zen-agentic-dataset`)
- Adaptador de recurrencia original: https://huggingface.co/sliderforthewin/Looped-Zen 7 35B-A3B
- Zoo Network: https://zoo.network
- Zoo Labs Foundation: https://zoo.ngo
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
