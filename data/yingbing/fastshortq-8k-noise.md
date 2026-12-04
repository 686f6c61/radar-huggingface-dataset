# Yingbing/FastShortQ-8K-noise

## Resumen

FastShortQ-8K-noise es un ranker basado en redes neuronales de grafos (GNN) disenado para decidir la ubicacion jerarquica de bloques de KV-cache en inferencia de modelos Llama con contextos largos. Lo desarrolla el usuario Yingbing y se distribuye como un checkpoint independiente de 35 millones de parametros que no carga ni ejecuta el LLM en tiempo de inferencia; solo predice, para cada bloque de 16 tokens, una de cuatro capas de ubicacion (Drop, Disk, CPU o GPU) y una puntuacion continua de prioridad de 0 a 100.

El modelo parte de meta-llama/Llama-3.1-8B-Instruct como modelo base y hereda la licencia Llama 3.1 Community License. Su embedding compacto de tokens (256 dimensiones) se inicializo a partir de una proyeccion aleatoria de la tabla de embeddings de Llama 3.1 8B, y se entreno mediante destilacion de conocimiento desde un profesor de mayor capacidad. La innovacion principal es que la ubicacion del KV-cache se condiciona a la pregunta del usuario y a la estructura del grafo de recuperacion, en lugar de depender solo de heuristicas de recencia o frecuencia.

