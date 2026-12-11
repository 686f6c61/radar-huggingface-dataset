# Xylolabs/KV1-1.2B-GGUF

## Resumen

KV1-1.2B-GGUF es la conversion a formato GGUF del modelo klein-ml/KV1-1.2B, un modelo de lenguaje de 1.170 millones de parametros derivado de LiquidAI/LFM2.5-1.2B-Instruct. La particularidad del modelo base es que ha sido sometido a un entrenamiento consciente de la cuantizacion de la cache KV (KV-cache quantization-aware training) para operar con una cache de 2 bits, una innovacion que reduce de forma notable el consumo de memoria durante la inferencia en contextos largos. El repositorio lo publica Xylolabs, que ofrece un conjunto amplio de cuantizaciones junto con graficas de divergencia KL frente al BF16 de referencia.

El modelo resuelve el problema del coste de memoria de la cache KV en despliegues con ventanas de contexto largas, un cuello de botella habitual en modelos pequenos que se ejecutan en hardware de gama consumer. Al estar empaquetado en GGUF, es directamente utilizable con llama.cpp y con las herramientas que lo envuelven (Ollama, LM Studio, etc.), lo que facilita su ejecucion local en GPU consumer y en equipos con memoria unificada.

Es relevante ahora porque combina tres factores poco frecuentes en un modelo de este tamano: cuantizacion agresiva de pesos con perdida medida y documentada, entrenamiento especifico para cache KV de 2 bits y un ecosistema de ficheros GGUF listo para usar. No obstante, conviene advertir que llama.cpp estandar no implementa la cache de 2 bits del checkpoint original, por lo que las ventajas de esa innovacion solo se materializan con el runtime especifico descrito en la model card de klein-ml.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM2, segun tags del repositorio); detalles no disponibles |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | BF16, Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_S, IQ1_M (varias marcadas como pendientes) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open 1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como perteneciente a la familia LFM2 (tags `lfm2`), derivado de LiquidAI/LFM2.5-1.2B-Instruct, pero no detalla la arquitectura interna (tipo de atencion, capas, dimensiones ocultas ni composicion del dataset de entrenamiento). La innovacion tecnica documentada es el entrenamiento consciente de la cuantizacion de la cache KV para una cache de 2 bits, orientado a reducir el coste de memoria en inferencia con contexto largo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus ni si hubo fases de RLHF o DPO.

El repositorio de Xylolabs se limita a la conversion y cuantizacion a GGUF. Las cuantizaciones se generan con una matriz de importancia (imatrix.gguf) y se acompanan de mediciones de divergencia KL media y acuerdo top-1 frente al BF16 de referencia sobre fragmentos de 512 tokens de WikiText-2, texto de chat y texto reservado. Estas metricas permiten elegir el fichero segun el compromiso entre tamano y fidelidad.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Entrenamiento derivado de un modelo instruct (LFM2.5-1.2B-Instruct), por lo que se espera capacidad de seguir instrucciones, aunque no se detalla en la informacion disponible.
- Inferencia local eficiente gracias a cuantizaciones desde 0.304 GB (IQ1_S) hasta 2.343 GB (BF16).
- Soporte de contexto de hasta 32K tokens segun la tabla de hardware de la model card.
- Compatibilidad con llama.cpp y con endpoints compatibles (tag `endpoints_compatible`).
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (no se listan idiomas).

## Casos de uso

