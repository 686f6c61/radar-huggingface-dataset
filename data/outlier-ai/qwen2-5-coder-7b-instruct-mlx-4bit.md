# Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit

## Resumen

Qwen2.5-Coder-7B-Instruct-MLX-4bit es una conversion cuantizada a 4 bits del modelo Qwen/Qwen2.5-Coder-7B-Instruct, publicada por Outlier-Ai y empaquetada en formato MLX para ejecutarse de forma nativa en Apple Silicon (chips M1, M2, M3 y M4). El modelo original lo desarrolla el equipo Qwen de Alibaba y esta especializado en generacion y comprension de codigo, con capacidad conversacional y de instrucciones. Esta version no modifica los pesos originales: solo cambia el formato en disco a safetensors MLX 4-bit, manteniendo la licencia Apache 2.0 del modelo base.

La relevancia de esta conversion es practica: permite ejecutar un modelo de codigo de 7.6 mil millones de parametros en un Mac de consumo, sin conexion a la nube, sin claves de API y sin limites de uso, gracias a la cuantizacion de grupo 64 simetrica que reduce el repositorio a unos 4.3 GB. Es una opcion realista para desarrolladores que quieren un asistente de codigo local y privado en portatiles y equipos de sobremesa de Apple.

El modelo hereda las capacidades del Qwen2.5-Coder-7B-Instruct original: generacion de codigo, completado, refactorizacion, function calling y conversacion multilingue en 15 idiomas. Al ser una conversion, sus caracteristicas tecnicas (arquitectura, contexto, entrenamiento) son las del modelo base, no las de un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), segun el modelo base |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | MLX 4-bit, grupo de tamano 64, simetrica |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX 4-bit), con config.json, tokenizer y chat_template.jinja |

## Arquitectura y entrenamiento

Esta publicacion es una conversion de formato, no un entrenamiento nuevo. La arquitectura subyacente es la del Qwen2.5-Coder-7B-Instruct: un transformer decoder-only de la familia Qwen2.5, con los pesos originales intactos y solo recuantizados a 4 bits en formato MLX (grupo 64, simetrico). El repositorio incluye los shards de `model.safetensors`, `config.json`, el tokenizer y una plantilla de chat `chat_template.jinja`, compatible con `mlx-lm` 0.31.x.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. Esos datos corresponden a la model card del modelo original de Qwen y deben consultarse alli. La innovacion tecnica de esta version es exclusivamente la cuantizacion MLX optimizada para Metal en Apple Silicon, que reduce el peso en disco a 4.3 GB y permite inferencia on-device.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion, con ejemplos en la model card para Python y SQL.
- Completado de codigo y generacion de funciones con docstrings y casos de prueba.
- Refactorizacion y depuracion de codigo, incluyendo deteccion de errores.
- Function calling y tool use (etiqueta `function-calling` y `tool-use` en el repo).
- Conversacion multi-turno con plantilla de chat propia.
- Capacidades multilingues en 15 idiomas, incluido el espanol.
- Ejecucion local y offline en Apple Silicon, sin claves de API ni limites de uso.
- Compatible con la app Outlier para macOS y con cualquier cliente `mlx-lm`.

## Casos de uso

