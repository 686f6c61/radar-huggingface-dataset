# SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16

## Resumen

Mako-Speed-Qwen4-35B-A3B-BF16 es un checkpoint experimental en precision completa BF16 publicado por SharkQuant, derivado de SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16, que a su vez parte de Swift Qwen4-35B-A3B. Se presenta como la fuente BF16 completa del modelo Mako Speed (cuya variante cuantizada es Mako-Speed-Qwen4-35B-A3B-EXL3-4.17bpw) e incluye pesos de GatedDeltaNet, codificador de vision, tensores de prediccion multi-token nativa y la tabla completa de embeddings de n-gramas, sin necesidad de descargar adaptadores ni reconstruir pesos.

El modelo es un Mixture-of-Experts multimodal (pipeline image-text-to-text) con 40 capas de decoder, ocho expertos enrutados activos de 256 por token y un experto compartido adicional. La arquitectura combina capas GatedDeltaNet con atencion clasica y anade prediccion multi-token, lo que lo situa en la familia de modelos hibridos con mecanismos de estado recurrente. Su relevancia actual es doble: por un lado, documenta de forma trazable una fusion de adaptadores de codigo (Fable, DeepSeek, GLM y Kimi) sobre una base Qwen4; por otro, sirve como referencia de pesos sin cuantizar para generar versiones EXL3 orientadas a eficiencia energetica y throughput.

