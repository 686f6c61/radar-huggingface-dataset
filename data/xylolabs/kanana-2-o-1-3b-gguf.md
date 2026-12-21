# Xylolabs/kanana-2-o-1.3b-GGUF

## Resumen

kanana-2-o-1.3b-GGUF es la distribucion cuantizada en formato GGUF del modelo omnimodal kanana-2-o-1.3b de Kakao, publicada por Xylolabs. El modelo base es un modelo compacto de unos 1.530 millones de parametros que combina un LLM de 1,29B (kanana-2-1.3b-instruct) con un codificador de vision tiny (98,7M), un proyector de vision (6,8M), un codificador de audio tiny (122M) y un proyector de audio (11M). Esta variante GGUF es solo texto, pensada para ejecutarse en llama.cpp estandar.

La relevancia de esta publicacion radica en que permite ejecutar en hardware modesto un modelo disenado para coreano e ingles con capacidades de comprension de imagen, audio y reconocimiento de voz multihablante en el modelo original. Las cuantizaciones han sido calibradas con una matriz de importancia bilingue (coreano, ingles y codigo), lo que mejora la fidelidad frente a cuantizaciones genericas en un modelo de parametros reducidos.

El repositorio ocupa 7,8 GB e incluye ocho niveles de cuantizacion desde Q8_0 (1,55 GB) hasta IQ2_M (0,64 GB), con metricas de divergencia KL y acuerdo top-1 frente a la version BF16. La licencia es la Kanana Open License, heredada byte a byte del modelo base de Kakao.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM transformer (kanana-2-1.3b-instruct) con codificadores de vision y audio en el modelo base; la variante GGUF es solo texto |
| Parametros totales | 1.455.663.936 segun metadatos del Hub; el modelo base completo declara ~1,53B incluyendo codificadores |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en los ejemplos de ejecucion de la model card |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XS, IQ2_M |
| Idiomas soportados | coreano (ko) e ingles (en) |
| Licencia | Kanana Open License (license: other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base kanana-2-o-1.3b es un modelo omnimodal de Kakao que entiende texto, imagen y audio y responde en texto. Se construye sobre el LLM kanana-2-1.3b-instruct (1,29B), al que se anaden un codificador de vision tiny (98,7M) con un proyector MLP de fusion de parches 2x2 (6,8M) y un codificador de audio tiny (122M) con un proyector C-Abstractor 1-D (11M). El total declarado es de aproximadamente 1,53B de parametros.

La variante publicada por Xylolabs es una cuantizacion GGUF solo texto del modelo base, calibrada con una matriz de importancia bilingue de coreano, ingles y codigo (imatrix). Requiere llama.cpp estandar version b13072 o posterior. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos no estan disponibles. La innovacion destacable del modelo base es la integracion de STT en streaming con traduccion y ASR multihablante, aunque estas capacidades no estan presentes en esta distribucion GGUF solo texto.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y respuesta a preguntas generales (la model card cita como ejemplo la pregunta sobre la capital de Corea del Sur).
- Soporte de plantilla de chat mediante `--jinja` en llama.cpp.
- En el modelo base (no en esta variante GGUF): comprension de imagen y documentos, reconocimiento de voz en streaming, traduccion coreano-ingles en streaming, ASR multihablante de hasta 7 hablantes y 20 minutos con etiquetas de hablante y marcas de tiempo, y tool calling desde peticiones escritas o habladas mediante la interfaz `tools` de OpenAI.
- Capacidades multilingues limitadas a coreano e ingles.
- No se documentan modo de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso

- Asistente conversacional en coreano e ingles en local: el modelo puede gestionar dialogos multi-turno con hasta 32.768 tokens de contexto, adecuado para despliegues en entornos sin conexion o con requisitos de privacidad.
- Generacion de texto en aplicaciones embebidas: con cuantizaciones de 0,64 a 0,95 GB, cabe en dispositivos con poca memoria y permite inferencia en CPU o GPU de gama baja.
- Prototipado rapido de pipelines de chat: la compatibilidad con llama-server y `--jinja` facilita exponer una API compatible con OpenAI para pruebas de integracion.
- Clasificacion y resumen de texto en coreano: util para procesar documentacion o tickets en coreano con un modelo que mantiene calidad razonable en Q4_K_M (90,50% de acuerdo top-1 en el conjunto held-out bilingue).
- Filtrado y preprocesado en pipelines de datos: el bajo coste de inferencia permite usarlo como modelo auxiliar para etiquetado o generacion de respuestas en lotes.
- Educacion y demostraciones: el modelo permite mostrar inferencia local de un LLM coreano-ingles en portatiles o equipos de laboratorio con recursos limitados.
- Base para fine-tuning ligero: al ser un modelo de 1,3B, es viable ajustarlo con LoRA en GPUs de consumo para dominios especificos en coreano o ingles.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion frente a kanana-2-o-1.3b-BF16.gguf sobre WikiText-2 (80x512), Chat (33x512) y un conjunto held-out bilingue coreano/ingles/codigo (39x512). No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 1,55 GB | 0,001280 | 98,08% | 0,001007 | 98,24% | 0,001287 | 97,94% | 6/7 |
| Q6_K | 1,26 GB | 0,003979 | 96,28% | 0,003513 | 96,96% | 0,003609 | 96,67% | 6/7 |
| Q5_K_M | 1,08 GB | 0,009567 | 94,55% | 0,008914 | 95,56% | 0,009948 | 94,80% | 6/7 |
| Q4_K_M | 0,95 GB | 0,034470 | 89,98% | 0,033628 | 91,85% | 0,036189 | 90,50% | 6/7 |
| IQ4_XS | 0,84 GB | 0,036558 | 90,28% | 0,038066 | 91,31% | 0,040387 | 90,41% | 6/7 |
| Q3_K_M | 0,79 GB | 0,126906 | 82,75% | 0,127721 | 84,53% | 0,117037 | 83,89% | 6/7 |
| IQ3_XS | 0,71 GB | 0,198111 | 76,96% | 0,190549 | 81,44% | 0,205491 | 77,70% | 7/7 |
| IQ2_M | 0,64 GB | 0,453208 | 66,42% | 0,463775 | 69,72% | 0,485883 | 67,45% | 6/7 |

Las cuantizaciones por debajo de 4,5 bits por peso estan marcadas como orientadas a entornos con memoria limitada.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,64 GB (IQ2_M) y 1,55 GB (Q8_0) solo para los pesos; hay que anadir la memoria de la cache KV para el contexto configurado (hasta 32.768 tokens).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM efectiva para cuantizaciones bajas; para Q8_0 con contexto largo se recomienda al menos 4 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU con memoria compartida para cuantizaciones de 4 bits o menos.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server) en version b13072 o posterior; tambien es compatible con endpoints compatibles con OpenAI segun las etiquetas del repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Parametros de ejecucion recomendados por el autor: `-ngl 99 -fa on -c 32768 --jinja`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-GGUF (este) | 1,46B (1,53B en el base) | 32.768 | ko, en | Kanana Open License | GGUF |
| kanana-2-1.3b-instruct | 1,29B | no disponible | ko, en | Kanana Open License (heredada) | no disponible |
| kanana-2-o-1.3b (modelo base) | ~1,53B | no disponible | ko, en | Kanana Open License | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables de terceros, por lo que la comparativa se limita a las variantes de la propia familia Kanana 2.

