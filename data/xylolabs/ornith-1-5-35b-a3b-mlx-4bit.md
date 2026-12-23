# Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit

## Resumen

Ornith-1.5-35B-A3B-MLX-4bit es una cuantizacion en 4 bits en formato MLX del modelo ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs para ejecucion eficiente en Apple Silicon. El modelo base emplea una arquitectura de mezcla de expertos (MoE) de tipo `qwen3_5_moe`, con 35B parametros totales y aproximadamente 3B parametros activos por token, lo que permite un rendimiento de inferencia propio de un modelo mucho mas pequeno.

La ficha se centra en la variante cuantizada: pesos MLX de 4 bits (por debajo de 4,5 bits por peso) con un tamano de repositorio de 22,3 GB, pensada para equipos con memoria unificada limitada. Xylolabs publica la familia completa de cuantizaciones (3, 4, 6 y 8 bits) junto con metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que facilita evaluar el compromiso entre memoria y fidelidad numerica.

Su relevancia actual radica en que permite ejecutar un modelo MoE de 35B en portatiles Mac con 36 GB de memoria unificada, con soporte de decodificacion especulativa MTP en oMLX y una perdida de calidad medible y documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), tipo `qwen3_5_moe` |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B, aproximadamente 3B activos por token (segun el nombre del modelo) |
| Longitud de contexto | 32K (contexto maximo indicado en la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits MLX (esta variante); la familia incluye 3, 6 y 8 bits MLX |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (`qwen3_5_moe`) de 35B parametros totales y unos 3B activos por token. La activacion dispersa reduce el coste computacional por token frente a un modelo denso del mismo tamano, manteniendo la capacidad de representacion de un modelo grande. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponderian al modelo base ornith-ai/Ornith-1.5-35B-A3B y no estan disponibles en la informacion proporcionada.

La innovacion destacable de esta publicacion es la cuantizacion en 4 bits realizada por Xylolabs, con evaluacion cuantitativa frente a la referencia BF16 en WikiText-2, conversacion y prosa reservada. Ademas, la model card indica soporte de decodificacion especulativa MTP (multi-token prediction) en oMLX >= 0.8.6rc1, activable con `mtp_enabled = true`. La cuantizacion se situa por debajo de 4,5 bits por peso y esta orientada a entornos con memoria limitada, emparejada con una variante de 8 bits de mayor fidelidad.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de codigo: capacidades esperables del modelo base, aunque no se documentan de forma especifica en la model card de la cuantizacion.
- Decodificacion especulativa MTP para acelerar la inferencia en oMLX.
- Ejecucion local en Apple Silicon mediante MLX (`mlx_lm` y oMLX).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling, function calling y uso como agente: no documentado en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto en un MacBook Pro de 36 GB de memoria unificada, sin depender de la nube.
- Generacion de texto en entornos con privacidad estricta: al ejecutarse integramente en local con MLX, es adecuado para procesar documentos sensibles que no pueden salir del dispositivo.
- Prototipado de aplicaciones de IA en Apple Silicon: permite a desarrolladores probar un modelo MoE de 35B en portatiles antes de escalar a infraestructura mayor.
- Servidor local con oMLX: la model card documenta `omlx serve --model-dir ./models`, lo que permite exponer el modelo como servicio local para herramientas internas.
- Evaluacion de compromisos de cuantizacion: las metricas KL y top-1 publicadas permiten decidir entre las variantes de 3, 4, 6 y 8 bits segun la memoria disponible y la fidelidad requerida.
- Generacion de codigo asistida en local: si el modelo base rinde bien en tareas de codigo, esta variante de 4 bits permite integrarlo en editores o scripts de desarrollo sin GPU dedicada.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 (divergencia KL media y acuerdo top-1 en WikiText-2, chat y prosa reservada), no benchmarks de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (esta variante) | 22,298 | 0,045724 | 90,73% | 0,035178 | 93,41% | 0,043632 | 91,73% | 7/7 |
| Xylolabs MLX 8-bit | 37,734 | 0,022047 | 93,62% | 0,013537 | 95,94% | 0,016231 | 94,55% | 7/7 |
| Xylolabs MLX 6-bit | 29,074 | 0,026272 | 92,89% | 0,018060 | 95,30% | 0,020137 | 93,98% | 7/7 |
| Xylolabs MLX 3-bit | 17,601 | 0,108708 | 86,13% | 0,082174 | 89,66% | 0,114123 | 86,49% | 38/40 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: segun la model card, la variante 4-bit cabe con 32K de contexto en equipos Apple Silicon con 36 GB, 48 GB, 64 GB, 128 GB y 256 GB de memoria unificada (MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra).
- Tamano en disco: 22,3 GB de repositorio para los pesos de 4 bits.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente; los pesos estan en formato MLX para Apple Silicon. No se documenta compatibilidad con CUDA en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta (MacBook Pro y Mac Studio con 36 GB o mas).
- Despliegue: `mlx_lm.generate` y oMLX (`omlx serve`), con decodificacion especulativa MTP disponible en oMLX >= 0.8.6rc1.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-4bit | 35B totales / ~3B activos | 32K | MLX 4-bit | MIT | Esta variante, 22,3 GB, orientada a memoria limitada |
| Ornith-1.5-35B-A3B-MLX-8bit | 35B totales / ~3B activos | 32K | MLX 8-bit | MIT | Mayor fidelidad (KL 0,022 en WikiText-2), 37,7 GB |
| Ornith-1.5-35B-A3B-MLX-6bit | 35B totales / ~3B activos | 32K | MLX 6-bit | MIT | Compromiso intermedio, 29,1 GB |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35B totales / ~3B activos | No disponible | No disponible | No disponible | Referencia BF16 frente a la que se mide la cuantizacion |

No se dispone de datos de modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce perdida de fidelidad medible: KL de 0,0457 en WikiText-2 y acuerdo top-1 del 90,73% frente a BF16; para tareas sensibles a la precision numerica puede ser preferible la variante de 6 u 8 bits.
- El recuento de parametros del nombre (35B-A3B) no esta verificado; no debe inferirse el tamano exacto de pesos ni la VRAM a partir de el.
- Los pesos estan en formato MLX y estan pensados para Apple Silicon; no se documenta su uso en GPUs NVIDIA o AMD.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni datos de entrenamiento en la model card de esta cuantizacion.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base ornith-ai/Ornith-1.5-35B-A3B, cuya licencia no se detalla en la informacion disponible.
- El contexto maximo documentado es de 32K; no se indica si el modelo base soporta ventanas mayores.
- El soporte de decodificacion especulativa MTP requiere oMLX >= 0.8.6rc1, una version candidata, lo que implica riesgo de inestabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-3bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
