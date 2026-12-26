# Xylolabs/bge-reranker-v2-m3-CoreML

## Resumen

bge-reranker-v2-m3-CoreML es una conversion a Core ML del reranker multilingue BAAI/bge-reranker-v2-m3, publicada por Xylolabs. El modelo original es un cross-encoder basado en XLM-RoBERTa que puntua pares (consulta, pasaje) devolviendo un logit de relevancia, y se usa como segunda etapa en pipelines de recuperacion (RAG, busqueda) para reordenar los candidatos devueltos por un retriever. Esta version empaqueta los pesos en int8 (564 MB) y compila para el Neural Engine de los chips Apple Silicon.

El interes practico es la eficiencia en hardware de consumo: en un Mac mini con Apple M4 ejecuta 28 ms por par (media sobre pares de 54 a 512 tokens) con 179 mJ por par, aproximadamente el 23 % de la energia del CPU y el 16 % de la del GPU en la misma tarea, manteniendo la precision del modelo original (nDCG@10 de 82,41 en Ko-StrategyQA y 71,86 en SciFact frente a 82,42 y 71,59 del FP32). Es relevante para quienes despliegan RAG local en macOS sin GPUs dedicadas ni servidores.

La ficha cubre la version Core ML de Xylolabs; los datos de arquitectura y entrenamiento del modelo base se indican cuando estan disponibles y se marcan como no disponibles en caso contrario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer basado en XLM-RoBERTa (modelo base BAAI/bge-reranker-v2-m3) |
| Parametros totales | no disponible (el repo pesa 0,6 GB con pesos int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Hasta 512 tokens por par; el truncado se aplica solo al pasaje |
| Tipos de cuantizacion | int8 (pesos del paquete Core ML); existe tambien una build separada FP16 para GPU |
| Idiomas soportados | Multilingue (segun el modelo base); la model card de la conversion no lista idiomas concretos |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete Core ML (.mlpackage/.mlmodelc) con tokenizer.json para la tokenizacion |

## Arquitectura y entrenamiento

El modelo es un reranker de tipo cross-encoder: recibe conjuntamente la consulta y un pasaje tokenizados, con IDs enteros (`ids`, int32, relleno con 1) y una mascara FP16 (`hide`, 0 para tokens y -10000 para padding), y devuelve un unico logit de relevancia (`score`, FP16). La conversion expone cinco funciones (`s64`, `s128`, `s256`, `s384` y `s512`) que comparten un mismo conjunto de pesos y seleccionan la ventana de secuencia mas pequena que contiene el par, lo que reduce tiempo y energia en pares cortos. Los pares mas largos de 512 tokens se truncan solo en el pasaje.

Sobre el entrenamiento del modelo base (composicion del dataset, numero de tokens, uso de RLHF o DPO) no hay informacion en la model card de esta conversion. La innovacion destacable de este paquete es el despliegue: ejecucion en el Neural Engine de Apple Silicon con pesos int8 y ventanas dinamicas, sin perdida medible de precision frente al FP32 original en los dos conjuntos evaluados. Requiere macOS 15 o superior y la primera ejecucion tarda entre uno y dos minutos por la compilacion para el Neural Engine; las siguientes arrancan en unos 2 segundos y necesitan otros 0,6 GB para la copia compilada.

## Capacidades

- Puntuacion de relevancia de pares (consulta, pasaje) como logit, para reordenar resultados de un retriever.
- Reranking multilingue heredado de BAAI/bge-reranker-v2-m3 (los idiomas concretos no se detallan en la card).
- Procesamiento de pares de hasta 512 tokens con cinco ventanas de longitud (64, 128, 256, 384 y 512 tokens).
- Inferencia en el Neural Engine de Apple Silicon con seleccion explicita de unidades de computo (`.cpuAndNeuralEngine` en Swift).
- Ejecucion tambien en CPU y GPU, con metricas comparadas de tiempo y energia para cada ruta.
- Flujo de uso programatico: script `rerank.py` que descarga el paquete y el tokenizer y devuelve los pasajes ordenados de mayor a menor puntuacion.
- No es un modelo generativo: no soporta tool calling, agentes ni generacion de texto.

## Casos de uso

- RAG local en macOS: integrar el reranker como segunda etapa despues de un retriever (BM25 o embeddings) en una aplicacion de escritorio Apple Silicon, reordenando los 20 mejores candidatos por consulta con 28 ms por par en el Neural Engine.
- Busqueda semantica en dispositivos de consumo: reordenar resultados de un indice local sin servidor GPU, aprovechando el consumo de 179 mJ por par frente a 1.154 mJ de una build FP16 en GPU.
- Asistentes personales offline: puntuar fragmentos de documentos del usuario para decidir que contexto enviar a un LLM generativo, manteniendo los datos en el dispositivo.
- Filtrado de FAQ y soporte tecnico: dado un corpus de respuestas, seleccionar la mas relevante para cada consulta entrante antes de mostrarla o de pasarla a un modelo de generacion.
- Evaluacion de calidad de recuperacion en desarrollo: usar el logit como senal para medir y comparar estrategias de chunking o de retrieval con nDCG@10 en conjuntos como SciFact.
- Procesamiento por lotes en portatiles: reordenar cientos de pares en una sesion tras el arranque inicial de 2 segundos, con latencias por par de 5 ms (hasta 64 tokens) a 53 ms (385 a 512 tokens).
- Prototipado rapido con agentes de programacion: el prompt de la card permite a un agente descargar y ejecutar el paquete siguiendo las instrucciones de inicio.

## Benchmarks y rendimiento

Metrica: nDCG@10 tras reordenar 20 pasajes por consulta. Mediciones en un Mac mini con Apple M4 y macOS 27.3, un par cada vez; solo el original se ejecuto en un servidor.

| Build | Ejecucion | Ko-StrategyQA | SciFact | Tiempo por par | Energia por par |
|---|---|---:|---:|---:|---:|
| Original, FP32 | Servidor GPU | 82,42 | 71,59 | no disponible | no disponible |
| Este paquete, int8 | Neural Engine | 82,41 | 71,86 | 28 ms | 179 mJ |
| Este paquete, int8 | CPU | 82,39 | 71,71 | 75 ms | 779 mJ |
| Build separada FP16 | GPU | 82,42 | 71,60 | 65 ms | 1.154 mJ |

Tiempos y energia en el Neural Engine segun la longitud del par (medias sobre 40 pares de 54 a 512 tokens; la energia es la estimacion del propio chip, incluye potencia en reposo y excluye la carga):

| Tokens en el par | Hasta 64 | 65 a 128 | 129 a 256 | 257 a 384 | 385 a 512 |
|---|---:|---:|---:|---:|---:|
| Tiempo | 5 ms | 7 ms | 20 ms | 33 ms | 53 ms |
| Energia | 40 mJ | 64 mJ | 135 mJ | 210 mJ | 325 mJ |

## Requisitos de hardware

- Hardware: Apple Silicon con macOS 15 o posterior; el paquete esta compilado para el Neural Engine.
- Almacenamiento: 0,6 GB para el paquete descargado y otros 0,6 GB para la copia compilada.
- Memoria: no se especifica un requisito de RAM en la card; el peso int8 del paquete es de 564 MB.
- VRAM dedicada: no aplica; la ejecucion es en memoria unificada de Apple Silicon.
- GPU recomendadas: no hay GPU CUDA soportada; las rutas disponibles son Neural Engine, CPU y GPU integrada de Apple Silicon.
- Cabida en hardware de consumo: si, en cualquier Mac con Apple Silicon; las cifras publicadas corresponden a un Mac mini con M4.
- Opciones de despliegue: Core ML / coremltools con Python (`coremltools`, `tokenizers`, `numpy`, `huggingface_hub`) y llamada nativa en Swift. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 28 ms por par de media en Neural Engine; 75 ms en CPU; 65 ms en GPU (build FP16). Por ventana, de 5 a 53 ms en Neural Engine.
- Rankine/arranque: primera ejecucion de 1 a 2 minutos (compilacion); arranques posteriores de unos 2 segundos.
- Nota de integracion: en Python hay que mantener vivas las matrices de entrada hasta terminar todas las llamadas; con varias funciones en uso, liberar las entradas provoca un cierre del proceso.

## Comparativa con modelos similares

| Aspecto | Este paquete (int8, Neural Engine) | Original BAAI/bge-reranker-v2-m3 (FP32) | Build separada FP16 (GPU) |
|---|---|---|---|
| Formato | Core ML | Pesos originales del modelo base | Core ML FP16 |
| Hardware | Apple Silicon, Neural Engine/CPU/GPU | Servidor GPU | GPU integrada de Apple Silicon |
| Ko-StrategyQA (nDCG@10) | 82,41 (NE), 82,39 (CPU) | 82,42 | 82,42 |
| SciFact (nDCG@10) | 71,86 (NE), 71,71 (CPU) | 71,59 | 71,60 |
| Tiempo por par | 28 ms (NE), 75 ms (CPU) | no disponible | 65 ms |
| Energia por par | 179 mJ (NE), 779 mJ (CPU) | no disponible | 1.154 mJ |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |

No se dispone de datos en la informacion proporcionada para comparar con otros rerankers de la misma categoria (por ejemplo, otros cross-encoders multilingues), por lo que esa comparacion se marca como no disponible.

## Limitaciones y advertencias

- Exclusion de plataforma: solo funciona en Apple Silicon con macOS 15 o superior; no hay soporte para Linux, Windows ni GPUs CUDA en este paquete.
- Contexto limitado: los pares se truncan a 512 tokens, y el recorte afecta solo al pasaje, de modo que consultas muy largas pueden desplazar contenido del pasaje.
- Precisión de la evaluacion: los numeros publicados provienen de dos conjuntos (Ko-StrategyQA y SciFact) y de un unico dispositivo; no hay evaluacion en otros dominios ni en todos los idiomas del modelo base.
- Interfaz restringida: el modelo solo devuelve un logit por par; no genera texto ni proporciona justificaciones de la puntuacion.
- Integracion fragil en Python: con varias funciones de ventana activas, la liberacion de matrices de entrada provoca un cierre del proceso; hay que mantenerlas vivas hasta el final de las llamadas.
- Arranque inicial: la compilacion para el Neural Engine tarda de 1 a 2 minutos y duplica el espacio en disco (0,6 GB adicionales).
- Idiomas: la card de la conversion no detalla la lista de idiomas soportados; aunque el modelo base es multilingue, la cobertura real de esta build no esta documentada.
- Licencia: Apache-2.0 permite uso comercial, con las obligaciones habituales de atribucion y avisos; se recomienda revisar el fichero NOTICE del repo.
- Sesgos y alucinacion: la card no documenta sesgos; al ser un modelo discriminativo no alucina texto, pero puede ordenar de forma incorrecta pasajes poco representados en los datos del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/bge-reranker-v2-m3-CoreML
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Revision concreta del modelo base citada en la card: https://huggingface.co/BAAI/bge-reranker-v2-m3/tree/953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e
- Benchmark detallado citado en la card: BENCHMARKS.md (en el repositorio de Hugging Face)
- Aviso de licencia citado en la card: NOTICE (en el repositorio de Hugging Face)
- Script de inicio: rerank.py (en el repositorio de Hugging Face)
- Recursos graficos del autor: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
