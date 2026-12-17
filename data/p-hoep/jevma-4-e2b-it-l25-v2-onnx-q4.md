# p-hoep/jevma-4-E2B-it-L25-v2-ONNX-Q4

## Resumen

`jevma-4-E2B-it-L25-v2-ONNX-Q4` es la variante cuantizada a 4 bits en formato ONNX del modelo `Jevma-4-E2B-it-L25-v2`, desarrollado por el usuario `p-hoep`. Se trata de un modelo derivado de la familia Gemma 4 E2B, con 25 capas, disenado como un "System 1 decision model": en lugar de generar texto libre, produce una decision calibrada de una sola pasada sobre un conjunto arbitrario de opciones, con una cabeza de salida `EquivariantOptionHead` en `float32`.

El modelo incorpora innovaciones poco habituales para su tamano: 6 tokens de pausa latente, temperatura aprendida por prompt, truncado intermedio de contextos de 2048 o mas tokens y numero ilimitado de opciones de salida. Esta orientado a tareas de clasificacion, enrutado y toma de decisiones con requisitos de calibracion estricta (ECE y Brier bajos), y su empaquetado ONNX con soporte WebGPU permite ejecutarlo en navegador.

Su relevancia actual radica en que demuestra que un modelo de ~2B de parametros puede obtener 100% de precision en tareas faciles y ~82% en tareas originales del benchmark JevBench con una validez de esquema del 100%, todo ello con un tamano en disco de 2.02 GB y ejecutable mediante ONNX Runtime en entornos cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E2B, 25 capas, con cabeza de salida `EquivariantOptionHead` en float32 |
| Parametros totales | no disponible (la nomenclatura E2B sugiere ~2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048+ tokens (truncado intermedio) |
| Tipos de cuantizacion | 4 bits (ONNX-Q4) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una variante de 25 capas de la familia Gemma 4 E2B, adaptada como modelo de decision "System 1": en una sola pasada y sin generacion autoregresiva larga, emite una eleccion calibrada sobre un conjunto de opciones arbitrario. La cabeza `EquivariantOptionHead` se mantiene en `float32` para preservar la precision numerica de las probabilidades de salida, mientras que el cuerpo del modelo se cuantiza a 4 bits en ONNX.

Entre las innovaciones tecnicas destacadas en la model card se encuentran: 6 tokens de pausa latentes que actuan como mecanismo de computacion interna sin generar texto; temperatura aprendida por prompt, lo que permite una calibracion dependiente del contexto; truncado intermedio de contextos de 2048 o mas tokens; y soporte para un numero ilimitado de opciones de salida. El modelo se ha destilado sobre el dataset `SargeDev/jev-distill-corpus-v3`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Toma de decisiones calibrada de una sola pasada sobre conjuntos de opciones arbitrarios (sin limite de opciones).
- Salida con validez de esquema estricta (100% segun el benchmark JevBench).
- Estimacion de confianza calibrada por prompt mediante temperatura aprendida (ECE y Brier reportados).
- Manejo de contextos de 2048 o mas tokens con truncado intermedio.
- Capacidad de computacion interna mediante 6 tokens de pausa latente.
- Ejecucion en navegador mediante ONNX Runtime y WebGPU.
- Soporte para parafraseo de entradas (paraphrase accuracy reportada en JevBench).
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso mas alla de la decision de una pasada.

## Casos de uso

- Enrutado de consultas en sistemas RAG: el modelo puede recibir un prompt y un conjunto de rutas o herramientas candidatas y devolver la opcion mas probable con una probabilidad calibrada, gracias a su cabeza de salida en float32 y a la temperatura aprendida por prompt.
- Clasificacion de intenciones en asistentes conversacionales: con 2048+ tokens de contexto y soporte para un numero ilimitado de opciones, puede clasificar una intervencion del usuario entre decenas de intenciones sin necesidad de reentrenar la cabeza.
- Moderacion de contenido en el cliente: al ejecutarse en navegador via ONNX Runtime y WebGPU, permite clasificar texto sensible localmente sin enviar datos a un servidor, con un modelo de 2.02 GB.
- Filtrado de candidatos en pipelines de busqueda: puede puntuar y ordenar opciones (documentos, respuestas candidatas) en una sola pasada, aprovechando la calibracion para umbralizar decisiones.
- Evaluacion de calidad de respuestas generadas: dado un prompt y varias respuestas candidatas, el modelo elige la mejor con una probabilidad calibrada, util como juez ligero en pipelines de evaluacion.
- Toma de decisiones en agentes con pasos discretos: en lugar de generar texto, el agente puede consultar al modelo para elegir la siguiente accion entre un conjunto predefinido, reduciendo latencia y evitando errores de formato.
- Despliegue en dispositivos con recursos limitados: el empaquetado ONNX-Q4 de 2.02 GB y la ejecucion en WebGPU permiten integrarlo en aplicaciones web o entornos sin GPU dedicada.

## Benchmarks y rendimiento

Resultados oficiales de JevBench (`fstandhartinger/jevbench`) sobre 231 tareas publicas (48 easy, 72 original, 111 hard), evaluado en RTX 5090 con ONNX Runtime en CPU:

| Split | Accuracy | ECE (↓) | Brier (↓) | Paraphrase | p50 Latency | p95 Latency |
|---|---|---|---|---|---|---|
| easy | 100.00% | 0.0189 | 0.0055 | no disponible | 357.5 ms | 422.2 ms |
| original | 81.94% | 0.0464 | 0.2630 | 91.7% | 353.8 ms | 444.1 ms |
| hard | 47.75% | 0.1808 | 0.7129 | no disponible | 1703.0 ms | 7427.1 ms |

Validez de esquema estricta: 100.0%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano en disco es de 2.02 GB, por lo que la huella en memoria es del orden de 2-3 GB segun overhead del runtime.
- GPU recomendadas: la model card reporta benchmarks en RTX 5090 ejecutando ONNX Runtime en CPU (no en GPU); no se especifican otras GPU.
- Compatibilidad con GPU de consumo: no se documenta; el empaquetado ONNX con WebGPU sugiere que puede ejecutarse en navegadores con GPU integrada o dedicada, pero no hay mediciones publicadas.
- Opciones de despliegue: ONNX Runtime (CPU y WebGPU). El quickstart usa `python serve.py --model p-hoep/jevma-4-E2B-it-L25-v2-ONNX-Q4 --onnx --port 8000` con endpoint `/v1/systemone`.
- Latencia y throughput: p50 de 353.8 ms y p95 de 444.1 ms en el split original sobre RTX 5090 con ORT CPU; en el split hard, p50 de 1703.0 ms y p95 de 7427.1 ms.

## Comparativa con modelos similares

| Modelo | Hardware | Disco (GB) | easy Acc | original Acc | original ECE | original Para | hard Acc | orig p50 / p95 |
|---|---|---|---|---|---|---|---|---|
| jevma-4-E2B-it-L25-v2 | RTX 5090 | 6.28 | 100.00% | 84.72% | 0.0682 | 86.1% | 45.95% | 17.1 / 17.5 ms |
| jevma-4-E2B-it-L25-v2-MLX-4bit | Apple Silicon Metal | 1.78 | 100.00% | 80.56% | 0.0944 | 77.8% | 46.85% | 395.2 / 4035.6 ms |
| jevma-4-E2B-it-L25-v2-ONNX-Q4 (este) | RTX 5090 (ORT CPU) | 2.02 | 100.00% | 81.94% | 0.0464 | 91.7% | 47.75% | 353.8 / 444.1 ms |
| jevma-4-E2B-it-L25-v2-MLX-6bit | Apple Silicon Metal | 2.55 | 100.00% | 86.11% | 0.0828 | 83.3% | 43.24% | 380.4 / 4000.6 ms |
| jevma-4-E2B-it-L25-v2-MLX-8bit | Apple Silicon Metal | 3.32 | 100.00% | 83.33% | 0.0674 | 83.3% | 44.14% | 340.4 / 2866.1 ms |
| jevma-4-E2B-it-L25-v2-8bit | RTX 5090 | 5.06 | 100.00% | 83.33% | 0.0517 | 83.3% | 45.05% | 74.9 / 76.0 ms |
| jevma-4-E2B-it-L25-v2-4bit | RTX 5090 | 4.51 | 100.00% | 75.00% | 0.1058 | 88.9% | 40.54% | 27.8 / 28.4 ms |

La variante ONNX-Q4 ofrece el mejor ECE en el split original (0.0464) y la mejor precision de parafraseo (91.7%) de toda la familia, a costa de una latencia mayor que las variantes nativas en RTX 5090 (353.8 ms frente a 17.1 ms del modelo base). No se dispone de comparativas con modelos de otras familias.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta cobertura multilingue.
- El modelo esta disenado para toma de decisiones, no para generacion de texto libre; no debe usarse como LLM generativo general.
- En el split hard la precision cae al 47.75% y la calibracion empeora notablemente (ECE 0.1808, Brier 0.7129), lo que limita su uso en tareas complejas.
- La latencia p95 en el split hard alcanza 7427.1 ms, lo que puede ser problematica en aplicaciones interactivas.
- El benchmark se ha ejecutado con ONNX Runtime en CPU sobre RTX 5090, no en GPU; el rendimiento real en WebGPU o en otras GPU no esta documentado.
- No se especifican sesgos conocidos, riesgos de alucinacion ni detalles del dataset de destilacion (`SargeDev/jev-distill-corpus-v3`), por lo que no pueden evaluarse.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Gemma 4 E2B conviene verificar que se cumplen las condiciones de la licencia del modelo base.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-ONNX-Q4
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2
- Variante MLX 4bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-MLX-4bit
- Variante MLX 6bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-MLX-6bit
- Variante MLX 8bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-MLX-8bit
- Variante 8bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-8bit
- Variante 4bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-4bit
- Repositorio de codigo, notebooks y exportadores: https://github.com/P-Hoep/Jevma-2b
- Benchmark JevBench: https://huggingface.co/fstandhartinger/jevbench
- Dataset de destilacion: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
