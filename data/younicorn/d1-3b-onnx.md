# Younicorn/d1-3B-ONNX

## Resumen
d1-3B-ONNX es la version en formato ONNX del modelo multimodal LiquidAI/d1-3B, un modelo de decision de 3.000 millones de parametros desarrollado por LiquidAI dentro de su familia LFM2.5. El modelo original esta etiquetado como "decision model" y "system-one", lo que indica que su proposito no es la generacion libre de texto, sino la clasificacion rapida, la calibracion de puntuaciones y la toma de decisiones sobre entradas de texto e imagen (pipeline image-text-to-text).

Este repositorio, publicado por el usuario Younicorn, empaqueta todas las precisiones del modelo en un unico lugar con la nomenclatura `onnx/{componente}_{precision}.onnx` y pesos externos en ficheros `*.onnx_data`. Incluye variantes fp16, q4f16, q4 y mxfp4, pensadas para ejecutarse en GPU, CPU, WebGPU y WASM mediante ONNX Runtime (version 1.30 o superior para navegador). Es relevante porque permite desplegar un modelo multimodal de 3.000 millones de parametros en entornos edge y en el navegador con un consumo de memoria que va desde 424 MB (mxfp4) hasta 7.197 MB (fp16).

El repositorio ocupa 19,5 GB en total y esta orientado a desarrolladores que necesitan inferencia multimodal ligera y portable sin depender de stacks propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es de la familia LFM2.5 de LiquidAI; tag `lfm2_vl`) |
| Parametros totales | 3.000 millones (segun el nombre del modelo base d1-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q4f16 (4-bit weights + float16 compute), q4 (4-bit weights + float32 compute), mxfp4 (MXFP4, bloques de 32 con escala compartida) |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | lfm-open-license-v1.0 (licencia del modelo base LiquidAI/d1-3B) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); tamano del repo 19,5 GB |

## Arquitectura y entrenamiento
La informacion disponible no describe en detalle la arquitectura del modelo base. Los tags del repositorio indican que pertenece a la familia `lfm2_vl` / `lfm2.5` de LiquidAI, con capacidad multimodal (image-text-to-text) y orientacion a "decision", "classification", "calibration" y "system-one". El modelo base es LiquidAI/d1-3B, con 3.000 millones de parametros segun su denominacion.

Este repositorio no aporta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO). Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal. Lo unico verificable es el proceso de exportacion a ONNX y cuantizacion: los grafos float32 son la referencia y no se publican; las variantes fp16, q4f16, q4 y mxfp4 se derivan de ellos, y se eliminaron las variantes que perdian calidad o no aportaban nada.

## Capacidades
- Clasificacion y decision multimodal (texto e imagen) con puntuaciones calibradas, segun los benchmarks reportados (sentiment, toxicity, tickets-priority, tickets-team, zero-shot CIFAR-10 y STL-10).
- Clasificacion zero-shot de imagenes: top-1 de 98,00-99,00 % en CIFAR-10 y STL-10 en las precisiones fp16, q4f16 y q4.
- Clasificacion zero-shot de texto en frances (zeroshot-fr: 76,00-78,33 %).
- Clasificacion de toxicidad en ingles y frances (97,67-98,33 % en en; 89,00-90,00 % en fr).
- Soporte de 16 idiomas en la entrada (ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi).
- Ejecucion en Python, C++, C#, transformers.js, WebGPU y WASM via ONNX Runtime (1.30+ para navegador).
- No se documenta soporte de tool calling, function calling, agentes, modo razonamiento ni generacion de codigo; el modelo esta orientado a decision y clasificacion, no a generacion libre.

## Casos de uso
- Clasificacion de sentimiento en frances en produccion: el modelo alcanza 73,67-74,33 % en `sentiment-fr` y puede integrarse en pipelines de analisis de opiniones con inferencia en CPU o GPU segun la precision elegida.
- Moderacion de toxicidad en ingles y frances: con 97,67-98,33 % en `toxicity-en` y 89,00-90,00 % en `toxicity-fr`, es adecuado para filtros previos a publicacion en foros y comentarios.
- Triaje de tickets de soporte: las tareas `tickets-priority-en/de` (40,00-47,33 %) y `tickets-team-en/de` (31,00-40,00 %) permiten priorizar y enrutar tickets automaticamente; los porcentajes son moderados, por lo que conviene usarlo como senal auxiliar.
- Clasificacion zero-shot de imagenes en el navegador: con `q4f16` (2.284 MB) y WebGPU/WASM se puede ejecutar CIFAR-10/STL-10 con top-1 de 98-99 % directamente en el cliente, sin servidor.
- Despliegue edge en CPU: la variante `q4` (2.712 MB, 1.789 MB de memoria) esta pensada para CPU; su throughput medido es de 0,025 runs/s en un Intel i7-8700K, adecuado para tareas por lotes o de baja frecuencia.
- Clasificacion zero-shot multilingue de texto: el soporte de 16 idiomas permite construir clasificadores sin entrenamiento especifico, con la precision medida en `zeroshot-fr` (76,00-78,33 %) como referencia.
- Inferencia en GPU de consumo: `fp16` (6.772 MB) corre a 13,4 runs/s en una RTX 4070 Ti (12 GB), valido para servicios de clasificacion de baja latencia.
- Experimentacion con FP4: la variante `mxfp4` (424 MB, fidelidad 0,985 respecto a float32) esta destinada a GPUs con computo FP4; no incluye el componente `decide`, por lo que para esa tarea hay que usar `fp16`.

