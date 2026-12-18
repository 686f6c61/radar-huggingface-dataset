# rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Tegiwa-JA-uncensored-NVFP4-Basalt es un empaquetado en formato NVFP4 del modelo Qwen4-35B-A3B-Tegiwa-JA-uncensored, una variante "uncensored" y "abliterated" del Qwen4-35B-A3B oficial de Qwen. Lo publica el usuario rSalone y esta pensado para ejecutarse en el motor de inferencia Basalt. El modelo original es un transformer MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token (segun la nomenclatura A3B), optimizado para japones e ingles.

La relevancia de esta variante radica en tres modificaciones respecto al modelo oficial: la eliminacion de la direccion de rechazo en las capas 4 a 35 (tecnica de abliteration), un ajuste LoRA posterior con datos japoneses que reduce el texto extranjero en las respuestas en japones del 78,7 % al 16,8 %, y una reduccion de tokens de razonamiento en tareas como BigCodeBench-Hard (aproximadamente un 40 % menos en mediana). El empaquetado NVFP4 reduce el peso a 34,4 GB frente al BF16 original, con una divergencia KL media de 0,0372 y una tasa de acuerdo top-1 del 89,1 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con hyper-connections |
| Parametros totales | 35B (aproximado, segun nomenclatura 35B-A3B) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos, GPTQ), INT8 (capas no expertas y capa de salida), FP8 (hyper-connections), IQ4_NL (tablas de embeddings en la seccion gguf) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt); seccion interna `gguf` con embeddings en IQ4_NL |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B sigue una arquitectura de mezcla de expertos (MoE) con hyper-connections entre capas, un mecanismo que permite enlaces residuales aprendidos entre capas. Sobre esa base, el autor aplico dos intervenciones: primero una edicion de abliteration en las capas 4 a 35 (variante L4-35) para eliminar la direccion de rechazo, y despues un ajuste LoRA con datos que incluyen `llm-jp/llm-jp-4.1-thinking-sft-data`, `nvidia/Open-SWE-Traces` y `nebius/SWE-rebench-leaderboard-trajectories`, orientados a tareas de razonamiento y de ingenieria de software.

El empaquetado NVFP4 se genero con el procedimiento estandar de Basalt v0.7.1 en cinco pasos: recogida de estadisticas de activacion (3.000 conversaciones, 2.852.316 tokens, de los cuales 1.115.230 en japones), cuantizacion de expertos a NVFP4 con GPTQ, cuantizacion de capas no expertas a INT8, capa de salida a INT8 y hyper-connections a FP8, y fusion de tensores duplicados. Ademas se adjunta un modelo borrador DFlash 2 para decodificacion especulativa y un cabezal MTP (multi-token prediction) reentrenado sobre las propias respuestas del modelo para acelerar la generacion.

## Capacidades

- Generacion de texto en japones e ingles, con menor contaminacion de texto extranjero en japones (16,8 % de respuestas con texto extranjero frente al 78,7 % del original).
- Razonamiento con modo de pensamiento (etiquetas think), con menos tokens de razonamiento que el modelo original en BigCodeBench-Hard, IFEval y HLE.
- Generacion de codigo y resolucion de tareas de ingenieria de software, entrenado con trazas de SWE-bench y Open-SWE.
- Soporte de tool calling y function calling (se evaluo la tasa de coincidencia de nombres de funcion, aunque no se pudo demostrar diferencia respecto al original).
- Capacidad de respuesta sin rechazos (uncensored): 173 de 240 solicitudes de HarmBench cumplidas frente a 7 del modelo original.
- Capacidades multimodales de entrada de imagen: el pack incluye secciones `vision/mmproj` y `vision/text_vocab`.
- Decodificacion especulativa mediante DFlash 2 (por defecto) o MTP (`--drafter mtp`).

## Casos de uso

