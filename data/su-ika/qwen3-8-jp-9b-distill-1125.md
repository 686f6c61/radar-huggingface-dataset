# SU-IKA/Qwen3.8-JP-9B-Distill-1125

## Resumen

Qwen3.8-JP-9B-Distill-1125 es un ajuste fino del modelo empero-ai/Qwen3.8-9B-Distill (revision 0934f3d) desarrollado por SU-IKA, cuyo objetivo no es tanto mejorar las capacidades del modelo base como optimizar su tokenizador para japones. El autor sustituye 18.446 tokens del vocabulario original, en su mayoria asignados a caracteres y palabras chinas de baja frecuencia en japones, por palabras japonesas seleccionadas mediante el segmentador morfologico Sudachi. El resultado es una reduccion de aproximadamente el 6% en el numero de tokens necesarios para representar texto japones, con un vocabulario que pasa de 248.320 a 206.166 entradas.

El modelo conserva la arquitectura del base, un transformer denso de aproximadamente 8.608 millones de parametros (etiquetado comercialmente como "9B"), y se distribuye exclusivamente en formato GGUF con cinco cuantizaciones (Q4_K_M a BF16). Esta pensado para despliegue local con llama.cpp, con soporte declarado para Qwen3.5 y verificacion en la build b12418. Su relevancia practica reside en el ahorro de tokens en contextos japoneses, lo que se traduce en menor uso de VRAM para la cache KV y mayor throughput efectivo en prompts largos en ese idioma.

La ficha debe leerse con cautela: el autor documenta una perdida medible de calidad (bits per byte un 1,5% peor y dos fallos mas en una prueba de 27 preguntas) y advierte de errores factuales en historia japonesa y de sesgos prorrogimen chino en temas como Tibet. Es, por tanto, una herramienta de especializacion linguistica, no una mejora general del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5/Qwen3.8), no se detalla en la model card |
| Parametros totales | 8.608.477.696 (aprox. 9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 163.840 tokens en GPU de 12 GB con `-ctk q8_0 -ctv q8_0 -fa on`; ejemplo de arranque con `-c 32768` |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unico formato publicado) |
| Vocabulario | 206.166 tokens (original: 248.320; 18.446 sustituidos) |
| Tamano del repo | 45,1 GB |
| Libreria | gguf / llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de empero-ai/Qwen3.8-9B-Distill y mantiene su arquitectura transformer densa de 32 capas, sin cambios estructurales. La intervencion principal es sobre el vocabulario: se identifican tokens del modelo base asociados a caracteres chinos poco frecuentes en japones y se reemplazan por palabras japonesas extraidas de la interseccion entre los tokens chinos originales y la segmentacion con Sudachi. El token ID 5092 (`[PAD5092]`) queda reservado como hueco para futuras ampliaciones del vocabulario.

El entrenamiento se organiza en cuatro etapas. La primera entrena las embeddings de entrada y salida de los tokens sustituidos con articulos de Wikipedia en japones e ingles y frases de CC-100 japones que contienen esos tokens, anadiendo una perdida que acerca las representaciones de las capas intermedias a las del modelo original. La segunda etapa refina solo las embeddings de salida con CC-100 japones. La tercera aplica LoRA sobre las capas 12 a 31 usando CC-100 japones junto con WikiText-103 y the-stack-smol-xl para preservar ingles y codigo, con una perdida que aproxima la distribucion de salida del modelo base. La cuarta entrena LoRA en las 32 capas y las embeddings de entrada de tokens poco frecuentes con la misma mezcla de datos. El LoRA se fusiona finalmente en los pesos. No se documenta el numero total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en japones e ingles, heredada del modelo base Qwen3.8-9B-Distill.
- Tokenizacion japonesa optimizada: aproximadamente un 6% menos de tokens para el mismo texto (6.225 frente a 6.624 tokens en una muestra de 100 documentos).
- Procesamiento de prompts largos en japones con menor presion sobre la cache KV gracias a la reduccion de tokens.
- Preservacion parcial de capacidades en ingles y codigo mediante el entrenamiento con WikiText-103 y the-stack-smol-xl, aunque no se han publicado evaluaciones de codigo.
- Modo thinking disponible en la arquitectura base (etiquetas think), aunque el autor no lo ha probado y recomienda desactivarlo con `enable_thinking: false`.
- Tool calling y function calling: no verificados por el autor; se desconoce su estado real.
- Vision y audio: no soportados (el autor indica que la entrada de imagenes no se ha probado).

## Casos de uso

- Procesamiento de documentacion tecnica en japones: el ahorro de tokens reduce el coste de ingestao y el consumo de contexto en pipelines RAG sobre manuales, normativas o documentacion interna en japones.
- Atencion al cliente en japones: conversaciones multi-turno con contexto largo (hasta 163.840 tokens en 12 GB) donde la reduccion de tokens por turno permite mantener historiales mas extensos en la misma VRAM.
- Resumen y clasificacion de articulos de noticias japonesas: el modelo maneja bien registro periodistico y textos de extension media, y el menor numero de tokens acelera el preprocesado por lotes.
- Traduccion asistida japones-ingles: util para borradores y postedicion, con la advertencia de que la calidad en ingles no ha sido evaluada de forma independiente.
- Asistente local en equipos de consumo: cabe en GPUs de 12 GB con cuantizacion Q4_K_M o Q5_K_M, lo que permite desplegarlo en estaciones de trabajo sin aceleradores de datacenter.
- Generacion de contenido editorial en japones con control de estilo: adecuado para borradores de blogs, fichas de producto o correos, siempre con revision humana por el riesgo de errores factuales.
- Experimentacion academica sobre tokenizadores: el modelo sirve como caso de estudio reproducible de sustitucion de vocabulario con LoRA y destilacion de representaciones.