## Benchmarks y rendimiento

Resultados reportados en la model card (una ejecucion = una llamada de cada componente sobre entradas grabadas; medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Calidad (seleccion) | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 6.772 MB | sentiment-fr 73,67 %; toxicity-en 97,67 %; toxicity-fr 89,00 %; zeroshot-fr 78,00 %; CIFAR-10 top1 98,40 %; STL-10 top1 99,00 % | 13,4 runs/s (GPU) | 7.197 MB |
| q4f16 | 2.284 MB | sentiment-fr 74,33 %; toxicity-en 97,67 %; toxicity-fr 90,00 %; zeroshot-fr 76,00 %; CIFAR-10 top1 98,00 %; STL-10 top1 99,00 % | 11,9 runs/s (GPU) | 2.947 MB |
| q4 | 2.712 MB | sentiment-fr 74,33 %; toxicity-en 98,33 %; toxicity-fr 89,67 %; zeroshot-fr 78,33 %; CIFAR-10 top1 98,00 %; STL-10 top1 99,00 % | 0,025 runs/s (CPU) | 1.789 MB |
| mxfp4 | 424 MB | fidelidad a float32: 0,985 | no disponible | no disponible |

Resultados completos de clasificacion de tickets por precision:

| Precision | tickets-priority-de | tickets-priority-en | tickets-team-de | tickets-team-en |
|---|---|---|---|---|
| fp16 | 42,00 % | 47,00 % | 31,00 % | 37,67 % |
| q4f16 | 40,00 % | 47,33 % | 34,33 % | 40,00 % |
| q4 | 41,00 % | 47,00 % | 32,67 % | 38,67 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria por precision (proceso en carga ligera): fp16 7.197 MB; q4f16 2.947 MB; q4 1.789 MB; mxfp4 no medido (424 MB de pesos).
- GPU recomendadas: RTX 4070 Ti (12 GB) es la referencia medida; fp16 y q4f16 caben en GPUs consumer de 8-12 GB. q4f16 tambien corre en WebGPU y WASM. mxfp4 esta destinado a GPUs con computo FP4; TensorRT y CPU aparecen como destinos en la tabla.
- CPU: q4 y q4f16 pueden ejecutarse en CPU; con un Intel i7-8700K, q4 rinde 0,025 runs/s.
- Opciones de despliegue: ONNX Runtime 1.29 en Python, C++, C# y transformers.js; onnxruntime-web 1.30 o superior para WebGPU y WASM (importar `onnxruntime-web/webgpu` y crear la sesion con `executionProviders: ["webgpu"]`); TensorRT para mxfp4.
- Latencia y throughput: 13,4 runs/s (fp16, GPU), 11,9 runs/s (q4f16, GPU), 0,025 runs/s (q4, CPU i7-8700K). No hay datos de latencia por llamada ni de otras precisiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/d1-3B-ONNX | 3.000 M | no disponible | imagen-texto | lfm-open-license-v1.0 | ONNX (fp16, q4f16, q4, mxfp4) |
| LiquidAI/d1-3B | 3.000 M | no disponible | imagen-texto | lfm-open-license-v1.0 | pesos originales en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada. La unica comparacion directa posible es con el modelo base LiquidAI/d1-3B, del que este repositorio es una exportacion ONNX cuantizada.

## Limitaciones y advertencias
- El modelo esta orientado a decision y clasificacion, no a generacion libre de texto; no se documentan capacidades de razonamiento generativo, codigo o tool calling.
- La precision en tareas de tickets es baja (31,00-47,33 %), insuficiente como clasificador autonomo en produccion; debe usarse como senal auxiliar o combinarse con otros componentes.
- La variante `mxfp4` no incluye el componente `decide`; para esa tarea hay que usar `fp16`.
- `mxfp4` no tiene velocidad ni memoria medidas porque ONNX Runtime 1.29 no dispone de kernel para computar floats de 4 bits en la maquina de prueba; su calidad se midio decodificando los pesos a float16.
- Los grafos float32 de referencia no se publican; las precisiones disponibles se derivan de ellos y pueden presentar pequenas diferencias respecto al modelo original.
- La licencia lfm-open-license-v1.0 es de tipo "other"; deben revisarse sus terminos antes de uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion, longitud de contexto ni limitaciones por idioma mas alla de la lista de 16 idiomas soportados.
- El repositorio ocupa 19,5 GB, aunque cada programa solo carga la precision que necesita (un decoder fusionado o su par dividido, no ambos).
- La memoria indicada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.

## Enlaces
- Repositorio ONNX: https://huggingface.co/Younicorn/d1-3B-ONNX
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Licencia: https://huggingface.co/LiquidAI/d1-3B (enlace de licencia indicado en la model card)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
