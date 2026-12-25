# Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una familia de builds cuantizados en GGUF para llama.cpp del modelo multimodal Muse Glimmer 1.5 30B, publicado por Meta Superintelligence Labs y modificado por Xylolabs para eliminar los rechazos del modelo de lenguaje mediante una proyección sin entrenamiento (abliteration). La visión no se modifica: el codificador de percepción se distribuye aparte como `mmproj-Muse-Glimmer-1.5-30B-Uncensored-Q8_0.gguf` (2,052 GB) y el pipeline declarado es `image-text-to-text`.

El modelo base es un transformer causal denso de aproximadamente 29,6B parámetros con codificador de percepción dedicado, 52 capas y dimensión oculta de 6656, orientado a flujos agenticos y generación de código con despliegue local. Muse Glimmer 1.5 añade frente a la versión 1.0 soporte de contexto superior a 1M de tokens, trazas de razonamiento y llamadas a herramientas más concisas, entrada nativa de imagen y vídeo, y decodificación especulativa con el drafter DFlash-2 de Meta.

La relevancia práctica del repositorio es que ofrece 12 builds desde IQ2_XS (8,714 GB) hasta Q8_0 (29,613 GB) con métricas de degradación medidas (KL medio y Top-1 frente al BF16 sin censura), lo que permite elegir el compromiso tamaño/calidad segun la VRAM disponible. El repositorio acumula 14.339 descargas y el tamaño total del repo es de 189,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (perception encoder) |
| Parametros totales | 27.854.794.240 segun metadatos del Hub; aproximadamente 29,6B segun la model card del modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1M+ tokens (segun la model card del modelo base) |
| Tipos de cuantizacion | IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos BF16 completos en el repo Xylolabs/Muse-Glimmer-1.5-30B-Uncensored |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con 52 capas, dimensión oculta de 6656 y un codificador de percepción independiente que habilita la entrada de imagen y vídeo. Los builds GGUF se generaron con cuantizacion asistida por matriz de importancia (etiqueta `imatrix`) y el repositorio incluye tablas de selección de tokens en Q8_0 para el drafter especulativo. La model card del modelo base menciona destilación con conciencia de cuantizacion y decodificación especulativa como palancas para acelerar la inferencia local.

Sobre el proceso de abliteration, la model card del repositorio indica únicamente que los rechazos se eliminaron del modelo de lenguaje con una proyección sin entrenamiento, sin detallar el dataset ni el procedimiento; tampoco se documentan el número de tokens de entrenamiento, la composición del corpus, ni si hubo RLHF o DPO. Las benchmarks declaradas se midieron en BF16 antes de cuantizar y con el modo de pensamiento desactivado.

## Capacidades

- Generación de texto conversacional en pipeline `image-text-to-text`.
- Comprensión de imagen y vídeo mediante el codificador de percepción, que se descarga automáticamente con `-hf`.
- Capacidades agenticas y de codigo reforzadas frente a Muse Glimmer 1.0, con trazas de razonamiento y secuencias de tool calls más breves.
- Soporte de llama.cpp con opciones `--jinja`, `-fa on` (flash attention) y decodificación especulativa mediante `--spec-type draft-dflash2`.
- Modo de pensamiento (thinking) presente en el modelo base: las benchmarks se reportaron con thinking desactivado.
- Compatibilidad con endpoints (`endpoints_compatible`).
- Idiomas soportados: no disponibles.

## Casos de uso

- Atención al cliente automatizada: la ventana de 1M+ tokens permite mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar el contexto.
- Generación de código en producción: el modelo base está optimizado para tareas de programación y puede integrarse en pipelines de CI/CD con llama-server exponiendo una API compatible con endpoints.
- Agentes de larga duración: las trazas de razonamiento y tool calls más concisas reducen el coste computacional en bucles de razonamiento de varios pasos.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite extraer y razonar sobre capturas, diagramas o escaneos junto con texto.
- Despliegue local en estación de trabajo: con Q4_K_M (16,935 GB) el modelo cabe en una GPU consumer de 24 GB junto con el proyector de 2,052 GB, con KL medio de 0,022803 y Top-1 del 94,48%.
- Investigación sobre modelos sin censura: útil para estudiar diferencias de comportamiento entre el modelo original y la variante abliterada, con benchmarks comparativos ya publicados (MMLU 84,72% frente a 83,96%).
- Aceleración de inferencia con decodificación especulativa: el drafter DFlash-2 Q4_K_M (1,697 GB) puede reducir la latencia en generación greedy, con la salvedad de que los logits del modelo objetivo cambian con el tamaño de batch.

## Benchmarks y rendimiento

Benchmarks del modelo base en BF16 antes de cuantizar, con thinking desactivado:

| | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 84,72% | 94,62% | 70,99% | 85,07% | 70,61% |
| Uncensored | 83,96% | 94,24% | 69,97% | 84,33% | 73,01% |

