# Xylolabs/bge-m3-CoreML

## Resumen

bge-m3-CoreML es la conversion a Core ML de BAAI/bge-m3, un modelo multilingue de embeddings de frases basado en XLM-RoBERTa y desarrollado originalmente por BAAI (Beijing Academy of Artificial Intelligence). La version que nos ocupa la publica Xylolabs, que ha cuantizado los pesos a int8 y ha empaquetado el modelo para ejecutarse en el Neural Engine de los chips Apple Silicon bajo macOS 15 o posterior.

La conversión resuelve un problema muy concreto: llevar un modelo de recuperacion densa de calidad cercana al original (y incluso ligeramente superior en las metricas publicadas) a un formato nativo de Apple que se ejecuta con un consumo energetico muy bajo. El paquete con pesos int8 ocupa 563 MB y ofrece unicamente embeddings densos de 1024 dimensiones; no incluye las salidas sparse ni multi-vector del bge-m3 original.

Es relevante ahora porque permite ejecutar recuperacion semantica y similitud de frases en local en portatiles y Macs de escritorio sin depender de la nube, con latencias de milisegundos (5 ms para textos de hasta 64 tokens en el Neural Engine) y un consumo de energia del orden de decenas de milijulios por consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) convertido a Core ML |
| Parametros totales | no disponible (pesos int8 de 563 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 512 tokens por ventana (funciones s32, s64, s128, s256, s512 y s128x8) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | no disponible (el modelo base bge-m3 es multilingue) |
| Licencia | MIT |
| Formato de pesos | Core ML (paquete `.mlpackage` / compilado para Neural Engine) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de BAAI/bge-m3: un encoder XLM-RoBERTa entrenado con objetivos de retrieval denso, sparse y multi-vector. Xylolabs ha realizado una conversion a Core ML con cuantizacion int8 y ha expuesto cinco funciones de inferencia (`s32`, `s64`, `s128`, `s256`, `s512`) que comparten pesos y ejecutan cada texto en la ventana mas pequena que lo contiene, ademas de `s128x8` para lotes de 8 textos de hasta 128 tokens.

La salida es un embedding denso FP16 de dimension 1024 (`emb`) junto con los tensores de entrada `ids` (tokens int32 con padding 1) y `hide` (mascara en FP16 con -10000 para el padding). La innovacion tecnica propia de la conversion es el diseno multi-ventana para minimizar tiempo y energia segun la longitud del texto, y la orientacion explicita al Neural Engine (en Swift se recomienda `.cpuAndNeuralEngine`). No se dispone de informacion adicional sobre el procedimiento de entrenamiento original en la documentacion proporcionada.

## Capacidades

- Generacion de embeddings densos de 1024 dimensiones para textos de hasta 512 tokens.
- Similitud semantica entre frases y busqueda por recuperacion (retrieval) sobre colecciones de pasajes.
- Ejecucion nativa en Apple Silicon (Neural Engine, GPU o CPU) via Core ML.
- Procesamiento por lotes limitado (`s128x8` para 8 textos de hasta 128 tokens).
- Multilingue: el modelo base bge-m3 es multilingue, aunque la model card de esta conversion no lista los idiomas soportados.
- No soporta tool calling, agentes ni generacion de texto: es unicamente un modelo de extraccion de caracteristicas (feature-extraction).
- No genera las representaciones sparse ni multi-vector del bge-m3 original.

## Casos de uso

- Busqueda semantica local en aplicaciones de escritorio para macOS: indexar pasajes con `embed.py --save vectors.npy` y recuperar los mas similares a una consulta en milisegundos, sin salida a red.
- Sistemas de recomendacion de contenido en el dispositivo: calcular similitud coseno entre la descripcion de un usuario y un catalogo de articulos, aprovechando el bajo consumo energetico (33 mJ por consulta en Neural Engine).
- Deduplicacion y agrupacion de documentos: generar embeddings de registros o tickets y agrupar por similitud para eliminar duplicados o clasificar incidencias.
- Asistentes de escritorio con memoria: almacenar embeddings de conversaciones anteriores y recuperar fragmentos relevantes para alimentar el contexto de otro modelo.
- Filtrado previo en pipelines RAG: usar este modelo para recuperar candidatos y luego reordenar con bge-reranker-v2-m3-CoreML, que el propio autor recomienda para el reranking.
- Analisis de correos o noticias en local: clasificar y agrupar mensajes por tema mediante similitud con etiquetas o prototipos, manteniendo los datos fuera de la nube.
- Aplicaciones edge en portatiles Apple: ejecutar recuperacion semantica en entornos sin conexion o con restricciones de privacidad.

## Benchmarks y rendimiento

Los datos provienen de un Mac mini con Apple M4 y macOS 27.3, con un texto cada vez. La metrica de retrieval es nDCG@10 sobre la coleccion completa.

| Build | Plataforma | Ko-StrategyQA | SciFact | Energia por consulta | Energia por pasaje |
|---|---|---:|---:|---:|---:|
| Original, FP32 | servidor GPU | 79.39 | 64.15 | no disponible | no disponible |
| Este paquete, int8 | Neural Engine | 79.52 | 64.19 | 33 mJ | 219 mJ |
| Este paquete, int8 | CPU | 79.55 | 64.23 | 117 mJ | 933 mJ |
| Este paquete, int8 | GPU | 79.58 | 64.17 | 210 mJ | 2.022 mJ |

Tiempo y energia en Neural Engine segun la longitud del texto:

| Tokens | hasta 32 | 33 a 64 | 65 a 128 | 129 a 256 | 257 a 512 |
|---|---:|---:|---:|---:|---:|
| Tiempo | 5 ms | 5 ms | 7 ms | 20 ms | 53 ms |
| Energia | 33 mJ | 42 mJ | 66 mJ | 138 mJ | 333 mJ |

La energia es la estimacion del propio chip, incluyendo potencia en reposo y excluyendo la carga del modelo. En CPU se observo un fallo en una de 80 pasajes truncados a 128 tokens, por lo que el autor recomienda Neural Engine o GPU.

## Requisitos de hardware

- Hardware: Apple Silicon con macOS 15 o posterior.
- VRAM/RAM: el paquete int8 ocupa 563 MB; la copia compilada para Neural Engine anade unos 0,6 GB adicionales.
- GPUs recomendadas: Neural Engine de Apple M4 (datos medidos) o GPU integrada del chip; no aplica a GPU dedicadas NVIDIA/AMD porque el formato es Core ML.
- Cabe en cualquier Mac con Apple Silicon; no cabe en GPU consumer de PC sin reconversion a otro formato.
- Despliegue: Core ML (Swift con `computeUnits = .cpuAndNeuralEngine`, o Python con `coremltools`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia: 5 ms para textos de hasta 64 tokens, 7 ms hasta 128, 20 ms hasta 256 y 53 ms hasta 512 en Neural Engine. El primer arranque tarda 1-2 minutos por la compilacion para Neural Engine; los siguientes arranques, unos 2 segundos.
- Consumo: 33 mJ por consulta y 219 mJ por pasaje en Neural Engine; el equivalente en GPU supone aproximadamente un 16 % de la energia del Neural Engine.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/bge-m3-CoreML | no disponible (563 MB int8) | 512 tokens | denso 1024 dim | MIT | Hugging Face, Core ML |
| BAAI/bge-m3 (original) | no disponible | 8192 tokens en el modelo original | denso, sparse y multi-vector | MIT | Hugging Face, PyTorch/safetensors |
| Xylolabs/bge-reranker-v2-m3-CoreML | no disponible | no disponible | score de reranking | no disponible | Hugging Face, Core ML |

El modelo original ofrece contexto mucho mayor y tres tipos de representacion, pero requiere un runtime de PyTorch o similar y no esta optimizado para Neural Engine. La version Core ML sacrifica contexto y salidas sparse/multi-vector a cambio de un despliegue nativo en Apple Silicon con bajo consumo.

## Limitaciones y advertencias

- Solo devuelve embeddings densos: si el flujo depende de salidas sparse o multi-vector de bge-m3, esta conversion no es suficiente.
- La ventana maxima es de 512 tokens; textos mas largos deben trocearse y agregarse.
- En CPU se detecto al menos un resultado incorrecto en una de 80 pasajes truncados a 128 tokens; el autor desaconseja CPU para produccion.
- El primer arranque implica compilar el paquete (1-2 minutos) y duplica el espacio en disco (0,6 GB extra).
- Al ser un modelo de extraccion de caracteristicas no genera texto ni soporta tool calling; no puede usarse como generador.
- Riesgo de alucinacion no aplica directamente, pero la calidad de la recuperacion depende de la calidad de los embeddings y del truncado.
- La cuantizacion int8 puede introducir pequenas diferencias numericas frente al original FP32, aunque las metricas publicadas no muestran degradacion.
- El autor no documenta la lista exacta de idiomas soportados ni sesgos conocidos en esta conversion.
- Licencia MIT, compatible con uso comercial; revisar el fichero NOTICE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/bge-m3-CoreML
- Modelo base: https://huggingface.co/BAAI/bge-m3/tree/5617a9f61b028005a4858fdac845db406aefb181
- Reranker complementario: https://huggingface.co/Xylolabs/bge-reranker-v2-m3-CoreML
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
- Fichero de ejemplo de uso: embed.py dentro del repositorio de Hugging Face
