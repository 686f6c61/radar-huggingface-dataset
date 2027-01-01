# SLM-Records/glossia__Rambley-V2-Next-50M-Pretrain

## Resumen

Rambley-V2-Next-50M-Pretrain es un modelo de lenguaje de aproximadamente 50 millones de parametros (49.718.600 segun los metadatos del Hub) publicado por SLM-Records bajo la arquitectura personalizada `rambley_v2`. Se trata de un checkpoint de preentrenamiento, no de un modelo ajustado para instrucciones, orientado a experimentacion con modelos pequenos de lenguaje (SLM) y a servir como base para posteriores fases de fine-tuning.

El modelo es relevante por su tamano reducido, que permite entrenamiento e inferencia en hardware de consumo, y por emplear codigo de arquitectura propio (`custom_code`), lo que implica que su carga requiere `trust_remote_code=True`. La model card esta marcada como trabajo en curso ("WIP :)") y solo incluye resultados parciales de evaluacion zero-shot en tareas de comprension.

No se dispone de informacion publicada sobre datos de entrenamiento, licencia, idiomas soportados ni pipeline de uso, por lo que la evaluacion para produccion queda limitada a los benchmarks incluidos y al analisis de sus pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | rambley_v2 (transformer de codigo personalizado, `custom_code`); detalles internos no disponibles |
| Parametros totales | 49.718.600 (~50M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a GGUF/INT8 no publicada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia `rambley_v2`, segun los tags del Hub, e implementa una arquitectura propia distribuida con codigo personalizado (`auto_map` con `custom_code`). Los metadatos no detallan el numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora tecnicas como atencion lineal o decodificacion especulativa. El sufijo "Pretrain" indica que el checkpoint corresponde a la fase de preentrenamiento base.

No hay informacion publicada sobre el corpus de entrenamiento (numero de tokens, composicion, idiomas), ni sobre si se aplicaron fases de RLHF, DPO o SFT. La model card se limita a un aviso de trabajo en curso y a una tabla de resultados zero-shot, sin describir el procedimiento de evaluacion mas alla de indicar `n-shot = 0` y filtro `none`.

## Capacidades

- Generacion de texto autoregresiva como modelo base de preentrenamiento.
- Razonamiento y comprension lectora basicos, reflejados en los resultados de ARC, HellaSwag y PIQA (por debajo del azar o cerca de el en la mayoria de metricas norm).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en arquitecturas SLM: el modelo sirve como banco de pruebas para validar la arquitectura `rambley_v2` con ~50M de parametros antes de escalar a modelos mayores.
- Fine-tuning academico en GPUs de consumo: su tamano permite experimentar con tecnicas de ajuste (LoRA, full fine-tuning) en una unica GPU de 8-24 GB.
- Destilacion y comparacion de tecnicas de entrenamiento: al ser un checkpoint de preentrenamiento, es util como punto de partida para medir el efecto de distintas recetas de SFT/DPO frente a lineas base publicas.
- Evaluacion de pipelines de inferencia ligeros: permite probar vLLM, llama.cpp o TGI en entornos con memoria limitada y medir latencia base de la arquitectura.
- Educacion y docencia: ejemplo practico para explicar el ciclo completo de preentrenamiento y evaluacion zero-shot con lm-evaluation-harness (formato de la tabla de benchmarks).
- Prototipado de modelos de dominio especifico: al ser un modelo base pequeno, puede adaptarse a tareas acotadas (clasificacion, generacion de plantillas) con datasets reducidos.

## Benchmarks y rendimiento

Resultados zero-shot publicados en la model card (n-shot = 0, filtro none):

| Tarea | Version | Metrica | Valor | StdErr |
|---|---|---|---|---|
| arc_challenge | 1 | acc | 0.1988 | ±0.0117 |
| arc_challenge | 1 | acc_norm | 0.2406 | ±0.0125 |
| arc_easy | 1 | acc | 0.4815 | ±0.0103 |
| arc_easy | 1 | acc_norm | 0.4310 | ±0.0102 |
| hellaswag | 1 | acc | 0.2978 | ±0.0046 |
| hellaswag | 1 | acc_norm | 0.3308 | ±0.0047 |
| piqa | 1 | acc | 0.6251 | ±0.0113 |
| piqa | 1 | acc_norm | 0.6333 | ±0.0112 |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, HumanEval) ni comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 100-200 MB en FP32 para 49,7M de parametros (0,2 GB de pesos), y del orden de 50-100 MB en FP16/BF16; el repo ocupa 0,1 GB en safetensors.
- GPU recomendadas: cualquier GPU moderna, incluidas GTX 16xx, RTX 30xx/40xx, A100, H100; el modelo cabe holgadamente incluso en GPUs integradas con suficiente memoria compartida.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con mas de 1 GB de VRAM.
- Opciones de despliegue: al usar `custom_code`, es necesario cargar con `trust_remote_code=True` en Transformers. El soporte en vLLM, llama.cpp, Ollama o TGI no esta confirmado y probablemente requiera portar la arquitectura.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera una latencia muy baja en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rambley-V2-Next-50M-Pretrain | 49,7M | no disponible | ARC-easy acc 0.4815; PIQA acc 0.6251 | no disponible | Hugging Face (custom_code) |
| GPT-2 (124M) | 124M | 1024 | ampliamente documentado | MIT | Hugging Face |
| SmolLM-135M | 135M | 2048 | benchmarks publicados por HuggingFace | Apache 2.0 | Hugging Face |
| Qwen2-0.5B | 494M | 32768 | benchmarks publicados por Qwen | Apache 2.0 | Hugging Face |

La comparativa directa no esta disponible en la informacion proporcionada; los modelos de la tabla son referencias habituales de la misma categoria (SLM de menos de 500M) y sus datos no provienen de la ficha del modelo.

## Limitaciones y advertencias

- Modelo en estado de preentrenamiento (sufijo "Pretrain"): no esta ajustado para instrucciones ni para conversacion; su salida no debe usarse directamente en atencion al usuario sin fine-tuning.
- Rendimiento bajo en las tareas evaluadas: HellaSwag acc_norm 0.3308 y ARC-challenge acc_norm 0.2406, valores cercanos o inferiores a lineas base triviales para un modelo de este tipo; no es apto para tareas que requieran razonamiento complejo.
- Etiqueta `custom_code`: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor al cargar el modelo; conviene auditar el repositorio antes de usarlo en entornos de confianza baja.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idiomas no declarados: se desconoce la cobertura linguistica y la calidad en idiomas distintos del ingles.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema minimo y sin soporte comunitario documentado.
- Model card incompleta ("WIP :)"): la informacion tecnica puede cambiar sin aviso.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/glossia__Rambley-V2-Next-50M-Pretrain
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
