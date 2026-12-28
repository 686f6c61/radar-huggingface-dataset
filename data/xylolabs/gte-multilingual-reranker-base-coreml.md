# Xylolabs/gte-multilingual-reranker-base-CoreML

## Resumen

gte-multilingual-reranker-base-CoreML es una conversión a Core ML del modelo de reranking multilingüe gte-multilingual-reranker-base de Alibaba-NLP, publicada por Xylolabs. El paquete, de 308 MB y cuantizado en int8, está optimizado para ejecutarse en el Neural Engine de los chips de Apple, y su función es puntuar la relevancia de un pasaje respecto a una consulta para reordenar resultados de búsqueda en más de 70 idiomas.

El modelo resuelve la segunda fase de un pipeline de recuperación de información: tras una búsqueda inicial por embeddings, el reranker evalúa pares consulta-pasaje de hasta 512 tokens y devuelve una puntuación logit que permite colocar primero los documentos más relevantes. Su relevancia actual radica en que traslada un reranker multilingüe de calidad a hardware de consumo Apple con latencias de milisegundos.

La ficha se centra en el artefacto CoreML publicado el 28 de diciembre de 2026, que no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base del modelo Alibaba-NLP/gte-multilingual-reranker-base), empaquetado en Core ML con pesos int8 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por par (consulta de hasta 507 tokens + pasaje); funciones `s64`, `s128`, `s256` y `s512` |
| Tipos de cuantizacion | int8 (pesos); entradas/salidas en FP16 |
| Idiomas soportados | más de 70 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquete `.mlpackage`/`.mlmodelc` compilado por Core ML) |

## Arquitectura y entrenamiento

El artefacto es una conversión cuantizada a int8 del modelo original Alibaba-NLP/gte-multilingual-reranker-base, un encoder Transformer orientado a reranking cross-encoder: recibe el par consulta-pasaje tokenizado y produce un único logit de relevancia. La conversión expone cuatro funciones (`s64`, `s128`, `s256` y `s512`) que comparten pesos y se seleccionan según la longitud del par, con entradas `ids` (int32), `hide` (máscara de atención en FP16 con valor -10000 para padding) y salida `score` (logit FP16).

No se detallan en la información disponible los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO) ni innovaciones de entrenamiento específicas. La conversión no incorpora entrenamiento adicional: se limita a cuantizar a int8 y compilar para el Neural Engine, lo que preserva la precisión del original según la tabla del autor.

## Capacidades

- Reranking de pasajes respecto a una consulta, devolviendo una puntuación de relevancia (logit).
- Soporte multilingüe en más de 70 idiomas.
- Procesamiento de pares consulta-pasaje de hasta 512 tokens; la consulta puede tener hasta 507 tokens.
- Ejecución nativa en Apple Neural Engine, CPU o GPU de Apple silicon mediante Core ML.
- Cuatro variantes de longitud compartiendo pesos para reducir coste computacional en pares cortos.
- Integración documentada con scripts de Python (`rerank.py`) y Swift (con `computeUnits = .cpuAndNeuralEngine`).
- No incluye generación de texto, tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Re-ranking en búsqueda documental: tras una recuperación por embeddings (por ejemplo, con gte-multilingual-base-CoreML), el modelo reordena los 20 mejores pasajes con nDCG@10 cercano al original, ejecutándose localmente en un Mac.
- Atención al cliente sobre base de conocimiento: dado un corpus en varios idiomas y una consulta, se filtran los pasajes más relevantes antes de pasarlos a un LLM generador para reducir alucinaciones.
- Búsqueda interna empresarial en portátiles Apple: al ejecutarse en Neural Engine con 12,7 ms por par de media, permite reordenar resultados en tiempo real sin enviar datos a la nube.
- Sistemas RAG locales: el reranker sirve como fase de filtrado entre el retriever vectorial y el modelo generador en aplicaciones que exigen privacidad y funcionamiento offline en Apple silicon.
- Procesamiento de evidencia para QA: en pipelines de question answering, el modelo ayuda a seleccionar el pasaje correcto entre candidatos, especialmente en contextos multilingües como Ko-StrategyQA.
- Integración en aplicaciones Swift nativas: las funciones `s64` a `s512` y la API Core ML permiten incrustar el reranker en apps de macOS e iOS con latencias sub-50 ms según longitud.

## Benchmarks y rendimiento

