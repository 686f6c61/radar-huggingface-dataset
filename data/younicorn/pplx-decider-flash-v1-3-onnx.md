# Younicorn/pplx-decider-flash-v1.3-ONNX

## Resumen

pplx-decider-flash-v1.3-ONNX es una distribucion en formato ONNX del modelo perplexity-ai/pplx-decider-flash-v1.3, publicado por el usuario Younicorn bajo licencia Apache-2.0. No se trata de un modelo nuevo, sino de una conversion y cuantizacion del modelo base de Perplexity AI, empaquetada con multiples precisiones (fp16, fp8, q4 y q8f16) en un unico repositorio para que cualquier programa compatible con ONNX Runtime pueda cargarlas directamente.

El modelo base pplx-decider-flash-v1.3 parece orientado a tareas de clasificacion y decision (sentiment, prioridad de tickets, asignacion de equipo, toxicidad, zero-shot), a juzgar por las metricas publicadas en la model card. El repositorio ONNX ocupa 22,2 GB e incluye grafos separados por componente y precision, con los pesos externos almacenados junto a cada grafo en ficheros `*.onnx_data`.

La relevancia de esta publicacion es practica: ofrece una via de despliegue multiplataforma (Python, C++, C#, transformers.js, WebGPU, wasm) con precisiones que van desde fp16 en GPU hasta q4 en CPU, lo que permite ejecutar el modelo en hardware muy diverso sin depender del ecosistema PyTorch. La informacion disponible sobre arquitectura, parametros y contexto del modelo base es muy limitada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, no confirmado en la informacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), q4 (4-bit pesos, computo float32), q8f16 (8-bit pesos, computo float16) |
| Idiomas soportados | no disponible (la model card solo menciona evaluaciones en en, fr y de) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos `onnx/{componente}_{precision}.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la model card proporcionada. El repositorio es una conversion a ONNX del modelo perplexity-ai/pplx-decider-flash-v1.3, con grafos float32 de referencia (no publicados) a partir de los cuales se generan las precisiones fp16, fp8, q4 y q8f16. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el empaquetado multi-precision en un solo repositorio y la verificacion de calidad por precision mediante dos criterios: la metrica propia de cada tarea en cada dataset y la "fidelidad a float32" (similitud coseno de las salidas respecto al grafo float32 en entradas reales). Segun la model card, las variantes que perdian calidad fueron eliminadas y no se listan. Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones solo-CPU.

## Capacidades

- Clasificacion de sentimiento (evaluada en frances, con score del 79,33 % en fp16).
- Clasificacion de prioridad de tickets (evaluada en aleman e ingles).
- Clasificacion de asignacion de equipo para tickets (aleman e ingles).
- Deteccion de toxicidad (ingles y frances, con scores superiores al 97 % en fp16).
- Clasificacion zero-shot (frances, score del 84,00 % en fp16).
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y wasm.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Moderacion de contenido: el modelo puede clasificar toxicidad en ingles y frances con scores superiores al 97 % (fp16), lo que lo hace adecuado para filtrar comentarios en plataformas comunitarias antes de su publicacion.
- Triage de tickets de soporte: la clasificacion de prioridad de tickets (aleman e ingles) permite enrutar automaticamente incidencias a colas de alta o baja prioridad, reduciendo el tiempo de primera respuesta.
- Asignacion automatica de tickets a equipos: la tarea de clasificacion tickets-team permite dirigir cada incidencia al equipo responsable (por ejemplo, facturacion, infraestructura o atencion al cliente) sin intervencion manual.
- Analisis de sentimiento en redes sociales: con soporte para frances y un score del 79,33 % en fp16, se puede integrar en pipelines de monitorizacion de marca para agregar la percepcion de los usuarios.
- Clasificacion zero-shot de textos no etiquetados: la tarea zeroshot-fr (84,00 % en fp16) permite categorizar documentos nuevos sin reentrenamiento, util para clasificar correos o formularios entrantes.
- Despliegue en entornos sin GPU: la precision q4 (4.447 MB, solo CPU) permite ejecutar el modelo en servidores sin acelerador, adecuado para procesamiento por lotes de bajo coste o entornos edge.
- Integracion en aplicaciones web del lado del cliente: las precisiones fp16 (WebGPU) y q8f16 (wasm) permiten ejecutar la inferencia en el navegador, util para clasificar texto sin enviar datos a un servidor.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Sentiment-fr | Tickets-priority-de | Tickets-priority-en | Tickets-team-de | Tickets-team-en | Toxicity-en | Toxicity-fr | Zeroshot-fr | Velocidad | VRAM |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fp16 | 8.418 MB | GPU, WebGPU | 79,33 % | 41,67 % | 45,33 % | 26,00 % | 28,67 % | 98,33 % | 97,00 % | 84,00 % | 18,7 items/s | 9.324 MB |
| fp8 | 4.216 MB | CUDA, TensorRT | 79,33 % | 42,67 % | 45,00 % | 27,00 % | 29,00 % | 98,00 % | 97,00 % | 83,67 % | no disponible | no disponible |
| q4 | 4.447 MB | CPU | 79,00 % | 45,67 % | 48,00 % | 25,00 % | 28,00 % | 97,00 % | 96,00 % | 81,00 % | no disponible | no disponible |
| q8f16 | 5.071 MB | GPU, wasm | 79,67 % | 42,00 % | 45,33 % | 27,00 % | 29,00 % | 98,33 % | 97,33 % | 84,00 % | 25,9 items/s | 9.297 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores corresponden a tareas de clasificacion propias del modelo base.

## Requisitos de hardware

- VRAM: 9.324 MB en fp16 y 9.297 MB en q8f16 (medidos en RTX 4070 Ti). fp8 y q4 no tienen cifra de VRAM publicada.
- GPU recomendadas: RTX 4070 Ti (12 GB) es el hardware de referencia; cabe en cualquier GPU consumer con 12 GB o mas para fp16 y q8f16. fp8 requiere soporte CUDA o TensorRT con FP8.
- GPU consumer: si, en fp16 y q8f16 cabe en tarjetas de 12 GB como la RTX 4070 Ti. q4 esta pensado para CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, wasm, TensorRT (para fp8). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 18,7 items/s en fp16 y 25,9 items/s en q8f16 (medias sobre los datasets, RTX 4070 Ti). Sin datos para fp8 y q4.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos del modelo base que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al tratarse de un clasificador de toxicidad y sentimiento, es previsible que herede sesgos de sus datos de entrenamiento, pero no hay datos publicados.
- Riesgo de alucinacion: no aplica de forma directa si el modelo se usa solo para clasificacion, pero no hay informacion sobre su comportamiento en generacion.
- Cobertura idiomatica limitada en las evaluaciones: solo se miden en, fr y de; no hay datos de espanol ni de otros idiomas.
- Las metricas de calidad son especificas de tareas de clasificacion y no deben interpretarse como rendimiento general del modelo.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar las condiciones del modelo original de Perplexity AI.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad a float32 sin el modelo original.
- El repositorio tiene solo 2 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.
- El autor del repositorio (Younicorn) no es el desarrollador del modelo base; la calidad de la conversion no esta avalada por Perplexity AI.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/pplx-decider-flash-v1.3-ONNX
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