- Asistente de codigo local en portatil: un desarrollador con un MacBook Air o Pro puede cargar el modelo con `mlx-lm` y obtener sugerencias de codigo sin enviar codigo propietario a ningun servidor, algo critico en entornos con requisitos de confidencialidad.
- Completado y generacion de funciones en el editor: el modelo genera funciones con docstrings y tests, como en el ejemplo de la model card (comprobacion de primos en Python), adecuado para prototipado rapido.
- Generacion de consultas SQL: el modelo produce consultas analiticas (por ejemplo, top 10 usuarios por valor de compra en 90 dias), util para equipos de datos que trabajan con esquemas internos sensibles.
- Refactorizacion y revision de codigo: se puede usar para reescribir fragmentos por legibilidad y senalar errores, integrándolo en un flujo de revision previa al commit.
- Function calling en agentes locales: al soportar tool use, puede integrarse en automatizaciones que invocan herramientas locales (scripts, APIs internas) sin salir del Mac.
- Atencion al desarrollador en soporte interno: un chatbot local que responde dudas sobre una base de codigo o documentacion tecnica, con privacidad total y sin coste por token.
- Educacion y aprendizaje de programacion: al ser offline y gratuito tras la descarga, sirve para practicar en entornos sin conexion o con conectividad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `outlier.host/benchmarks` para cifras de MMLU, HumanEval y tok/s en Macs de la serie M, pero no incluye los numeros en el repositorio. No se deben asumir cifras del modelo base sin verificarlas en la fuente original de Qwen.

## Requisitos de hardware

- VRAM/unificada estimada: el repositorio ocupa 4.3 GB en disco; en Apple Silicon la memoria unificada necesaria para cargar el modelo ronda ese orden de magnitud, mas overhead de contexto y KV cache.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4), segun las etiquetas del repo; no esta pensado para GPU NVIDIA ni CPU x86 con CUDA.
- Cabe en equipos de consumo: MacBook Air, MacBook Pro, Mac mini y Mac Studio con memoria unificada suficiente (orientativamente 8 GB o mas, aunque se recomienda margen adicional para contexto).
- Despliegue: `mlx-lm` (CLI y API Python) y la app Outlier para macOS; no es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card remite a la pagina de benchmarks de Outlier.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct-MLX-4bit (este) | 7.615.616.512 | no disponible | MLX 4-bit | apache-2.0 | Hugging Face, app Outlier |
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | ~7.6B | no disponible | safetensors fp16/bf16 | apache-2.0 | Hugging Face |
| Qwen2.5-Coder-14B-Instruct-MLX-4bit (Outlier-Ai) | ~14B | no disponible | MLX 4-bit | apache-2.0 | Hugging Face |
| Qwen2.5-Coder-32B-Instruct-MLX-4bit (Outlier-Ai) | ~32B | no disponible | MLX 4-bit | apache-2.0 | Hugging Face |

La comparativa se limita a variantes de la misma familia porque no se dispone de datos de rendimiento de esta conversion frente a alternativas de otros fabricantes. Las versiones de 14B y 32B ofrecen mas capacidad a cambio de mayor uso de memoria; la de 7B es la mas ligera de la serie Coder de Outlier.

## Limitaciones y advertencias

- Es una conversion de formato, no un modelo afinado: hereda los sesgos y limitaciones del Qwen2.5-Coder-7B-Instruct original.
- Riesgo de alucinacion en codigo: puede generar APIs, funciones o firmas inexistentes; requiere revision y tests antes de produccion.
- Solo Apple Silicon: no se puede ejecutar en GPU NVIDIA, CPU x86 ni en la mayoria de plataformas cloud sin conversion adicional.
- La cuantizacion a 4 bits puede degradar ligeramente la calidad frente al modelo base en tareas complejas; no se han publicado metricas de esa perdida en la informacion disponible.
- Contexto maximo no documentado en esta ficha; conviene consultar el modelo base antes de disenar flujos con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la model card del modelo base de Qwen para cualquier restriccion adicional.
- La model card incluye enlaces de afiliacion y promocion de la app Outlier; las cifras de rendimiento no estan incluidas en el repositorio y deben validarse de forma independiente.
- El modelo se publico con fecha de creacion 2026-04-20 y actualizacion 2026-12-07; conviene comprobar si hay revisiones posteriores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Benchmarks de Outlier: https://outlier.host/benchmarks
- App Outlier: https://outlier.host/
- Conversion 14B: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-14B-Instruct-MLX-4bit
- Conversion 32B: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-32B-Instruct-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B MLX 4-bit: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Outlier-Core-27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier-Nano-4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