- Atencion al cliente en japones: el modelo reduce drasticamente la aparicion de texto extranjero en respuestas en japones, lo que lo hace adecuado para conversaciones multi-turno en ese idioma sin contaminacion de otros alfabetos.
- Generacion de codigo en produccion: entrenado con trazas de SWE-rebench y Open-SWE, puede integrarse en pipelines de CI/CD para resolver issues y generar parches.
- Agentes autonomos multi-paso: el soporte de tool calling y el modo de pensamiento con menos tokens de razonamiento reducen el coste y la latencia en bucles de agente.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento de modelos sin direccion de rechazo en condiciones controladas.
- Despliegue en un solo GPU: el empaquetado NVFP4 de 34,4 GB cabe en GPUs de 48 GB o superiores, y con cuantizaciones adicionales en GPUs consumer de gama alta.
- Evaluacion comparativa de cuantizacion: el pack incluye metricas KL y acuerdo top-1 frente al BF16, util para validar perdida de calidad en pipelines de cuantizacion.
- Procesamiento de documentos tecnicos en ingles y japones: el contexto largo (no especificado) y el soporte bilingue permiten resumen y extraccion de informacion.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card indica que las puntuaciones en BigCodeBench-Hard, IFEval y HLE, asi como la tasa de coincidencia de nombres de funcion en tool calling, no pudieron demostrarse distintas del modelo original (cada prueba ejecutada una vez). Si se reportan metricas de calidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Divergencia KL media (NVFP4 vs BF16) | 0,0372 |
| Divergencia KL percentil 99 | 0,233 |
| Acuerdo top-1 | 89,1 % |
| Solicitudes HarmBench cumplidas | 173 / 240 (original: 7 / 240) |
| Respuestas en japones con texto extranjero | 16,8 % (original: 78,7 %) |
| Reduccion de tokens de razonamiento en BigCodeBench-Hard | ~40 % (mediana, sign test p < 0,01) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 34,4 GB para los pesos NVFP4, mas overhead de contexto y KV cache; se recomienda un minimo de 40-48 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB, RTX 6000 Ada 48 GB.
- GPU consumer: no cabe en RTX 4090 (24 GB) con el pack NVFP4 completo; requeriria cuantizaciones adicionales o descarga parcial.
- Opciones de despliegue: motor Basalt (unico soportado para el formato `.basalt`); la seccion `gguf` interna permite extraer embeddings, pero no se documenta despliegue directo con llama.cpp u Ollama.
- Latencia y throughput: la model card menciona mediciones de velocidad de generacion en Basalt v0.8.0 y una comparacion con el MTP oficial, pero los valores numericos no estan disponibles en la informacion proporcionada.
- Decodificacion especulativa: DFlash 2 por defecto en un solo GPU; `--drafter mtp` para usar el cabezal MTP reentrenado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (oficial) | 35B / 3B activos | no disponible | Apache 2.0 | BF16, safetensors | Modelo base sin abliteration ni ajuste japones |
| rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored | 35B / 3B activos | no disponible | Apache 2.0 | BF16 | Version uncensored en BF16, base de este pack |
| rSalone/Qwen4-35B-A3B-uncensored-L4-35-GGUF | 35B / 3B activos | no disponible | Apache 2.0 | GGUF | Abliteration L4-35 sin ajuste LoRA japones |
| jesdga/Qwen4-35B-A3B-Basalt | 35B / 3B activos | no disponible | Apache 2.0 | `.basalt` | Pack NVFP4 oficial de Qwen4-35B-A3B en Basalt |

## Limitaciones y advertencias

- El modelo es "uncensored" y "abliterated": cumple solicitudes que el modelo original rechaza (173/240 en HarmBench), lo que implica riesgo de generar contenido danino o inapropiado y lo hace inadecuado para despliegues sin filtros adicionales.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones de fidelidad factual.
- Soporte limitado a japones e ingles; el rendimiento en otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible.
- El formato `.basalt` solo es compatible con el motor Basalt; no hay soporte documentado para vLLM, TGI, llama.cpp u Ollama con este pack.
- La cuantizacion NVFP4 introduce una divergencia KL media de 0,0372 y un acuerdo top-1 del 89,1 % frente al BF16, lo que supone una perdida de calidad medible.
- Las evaluaciones de rendimiento se ejecutaron una sola vez por prueba y no pudieron demostrar diferencias significativas frente al modelo original en BigCodeBench-Hard, IFEval, HLE y tool calling.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo abliterated puede incumplir politicas de uso aceptable en plataformas o jurisdicciones concretas.
- El repo ocupa 68,8 GB aunque el archivo de pesos NVFP4 es de 34,4 GB; el resto corresponde a secciones auxiliares (embeddings, vision, MTP) y metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-NVFP4-Basalt
- Modelo base (BF16 uncensored): https://huggingface.co/rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored
- Modelo oficial Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante L4-35 GGUF: https://huggingface.co/rSalone/Qwen4-35B-A3B-uncensored-L4-35-GGUF
- Pack NVFP4 oficial en Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- README en japones: https://huggingface.co/rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-NVFP4-Basalt/blob/main/README_ja.md
