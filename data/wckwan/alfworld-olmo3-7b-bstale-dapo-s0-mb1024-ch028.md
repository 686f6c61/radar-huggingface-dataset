# wckwan/Alfworld-Olmo3-7B-bstale-dapo-s0-mb1024-ch028

## Resumen

Alfworld-Olmo3-7B-bstale-dapo-s0-mb1024-ch028 es un checkpoint de 7.000 millones de parametros derivado de Olmo 3 (familia de modelos abiertos de AI2), publicado por el usuario wckwan en Hugging Face. Por el nombre del repositorio se deduce que se trata de un ajuste fino orientado a la tarea ALFWorld (agente textual en entornos de tipo hogar) mediante un procedimiento de optimizacion de preferencias del tipo DAPO, con hiperparametros concretos indicados en el sufijo (`bstale`, `s0`, `mb1024`, `ch028`).

El interes practico es acotado: es un experimento de investigacion de un tercero, no un modelo base oficial, con cero descargas y un unico "like" en el momento de la consulta. El repositorio ocupa 14,6 GB en formato safetensors, coherente con un modelo de 7B en precision bf16/fp16 (unos 14 GB de pesos mas ficheros auxiliares).

No hay model card publica con datos de entrenamiento, licencia ni idiomas, por lo que cualquier evaluacion en produccion exige inspeccionar los ficheros del repositorio antes de su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Olmo 3 7B; arquitectura exacta no confirmada en la informacion) |
| Parametros totales | 7B (segun el nombre del repositorio) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se listan pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de Olmo 3 7B, un transformer decoder-only de AI2, pero la informacion proporcionada no detalla la arquitectura exacta del derivado ni sus modificaciones. El sufijo del nombre sugiere un entrenamiento con DAPO (optimizacion de preferencias con muestreo y filtrado de grupo) sobre la tarea ALFWorld, que evalua agentes capaces de ejecutar instrucciones de lenguaje natural en un entorno domestico simulado.

Los tokens del nombre (`bstale`, `s0`, `mb1024`, `ch028`) parecen corresponder a configuraciones del experimento (posiblemente "best stale", semilla 0, mini-batch 1024, checkpoint 28), pero no hay documentacion que lo confirme. Se desconoce el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO adicional ni si se aplicaron tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento basico, heredados del modelo base Olmo 3 7B (no verificado en este checkpoint).
- Ejecucion de tareas de agente textual en entornos tipo ALFWorld, segun el nombre del repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: probable por el dominio de entrenamiento (ALFWorld), aunque no documentado.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion en agentes textuales: el checkpoint sirve como punto de partida para reproducir o comparar experimentos de DAPO sobre ALFWorld, evaluando tasas de exito en tareas de manipulacion de objetos descritas en lenguaje natural.
- Analisis de tecnicas de optimizacion de preferencias: util para estudiar el efecto de hiperparametros (`mb1024`, `ch028`) en el rendimiento de agentes, comparando checkpoints intermedios de una misma ejecucion.
- Generacion de trayectorias sinteticas para entrenamiento: el modelo puede producir secuencias de acciones en entornos simulados que alimenten pipelines de RL o imitation learning.
- Evaluacion de robustez de agentes: permite probar como se degrada el comportamiento cuando las instrucciones son ambiguas o el entorno cambia, dado que el entrenamiento se centra en un dominio estrecho.
- Base para ajuste fino posterior en tareas de planificacion: al estar en safetensors y con 7B de parametros, es viable continuar el entrenamiento con LoRA o QLoRA en una unica GPU de 24 GB.
- Prototipado de asistentes de tareas domesticas en simulacion: integrable en entornos tipo ALFWorld o TextWorld para validar politicas antes de trasladarlas a robots o sistemas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 14-16 GB para los pesos mas margen para el contexto y el KV cache; en cuantizacion de 4 bits (si se genera con herramientas externas) rondaria los 4-5 GB.
- GPU recomendadas para precision completa: A100 40/80 GB, H100, L40S o RTX 4090 24 GB para bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB en bf16 con contexto limitado, y en GPUs de 8-12 GB solo con cuantizacion de 4-8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversion a GGUF), Ollama (tras conversion) y transformers con PyTorch; no se proporcionan configuraciones especificas del repo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alfworld-Olmo3-7B-bstale-dapo-s0-mb1024-ch028 | 7B | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| Olmo 3 7B (AI2) | 7B | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face (modelo base oficial) |
| Qwen2.5 7B | 7B | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Llama 3.1 8B | 8B | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face |

La comparativa se limita a modelos de tamano equivalente; no hay datos de benchmarks ni de contexto para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Olmo 3 7B hereda los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: alto en tareas fuera del dominio ALFWorld, dado el ajuste fino especifico.
- Limitaciones de contexto o idioma: no disponibles; el ajuste en un dominio en ingles (ALFWorld) puede degradar el rendimiento multilingue.
- Restricciones de licencia: la licencia no esta indicada en el repositorio, por lo que no se puede asumir uso comercial sin verificarla.
- Caveats para produccion: checkpoint experimental de un usuario individual, sin model card, sin evaluaciones publicadas y con cero descargas; no apto para produccion sin validacion previa.
- El nombre del repositorio sugiere un checkpoint intermedio (`ch028`) de una ejecucion de entrenamiento, no necesariamente el mejor resultado de la serie.

## Enlaces

- Hugging Face: https://huggingface.co/wckwan/Alfworld-Olmo3-7B-bstale-dapo-s0-mb1024-ch028
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
