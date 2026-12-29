# Xylolabs/bge-reranker-v2-m3-CoreML

## Resumen

`bge-reranker-v2-m3-CoreML` es una conversión a Core ML en int8 del reranker `BAAI/bge-reranker-v2-m3`, publicada por Xylolabs. Su propósito es el reordenamiento (reranking) de pasajes recuperados en pipelines de búsqueda y RAG, devolviendo una puntuación de relevancia (logit) para cada par consulta-pasaje. El paquete pesa 564 MB y está optimizado para ejecutarse en el Neural Engine de Apple silicon (macOS 15 o superior), con un consumo reportado de 179 mJ y 28 ms por par.

La relevancia práctica reside en que permite llevar un reranker multilingüe basado en XLM-RoBERTa a dispositivos locales con eficiencia energética: según la model card, mantiene la precisión del modelo original en FP32 (nDCG@10 de 82,41 en Ko-StrategyQA y 71,86 en SciFact) mientras reduce el coste computacional frente a alternativas int8 y FP16. Se distribuye bajo licencia Apache-2.0 y se acompaña de un script `rerank.py` para inferencia directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) para reranking de pares |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (los pares más largos se recortan en el pasaje) |
| Tipos de cuantizacion | int8 (Core ML); el original del que deriva existe en FP32/FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquetes `s64`, `s128`, `s256`, `s384`, `s512` que comparten pesos); script Python `rerank.py` |

## Arquitectura y entrenamiento

El modelo es una conversión a Core ML de `BAAI/bge-reranker-v2-m3`, un reranker basado en XLM-RoBERTa que puntúa pares (consulta, pasaje) con un logit de relevancia. La conversión cuantiza los pesos a int8 y ofrece cinco variantes de longitud de secuencia (`s64` a `s512`) que comparten pesos, lo que permite seleccionar el coste de cómputo según la longitud del par. Las entradas son `ids` (tokens int32 con padding a 1) y `hide` (máscara FP16 con -10000 en el padding), y la salida es `score` (logit FP16).

No se detallan en la información disponible los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO). La model card tampoco describe innovaciones técnicas adicionales más allá de la cuantización int8 y la ejecución en Neural Engine. La inferencia se recomienda configurando `computeUnits` a `.cpuAndNeuralEngine` en Swift, y en Python se advierte de mantener las últimas matrices de entrada en memoria mientras el modelo esté cargado para evitar cierres inesperados.

## Capacidades

- Reranking de texto: puntúa la relevancia de pasajes respecto a una consulta, devolviendo un logit.
- Procesamiento de pares de hasta 512 tokens, con recorte aplicado solo al pasaje.
- Ejecución eficiente en Neural Engine de Apple silicon y en CPU.
- Integración con pipelines de recuperación (se menciona `bge-m3-CoreML` como modelo de retrieval complementario).
- Inferencia local en dispositivos Apple sin requisitos de servidor.
- Multilingüismo: no confirmado explícitamente en la información disponible (el modelo base es multilingüe, pero la ficha no lo detalla).
- No se documentan capacidades de generación, tool calling, agentes, visión o audio (es un modelo exclusivamente de ranking).

## Casos de uso

- Búsqueda semántica local en macOS: reordenar los candidatos devueltos por `bge-m3-CoreML` en una app de escritorio, aprovechando el bajo consumo del Neural Engine.
- RAG en dispositivo: puntuar fragmentos recuperados antes de pasarlos a un LLM local, reduciendo ruido en el contexto.
- Asistentes de documentación offline: priorizar pasajes relevantes de manuales o bases internas sin salida a la nube.
- Sistemas de preguntas y respuestas sobre corpus propios: seleccionar los 5-10 pasajes más relevantes de un conjunto más amplio antes de la etapa de respuesta.
- Herramientas de búsqueda en aplicaciones nativas: ejecutar reranking en segundo plano manteniendo el consumo energético bajo (179 mJ por par reportado).
- Pipelines de evaluación offline: batchear pares en Apple silicon para calcular métricas de recuperación sin depender de GPUs.

## Benchmarks y rendimiento