nDCG@10 x 100 tras reordenar los 20 mejores pasajes de cada consulta; tiempo medio sobre los 17 840 pares en un Apple M4.

| Build | Ejecución | Ko-StrategyQA | SciFact | Tiempo por par |
|---|---|---|---|---|
| Original, FP32 | GPU server | 78,59 | 71,51 | no disponible |
| Este paquete, int8 | Neural Engine | 78,51 | 71,50 | 12,7 ms |
| Este paquete, int8 | CPU | 78,64 | 71,52 | 33 ms |
| Este paquete, int8 | GPU | 78,62 | 71,54 | 39 ms |

Tiempo mediano según longitud del par:

| Tokens en el par | hasta 64 | 65 a 128 | 129 a 256 | 257 a 512 |
|---|---:|---:|---:|---:|
| Neural Engine | 2,0 ms | 3,0 ms | 7,3 ms | 20 ms |
| CPU | 7,7 ms | 12,8 ms | 24 ms | 48 ms |
| GPU | 9,7 ms | 15,3 ms | 28 ms | 55 ms |

Nota del autor: el orden inicial de bge-m3 en Ko-StrategyQA parte de 79,52, por lo que ni el original ni este paquete lo mejora en ese conjunto.

## Requisitos de hardware

- Hardware objetivo: Apple silicon con macOS 15 o posterior.
- Memoria: el paquete pesa 308 MB en int8; el modelo base se carga en Neural Engine, CPU o GPU de Apple silicon (no se publican cifras de VRAM/RAM en uso); no se especifican requisitos para GPUs convencionales.
- GPU recomendadas: no aplica para el artefacto CoreML; el original FP32 se evaluó en GPU server sin detalle hardware.
- Ejecución en consumer: sí, en equipos Apple silicon (el benchmark usa un M4); no cabe en GPUs NVIDIA/AMD porque el formato es Core ML.
- Opciones de despliegue: Core ML en Python (`coremltools`) y Swift; script `rerank.py` incluido. No soporta vLLM, llama.cpp, Ollama ni TGI al no ser un formato GGUF/safetensors.
- Latencia y throughput: 12,7 ms/par de media en Neural Engine, 33 ms en CPU, 39 ms en GPU (M4); primer arranque ~45 s por compilación, arranques posteriores ~1 s. No se reporta throughput batched.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | nDCG@10 Ko-StrategyQA | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---:|---|
| Xylolabs gte-multilingual-reranker-base-CoreML | no disponible | 512 | 78,51 (NE) | Core ML int8 | Apache-2.0 | Hugging Face |
| Alibaba-NLP/gte-multilingual-reranker-base (original) | no disponible | 512 | 78,59 (FP32) | safetensors (presumible) | Apache-2.0 | Hugging Face |
| bge-m3 (como retriever de partida) | no disponible | no disponible | 79,52 (orden inicial) | no disponible | no disponible | no disponible |

No se dispone de más datos de parámetros ni de otros rerankers comparables en la información proporcionada.

## Limitaciones y advertencias

- Los pares de más de 512 tokens truncan el final del pasaje; la consulta no puede exceder 507 tokens.
- Empaquetado exclusivamente para Core ML/Apple silicon: no es portable a GPUs NVIDIA/AMD ni a servidores Linux sin conversión.
- En Python, mantener las últimas matrices de entrada de cada función mientras el modelo esté cargado evita un posible cierre inesperado entre llamadas.
- En Ko-StrategyQA no mejora el orden inicial de bge-m3 (79,52 frente a 78,51).
- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no aplica directamente al no generar texto, pero sí puede propagarse errores de ranking a un LLM posterior si los pasajes son ambiguos.
- Idioma: más de 70 idiomas, pero sin cifras por idioma; el rendimiento puede variar en lenguas de bajos recursos.
- Licencia Apache-2.0, permisiva para uso comercial; conservar `LICENSE` y `NOTICE` del paquete.
- Uso de `.cpuAndNeuralEngine` en Swift recomendado; con otros `computeUnits` el rendimiento cae.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gte-multilingual-reranker-base-CoreML
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-reranker-base
- Embeddings para la primera búsqueda: https://huggingface.co/Xylolabs/gte-multilingual-base-CoreML
- Repositorio/assets Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y LICENSE/NOTICE: referenciados en el propio repositorio de Hugging Face
