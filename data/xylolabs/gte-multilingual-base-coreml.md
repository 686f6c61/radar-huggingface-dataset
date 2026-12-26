# Xylolabs/gte-multilingual-base-CoreML

## Resumen

gte-multilingual-base-CoreML es un paquete Core ML cuantizado a int8 del modelo de embeddings de frases gte-multilingual-base, desarrollado originalmente por Alibaba-NLP y convertido por Xylolabs. Su función es generar embeddings densos de texto para tareas de similitud semántica y recuperación de información (retrieval), sustituyendo al modelo original en FP32 por una versión optimizada para el Neural Engine de Apple Silicon.

El paquete ocupa 308 MB y solo incluye los embeddings densos, sin las cabezas auxiliares del modelo original. Según la model card, en el Neural Engine consume aproximadamente una cuarta parte de la energía de la mejor compilación para CPU, manteniendo la precisión del modelo original: los resultados en Ko-StrategyQA, SciFact, KorSTS, KLUE-STS y STS benchmark son prácticamente idénticos a los del FP32.

Es relevante ahora porque permite ejecutar un modelo de embeddings multilingüe de buena calidad en portátiles y equipos de sobremesa con Apple Silicon, con consumos de 13 mJ por consulta corta en el Neural Engine, lo que facilita aplicaciones locales de búsqueda semántica, RAG y clasificación sin depender de servidores GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base gte-multilingual-base; empaquetado Core ML) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 512 tokens |
| Tipos de cuantizacion | int8 (paquete Core ML); el modelo original tambien tiene versiones FP32 y FP16 |
| Idiomas soportados | no disponible (el nombre del modelo indica multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (.mlpackage / compilado); el repo ocupa 0.3 GB |

## Arquitectura y entrenamiento

El modelo subyacente es gte-multilingual-base, un transformer orientado a generar embeddings densos de frases, desarrollado por Alibaba-NLP. Esta ficha no incluye detalles sobre el número de capas, dimensiones o datos de entrenamiento del modelo base, más allá de que es un modelo de extracción de características para similitud de frases y retrieval.

La contribución de este repositorio es la conversión y cuantización a int8 para Core ML, con dos optimizaciones prácticas: el paquete se compila en el primer arranque (unos 60 segundos) y los arranques posteriores tardan unos 2 segundos; además, la model card recomienda fijar `computeUnits` a `.cpuAndNeuralEngine` en Swift y mantener vivos los últimos arrays de entrada mientras el modelo esté cargado en Python para evitar fallos entre llamadas. Se excluyen las cabezas densas del modelo original y solo se exportan los embeddings densos.

## Capacidades

- Generación de embeddings densos de texto para similitud semántica y recuperación de información.
- Búsqueda semántica y re-ranking de pasajes y consultas.
- Agrupación de textos por similitud y detección de duplicados semánticos.
- Clasificación de textos mediante similitud con prototipos.
- Funcionamiento en Apple Silicon con el Neural Engine, con tiempo y consumo crecientes según la longitud del texto.
- Procesamiento de textos de hasta 512 tokens por vez.
- Soporte de inferencia tanto en Neural Engine como en GPU y CPU dentro de Core ML.
- No incluye generación de texto, razonamiento, tool calling ni visión.

## Casos de uso

- Búsqueda semántica local en aplicaciones de escritorio de macOS: el modelo indexa pasajes (un texto por línea) y genera embeddings con `embed.py` en unos 20 ms por texto de 257 a 512 tokens en el Neural Engine, permitiendo búsquedas en tiempo real sin servidor.
- RAG en dispositivos de Apple Silicon: sirve como modelo de embeddings para recuperar fragmentos relevantes de una base documental local antes de pasarlos a un LLM, con un consumo de 85 mJ por pasaje en el Neural Engine.
- Clasificación de correos o tickets por similitud: con embeddings de consulta y documentos se pueden asignar categorías comparando vectores con prototipos, ejecutando todo el pipeline en el portátil del usuario.
- Detección de duplicados y agrupación de documentos: calcular los embeddings de una colección y agrupar por distancia coseno para eliminar duplicados en corpus locales.
- Motor de búsqueda en aplicaciones iOS o macOS a través de Core ML: el paquete compilado se integra en apps nativas y fija `computeUnits` a `.cpuAndNeuralEngine` para minimizar el consumo energético.
- Evaluación rápida de modelos de retrieval en local: la model card proporciona resultados reproducibles en Ko-StrategyQA, SciFact y STS que permiten verificar la precisión en el hardware del usuario antes de desplegar.

## Benchmarks y rendimiento

Resultados publicados en la model card (retrieval como nDCG@10; pares de frases como correlación de Spearman x 100; mayor es mejor):

| Build | Plataforma | Ko-StrategyQA | SciFact | KorSTS | KLUE-STS | STS benchmark | Energía consulta | Energía pasaje |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Original FP32 | Servidor GPU | 75.08 | 72.96 | 78.93 | 82.11 | 86.46 | | |
| Este paquete int8 | Neural Engine | 75.01 | 73.08 | 78.88 | 82.19 | 86.45 | 13 mJ | 85 mJ |
| Este paquete int8 | GPU | 75.15 | 73.05 | 78.88 | 82.19 | 86.44 | 86 mJ | 774 mJ |
| Build FP16 separado | GPU | 75.00 | 72.98 | 78.93 | 82.10 | 86.45 | 87 mJ | 496 mJ |
| Este paquete int8 | CPU | 75.03 | 72.96 | 78.85 | 82.18 | 86.45 | 46 mJ | 371 mJ |
| Build FP16 separado | CPU | 74.96 | 73.09 | 78.93 | 82.16 | 86.48 | 47 mJ | 351 mJ |

Tiempo y energía en el Neural Engine según la longitud del texto (Mac mini con Apple M4):

| Tokens | hasta 32 | 33 a 64 | 65 a 128 | 129 a 256 | 257 a 512 |
|---|---:|---:|---:|---:|---:|
| Tiempo | 2 ms | 2 ms | 3 ms | 7 ms | 20 ms |
| Energía | 13 mJ | 16 mJ | 26 mJ | 52 mJ | 120 mJ |

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con macOS 15 o posterior.
- Memoria: el paquete ocupa 308 MB (0.3 GB de repo); no se publica cifra concreta de VRAM ni de memoria unificada necesaria.
- Aceleradores: Neural Engine (recomendado), GPU o CPU a través de Core ML; en Swift se recomienda `computeUnits = .cpuAndNeuralEngine`.
- No hay disponibilidad para GPU NVIDIA ni para otros backends (vLLM, llama.cpp, Ollama o TGI no aplican a un paquete Core ML).
- Tiempo de arranque: compilación de unos 60 segundos en el primer inicio y unos 2 segundos en arranques posteriores.
- Latencia en Neural Engine: de 2 ms (hasta 32 tokens) a 20 ms (257 a 512 tokens) por texto.
- Consumo en Neural Engine: de 13 mJ (consulta corta) a 85 mJ (pasaje) según la model card.

## Comparativa con modelos similares

| Modelo | Formato | Contexto | Licencia | Precisión en bench publicados | Disponibilidad |
|---|---|---|---|---|---|
| gte-multilingual-base-CoreML (este) | Core ML int8 | 512 tokens | Apache-2.0 | 75.01 Ko-StrategyQA, 73.08 SciFact, 86.45 STS | Hugging Face (Xylolabs) |
| Alibaba-NLP/gte-multilingual-base (original) | safetensors FP32 | 512 tokens (según esta ficha) | Apache-2.0 | 75.08 Ko-StrategyQA, 72.96 SciFact, 86.46 STS | Hugging Face |
| Build FP16 separado del mismo modelo | Core ML FP16 | no disponible | Apache-2.0 | 75.00 Ko-StrategyQA, 72.98 SciFact, 86.45 STS | Citado en la model card |
| Otros modelos de embeddings multilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con otros modelos de embeddings de terceros en la información proporcionada.

## Limitaciones y advertencias

- Solo genera embeddings densos: no incluye las cabezas auxiliares del modelo original, por lo que no sirve para tareas que requieran esas salidas.
- Límite de 512 tokens por texto; los documentos más largos deben fragmentarse.
- Exclusivo de Apple Silicon con macOS 15 o posterior; no puede ejecutarse en GPU NVIDIA ni en otros sistemas operativos.
- En Python es necesario mantener vivos los últimos arrays de entrada mientras el modelo esté cargado; de lo contrario, una pausa entre llamadas puede tumbar el proceso.
- La cuantización int8 mantiene la precisión del FP32 según los benchmarks publicados, pero los datos de evaluación son los que reporta el autor y no se han verificado de forma independiente.
- Riesgo de alucinación: no aplica como modelo generativo, pero la calidad de la búsqueda depende de la fragmentación y de la longitud de los textos.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Idiomas: la model card no enumera los idiomas soportados; las métricas publicadas incluyen conjuntos en coreano e inglés.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gte-multilingual-base-CoreML
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Repositorio GitHub de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de benchmarks del paquete: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia del paquete: NOTICE (en el repositorio de Hugging Face)