## Limitaciones y advertencias

- Esta distribucion GGUF es solo texto: no incluye las capacidades de vision, audio, STT ni tool calling por voz del modelo base.
- Idiomas limitados a coreano e ingles; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Las cuantizaciones por debajo de 4,5 bits por peso (Q3_K_M, IQ3_XS, IQ2_M) muestran perdidas notables de fidelidad: IQ2_M baja al 66,42% de acuerdo top-1 en WikiText-2.
- Riesgo de alucinacion inherente a modelos de 1,3B; no se han publicado evaluaciones especificas de factualidad.
- La Kanana Open License es una licencia personalizada (license: other); es necesario revisar el archivo LICENSE y NOTICE antes de cualquier uso comercial.
- No se documentan sesgos conocidos en la informacion disponible.
- Requiere llama.cpp b13072 o posterior; versiones anteriores pueden no soportar el modelo correctamente.
- El contexto de 32.768 tokens en los ejemplos puede consumir memoria adicional significativa en la cache KV.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-GGUF
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de vision: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao sobre kanana-2-o-1.3b: https://tech.kakao.com/posts/853
- Benchmarks detallados: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-GGUF/blob/main/accuracy-by-size.csv
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Papers citados en los tags: arxiv:2605.27984 y arxiv:2604.19782 (no se dispone de titulo ni enlace directo en la informacion proporcionada)
