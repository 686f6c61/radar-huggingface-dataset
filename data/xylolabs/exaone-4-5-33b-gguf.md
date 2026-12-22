# Xylolabs/EXAONE-4.5-33B-GGUF

## Resumen

EXAONE-4.5-33B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal EXAONE 4.5 de 33B, desarrollado por LG AI Research y convertido por Xylolabs. Se trata del primer modelo de vision-lenguaje con pesos abiertos de LG AI Research: integra un codificador visual de 1,29B de parametros sobre el marco de EXAONE 4.0 para procesar imagenes y texto de forma conjunta. El modelo base contiene 31,7B de parametros de lenguaje mas 1,29B del codificador visual, con una ventana de contexto de 262.144 tokens.

La relevancia de esta publicacion radica en que ofrece pesos GGUF cuantizados con calibracion imatrix, listos para ejecutarse con llama.cpp y llama-mtmd-cli, lo que permite desplegar un modelo multimodal de 33B en hardware de consumo o estaciones de trabajo con VRAM limitada. Xylolabs publica ademas mediciones de divergencia KL frente a BF16 para cada nivel de cuantizacion, lo que facilita elegir el compromiso entre tamano en disco y fidelidad numerica.

La licencia es la EXAONE AI Model License Agreement 1.2 - NC, restringida a uso de investigacion y educativo, lo que limita su empleo comercial directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atencion hibrida (sliding window + global) y codificador visual con GQA |
| Parametros totales | 33,06B (31,7B lenguaje + 1,29B vision) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, IQ4_XS, Q3_K_M (imatrix) |
| Idiomas soportados | no disponible (el modelo base destaca en razonamiento contextual en coreano) |
| Licencia | EXAONE AI Model License Agreement 1.2 - NC (investigacion y educacion) |
| Formato de pesos | GGUF (mas proyector visual mmproj-EXAONE-4.5-33B-Q8_0.gguf, 1,38 GB) |

## Arquitectura y entrenamiento

El modelo combina un transformer causal de 64 capas principales mas 1 capa MTP (multi-token prediction) con un codificador visual dedicado. La dimension oculta es 5.120 y la dimension intermedia 27.392. La atencion sigue un patron hibrido de 16 bloques compuestos por 3 capas de sliding window attention (ventana de 4.096 tokens) y 1 capa de atencion global; las capas de atencion global no emplean Rotary Positional Embedding (NoPE). Tanto la atencion deslizante como la global usan 40 cabezas Q y 8 cabezas KV con dimension de cabeza 128. Se aplica una normalizacion reordenada (despues de atencion/MLP y antes de la conexion residual). El vocabulario tiene 153.600 tokens.

El codificador visual emplea Grouped Query Attention y RoPE 2D para los embeddings de imagen. El corte de conocimiento declarado es diciembre de 2024. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Comprension de documentos, area en la que el modelo base supera a modelos de tamano similar segun LG AI Research.
- Razonamiento contextual en coreano, con rendimiento destacado frente a modelos comparables.
- Conversacion multiturno con contexto de hasta 262.144 tokens.
- Capacidad de prediccion multi-token (capa MTP) para decodificacion especulativa.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos escaneados: el modelo puede recibir una imagen de documento y extraer texto, tablas o estructura, aprovechando su rendimiento destacado en comprension de documentos y su ventana de 262.144 tokens para procesar documentos extensos sin truncar.
- Asistencia en entornos de investigacion academica: al estar bajo licencia NC, encaja en proyectos universitarios de vision-lenguaje donde se necesita un modelo multimodal de 33B con pesos abiertos y contexto largo.
- Procesamiento de imagenes en local con llama.cpp: mediante llama-mtmd-cli y el proyector mmproj Q8_0, se puede describir o interrogar imagenes en una estacion de trabajo sin depender de APIs externas.
- Razonamiento contextual multilingue con enfasis en coreano: util para tareas de comprension lectora, resumen o preguntas y respuestas sobre textos largos en coreano.
- Prototipado de pipelines multimodales: las distintas cuantizaciones (desde Q8_0 hasta Q3_K_M) permiten ajustar el modelo a distintos presupuestos de memoria durante el desarrollo antes de escalar.
- Evaluacion comparativa de cuantizaciones: los datos de divergencia KL publicados permiten a investigadores medir el impacto de la cuantizacion en tareas concretas de vision-lenguaje.

## Benchmarks y rendimiento

