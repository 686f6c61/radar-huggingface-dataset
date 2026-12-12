# Younicorn/llmlingua-2-bert-base-multilingual-cased-meetingbank-ONNX

## Resumen

Este repositorio contiene graficos ONNX del modelo `microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank`, un compresor de prompts basado en BERT multilingue. LLMLingua-2 es una tecnica de compresion de prompts que clasifica tokens como preservables o descartables mediante un modelo encoder, reduciendo la longitud del contexto de entrada antes de enviarlo a un LLM generativo. El modelo base fue desarrollado por Microsoft Research y este repositorio lo empaqueta en formato ONNX en varias precisiones para su despliegue en distintos entornos de inferencia.

El repositorio, publicado por el usuario Younicorn, agrupa cinco variantes de precision en un unico lugar: `fp16`, `fp8`, `int16`, `q4f16` y `yd-q4sf16` (Youni Dynamic). Cada variante se almacena como `onnx/{component}_{precision}.onnx` con pesos externos en ficheros `*.onnx_data`, de modo que cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente. El tamano total del repositorio es de 1,3 GB.

La relevancia de este empaquetado radica en que permite ejecutar la compresion de prompts en hardware muy diverso, desde GPUs de consumo hasta NPUs y entornos WebGPU/wasm, con una perdida de calidad minima en la tarea de compresion. El modelo base tiene licencia Apache 2.0, que se mantiene en este repositorio derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base multilingue (encoder transformer), empaquetado como graficos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), q4f16 (4-bit pesos, compute fp16), yd-q4sf16 (Youni Dynamic, 4,5 bits de media, compute fp16) |
| Idiomas soportados | no disponible (el modelo base es multilingue por su nombre, pero no se detalla la lista) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es `microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank`, un encoder BERT base multilingue afinado para la tarea de compresion de prompts de LLMLingua-2. En lugar de generar texto, el modelo realiza una clasificacion token a token para decidir que fragmentos del prompt original deben conservarse y cuales pueden eliminarse, manteniendo la informacion semantica relevante. El sufijo `meetingbank` indica el conjunto de datos de entrenamiento o evaluacion asociado a esa variante.

Este repositorio no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que se limita a redistribuir los graficos ONNX del modelo base. La innovacion tecnica del empaquetado es la inclusion de multiples precisiones en un solo repositorio, con una variante propietaria denominada Youni Dynamic (`yd-q4sf16`) que usa 4,5 bits de media con compute en float16 y funciona en GPU, CPU y wasm. Segun la model card, las variantes que perdian calidad fueron eliminadas y no se listan; los graficos float32 de referencia no se publican.

## Capacidades

- Compresion de prompts: clasifica tokens de un prompt para conservar solo los relevantes, reduciendo la longitud de entrada a LLMs generativos.
- Procesamiento multilingue: hereda la naturaleza multilingue del BERT base de Microsoft (aunque la lista exacta de idiomas no se detalla).
- Ejecucion en multiples backends: los graficos ONNX se cargan desde Python, C++, C#, transformers.js y cualquier runtime compatible con ONNX Runtime.
- Despliegue en GPU, CPU, NPU, WebGPU y wasm segun la precision elegida.
- No es un modelo generativo: no produce texto, razona, escribe codigo ni soporta tool calling por si mismo.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Reduccion de costes en APIs de LLM: comprimir prompts largos antes de enviarlos a un modelo generativo de pago, recortando el numero de tokens de entrada y, por tanto, el coste por llamada, manteniendo la informacion esencial.
- Aumento de la ventana efectiva de contexto: en aplicaciones con documentos largos (RAG, resumen de actas), comprimir el contexto recuperado para que quepa en la ventana del LLM generativo sin perder los pasajes relevantes.
- Inferencia en el navegador: usar la variante `yd-q4sf16` con WebGPU o wasm para comprimir prompts en aplicaciones web del lado del cliente, sin enviar el texto completo a un servidor.
- Despliegue en dispositivos con recursos limitados: la variante `int16` esta pensada para NPUs y la `yd-q4sf16` ocupa 112 MB, lo que permite ejecutar la compresion en hardware embebido o movil.
- Preprocesamiento en pipelines de agentes: insertar el compresor como paso previo en un pipeline multi-paso para reducir el historial de conversacion que se reinyecta en cada turno, bajando la latencia y el consumo de tokens.
- Procesamiento por lotes de alta velocidad: con 123,9 items/s en `fp16` y 127,8 items/s en `yd-q4sf16` sobre una RTX 4070 Ti, es adecuado para comprimir grandes volumenes de prompts en tareas de evaluacion o preprocesamiento offline.
- Integracion en servicios C++/C#: al ser ONNX puro, se puede incrustar en servicios backend no Python que ya usen ONNX Runtime.

