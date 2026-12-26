# Qdrant/constella-zero

## Resumen

Constella Zero es un codificador de consultas (*query encoder*) para busqueda semantica en ingles desarrollado por Qdrant, disenado para funcionar sin transformer en tiempo de inferencia: convierte cada token de la consulta en un vector mediante una unica consulta a una tabla de busqueda (*zero-lookup-table*) de 31 MB. El modelo deriva de NovaSearch/stella_en_400M_v5 y forma parte de una arquitectura de codificador dual asimetrico, pensada para despliegue en el borde (*edge*) y en busqueda en dispositivo.

Su relevancia actual radica en la latencia: en una CPU Apple M5 Pro, la codificacion mediana de una consulta es de 44 microsegundos, lo que permite ejecutar busqueda vectorial sin ningun transformer en tiempo de consulta. No obstante, solo codifica consultas: los documentos deben indexarse con un modelo completo como Stella 400M, aunque Zero, Nano y Stella pueden intercambiarse en tiempo de consulta sin reconstruir el indice, ya que todos comparten dimension 1.024 y distancia coseno.

La licencia MIT, el formato ONNX y la integracion con FastEmbed y Qdrant lo hacen especialmente adecuado para aplicaciones donde el coste de CPU en consulta es critico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de busqueda por token (*zero-lookup-table*), sin transformer; codificador dual asimetrico |
| Parametros totales | 31.285.050 (31 MB segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | 8-bit (tag `8-bit`) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | ONNX, safetensors, GGUF-like formato FastEmbed (repositorio de 0,3 GB) |
| Dimension del embedding | 1.024 |
| Metrica recomendada | Coseno (producto escalar de vectores normalizados) |
| Pipeline | feature-extraction |
| Libreria | fastembed (>= 0.10.0) |
| Modelo base | NovaSearch/stella_en_400M_v5 |
| Descargas / likes | 351 / 7 |

## Arquitectura y entrenamiento

Zero sustituye al transformer por una tabla de busqueda: cada token de la consulta se mapea a un vector mediante una consulta directa, sin atencion ni capas profundas. El resultado es un vector de 1.024 dimensiones, compatible con los embeddings de documentos generados por Stella 400M, lo que permite intercambiar el codificador de consultas sin reindexar. La model card describe explicitamente este diseno como "transformer-free query encoding" y lo enmarca en un codificador dual asimetrico (*asymmetric dual encoder*), donde documentos y consultas se codifican con modelos distintos.

No se dispone de informacion sobre volumen de datos de entrenamiento, composicion del dataset ni sobre procesos de RLHF o DPO en la informacion proporcionada. Si se indica que Zero puede combinarse con BM25 en busqueda hibrida: en BEIR-15, esta combinacion eleva el nDCG@10 medio de 45,72 a 49,33 puntos sin ejecutar ningun transformer en tiempo de consulta. Tambien se advierte que Zero asigna el mismo vector a "Paris to Rome" y "Rome to Paris", es decir, no preserva el orden de las palabras.

## Capacidades

- Codificacion de consultas en ingles en formato vector de 1.024 dimensiones.
- Inferencia extremadamente rapida: 0,044 ms de mediana en CPU Apple M5 Pro (4 hilos, consultas de 5 a 12 palabras, una a una tras warmup).
- Intercambio en caliente con Nano y Stella en tiempo de consulta sin reindexar documentos.
- Compatibilidad con busqueda hibrida junto a BM25 (fusion DBSF en Qdrant).
- Integracion nativa con FastEmbed y el cliente de Qdrant.
- Capacidad de re-ranking sobre indices preconstruidos con embeddings de Stella 400M.
- No dispone de generacion de texto, razonamiento, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Busqueda semantica en dispositivo: aplicaciones moviles o de escritorio con un indice de documentos precalculado que codifican consultas en microsegundos sin cargar un transformer.
- Atencion al cliente automatizada: busqueda de respuestas en bases de conocimiento donde cada mensaje del usuario se convierte en vector con Zero y se compara contra documentos indexados con Stella 400M.
- Busqueda hibrida en Qdrant: combinacion de vectores densos de Zero con BM25 mediante DBSF, mejorando el nDCG@10 de 45,72 a 49,33 sin coste de transformador.
- Aplicaciones con restricciones edge y bajo consumo: entornos sin GPU donde la latencia de consulta es critica y el presupuesto de memoria es reducido (tabla de 31 MB).
- Reranking rapido en pipelines RAG: uso de Zero para una primera pasada de recuperacion de baja latencia y posterior re-ranking con Stella cuando se requiere mayor precision.
- Sistemas de recomendacion con consultas cortas: conversion en tiempo real de terminos de busqueda en vectores de 1.024 dimensiones para recuperacion de elementos similares.
- Intercambio adaptativo de codificadores: aplicaciones que usan Zero para trafico masivo y cambian a Nano o Stella en consultas criticas sin reconstruir el indice.

## Benchmarks y rendimiento

La model card proporciona metricas de recuperacion en BEIR-15 (media exact-search de 15 datasets equiponderados, escala 0-100) y tiempos de codificacion en CPU Apple M5 Pro (4 hilos, 100 consultas de 5-12 palabras):

| Codificador | BEIR-15 nDCG@10 | Codificacion mediana |
|---|---:|---:|
| Zero | 45,72 | 0,044 ms |
| Nano | 50,81 | 2,25 ms |
| Stella | 56,14 | 31,6 ms |
| Zero + BM25 (hibrido) | 49,33 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es un codificador de consultas y no un modelo generativo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 31 MB para la tabla de busqueda en 8 bits; el repositorio completo ocupa 0,3 GB.
- Cabe en cualquier CPU consumer; no requiere GPU.
- GPU recomendadas: no aplica para Zero en si, aunque el indexado de documentos con Stella 400M se beneficia de GPU.
- Latencia medida: 44 microsegundos por consulta (mediana) en Apple M5 Pro con 4 hilos de CPU.
- Opciones de despliegue: FastEmbed (>= 0.10.0), Qdrant con dimension 1.024 y distancia coseno, ONNX Runtime.
- Compatible con Sentence Transformers para los documentos (Stella) mientras Zero se usa desde FastEmbed; el ejemplo de la model card ejecuta codigo Python personalizado de Stella, por lo que recomienda revisarlo antes de habilitar `trust_remote_code`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BEIR-15 nDCG@10 | Codificacion mediana | Licencia |
|---|---|---:|---:|---:|---|
| Zero | 31,3 M (tabla 31 MB) | 512 | 45,72 | 0,044 ms | MIT |
| Nano (Qdrant) | no disponible | 512 | 50,81 | 2,25 ms | no disponible en la informacion |
| Stella 400M (NovaSearch) | no disponible (aprox. 400 M por nombre) | 512 | 56,14 | 31,6 ms | no disponible en la informacion |

Zero y Nano y Stella estan disenados para convivir: Zero prioriza velocidad, Nano ofrece busqueda contextual en CPU y Stella da la mejor puntuacion de recuperacion. No se dispone de informacion para comparar con otras familias de encoders.

## Limitaciones y advertencias

- Solo codifica consultas: no debe usarse para indexar documentos; estos deben embeberse con Stella 400M (o equivalente).
- No preserva el orden de las palabras: "Paris to Rome" y "Rome to Paris" producen el mismo vector; para casos sensibles al orden debe usarse Nano o Stella con el prompt `s2p_query`.
- Solo idioma ingles; no ofrece soporte multilingue.
- Contexto maximo de 512 tokens: los documentos largos deben dividirse en pasajes antes de indexar.
- La calidad de recuperacion es inferior a Stella (45,72 frente a 56,14 en BEIR-15); se recomienda busqueda hibrida con BM25 para paliar la perdida.
- Riesgo de alucinacion no aplica en sentido generativo, pero la calidad de la recuperacion depende de la calidad del indice y del encoders de documentos.
- En el ejemplo con Sentence Transformers se requiere `trust_remote_code=True` sobre el repositorio de Stella; debe auditarse el codigo antes de habilitarlo.
- La informacion sobre el proceso de entrenamiento no esta disponible, lo que limita la evaluacion de sesgos.

## Enlaces

- [Qdrant/constella-zero en Hugging Face](https://huggingface.co/Qdrant/constella-zero)
- [Qdrant/constella-nano](https://huggingface.co/Qdrant/constella-nano)
- [NovaSearch/stella_en_400M_v5](https://huggingface.co/NovaSearch/stella_en_400M_v5)
- [Qdrant/stella-en-400M-v5-doc-onnx](https://huggingface.co/Qdrant/stella-en-400M-v5-doc-onnx)
- [FastEmbed (GitHub)](https://github.com/qdrant/fastembed)
- [Qdrant Vector Search Engine](https://qdrant.tech/)
- [Qdrant (GitHub)](https://github.com/qdrant/qdrant)
- [Documentacion de instalacion de Qdrant](https://qdrant.tech/documentation/installation/)
- [Qdrant Cloud](https://cloud.qdrant.io/)
- [Metodos y puntuaciones por dataset (EVIDENCE.md)](https://github.com/Dylancouzon/asymmetric-dual-encoders/blob/main/m15/EVIDENCE.md)