La licencia es Apache 2.0 y el repositorio ocupa 113,7 GB (34 ficheros safetensors, 105,84 GiB). El autor advierte explicitamente de que no dispone de benchmarks de inferencia directos en BF16: las cifras publicadas corresponden a las variantes EXL3 de 4,17 bpw ejecutadas sobre una Intel Arc Pro B70.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal con capas GatedDeltaNet, atencion y prediccion multi-token nativa (clase `Qwen4MoeForConditionalGeneration`) |
| Parametros totales | No disponible de forma verificada; el identificador del modelo indica 35B-A3B (35.000 millones totales, 3.000 millones activos) |
| Parametros activos | 8 expertos enrutados de 256 por token mas un experto compartido (cifra agregada de parametros activos no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El checkpoint publicado es BF16; existe una variante cuantizada EXL3 de 4,17 bpw (Mako-Speed-Qwen4-35B-A3B-EXL3-4.17bpw) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (34 ficheros, 113,65 GB / 105,84 GiB; 1.466 tensores indexados: 1.463 BF16 y 3 enteros) |

## Arquitectura y entrenamiento

El modelo tiene 40 capas de decoder. Ocho de las 256 rutas de expertos se activan por token, ademas de un experto compartido independiente. Un subconjunto de las capas emplea GatedDeltaNet, un mecanismo de atencion lineal con estado recurrente que reduce el coste de contexto frente a la atencion cuadratica completa. El checkpoint incorpora tambien un codificador de vision (de ahi el pipeline image-text-to-text), tensores de prediccion multi-token nativa y una tabla de embeddings de n-gramas que el loader debe soportar explicitamente. La configuracion registra Transformers 5.26.0.dev0.

El proceso de construccion parte de Swift Qwen4-35B-A3B y combina cuatro adaptadores de codigo (Fable, DeepSeek, GLM y Kimi), cada uno con un peso de un cuarto. La actualizacion combinada se comprimio a rango 64 y se aplico con fuerza 1,50 de forma uniforme sobre las 30 capas GatedDeltaNet. La fusion se realizo en aritmetica FP32 con un unico redondeo a BF16. Solo cambiaron los tensores `in_proj_qkv`, `in_proj_z` y `out_proj` de esas capas; los 1.376 tensores restantes conservan sus valores originales. El manifiesto de integracion (provenance/Integration.json) identifica cada tensor modificado con sus hashes SHA-256 original y fusionado, y provenance/Sources.json fija las versiones de la base y de los donantes. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo de bajo esfuerzo de razonamiento (la evaluacion del autor se hizo con low reasoning effort, temperatura 0 y semilla fija).
- Codigo y depuracion multi-fichero: los adaptadores donantes son de codigo (Fable, DeepSeek, GLM, Kimi), lo que orienta el ajuste hacia tareas de programacion.
- Matematicas, ciencia, finanzas cuantitativas y planificacion: son dominios evaluados explicitamente en el conjunto sintetico de siete dominios del autor.
- Uso exacto de herramientas (tool calling / function calling), evaluado como dominio propio en el benchmark interno.
- Capacidades multimodales de imagen a texto mediante el codificador de vision integrado (pipeline image-text-to-text).
- Prediccion multi-token nativa, pensada para acelerar la decodificacion.
- Soporte de agentes y razonamiento multi-paso: no se documenta de forma especifica mas alla del dominio de planificacion y tool use.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible.

## Casos de uso

- Asistencia a programacion en repositorios: el ajuste con adaptadores de codigo y la ventana de contexto (no publicada) permiten tareas de edicion multi-fichero y depuracion; el autor evalua explicitamente "multi-file debugging" en su conjunto de pruebas.
- Generacion y revision de codigo en pipelines de CI/CD: el soporte de tool calling y el dominio "exact tool use" lo hacen apto para invocar herramientas de build, tests o linters de forma estructurada, revisando siempre las llamadas generadas antes de ejecutarlas.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text con codificador de vision, puede extraer informacion de capturas, diagramas o formularios y combinarla con razonamiento textual.
- Automatizacion de tareas de planificacion: el dominio de planning evaluado sugiere uso en descomposicion de objetivos y generacion de planes paso a paso, con verificacion humana en pasos criticos.
- Calculo cuantitativo y financiero exploratorio: el modelo cubre el dominio de quantitative finance en la evaluacion del autor, pero este advierte que las pruebas no establecen idoneidad para trading ni decisiones de alto riesgo.
- Servicio de inferencia de alto rendimiento: la variante EXL3 de 4,17 bpw reporta 81,70 soluciones por minuto y 173,78 julios por solucion en una Intel Arc Pro B70, lo que la orienta a despliegues con restricciones de energia o throughput; el checkpoint BF16 sirve como fuente para generar o verificar esas cuantizaciones.
- Base para ajuste fino y destilacion: al ser un checkpoint BF16 completo con manifiestos de procedencia y hashes, es adecuado como punto de partida reproducible para nuevos merges de adaptadores.

## Benchmarks y rendimiento

Las cifras publicadas corresponden a las builds EXL3 de 4,17 bpw sobre una Intel Arc Pro B70, no al checkpoint BF16. El autor indica que los ficheros BF16 solo se verificaron por integridad y se usaron para conversion, y que no hay benchmark de inferencia BF16 que reportar.

| Modelo EXL3 | Aciertos / 1.400 | Precision | Soluciones por minuto | Julios de tarjeta por solucion |
|---|---:|---:|---:|---:|
| Original Swift | 1.167 | 83,36 % | 74,87 | 189,44 |
| Mako Speed | 1.154 | 82,43 % | 81,70 | 173,78 |
| Mako Pro | 1.165 | 83,21 % | 80,23 | 177,10 |

El conjunto de evaluacion cubre siete dominios sinteticos con igual peso: codigo, depuracion multi-fichero, matematicas, ciencia, finanzas cuantitativas, planificacion y uso exacto de herramientas. Todas las variantes recibieron peticiones identicas con bajo esfuerzo de razonamiento, temperatura 0, semilla 472 y limite de 512 tokens. Mako Speed obtiene el mayor throughput y la menor energia por solucion de la comparativa, con 13 respuestas correctas menos que el Swift original; el autor senala que la paridad de precision no esta demostrada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no disponible de forma oficial; el autor advierte que la inferencia BF16 puede requerir sustancialmente mas recursos que la version cuantizada y que el tamano de almacenamiento (113,65 GB) incluye la tabla de embeddings y no predice la memoria en tiempo de ejecucion.
- Espacio en disco: al menos 115 GB libres para la descarga; el repositorio completo son 34 ficheros safetensors que suman 113,65 GB (105,84 GiB).
- GPU recomendadas: no disponible para BF16. La unica plataforma documentada es Intel Arc Pro B70, y solo para la variante EXL3 de 4,17 bpw.
- GPU de consumo: no disponible. El checkpoint BF16 excede con claridad la memoria de tarjetas de consumo habituales; para ese escenario el autor remite a la build EXL3.
- Opciones de despliegue: software que soporte explicitamente `Qwen4MoeForConditionalGeneration`, incluidos los embeddings de n-gramas; se registra Transformers 5.26.0.dev0. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en BF16. En EXL3 sobre Intel Arc Pro B70, Mako Speed reporta 81,70 soluciones por minuto y 173,78 julios por solucion en el conjunto de evaluacion descrito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (EXL3, 1.400 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mako-Speed-Qwen4-35B-A3B (BF16) | 35B-A3B segun identificador; 40 capas, 8/256 expertos + compartido | No disponible | 82,43 % y 81,70 sol/min (build EXL3) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Mako-Pro-Qwen4-35B-A3B (BF16) | Misma base que Mako Speed | No disponible | 83,21 % y 80,23 sol/min (build EXL3) | Apache 2.0 | Hugging Face (modelo base declarado) |
| Swift Qwen4-35B-A3B | Base de la que derivan ambos | No disponible | 83,36 % y 74,87 sol/min (build EXL3) | No disponible en la informacion proporcionada | Hugging Face (ukisai/Swift-Qwen4-35B-A3B) |

La comparativa se limita a la propia familia Mako y a su base Swift, porque la informacion disponible no incluye otros modelos de referencia con datos verificables.

## Limitaciones y advertencias

- Etiqueta experimental: el propio autor califica la release como experimental (v1.0 Experimental) y senala que la paridad de precision frente al Swift original no esta demostrada (13 aciertos menos en 1.400 tareas).
- Ausencia de benchmarks BF16: no hay mediciones de inferencia en BF16; todas las cifras publicadas son de builds EXL3 sobre Intel Arc Pro B70 y pueden variar con la precision, el runtime y la carga de trabajo.
- Riesgo de alucinacion en codigo y llamadas a herramientas: el autor recomienda revisar el codigo generado y las llamadas a herramientas antes de usarlos.
- Idoneidad no establecida para dominios de alto riesgo: las pruebas no acreditan aptitud para trading ni para decisiones de alto impacto.
- Dependencia de software: requiere un loader que soporte `Qwen4MoeForConditionalGeneration` y los embeddings de n-gramas; la configuracion apunta a Transformers 5.26.0.dev0, por lo que hay que comprobar compatibilidad antes de reservar memoria.
- Descarga incompleta frecuente: el autor advierte de que la secuencia numerada de ficheros por si sola esta incompleta y hay que descargar el repositorio entero siguiendo el indice, incluido `model-00011-weights.safetensors`.
- Ejecucion de codigo remoto: la guia del tokenizer y los ficheros de compatibilidad incluyen codigo que debe revisarse antes de habilitar remote code execution.
- Idiomas y sesgos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse los avisos de atribucion y modificacion de NOTICE.md al redistribuir el checkpoint o derivados.
- Recuento de parametros sin verificar: la plataforma advierte de que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16
- Variante cuantizada EXL3: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-EXL3-4.17bpw
- Modelo base Mako Pro: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16
- Base original Swift Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
- Coleccion Mako: https://huggingface.co/collections/SharkQuant/sharkquant-mako-qwen4-fusion-series-6b254d8cd4b4c1d0ded8c41c
- Indice de tensores: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16/blob/main/model.safetensors.index.json
- Avisos de fuentes y modificaciones: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16/blob/main/NOTICE.md
- Guia del tokenizer: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16/blob/main/README-tokenizer.md
- Ficheros de compatibilidad del tokenizer: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16/tree/main/tokenizer-compat
- Manifiesto de integracion: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16/blob/main/provenance/Integration.json
- Manifiesto de fuentes: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16/blob/main/provenance/Sources.json
- Licencia: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16/blob/main/LICENSE