## Benchmarks y rendimiento

La model card proporciona metricas de calidad, velocidad y VRAM medidas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones solo para CPU. La metrica de calidad es la tarea propia de compresion de prompts sobre `squad-en` (porcentaje de tokens conservados).

| Precision | Tamano | Ejecuta en | Calidad (tokens conservados, squad-en) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 355 MB | GPU, WebGPU | 77,00 % | 123,9 items/s | 678 MB |
| fp8 | 178 MB | CUDA, TensorRT | 77,00 % | no medida | no medida |
| int16 | 455 MB | NPU | 77,00 % | no medida | no medida |
| q4f16 | 233 MB | GPU, WebGPU | 76,50 % | 112,7 items/s | 443 MB |
| yd-q4sf16 | 112 MB | GPU, CPU, wasm | 77,00 % | 127,8 items/s | 373 MB |

No se han publicado resultados de benchmarks de tareas generativas (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: 678 MB en `fp16`, 443 MB en `q4f16` y 373 MB en `yd-q4sf16` (medidos sobre RTX 4070 Ti).
- GPU recomendadas: cualquier GPU con soporte CUDA para `fp16`/`fp8`; las variantes `fp8` requieren hardware FP8 (TensorRT); `int16` esta orientada a NPUs.
- Cabe en GPU de consumo: si, con margen amplio; la variante `yd-q4sf16` ocupa 112 MB en disco y 373 MB de VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, wasm y TensorRT.
- Latencia y throughput: 123,9 items/s en `fp16` y 127,8 items/s en `yd-q4sf16` sobre RTX 4070 Ti; no hay datos para `fp8` ni `int16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (squad-en) | Licencia | Formato |
|---|---|---|---|---|---|
| Este repositorio (ONNX, varias precisiones) | no disponible | no disponible | 76,50-77,00 % conservado | apache-2.0 | ONNX |
| microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank | no disponible | no disponible | no disponible | apache-2.0 | safetensors (formato original de transformers) |
| Variante float32 de referencia | no disponible | no disponible | referencia (1,0 de fidelidad coseno) | no publicada | no disponible |

No se dispone de datos de otros compresores de prompts comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo comprime prompts; no puede sustituir a un LLM para tareas de generacion, razonamiento o codigo.
- La lista de idiomas soportados no se detalla, aunque el modelo base es multilingue; conviene validar el comportamiento en idiomas distintos del ingles antes de usarlo en produccion.
- La calidad de compresion se ha medido unicamente sobre `squad-en`; el rendimiento en otros dominios o idiomas no esta documentado.
- Las variantes `fp8` e `int16` no tienen mediciones de velocidad ni VRAM publicadas, por lo que su rendimiento real en produccion es incierto.
- Los graficos float32 de referencia no se publican, lo que dificulta la verificacion independiente de la fidelidad de las variantes cuantizadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base de Microsoft; conviene revisar los terminos del modelo original.
- Riesgo de perdida de informacion en la compresion: al descartar tokens, prompts muy sensibles a detalles literales (codigo, numeros, citas) pueden degradarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/llmlingua-2-bert-base-multilingual-cased-meetingbank-ONNX
- Modelo base: https://huggingface.co/microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank
