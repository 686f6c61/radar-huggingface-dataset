# p-hoep/jevma-4-E2B-it-L25-v2-ONNX-Q4

## Resumen

jevma-4-E2B-it-L25-v2-ONNX-Q4 es una compilacion cuantizada a 4 bits en formato ONNX del modelo p-hoep/jevma-4-E2B-it-L25-v2, disenada especificamente para ejecutarse en el navegador mediante WebGPU con ONNX Runtime. El modelo base es un derivado de Gemma 4 E2B de 25 capas, concebido como un "System 1 decision model": un modelo de decision de una sola pasada, calibrado, que elige entre un conjunto ilimitado de opciones en lugar de generar texto libre. Incorpora una cabeza de salida equivariante (EquivariantOptionHead) en float32, 6 tokens de pausa latentes, temperatura aprendida por prompt y truncado de contexto por el medio a partir de 2048 tokens.

El modelo resuelve un problema muy concreto: tomar decisiones estructuradas y calibradas (con probabilidades bien ajustadas) en escenarios de baja latencia, con validacion estricta de esquema. Su interes actual reside en que demuestra un pipeline completo de cuantizacion ONNX-Q4 para despliegue en navegador, con un tamano en disco de 2,02 GB y latencias p50 en el rango de 67 a 146 ms segun la dificultad de la tarea.

La relevancia practica es doble: por un lado, ofrece una alternativa ligera (2,02 GB frente a los 6,28 GB de la variante bf16) que mantiene una precision competitiva en el split "original" (80,56 % frente a 84,72 % del modelo insignia); por otro, valida el patron de ejecucion local en el cliente sin dependencia de servidores. La licencia Apache 2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E2B, 25 capas, con EquivariantOptionHead (float32) y 6 tokens de pausa latentes |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 2048+ tokens con truncado por el medio |
| Tipos de cuantizacion | ONNX Q4 (4 bits); el repo contiene unicamente esta variante |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (runtime ONNX Runtime / WebGPU) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 25 capas derivado de la familia Gemma 4 E2B, adaptado como modelo de decision de una sola pasada (single-pass). En lugar de generar texto autoregresivamente, evalua un conjunto de opciones y produce una distribucion de probabilidad sobre ellas mediante una cabeza de salida equivariante (EquivariantOptionHead) en float32. Esta cabeza es invariante al orden y al numero de opciones, lo que permite manejar un numero ilimitado de alternativas sin reentrenamiento. El modelo incorpora 6 tokens de pausa latentes que actuan como paso de computo intermedio antes de emitir la decision, y una temperatura aprendida por prompt que ajusta la calibracion de forma individualizada.

El entrenamiento se apoya en el corpus de destilacion SargeDev/jev-distill-corpus-v3, segun los metadatos del repositorio. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica mas destacable es la calibracion single-pass con validacion estricta de esquema (100 % de validez de esquema reportada en JevBench) y el truncado de contexto por el medio, que conserva informacion del inicio y del final del prompt descartando la parte central. La compilacion ONNX-Q4 traslada estas capacidades a WebGPU para ejecucion en navegador.

## Capacidades

- Decision estructurada de una sola pasada entre un conjunto ilimitado de opciones, con salida calibrada (probabilidades y metricas ECE/Brier reportadas).
- Validacion estricta de esquema: 100 % de validez estricta de esquema en las 231 tareas publicas de JevBench.
- Calibracion por prompt mediante temperatura aprendida, con ECE de 0,0190 en el split easy y 0,0557 en original.
- Manejo de contextos de 2048+ tokens con truncado por el medio.
- Ejecucion en navegador mediante ONNX Runtime y WebGPU, sin backend dedicado.
- Robustez ante parafraseo: 88,9 % en el split original de JevBench.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Clasificacion y enrutamiento en el cliente: el modelo puede decidir entre categorias o rutas de un flujo web directamente en el navegador, sin llamada a servidor, gracias a su ejecucion WebGPU y su latencia p50 de 68 ms en tareas original.
- Formularios y asistentes con validacion de esquema: al garantizar 100 % de validez estricta de esquema, encaja en pipelines donde la salida debe cumplir un contrato JSON o una estructura fija antes de procesarse.
- Toma de decisiones con incertidumbre calibrada: sus metricas ECE y Brier permiten usar las probabilidades de salida para umbrales de confianza, por ejemplo para derivar casos dudosos a revision humana.
- Moderacion y triaje local: la ejecucion en el navegador permite filtrar o clasificar contenido sin enviar datos a un servidor, util en entornos con requisitos de privacidad.
- Sistemas de recomendacion de opciones: la cabeza equivariante admite un numero ilimitado de alternativas, por lo que puede puntuar y seleccionar entre catalogos variables sin reentrenamiento.
- Prototipado rapido de agentes de decision: la variante ONNX-Q4 de 2,02 GB permite iterar en local y desplegar demos web con latencias de decenas de milisegundos en el split easy (67,3 ms p50).
- Evaluacion de calibracion en produccion: util para equipos que necesitan medir y ajustar la confianza de un clasificador desplegado en el cliente con un coste de infraestructura minimo.

