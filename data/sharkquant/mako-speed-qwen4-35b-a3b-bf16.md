# SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16

## Resumen

Mako Speed Qwen4-35B-A3B BF16 es un fine-tune experimental del modelo Qwen4-35B-A3B, publicado por SharkQuant. Se construye a partir de SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16 (que, a su vez, deriva de ukisai/Swift-Qwen4-35B-A3B) mediante la fusión de cuatro adaptadores de codigo (Fable 5, DeepSeek V4.1 Flash, GLM 5.2 y Kimi K3) aplicada exclusivamente a las 90 proyecciones Gated DeltaNet del modelo base, dejando intactos los pesos de atencion y de expertos.

El modelo es una variante de razonamiento y generacion de codigo orientada a reducir la verbosidad: segun las mediciones del autor, genera un 9,53 % menos de tokens de razonamiento, produce un 9,13 % mas de respuestas correctas por minuto y consume un 8,26 % menos de energia de GPU por problema resuelto frente al baseline Swift, con una caida relativa de precision global del 1,11 %. La arquitectura es un transformer hibrido con capas Gated DeltaNet y atencion dispersa, con mezcla de expertos (8 de 256 expertos enrutados por token mas un experto compartido).

La relevancia actual reside en su enfoque de eficiencia en inferencia local: el checkpoint BF16 completo incluye el codificador de vision, los pesos nativos de prediccion multi-token y la tabla completa de embeddings n-gram, lo que permite cuantizar sin depender de descargas adicionales. El modelo esta marcado como experimental y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Gated DeltaNet y atencion dispersa; mezcla de expertos (MoE) |
| Parametros totales | 35B (segun la nomenclatura del modelo; recuento no verificado) |
| Parametros activos | 3B (segun la nomenclatura A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; build EXL3 a 4,17 bpw publicada por el autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer hibrido en el que cada grupo de cuatro capas de decoder contiene tres capas Gated DeltaNet y una capa de atencion dispersa. El enrutamiento MoE selecciona 8 de 256 expertos enrutados por token, ademas de un experto compartido. El checkpoint contiene 1.463 tensores BF16 y 3 tensores enteros.

El entrenamiento de Mako Speed no parte de cero: se aplica una fusion de rango 64 con fuerza uniforme de 1,50 en aritmetica FP32 y un unico redondeo a BF16 sobre las proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj` de las 30 capas GDN. Los cuatro adaptadores de codigo se mezclan en partes iguales (un cuarto de cada uno). Las 40 proyecciones de atencion se conservan tal como estan en Swift. El resultado es que 1.336 tensores son identicos en los tres checkpoints (Qwen4 stock, Swift y Mako Speed), incluidos los expertos enrutados. El autor no documenta el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think), orientado a reducir la verbosidad del razonamiento.
- Generacion y depuracion de codigo, con especial enfasis en tareas de codigo y depuracion multi-archivo.
- Capacidades de vision: el pipeline es image-text-to-text y el checkpoint incluye el codificador de vision.
- Prediccion multi-token nativa (pesos MTP incluidos en el checkpoint).
- Tabla completa de embeddings n-gram incluida, util para cuantizacion y despliegue.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas en la model card.

## Casos de uso

- Asistente de programacion en local: el modelo puede generar y revisar codigo en un equipo con una unica GPU de consumo o profesional, gracias a su naturaleza MoE de 3B parametros activos y a la reduccion de tokens de razonamiento, que acelera la respuesta percibida en tareas de codigo.
- Depuracion de proyectos multi-archivo: la variante Speed mantiene estable la precision combinada de codigo y depuracion frente a Swift (+1,08 % relativo en depuracion multi-archivo), por lo que es adecuada para analizar trazas y proponer parches en repositorios medianos.
- Despliegue con restricciones energeticas: al consumir un 8,26 % menos de energia de GPU por problema resuelto, encaja en entornos con presupuesto termico o electrico ajustado, como estaciones de trabajo o servidores edge con GPU Intel Arc Pro B70.
- Cuantizacion y distribucion propia: al incluir el codificador de vision, los pesos MTP y la tabla n-gram completa en BF16, un equipo puede generar sus propias cuantizaciones (por ejemplo EXL3 a 4,17 bpw) sin depender de checkpoints adicionales.
- Evaluacion comparativa de tecnicas de fusion de adaptadores: el autor publica hashes de origen y destino por tensor, lo que permite reproducir y auditar el proceso de merge en experimentos de investigacion sobre model merging.
- Tareas de vision-lenguaje basicas: al ser un modelo image-text-to-text, puede usarse para describir imagenes o responder preguntas sobre capturas y diagramas, siempre que se valide su precision, no documentada en la model card.
- Generacion de codigo en pipelines de CI/CD: no disponible como capacidad verificada; la model card no documenta tool calling ni integracion con herramientas.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a una comparacion interna del autor entre Mako Pro, Mako Speed y Swift, todos ejecutados en EXL3 a 4,17 bpw sobre una Intel Arc Pro B70. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La inferencia en BF16 no ha sido evaluada por el autor.

| Metrica (relativa a Swift EXL3) | Mako Pro | Mako Speed |
|---|---:|---:|
| Respuestas correctas por minuto | +7,16 % | +9,13 % |
| Energia de GPU por respuesta correcta | -6,51 % | -8,26 % |
| Tokens de razonamiento | -7,45 % | -9,53 % |
| Precision en codigo y depuracion | +3,03 % | 0,00 % |
| Precision global | -0,17 % | -1,11 % |
| Precision en codigo | +3,45 % | -1,38 % |
| Precision en depuracion multi-archivo | +2,70 % | +1,08 % |
| Precision en matematicas | -1,70 % | -3,41 % |
| Precision en ciencia | no disponible | no disponible |

La velocidad de decodificacion aumento menos de un 1 % en ambos casos: la ganancia procede de respuestas mas cortas (7,0 % y 9,4 % menos de tokens de salida totales para Pro y Speed, respectivamente).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 113,7 GB en BF16; el autor advierte explicitamente de no inferir el tamano de pesos ni la VRAM a partir del recuento de parametros sin verificar.
- GPU recomendadas: el autor solo documenta pruebas en una Intel Arc Pro B70 con la build EXL3 a 4,17 bpw. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; no se han publicado mediciones en GPUs consumer.
- Opciones de despliegue: transformers (libreria declarada en la model card); existe una build EXL3 publicada por el autor. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponibles en valores absolutos; solo se publican variaciones relativas frente a Swift (menos del 1 % de mejora en velocidad de decodificacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mako Speed Qwen4-35B-A3B BF16 | 35B totales / 3B activos (no verificado) | no disponible | +9,13 % respuestas correctas/min y -9,53 % tokens de razonamiento frente a Swift (EXL3, B70) | Apache 2.0 | Hugging Face, 50 descargas |
| Mako Pro Qwen4-35B-A3B BF16 | 35B totales / 3B activos (no verificado) | no disponible | +7,16 % respuestas correctas/min; +3,03 % en codigo y depuracion frente a Swift | Apache 2.0 | Hugging Face |
| Swift Qwen4-35B-A3B | 35B totales / 3B activos (no verificado) | no disponible | Baseline de la comparacion; mejor precision global | no disponible | Hugging Face (ukisai) |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos (no verificado) | no disponible | No comparado en la model card | no disponible | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Modelo marcado como experimental (v1.0); no se recomienda su uso en produccion sin validacion propia.
- La precision global cae un 1,11 % relativo frente a Swift y la precision en matematicas cae un 3,41 % relativo; el modelo prioriza velocidad sobre exactitud.
- La ganancia de rendimiento procede de respuestas mas cortas, no de una decodificacion mas rapida (menos del 1 % de mejora). En tareas que requieren razonamiento extenso, la reduccion de tokens puede degradar la calidad.
- No se han evaluado los pesos BF16: todas las metricas provienen de la build EXL3 a 4,17 bpw en una Intel Arc Pro B70, por lo que la generalizacion a otras cuantizaciones y GPUs es incierta.
- El recuento de parametros no esta verificado y el autor advierte de no inferir tamano de pesos ni VRAM a partir de el.
- No se documentan sesgos conocidos, idiomas soportados ni riesgo de alucinacion.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen4-35B-A3B conviene revisar las condiciones del modelo base y del checkpoint Swift.
- La fusion se aplico con fuerza 1,50 sobre las proyecciones GDN; no hay analisis publicado del impacto de ese hiperparametro en dominios distintos de codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16
- Build EXL3: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-EXL3-4.17bpw
- Mako Pro: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16
- Baseline Swift: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-EXL3-4.17bpw
- Coleccion Mako Qwen4 Fusion Series: https://huggingface.co/collections/SharkQuant/sharkquant-mako-qwen4-fusion-series-6b254d8cd4b4c1d0ded8c41c
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Swift Qwen4-35B-A3B (ukisai): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
- Provenance Integration.json: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16/blob/main/provenance/Integration.json
- Provenance Sources.json: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16/blob/main/provenance/Sources.json
- Indice de tensores: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16/blob/main/model.safetensors.index.json
- Atribucion: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16/blob/main/NOTICE.md