La model card publica mediciones de fidelidad de cuantizacion frente a BF16 (divergencia KL y acuerdo Top-1) en WikiText-2, chat y texto reservado, medidas con llama.cpp b13270 en NVIDIA DGX Spark (GB10):

| Cuantizacion | Tamano | KL WikiText-2 | KL Chat | KL Held-out | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 35,14 GB | 0,00043 | 0,00388 | 0,00036 | 0,00156 | 98,97% | 6/7 |
| Q6_K | 28,09 GB | 0,00140 | 0,00528 | 0,00115 | 0,00261 | 98,42% | 6/7 |
| Q5_K_M | 24,84 GB | 0,00403 | 0,01052 | 0,00331 | 0,00595 | 97,19% | 7/7 |
| Q4_K_M | 20,05 GB | 0,01826 | 0,03105 | 0,01496 | 0,02142 | 94,19% | 7/7 |
| IQ4_NL | 19,59 GB | 0,02032 | 0,03236 | 0,01762 | 0,02344 | 94,24% | 5/7 |
| IQ4_XS | 18,19 GB | 0,02253 | 0,03531 | 0,01973 | 0,02585 | 94,02% | 6/7 |
| Q3_K_M | 16,08 GB | 0,05661 | 0,07363 | 0,05180 | 0,06068 | 90,22% | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para el modelo base; la model card menciona resultados de evaluacion en tareas vision-lenguaje y generales, pero la tabla aparece truncada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas overhead de contexto y el proyector visual (1,38 GB). Q8_0 ronda los 35 GB, Q4_K_M los 20 GB y Q3_K_M los 16 GB.
- GPU recomendadas: NVIDIA DGX Spark (GB10) fue el hardware usado para las mediciones; para Q8_0 se requiere una GPU con 40 GB o mas (A100 40/80 GB, H100, L40S). Para Q4_K_M y cuantizaciones menores cabe en GPUs de 24 GB (RTX 4090, RTX 3090) con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones de 4 bits o menos; con Q3_K_M puede caber en GPUs de 16-24 GB.
- Opciones de despliegue: llama.cpp (llama-mtmd-cli, llama-server), Ollama y cualquier runtime compatible con GGUF y proyector multimodal (mmproj).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXAONE-4.5-33B-GGUF (Xylolabs) | 33,06B | 262.144 | Texto + imagen | EXAONE 1.2 NC | GGUF en Hugging Face |
| EXAONE-4.5-33B (LGAI-EXAONE) | 33,06B | 262.144 | Texto + imagen | EXAONE 1.2 NC | Pesos originales en Hugging Face |
| Alternativas de 32-34B multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria para una comparativa numerica.

## Limitaciones y advertencias

- Licencia restringida: EXAONE AI Model License Agreement 1.2 - NC limita el uso a investigacion y educacion; no se permite uso comercial sin autorizacion.
- Riesgo de alucinacion: no se han publicado tasas especificas de alucinacion en la informacion disponible.
- Sesgos: no se han documentado sesgos conocidos en la informacion proporcionada.
- Idiomas: la lista de idiomas soportados no esta disponible; el modelo destaca en coreano, pero no se detalla cobertura de otros idiomas.
- Cuantizacion: las variantes por debajo de 4,5 bits por peso (IQ4_XS, Q3_K_M) degradan notablemente la fidelidad (KL medio 0,026 y 0,061 frente a 0,0016 de Q8_0); se recomienda Q5_K_M o superior para tareas sensibles.
- El proyector visual debe descargarse por separado (mmproj-EXAONE-4.5-33B-Q8_0.gguf, 1,38 GB) y consumir memoria adicional.
- Corte de conocimiento en diciembre de 2024: el modelo no conoce eventos posteriores.
- El repositorio ocupa 163,3 GB, ya que incluye todas las cuantizaciones; conviene descargar solo el archivo necesario.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Xylolabs/EXAONE-4.5-33B-GGUF
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-4.5-33B
- Coleccion EXAONE 4.5: https://huggingface.co/collections/LGAI-EXAONE/exaone-45
- Blog de LG AI Research: https://www.lgresearch.ai/blog/view?seq=641
- Informe tecnico (arXiv): http://arxiv.org/abs/2604.08644
- Repositorio GitHub: https://github.com/LG-AI-EXAONE/EXAONE-4.5
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/EXAONE-4.5-33B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/EXAONE-4.5-33B-GGUF/blob/main/accuracy-by-size.csv
