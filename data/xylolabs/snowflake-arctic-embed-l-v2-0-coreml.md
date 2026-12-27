# Xylolabs/snowflake-arctic-embed-l-v2.0-CoreML

## Resumen
`snowflake-arctic-embed-l-v2.0-CoreML` es un paquete Core ML cuantizado a int8 del modelo de embeddings de frases `Snowflake/snowflake-arctic-embed-l-v2.0`, publicado por Xylolabs. Convierte textos de hasta 512 tokens en vectores densos de 1.024 dimensiones para tareas de similitud semantica y recuperacion (search multilingue). El paquete pesa 563 MB y esta optimizado para ejecutarse en el Apple Neural Engine de chips Apple silicon con macOS 15 o superior, aunque tambien puede correr en CPU y GPU.

Se basa en la arquitectura xlm-roberta (derivada de la familia Snowflake Arctic Embed, con tag `xlm-roberta` y `arctic`), que en su version original es un encoder transformer. Es relevante porque permite ejecutar localmente un modelo de embeddings multilingue de calidad produccion en portatiles y equipos Apple sin depender de la nube, manteniendo casi identica la precision del modelo original en FP32.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | xlm-roberta / transformer encoder (según tags: xlm-roberta, arctic) |
| Parametros totales | no disponible (repo del paquete: 0.6 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | multilingue (los idiomas exactos no estan detallados; se citan pruebas en coreano, ingles, japones y chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (.mlpackage), repo de 0.6 GB |

## Arquitectura y entrenamiento
El modelo subyacente es `snowflake-arctic-embed-l-v2.0`, un encoder xlm-roberta que produce embeddings densos de 1.024 dimensiones. Esta ficha corresponde a un paquete Core ML cuantizado a int8 (repositorio de 0.6 GB) construido por Xylolabs para inferencia en Apple Neural Engine, con `computeUnits` recomendado como `.cpuAndNeuralEngine`.

La cuantizacion a int8 fue validada frente al modelo original en FP32 sobre benchmarks de recuperacion. Los datos de entrenamiento del modelo original (composicion del dataset, tokens, RLHF/DPO) no estan disponibles en la informacion proporcionada. El paquete mantiene el prefijo `query: ` en las consultas (no en los pasajes), tal como requiere el modelo original.

## Capacidades
- Generacion de embeddings densos de 1.024 dimensiones para textos de hasta 512 tokens.
- Similitud semantica y busqueda de pasajes (feature-extraction / sentence-similarity).
- Recuperacion multilingue: pruebas reportadas en coreano, ingles, japones y chino.
- Uso en Apple Neural Engine, CPU y GPU de chips Apple silicon (macOS 15 o superior).
- Inferencia local sin conexion, adecuada para privacidad de datos.
- No es un modelo generativo: no hace chat, codigo ni tool calling.

## Casos de uso
- Busqueda semantica local en aplicaciones macOS: integrar el paquete en una app de escritorio para indexar documentos del usuario y recuperar pasajes relevantes sin enviar datos a la nube, gracias a la ventana de 512 tokens y a 1.024 dimensiones.
- RAG en portatiles Apple silicon: usar como motor de embeddings para pipelines de retrieval-augmented generation sobre corpus propios, aprovechando la latencia baja en Neural Engine (4,8 ms por texto de hasta 64 tokens en un M4).
- Busqueda multilingue en base de conocimiento: dado que el modelo esta entrenado para varios idiomas (con pruebas en coreano, japones, chino e ingles), permite consultas en un idioma contra documentos en otro.
- Deduplicacion y clustering de documentos: generar vectores para detectar similitud y agrupar articulos, incidencias o tickets repetidos en flujos internos.
- Recomendacion de contenidos: comparar embeddings de consultas y catalogo para sugerir items similares en apps de lectura o notas.
- Moderacion / clasificacion semantica: usar la similitud contra prototipos textuales para filtrar contenido antes de acciones automaticas, ejecutado en local.
- Indexacion offline en dispositivos: construir indices vectoriales en el propio dispositivo para apps sin conectividad o con requisitos de privacidad estrictos.

## Benchmarks y rendimiento
Resultados de recuperacion reportados por el autor (nDCG@10 x 100, mayor es mejor, con intervalos de confianza del 95 %, ejecutados en Neural Engine de un Apple M4). La tabla compara el original en FP32 con este paquete int8; MIRACL aparece como conjunto de negativos duros con coleccion de pasajes reducida, por lo que no es comparable con MIRACL completo.

| Conjunto de prueba | Consultas / pasajes | Original FP32 | Paquete int8 | Diferencia | Diferencia frente al indice original |
|---|---:|---:|---:|---:|---:|
| MIRACL coreano | 213 / 43.293 | 66,61 | 66,57 | -0,04 [-0,36, +0,25] | -0,09 [-0,30, +0,07] |
| MIRACL ingles | 799 / 178.768 | 54,38 | 54,56 | +0,19 [-0,03, +0,43] | +0,08 [-0,10, +0,28] |
| MIRACL japones | 860 / 185.319 | 66,79 | 66,66 | -0,14 [-0,37, +0,09] | -0,22 [-0,45, -0,00] |
| MIRACL chino | 393 / 81.309 | 61,33 | 61,46 | +0,13 [-0,27, +0,57] | -0,02 [-0,30, +0,23] |
| Ko-StrategyQA | 592 / 9.251 | 80,42 | 80,43 | +0,01 [-0,13, +0,15] | +0,07 [-0,07, +0,24] |
| SciFact, ingles | 300 / 5.183 | 70,59 | 70,35 | -0,24 [-0,61, +0,06] | -0,05 [-0,30, +0,12] |

Tiempo por texto en Apple M4 segun el numero de tokens:

| Tokens | Hasta 32 | 33 a 64 | 65 a 128 | 129 a 256 | 257 a 512 |
|---|---:|---:|---:|---:|---:|
| Neural Engine | 4,8 ms | 4,8 ms | 6,7 ms | 19,7 ms | 52,5 ms |
| CPU | 12,2 ms | 19,0 ms | 32,3 ms | 59,6 ms | 119,7 ms |
| GPU | 14,4 ms | 21,4 ms | 37,6 ms | 70,8 ms | 140,2 ms |

## Requisitos de hardware
- Apple silicon con macOS 15 o superior (requisito indicado por el autor).
- Paquete de 0,6 GB; el modelo original cuantizado referenciado ocupa 563 MB.
- Recomendado ejecutar en Apple Neural Engine con `computeUnits = .cpuAndNeuralEngine`.
- Tambien funciona en CPU y GPU con mayor latencia (ver tabla de rendimiento).
- No dispone de variantes GGUF ni se documentan despliegues en vLLM, Ollama o TGI; la libreria es Core ML.
- Primer arranque tras la descarga: aproximadamente 90 segundos por compilacion del paquete; arranques posteriores: aproximadamente 2 segundos.

## Comparativa con modelos similares
| Modelo | Contexto | Dimensionalidad | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Este paquete (CoreML int8) | 512 tokens | 1.024 | int8 | Apache-2.0 | Core ML |
| Snowflake/snowflake-arctic-embed-l-v2.0 (original) | 512 tokens | 1.024 | FP32 | Apache-2.0 | safetensors (no disponible en los datos, formato habitual del original) |

No se dispone en la informacion proporcionada de comparativas con otros modelos de embeddings (por ejemplo, familia BGE, E5 o MiniLM); por tanto, la comparacion con alternativas de la misma categoria distinta del original queda como no disponible.

## Limitaciones y advertencias
- Solo genera embeddings; no es un modelo de generacion de texto ni de razonamiento.
- La longitud maxima de entrada es de 512 tokens: los textos mas largos deben dividirse en fragmentos.
- El paquete solo se ha documentado y validado para Apple silicon con macOS 15 o superior.
- Existe un posible cierre inesperado del proceso si no se conservan los ultimos arrays de entrada de cada ventana mientras el modelo esta cargado (el autor recomienda seguir el enfoque de `embed.py`).
- Las puntuaciones de MIRACL reportadas usan colecciones reducidas y no son comparables con las publicaciones sobre MIRACL completo.
- Los idiomas exactos soportados no estan detallados por el autor; solo se documentan pruebas en coreano, ingles, japones y chino.
- No se detallan sesgos conocidos ni tasas de alucinacion (no aplica directamente a un modelo de embeddings, pero los errores de similitud pueden introducir sesgo de recuperacion).
- Licencia Apache-2.0: permite uso comercial con las condiciones de la licencia (atribucion y avisos); consultar `NOTICE` del repositorio.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/snowflake-arctic-embed-l-v2.0-CoreML
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-l-v2.0
- Repositorio del autor en GitHub (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks (BENCHMARKS.md): ./BENCHMARKS.md (relativo al repo; URL completa no disponible)
- Documento NOTICE: ./NOTICE (relativo al repo; URL completa no disponible)