Es relevante para quienes despliegan Llama 3.1 8B con contextos de hasta 8K tokens y necesitan gestionar la memoria del KV-cache de forma selectiva: el ranker permite retener en GPU solo una fraccion pequena de bloques y desplazar el resto a CPU o disco. No obstante, el propio autor advierte que se trata de una evaluacion de investigacion en dominio y que no constituye una validacion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraphSAGE de dos capas con atencion question-to-block (ShortQ) y cross-attention sobre grafo; pooling mean/max sobre bloques de 16 tokens |
| Parametros totales | 35.048.489 (35,0 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens de entrada (maximo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | PyTorch (`model.pt` con `state_dict` y `config`) |

## Arquitectura y entrenamiento

El modelo es un ranker independiente, no un LLM. Procesa IDs de tokens del tokenizer de Llama 3.1 (hasta 8.192 tokens) junto con representaciones de nodos del grafo (`node_repr`, 256 dimensiones), IDs de nodos recuperados, puntuaciones de recuperacion y caracteristicas posicionales. El embedding compacto de tokens de 256 dimensiones se inicializo desde una proyeccion aleatoria de la tabla de embeddings de Llama 3.1 8B. Sobre esa representacion se aplica pooling mean/max sobre bloques de 16 tokens, seguido de un encoder GraphSAGE de dos capas, atencion question-to-block y cross-attention entre pregunta y nodos del grafo. La salida son logits de cuatro niveles (Drop, Disk, CPU, GPU) y una puntuacion continua de prioridad calibrada entre 0 y 100, con una calibracion residual de prioridad de 0,25.

El entrenamiento se basa en destilacion de conocimiento desde un profesor, sobre un dataset derivado de 2WikiMultiHopQA con contextos de 8K. El objetivo de prioridad usa bandas de puntuacion alineadas con los niveles, respetando el orden del profesor dentro de cada banda. El entrenamiento incluye permutacion completa de pasajes, preservando los bloques de pregunta, el orden de bloques dentro de cada pasaje y el orden de tokens dentro de cada bloque. La codificacion posicional es local al pasaje y invariante al orden global de pasajes, lo que hace que el modelo no dependa de la posicion global de cada pasaje en el contexto.

## Capacidades

- Prediccion de nivel de ubicacion de KV-cache en cuatro categorias: Drop, Disk, CPU y GPU.
- Prediccion de una puntuacion continua de prioridad de retencion (0 a 100) por bloque de 16 tokens.
- Condicionamiento a la pregunta del usuario: la atencion question-to-block ajusta la prioridad segun la relevancia para la consulta.
- Integracion de caracteristicas de grafo: representaciones de nodos, IDs de nodos recuperados, puntuaciones de recuperacion y margenes de recuperacion.
- Alineacion exacta bloque-nodo con caracteristicas de confianza de recuperacion.
- Invariancia al orden global de pasajes, gracias a la codificacion posicional local al pasaje.
- Inferencia sin dependencia de Llama: el estudiante no carga ni ejecuta el LLM.
- Soporte de presupuestos de GPU ajustables: la puntuacion continua permite fijar un porcentaje de GPU y seleccionar los bloques con mayor prioridad.

## Casos de uso

- Gestion de KV-cache en despliegues de Llama 3.1 8B con contextos largos: el ranker decide que bloques de 16 tokens se mantienen en GPU, se mueven a CPU, se escriben en disco o se descartan, reduciendo la presion de VRAM en inferencia con ventanas de hasta 8K tokens.
- Sistemas RAG con recuperacion multi-salto: al condicionar la prioridad a la pregunta y a los nodos recuperados, el modelo puede priorizar los pasajes y bloques mas relevantes para la consulta, lo que encaja con flujos de 2WikiMultiHopQA y similares.
- Servidores de inferencia con presupuesto de memoria fijo: fijando un presupuesto de GPU del 5 % o del 10 %, el ranker ofrece curvas de precision/recall documentadas (76,31 %/68,99 % y 49,14 %/88,54 % respectivamente) que permiten calibrar el compromiso entre memoria y calidad.
- Optimizacion de latencia en atencion con contexto largo: al mantener en GPU solo los bloques de mayor prioridad, se reduce el volumen de KV-cache leido en cada paso de decodificacion, lo que puede disminuir la latencia de atencion.
- Investigacion sobre politicas de gestion de cache: el checkpoint sirve como baseline reproducible para comparar heuristicas de recencia, frecuencia o atencion frente a una politica aprendida y condicionada a la pregunta.
- Preprocesado offline de trazas de recuperacion: el modelo puede ejecutarse por lotes sobre trazas de preguntas y pasajes para generar etiquetas de prioridad que alimenten sistemas de gestion de cache o analisis de sensibilidad.
- Evaluacion de robustez al orden de pasajes: al ser invariante al orden global, permite analizar como afecta la permutacion de pasajes a la retencion de cache sin reentrenar el ranker.

## Benchmarks y rendimiento

Resultados sobre la particion de test de 100 preguntas del dataset derivado de 2WikiMultiHopQA con 8K de contexto (evaluacion en dominio; los bloques de test comparten el grafo del dataset con el split de entrenamiento).

| Metrica de cuatro niveles | Resultado en test |
|---|---:|
| Precision de bloque | 82,83 % |
| Macro-F1 | 77,82 % |
| Precision de niveles adyacentes | 98,51 % |
| F1 Drop | 92,17 % |
| F1 Disk | 71,66 % |
| F1 CPU | 75,96 % |
| Precision GPU | 65,45 % |
| Recall GPU | 78,74 % |
| F1 GPU | 71,48 % |

| Metrica de puntuacion continua | Resultado en test |
|---|---:|
| Error absoluto medio sobre objetivo 0-100 | 10,33 |
| Precision de ordenacion por pares | 81,74 % |

| Presupuesto de GPU solicitado | Precision | Recall |
|---:|---:|---:|
| 2 % | 86,99 % | 31,41 % |
| 5 % | 76,31 % | 68,99 % |
| 7,5 % | 61,31 % | 82,83 % |
| 10 % | 49,14 % | 88,54 % |
| 15 % | 34,66 % | 93,43 % |

Los resultados con pasajes barajados son identicos a los limpios en cuatro niveles (82,83 % de precision y 71,48 % de F1 GPU). Con presupuesto de GPU del 5 %, la precision/recall con barajado es 75,92 %/68,64 %, lo que confirma la invariancia al orden global de pasajes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 35 M de parametros, el checkpoint en `model.pt` ocupa aproximadamente 0,3 GB en el repositorio, por lo que la inferencia en precision completa requiere del orden de 0,15-0,3 GB solo para pesos, mas activaciones y representaciones de nodos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente para el ranker por si solo (por ejemplo, RTX 3060, RTX 4090); el requisito dominante lo impone el LLM Llama 3.1 8B cuyo KV-cache se gestiona, no el ranker.
- Cabe en GPU consumer: si, el ranker cabe holgadamente en cualquier GPU consumer con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: el checkpoint se carga con PyTorch y el paquete `fast_shortq_distill` (clase `FastShortQStudent`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de ranking de KV-cache en la informacion proporcionada. Como referencia de categoria, se compara con el modelo base del que deriva y con heuristicas habituales de gestion de cache:

| Modelo / enfoque | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| FastShortQ-8K-noise | 35,0 M | 8.192 tokens | GNN + atencion condicionada a pregunta | llama3.1 |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128K tokens (modelo base) | LLM generativo | llama3.1 |
| Heuristica de recencia (referencia) | 0 | no aplica | Retencion por posicion | no aplica |
| Heuristica de frecuencia (referencia) | 0 | no aplica | Retencion por conteo de accesos | no aplica |

No se han publicado comparaciones directas con otros rankers de KV-cache en la informacion disponible.

## Limitaciones y advertencias

- Evaluacion en dominio: el test comparte el grafo del dataset con el split de entrenamiento, por lo que los resultados no garantizan generalizacion fuera de distribucion.
- No es una validacion de produccion: el autor indica explicitamente que la calidad de respuesta extremo a extremo, la latencia, el ahorro de memoria y el comportamiento fuera de distribucion deben medirse antes de desplegar.
- Dependencia de caracteristicas de grafo: el modelo espera representaciones de nodos, IDs de nodos recuperados y puntuaciones de recuperacion; sin ese pipeline de recuperacion no puede funcionar.
- Longitud maxima de 8.192 tokens: no se documenta soporte para contextos mayores.
- Idiomas soportados no documentados; el tokenizer es el de Llama 3.1, pero no se especifica cobertura linguistica del entrenamiento.
- Riesgo de alucinacion no aplica en el sentido generativo (no genera texto), pero si existe riesgo de asignacion erronea de niveles, con precision GPU del 65,45 % en el umbral de cuatro niveles.
- Restricciones de licencia: uso y redistribucion sujetos a la Llama 3.1 Community License, que impone condiciones adicionales para uso comercial y requiere cumplir la politica de uso aceptable de Meta.
- Sin datos de cuantizacion: no se documentan versiones GGUF, AWQ, GPTQ ni INT8/INT4, lo que limita el despliegue en entornos con requisitos estrictos de memoria.
- Sin integracion documentada con frameworks de serving: no hay soporte declarado para vLLM, TGI, llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yingbing/FastShortQ-8K-noise
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
- Politica de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy/
- Dataset de referencia 2WikiMultiHopQA: https://huggingface.co/datasets/xanhho/2WikiMultihopQA
- Paper GraphSAGE: https://arxiv.org/abs/1706.02216
