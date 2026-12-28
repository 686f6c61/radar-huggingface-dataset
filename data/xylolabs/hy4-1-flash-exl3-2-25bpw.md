# Xylolabs/Hy4.1-flash-EXL3-2.25bpw

## Resumen

Hy4.1-flash-EXL3-2.25bpw es una cuantizacion en formato EXL3 (2,25 bits por peso) del modelo multimodal Hy4.1-flash de Tencent, preparada por Xylolabs para su uso con ExLlamaV3 y TabbyAPI. El modelo original es un MoE de 220.000 millones de parametros totales (64.000 millones de ellos corresponden a parametros Engram) con solo 12.000 millones de parametros activos por token, y acepta entradas de texto e imagen con una ventana de contexto de hasta 1M de tokens.

Esta version cuantizada ocupa 74,4 GB, lo que supone 17,5 GB menos que el archivo GGUF IQ2_M del mismo autor, con una divergencia KL inferior en respuestas propias (0,0975 frente a 0,1084) y entre un 43 % y un 61 % menos de KL que el archivo de 2,0 bpw de Honkware. Requiere 51 GB de VRAM en GPU (53 GB con contexto de 131.072 tokens) y 25 GB en SSD o RAM para `ngram_embedding.safetensors`.

Es relevante porque permite ejecutar un modelo MoE multimodal de 220B en configuraciones con memoria muy limitada, algo imposible con los pesos BF16 originales, manteniendo un acuerdo top-1 del 93,5 % con respecto al modelo BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con backbone de lenguaje de 42 capas y parametros Engram |
| Parametros totales | 220B en el modelo base (24.657.927.245 parametros de pesos en los metadatos del Hub) |
| Parametros activos | 12B por token |
| Longitud de contexto | Hasta 1M tokens en el modelo base; 131.072 tokens en la configuracion documentada de esta cuantizacion |
| Tipos de cuantizacion | EXL3 a 2,25 bits por peso (2-bit); existen variantes GGUF, NVFP4, INT4, MLX, Sushi, Basalt y Strata del mismo modelo |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Tencent Hy License, Version 1.0 (license_name: tencent-hy-license) |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento

Hy4.1-flash es un modelo de mezcla de expertos (MoE) con un backbone de lenguaje de 42 capas que incluye una capa densa de feed-forward y 64.000 millones de parametros Engram sobre un total de 220.000 millones. Solo 12.000 millones de parametros estan activos por token, lo que reduce el coste computacional en inferencia. El modelo acepta de forma nativa texto e imagen y genera texto.

La cuantizacion EXL3 a 2,25 bpw reduce los pesos del modelo original a 2,25 bits por peso mediante el formato de ExLlamaV3, pensado para escenarios con memoria limitada. Xylolabs reporta mediciones de divergencia KL frente al modelo BF16 en una H200, asi como el porcentaje de acuerdo top-1 entre la cuantizacion y el BF16. Los detalles completos de datos de entrenamiento, composicion del dataset y tecnicas de alineacion del modelo base no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modelos MoE con 12B de parametros activos.
- Entrada multimodal de texto e imagen (pipeline image-text-to-text): el modelo acepta imagenes junto con texto y genera respuestas de texto.
- Modo de razonamiento configurable: admite `reasoning_effort` con el valor `no_think` para desactivar el razonamiento extendido en una peticion.
- Soporte de conversaciones multi-turno con plantilla de chat y API compatible con OpenAI en TabbyAPI (`http://127.0.0.1:5000/v1`).
- Contexto largo: hasta 1M de tokens en el modelo base; 131.072 tokens en la configuracion documentada de esta cuantizacion.
- Capacidad de trabajo administrativo y de conocimiento general, desarrollo frontend y computer use, segun las mejoras destacadas en la model card del modelo base.
- Decodificacion especulativa disponible en el modelo base mediante DFly2.1.
- Idiomas: ingles y chino.

## Casos de uso

- Analisis de imagenes con texto: el modelo recibe imagenes y preguntas en texto para describir contenido, extraer informacion o responder preguntas visuales, usando la modalidad image-text-to-text nativa.
- Asistente de documentacion tecnica con contexto largo: con 131.072 tokens de contexto en esta cuantizacion, se pueden procesar repositorios, manuales extensos o transcripciones completas en una sola sesion.
- Desarrollo frontend asistido: el modelo base destaca mejoras en desarrollo frontend, por lo que puede generar componentes, corregir maquetacion y explicar codigo en pipelines de desarrollo.
- Agentes de computer use: el modelo base incluye mejoras en computer use, lo que permite integrarlo en flujos agenticos que interpretan pantallas y deciden acciones.
- Atencion al cliente automatizada multilingue: soporta ingles y chino, con conversaciones multi-turno gestionadas a traves de la API compatible de OpenAI que expone TabbyAPI.
- Despliegue en entornos con memoria limitada: la cuantizacion necesaria de 51 GB de VRAM (53 GB a 131.072 tokens) permite ejecutar un modelo de 220B en una sola GPU con memoria suficiente, algo inviable con los pesos BF16.
- Asistente de razonamiento administrable: el modo de razonamiento se puede desactivar por peticion con `no_think`, lo que permite equilibrar latencia y profundidad de razonamiento segun la tarea.