## Benchmarks y rendimiento

Resultados oficiales en JevBench (231 tareas publicas: 48 easy, 72 original, 111 hard), con 100,0 % de validez estricta de esquema:

| Split | Precision | ECE (menor es mejor) | Brier (menor es mejor) | Parafraseo | Latencia p50 |
|---|---|---|---|---|---|
| easy | 100,00 % | 0,0190 | 0,0055 | no disponible | 67,3 ms |
| original | 80,56 % | 0,0557 | 0,2614 | 88,9 % | 68,0 ms |
| hard | 48,65 % | 0,2114 | 0,7152 | no disponible | 146,5 ms |

Comparativa dentro de la familia L25-v2:

| Variante | Disco (GB) | Precision easy | ECE easy | Precision original | ECE original | Parafraseo original | Precision hard | Brier hard | p50 original (ms) |
|---|---|---|---|---|---|---|---|---|---|
| bf16 (insignia, CUDA) | 6,28 | 100,00 % | 0,0171 | 84,72 % | 0,0703 | 86,1 % | 45,95 % | 0,7325 | 55,2 |
| 8-bit INT8 (CUDA) | 5,06 | 100,00 % | 0,0197 | 81,94 % | 0,0619 | 80,6 % | 45,95 % | 0,7280 | 231,4 |
| 4-bit NF4 (CUDA) | 4,51 | 100,00 % | 0,0367 | 75,00 % | 0,0975 | 88,9 % | 41,44 % | 0,7485 | 90,9 |
| ONNX-Q4 (WebGPU) | 2,02 | 100,00 % | 0,0190 | 80,56 % | 0,0557 | 88,9 % | 48,65 % | 0,7152 | 68,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano en disco es de 2,02 GB, por lo que la huella en memoria es del orden de esa cifra mas el overhead del runtime.
- GPU recomendadas: no se especifican modelos concretos; el destino principal es WebGPU en navegador, por lo que se apoya en la GPU integrada o dedicada del cliente.
- Compatibilidad con GPU de consumo: el objetivo declarado es ejecucion en navegador via WebGPU, lo que incluye GPU integradas y dedicadas de consumo que soporten WebGPU; no se detallan modelos verificados.
- Opciones de despliegue: ONNX Runtime con backend WebGPU; el quickstart oficial usa `python serve.py --model p-hoep/jevma-4-E2B-it-L25-v2-ONNX-Q4 --onnx --port 8000`. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia estimada: p50 de 67,3 ms (easy), 68,0 ms (original) y 146,5 ms (hard) segun JevBench. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (original) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jevma-4-E2B-it-L25-v2-ONNX-Q4 | no disponible | 2048+ (truncado por el medio) | 80,56 % | Apache 2.0 | Hugging Face (2,02 GB) |
| jevma-4-E2B-it-L25-v2 (bf16) | no disponible | 2048+ | 84,72 % | Apache 2.0 | Hugging Face (6,28 GB) |
| jevma-4-E2B-it-L25-v2-8bit | no disponible | 2048+ | 81,94 % | Apache 2.0 | Hugging Face (5,06 GB) |
| jevma-4-E2B-it-L25-v2-4bit | no disponible | 2048+ | 75,00 % | Apache 2.0 | Hugging Face (4,51 GB) |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada; la comparativa se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- El modelo esta disenado para decision estructurada, no para generacion de texto libre; no debe emplearse como modelo conversacional general.
- Precision limitada en tareas dificiles: 48,65 % en el split hard y ECE de 0,2114, lo que indica calibracion deficiente en ese regimen.
- Idiomas: unicamente ingles; no se documenta soporte de castellano ni de otros idiomas.
- Contexto limitado a 2048+ tokens con truncado por el medio, lo que puede descartar informacion central relevante en prompts largos.
- Sesgos conocidos: no disponible; la model card no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: no aplica en el mismo sentido que en modelos generativos, pero la calibracion en el split hard sugiere decisiones erroneas con confianza excesiva.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no obstante, al derivar de Gemma 4 E2B conviene verificar las condiciones de la licencia del modelo base original.
- Despliegue en navegador dependiente de WebGPU: la disponibilidad y el rendimiento varian segun el navegador y la GPU del cliente.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; se trata de una publicacion muy reciente y sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-ONNX-Q4
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2
- Variante 8-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-8bit
- Variante 4-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-4bit
- Repositorio de codigo, notebooks y exportadores: https://github.com/P-Hoep/Jevma-2b
- Dataset de destilacion: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Benchmark JevBench: https://huggingface.co/fstandhartinger/jevbench