- Asistente conversacional local en hardware modesto: con la cuantizacion Q4_K_M (0.731 GB) el modelo puede ejecutarse en GPU consumer con 8 GB o menos de VRAM, gestionando conversaciones multi-turno dentro de la ventana de 32K tokens.
- Procesamiento de documentos largos en el borde: la ventana de 32K y el entrenamiento para cache KV de 2 bits permiten resumir o extraer informacion de documentos extensos reduciendo el consumo de memoria de la cache, siempre que se use un runtime que implemente dicha cache.
- Prototipado rapido de aplicaciones de IA generativa: el conjunto de cuantizaciones permite iterar desde un fichero IQ1_S (0.304 GB) para pruebas de humo hasta BF16 (2.343 GB) para evaluacion de calidad, sin cambiar de modelo.
- Despliegue en entornos con memoria unificada (Mac Studio, DGX Spark): la model card indica que el BF16 cabe con contexto de 32K en equipos con 128 GB de memoria unificada, lo que facilita ejecutar la version sin perdida de cuantizacion.
- Integracion en pipelines de generacion de texto por lotes: al ser GGUF compatible con llama.cpp, puede integrarse en servicios de inferencia locales o en endpoints compatibles para tareas de clasificacion, extraccion o redaccion asistida.
- Evaluacion de tecnicas de cuantizacion: las tablas de divergencia KL y acuerdo top-1 por fichero convierten este repositorio en un banco de pruebas util para estudiar el impacto de distintas cuantizaciones en un modelo pequeno.
- Educacion e investigacion: el tamano reducido y la disponibilidad de pesos en multiples precisiones permiten experimentar con tecnicas de cache KV y cuantizacion en laboratorios con recursos limitados.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si incluye metricas de fidelidad de cuantizacion frente al BF16 de referencia:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 | 2.343 GB | 0.000045 | 99.598% | 0.000032 | 99.725% | 0.000038 | 99.745% |
| Q2_K | 0.483 GB | 0.489100 | 65.603% | 0.364506 | 73.882% | 0.530517 | 65.275% |
| Q3_K_M | 0.600 GB | 0.121888 | 81.426% | 0.081154 | 87.588% | 0.118618 | 83.118% |
| IQ4_XS | 0.663 GB | 0.047491 | 88.235% | 0.033110 | 91.608% | 0.047569 | 88.451% |
| Q4_K_S | 0.700 GB | 0.035893 | 89.833% | 0.024449 | 92.559% | 0.034045 | 90.686% |
| Q4_K_M | 0.731 GB | 0.032203 | 90.147% | 0.022258 | 93.127% | 0.030316 | 91.176% |
| Q5_K_M | 0.843 GB | 0.009376 | 94.716% | 0.006321 | 96.275% | 0.009376 | 94.853% |
| Q6_K | 0.963 GB | 0.004100 | 96.446% | 0.002398 | 97.892% | 0.003592 | 96.902% |
| Q8_0 | 1.246 GB | 0.000844 | 98.402% | 0.000539 | 99.039% | 0.000835 | 98.333% |

No se han publicado resultados de benchmarks de calidad del modelo (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para pesos: desde 0.304 GB (IQ1_S) hasta 2.343 GB (BF16); la cache KV anade consumo adicional segun contexto y runtime.
- GPU recomendadas segun la model card: RTX 4090, RTX 3090, RTX 5090, RTX 6000 Ada, H100, RTX PRO 6000 Blackwell, B200 y B300, todas con BF16 y contexto de 32K.
- Cabe en GPU consumer: si; con cuantizaciones Q4 o inferiores es viable en GPUs de 8 GB o menos, y el BF16 (2.34 GB) cabe en cualquier GPU consumer moderna con 8 GB o mas.
- Memoria unificada: la model card lista Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 y 512 GB) y DGX Spark (128 GB) como equipos capaces de ejecutar BF16 con 32K de contexto.
- Opciones de despliegue: llama.cpp (requiere build con soporte LFM2), y por extension las herramientas basadas en el (Ollama, LM Studio, etc.); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| KV1-1.2B-GGUF | 1.17B | 32K | LFM Open 1.0 | GGUF | Cache KV de 2 bits via QAT; cuantizaciones documentadas con KL |
| LiquidAI/LFM2.5-1.2B-Instruct | ~1.2B | no disponible | no disponible | safetensors | Modelo base del que deriva KV1; sin entrenamiento de cache KV de 2 bits documentado |
| klein-ml/KV1-1.2B | 1.17B | 32K | no disponible | safetensors | Modelo original con runtime que implementa la cache de 2 bits |

La comparativa con alternativas de otros fabricantes (Qwen, Llama, Gemma en el rango de 1-2B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- llama.cpp estandar no implementa la cache KV de 2 bits del checkpoint; las ventajas de memoria de esa innovacion solo se obtienen con el runtime especifico de klein-ml. Con llama.cpp se usan los tipos de cache soportados por este.
- Las cuantizaciones por debajo de 4.5 bits por peso (IQ3, IQ2, IQ1) pierden fidelidad de forma notable: Q2_K baja al 65.6% de acuerdo top-1 en WikiText-2, por lo que no son adecuadas para tareas sensibles a la calidad.
- Riesgo de alucinacion inherente a un modelo de 1.2B; no se documentan evaluaciones de veracidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingue equilibrado.
- Licencia LFM Open 1.0 (etiquetada como "other"): conviene revisar el fichero LICENSE antes de un uso comercial, ya que puede incluir restricciones adicionales.
- Varios ficheros de cuantizacion (IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ1_S, IQ2_M, IQ2_S, IQ2_XS, IQ1_M, IQ2_XXS) figuran como pendientes en la model card, por lo que su disponibilidad real debe verificarse.
- El repositorio tiene 0 likes y 2058 descargas; es un proyecto reciente (creado en diciembre de 2026) sin validacion independiente conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo del que deriva el base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Organizacion Xylolabs en GitHub: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks del repositorio: BENCHMARKS.md (referenciado en la model card)
- Datos de precision: accuracy-by-size.csv (referenciado en la model card)
- Licencia: LICENSE (incluido en el repositorio)