## Benchmarks y rendimiento

El autor publica una evaluacion comparativa limitada frente al modelo base cuantizado a Q8_0, ejecutada en una Tesla P100 de 12 GB. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

| Metrica | Modelo base (Q8_0) | Este modelo (Q8_0) |
|---|---:|---:|
| Tokens en 100 documentos japoneses | 6.624 | 6.225 |
| Bits per byte en japones (menor es mejor) | 0,93603 | 0,95005 |
| Tiempo de carga de 380 documentos japoneses | 621,2 s | 596,4 s |
| Aciertos en prueba de 27 preguntas en japones | 26 | 24 |

La mejora en eficiencia de tokenizacion es de aproximadamente el 6%, mientras que la calidad medida empeora un 1,5% en bits per byte y se pierden dos aciertos en la prueba de 27 preguntas. El tiempo de carga mejora un 4% aproximadamente, atribuible al menor numero de tokens a procesar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5 GB con Q4_K_M, 6,3 GB con Q5_K_M, 7,1 GB con Q6_K, 9,2 GB con Q8_0 y 17,3 GB con BF16, solo para los pesos.
- GPU verificada por el autor: Tesla P100 de 12 GB, con la que se alcanza un contexto de 163.840 tokens usando cache KV cuantizada a q8_0 y Flash Attention.
- GPU de consumo compatibles: RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090 y equivalentes. Con 8 GB cabe Q4_K_M pero con contexto reducido.
- Despliegue: llama.cpp (build b12418 verificada, requiere soporte de Qwen3.5), `llama-server` con `-ngl 99`. No se han publicado pesos en safetensors, por lo que vLLM y TGI no son opciones directas sin conversion.
- Parametros de generacion recomendados: temperature 0.6, top_p 0.95, top_k 20, con `chat_template_kwargs.enable_thinking` a false.
- Latencia y throughput: no disponibles de forma sistematica; el unico dato publicado es el tiempo de procesamiento de 380 documentos japoneses (596,4 s) en P100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-JP-9B-Distill-1125 | 8,6B | Hasta 163.840 tokens (verificado en 12 GB) | ja, en | Apache 2.0 | GGUF |
| empero-ai/Qwen3.8-9B-Distill (base) | 8,6B aprox. | No disponible | Multilingue | Apache 2.0 (segun el ajuste) | No disponible |
| Qwen3-8B (referencia de la familia) | 8,2B | 32.768 tokens nativos, extensible | Multilingue | Apache 2.0 | Safetensors, GGUF |

La comparativa directa con el modelo base es la mas relevante: este ajuste gana en eficiencia de tokenizacion japonesa (6%) y pierde ligeramente en calidad medida (1,5% en bits per byte). Frente a otros modelos Qwen de tamano similar, la ventaja es el tokenizador japones y el empaquetado GGUF listo para llama.cpp; la desventaja es la ausencia de pesos en safetensors y de evaluaciones estandar.

## Limitaciones y advertencias

- Errores factuales en historia japonesa: el autor documenta que el modelo describe el incidente del oraculo de Usa Hachiman como un suceso de la era Showa, un error que tambien presenta el modelo base.
- Sesgo prorrogimen chino en temas sensibles: ante preguntas sobre Tibet reproduce la postura del gobierno chino y escribe "西藏" en lugar de "チベット"; pueden aparecer caracteres simplificados mezclados en texto japones.
- Regresion en calidad linguistica: bits per byte un 1,5% peor que el base y dos fallos adicionales en la prueba de 27 preguntas.
- Penalizacion en otros idiomas: chino, coreano, ruso, arabe y tailandes consumen mas tokens que en el modelo original, ya que se eliminaron tokens utiles para esas lenguas.
- Modo thinking, tool calling y entrada de imagenes no verificados por el autor; no deben asumirse funcionales en produccion.
- Solo se ha evaluado la cuantizacion Q8_0; el resto de formatos se generaron por cuantizacion desde BF16 sin pruebas publicadas.
- Requiere una build de llama.cpp con soporte de Qwen3.5 (b12418 verificada); versiones anteriores pueden fallar al cargar el vocabulario modificado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones estandar desaconseja desplegarlo en dominios sensibles sin validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SU-IKA/Qwen3.8-JP-9B-Distill-1125
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Organizacion Empero: https://huggingface.co/empero-ai
- Organizacion Qwen: https://huggingface.co/Qwen
- Dataset CC-100 japones: https://huggingface.co/datasets/hotchpotch/cc100-ja-documents
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset the-stack-smol-xl: https://huggingface.co/datasets/bigcode/the-stack-smol-xl
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Segmentador Sudachi: https://github.com/WorksApplications/Sudachi
- Apoyo al autor: https://ko-fi.com/su_ika