Degradación de cada cuantizacion frente al BF16 sin censura (WikiText-2, chat y texto reservado; "Answers" = respuestas correctas a siete prompts):

| Build | GB | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|
| IQ2_XS | 8,714 | 0,389896 | 76,28% | 6/7 |
| IQ2_S | 9,131 | 0,311260 | 78,78% | 5/7 |
| IQ2_M | 9,845 | 0,228575 | 81,98% | 7/7 |
| IQ3_XXS | 11,142 | 0,135105 | 86,22% | 7/7 |
| IQ3_S | 12,524 | 0,081107 | 89,30% | 7/7 |
| Q3_K_M | 13,681 | 0,080435 | 89,06% | 7/7 |
| IQ4_XS | 15,218 | 0,030929 | 93,35% | 7/7 |
| Q4_K_S | 16,134 | 0,025548 | 94,07% | 7/7 |
| Q4_K_M | 16,935 | 0,022803 | 94,48% | 7/7 |
| Q5_K_M | 19,811 | 0,007340 | 96,88% | 7/7 |
| Q6_K | 22,867 | 0,003297 | 97,99% | 7/7 |
| Q8_0 | 29,613 | 0,001174 | 98,78% | 7/7 |

Los builds marcados con asterisco en la model card (IQ2_XS a IQ4_XS) están por debajo de 4,5 bpw y se destinan a entornos con memoria limitada.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 11 GB con IQ2_XS (8,714 GB de pesos más overhead de contexto) hasta unos 32 GB con Q8_0 (29,613 GB), sumando en todos los casos 2,052 GB del proyector de visión si se usa entrada multimodal.
- GPU recomendadas: A100 40/80 GB o H100 para Q6_K y Q8_0 con contexto largo; RTX 4090 (24 GB) o A6000 (48 GB) para Q4_K_M y Q5_K_M.
- Cabe en GPU consumer: sí, en tarjetas de 24 GB con Q4_K_M (16,935 GB) o Q5_K_M (19,811 GB) y margen para el proyector; en tarjetas de 12-16 GB con IQ2_M, IQ3_S o Q3_K_M.
- Opciones de despliegue: llama.cpp (`llama-server -hf Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF:Q4_K_M -ngl 99 -fa on --jinja`), con soporte de decodificación especulativa mediante `-md dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf --spec-type draft-dflash2 --spec-draft-n-max 7 -ngl 99 -ngld 99`.
- Latencia y throughput: no disponible (la model card remite las tasas de aceptación del drafter a BENCHMARKS.md, sin cifras en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (este) | ~27,9B segun Hub / ~29,6B segun card | 1M+ | Apache-2.0 | GGUF | Abliterado, multimodal, 12 builds cuantizados |
| Muse-Glimmer-1.5-30B (original, Meta) | ~29,6B | 1M+ | Apache-2.0 | BF16 | Sin abliterar; MMLU 84,72% y GSM8K 94,62% |
| Muse-Glimmer-1.5-30B-Uncensored (Xylolabs) | ~29,6B | 1M+ | Apache-2.0 | BF16 | Version completa sin cuantizar del mismo modelo |
| Muse-Glimmer 1.0 | no disponible | no disponible | Apache-2.0 | no disponible | Generacion anterior; la 1.5 mejora agentica y codigo sin aumentar tamano |

No se dispone de datos de modelos de terceros de la misma categoria en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos mediante una proyección sin entrenamiento; esto reduce las barreras de seguridad del modelo base y puede aumentar la probabilidad de generar contenido dañino o inapropiado. La model card enlaza USAGE_POLICY.md y NOTICE, que conviene revisar antes de un despliegue en produccion.
- La variante sin censura presenta caidas medibles frente al original: MMLU 83,96% frente a 84,72%, GSM8K 94,24% frente a 94,62%, ARC-Challenge 69,97% frente a 70,99% y HellaSwag 84,33% frente a 85,07%. IFEval mejora (73,01% frente a 70,61%).
- La cuantizacion por debajo de 4,5 bpw degrada la calidad de forma notable: IQ2_S obtiene 5/7 respuestas correctas y un KL medio de 0,311260, frente a 0,022803 en Q4_K_M.
- Con decodificación especulativa, la salida greedy puede diferir de la decodificación normal porque los logits del modelo objetivo cambian con el tamaño de batch.
- Sesgos conocidos, idiomas soportados y comportamiento en idiomas distintos del inglés no están documentados en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero las restricciones adicionales de USAGE_POLICY.md no han sido detalladas en la información proporcionada.
- El soporte nativo de Muse Glimmer 1.5 en motores upstream es temporalmente limitado segun la propia model card, que redirige a una guía de inicio de sesión rápida.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Pesos BF16 sin cuantizar: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Drafter DFlash-2 (assistant): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Benchmarks detallados: BENCHMARKS.md en el repositorio
- Scores por tamano: accuracy-by-size.csv en el repositorio
- Paper de referencia: arxiv:2504.13181
- Paper de referencia: arxiv:2609.19969
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