| Build | Ejecución | Ko-StrategyQA | SciFact | Tiempo por par | Energía por par |
|---|---|---:|---:|---:|---:|
| Original, FP32 | GPU server | 82,42 | 71,59 | no disponible | no disponible |
| Este paquete, int8 | Neural Engine | 82,41 | 71,86 | 28 ms | 179 mJ |
| Este paquete, int8 | CPU | 82,39 | 71,71 | 75 ms | 779 mJ |
| Build FP16 separado | GPU | 82,42 | 71,60 | 65 ms | 1.154 mJ |
| ozymandias211, int8 | Neural Engine | 82,41 | 71,85 | 51 ms | 318 mJ |

Latencia en Neural Engine por longitud de par (40 pares por longitud):

| Tokens en el par | hasta 64 | 65 a 128 | 129 a 256 | 257 a 384 | 385 a 512 |
|---|---:|---:|---:|---:|---:|
| Tiempo | 5 ms | 7 ms | 20 ms | 33 ms | 53 ms |
| Energía | 40 mJ | 64 mJ | 135 mJ | 210 mJ | 325 mJ |

Las métricas son nDCG@10 sobre 20 pasajes por consulta, medidas en Apple M4 con macOS 27.3, un par a la vez; tiempo y energía son medias sobre 40 pares de 54 a 512 tokens.

## Requisitos de hardware

- Hardware: Apple silicon con Neural Engine; macOS 15 o superior.
- Almacenamiento: paquete de 564 MB (repo de 0,6 GB); 0,6 GB extra en el primer arranque.
- Arranque: 1-2 minutos en la primera ejecución; 2 segundos posteriores.
- Memoria del dispositivo: no se proporciona una cifra de VRAM/RAM; la ejecución está pensada para Neural Engine y CPU.
- Configuración de ejecución: en Swift `computeUnits = .cpuAndNeuralEngine`; en Python, mantener las matrices de entrada en memoria mientras el modelo está cargado.
- Opciones de despliegue: Core ML (`coremltools`) y script `rerank.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 28 ms y 179 mJ por par en Neural Engine (media sobre pares de 54 a 512 tokens); 75 ms y 779 mJ en CPU.

## Comparativa con modelos similares

| Modelo | Ejecución | Ko-StrategyQA | SciFact | Tiempo por par | Energía por par | Licencia |
|---|---|---:|---:|---:|---:|---|
| Xylolabs/bge-reranker-v2-m3-CoreML (int8) | Neural Engine | 82,41 | 71,86 | 28 ms | 179 mJ | Apache-2.0 |
| ozymandias211/bge-reranker-v2-m3-coreml-int8 | Neural Engine | 82,41 | 71,85 | 51 ms | 318 mJ | no disponible |
| BAAI/bge-reranker-v2-m3 (FP32 original) | GPU server | 82,42 | 71,59 | no disponible | no disponible | Apache-2.0 |
| Build FP16 separado (mencionado en la card) | GPU | 82,42 | 71,60 | 65 ms | 1.154 mJ | no disponible |

La comparación se centra en variantes del mismo modelo base; no se aportan datos sobre otros rerankers de la misma categoría.

## Limitaciones y advertencias

- Longitud máxima de 512 tokens con recorte aplicado solo al pasaje: pasajes largos pueden perder información relevante.
- Es un modelo de ranking: no genera texto ni realiza tareas fuera de puntuar pares.
- El rendimiento medido se refiere a Apple M4 con macOS 27.3; no se garantizan cifras equivalentes en otros chips o versiones.
- En Python existe un riesgo de cierre del proceso si se liberan las matrices de entrada mientras el modelo está cargado.
- El primer arranque tarda 1-2 minutos y consume 0,6 GB adicionales.
- No se detallan sesgos, cobertura idiomática ni comportamiento en dominios distintos a los evaluados (Ko-StrategyQA y SciFact).
- Aunque la licencia es Apache-2.0, debe consultarse el archivo `NOTICE` incluido en el repositorio.
- El modelo base está pensado para reranking sobre resultados de recuperación; usarlo como ranker de corpus completos sin una etapa previa de retrieval no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/bge-reranker-v2-m3-CoreML
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/bge-reranker-v2-m3-coreml/
- Modelo de retrieval complementario: https://huggingface.co/Xylolabs/bge-m3-CoreML
- Variante int8 alternativa: https://huggingface.co/ozymandias211/bge-reranker-v2-m3-coreml-int8