## Benchmarks y rendimiento

La model card de la cuantizacion compara la divergencia KL frente al modelo BF16 medido en una H200 y el acuerdo top-1 con respecto al BF16. No se incluyen resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | KL, respuestas propias | KL, WikiText-2 | KL, held-out | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs EXL3 4.0 bpw | 114,7 GB | 0,0150 | 0,0287 | 0,0319 | 97,4 % |
| Xylolabs GGUF IQ3_XXS | 100,5 GB | 0,0437 | 0,0730 | 0,0701 | 95,6 % |
| Xylolabs EXL3 3.0 bpw | 96,2 GB | 0,0421 | 0,0733 | 0,0655 | 95,7 % |
| Xylolabs GGUF IQ2_M | 91,9 GB | 0,1084 | 0,1554 | 0,1379 | 93,6 % |
| Xylolabs EXL3 2.25 bpw | 74,4 GB | 0,0975 | 0,1433 | 0,1451 | 93,5 % |

Nota: las cuantizaciones por debajo de 4,5 bpw estan marcadas como destinadas a configuraciones con memoria limitada. El modelo base Hy4.1-flash destaca mejoras en trabajo administrativo, desarrollo frontend y computer use, pero no se proporcionan puntuaciones numericas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 51 GB en GPU para la configuracion base; 53 GB con contexto de 131.072 tokens.
- Almacenamiento adicional: 25 GB en SSD para `ngram_embedding.safetensors`, o en RAM si se lanza con `--ngram-ram true`.
- GPU recomendadas: no se especifican modelos concretos en la model card; las mediciones de KL se realizaron en una H200, y el requisito funcional es una GPU NVIDIA con al menos 53 GB de VRAM disponibles para contexto largo.
- GPUs de consumo: una RTX 4090 (24 GB) no tiene VRAM suficiente para esta cuantizacion; seria necesario repartir el modelo entre varias GPUs o elegir una cuantizacion menor del mismo modelo.
- Opciones de despliegue: ExLlamaV3 v1.7.5 o superior y TabbyAPI; la model card del modelo base menciona tambien vLLM y SGLang, y decodificacion especulativa con DFly2.1.
- Latencia y throughput: no se proporcionan valores concretos de latencia o throughput en la informacion disponible; los detalles de velocidad se remiten a BENCHMARKS.md en el repositorio.

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | KL (respuestas propias) | Top-1 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Xylolabs EXL3 2.25 bpw (este) | 74,4 GB | EXL3 2,25 bpw | 0,0975 | 93,5 % | Tencent Hy License 1.0 | Hugging Face |
| Xylolabs GGUF IQ2_M | 91,9 GB | GGUF IQ2_M | 0,1084 | 93,6 % | Tencent Hy License 1.0 | Hugging Face |
| Honkware 2.0 bpw | 60,8 GB | no disponible | no disponible (43-61 % mayor que este) | no disponible | no disponible | no disponible |
| tencent/Hy4.1-flash (BF16) | no disponible | BF16 | 0 (referencia) | 100 % (referencia) | Tencent Hy License 1.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 2,25 bpw introduce perdida de fidelidad: el acuerdo top-1 con el BF16 es del 93,5 % y la KL en held-out es 0,1451, valores notablemente peores que las variantes de 3,0 y 4,0 bpw.
- Esta pensada para configuraciones con memoria limitada; si hay VRAM suficiente, las versiones de 3,0 bpw o superiores ofrecen mejor fidelidad.
- Riesgo de alucinacion: no se han publicado evaluaciones de tasas de alucinacion en la informacion disponible; el modelo soporta modo de razonamiento que puede influir en la calidad de las respuestas.
- El modelo solo cubre ingles y chino; no se declara soporte para castellano ni otros idiomas.
- Requiere ExLlamaV3 v1.7.5 o posterior y una GPU NVIDIA; no funciona en hardware Apple ni en CPU con esta libreria.
- Licencia Tencent Hy License, Version 1.0: las restricciones concretas de uso comercial deben revisarse en LICENSE y NOTICE, que no se detallan en la informacion proporcionada.
- El archivo `ngram_embedding.safetensors` ocupa 25 GB adicionales en SSD o RAM, por lo que el requisito de memoria total supera los 51 GB de VRAM.
- La captura de pantalla y el modo de razonamiento requieren configuracion explicita en las peticiones (`--vision true` en el arranque y `reasoning_effort` en la peticion), lo que anade complejidad operativa.

## Enlaces

- Hugging Face de esta cuantizacion: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-2.25bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Listado de formatos del modelo: https://huggingface.co/Xylolabs/models?search=Hy4.1-flash
- Variante EXL3 4.0 bpw: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-4.0bpw
- Variante EXL3 3.0 bpw: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-3.0bpw
- Variante GGUF: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Repositorio TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- Repositorio GitHub del modelo base: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
