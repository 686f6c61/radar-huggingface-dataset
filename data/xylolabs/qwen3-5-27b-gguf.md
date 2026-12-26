# Xylolabs/Qwen3.5-27B-GGUF

## Resumen
Xylolabs/Qwen3.5-27B-GGUF es el paquete de cuantizaciones GGUF de Qwen/Qwen3.5-27B publicado por Xylolabs. Se distribuye como un único repositorio con 18 niveles de cuantización (de IQ1_S a Q8_0) calibrados con imatrix para su uso en llama.cpp, junto con proyectores de visión en Q8_0 y BF16. El modelo base es un modelo multimodal de 27.320.697.856 parámetros (unos 27,3 mil millones) con pesos completos, orientado a tareas conversacionales y de imagen-texto-a-texto.

La relevancia del repositorio reside en que pone a disposición del usuario local un modelo de 27 mil millones de parámetros en formatos ejecutables en hardware de consumo y estaciones de trabajo: desde 7,413 GB en IQ1_S hasta 29,047 GB en Q8_0. El modelo incluye los pesos nativos de MTP (multi-token prediction) incrustados en los GGUF (18 de 18 niveles), lo que permite aprovechar decodificación especulativa sobre el mismo archivo de pesos sin un modelo borrador adicional.

El autor ha publicado además datos de divergencia KL y acuerdo top-1 frente a la referencia en BF16 evaluados sobre WikiText-2, y recomienda Q4_K_M (16,811 GB) como nivel de partida, que cabe en tarjetas de 24 GB de VRAM y en Apple Silicon de 32 GB o más. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los metadatos indican un modelo base Qwen/Qwen3.5-27B de pipeline image-text-to-text; la model card de la cuantización no detalla el tipo de transformer) |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF, 18 niveles calibrados con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache License 2.0 |
| Formato de pesos | GGUF para llama.cpp; proyectores de visión mmproj en Q8_0 y BF16; pesos MTP incrustados en los GGUF |

## Arquitectura y entrenamiento
Este repositorio no contiene un entrenamiento propio: es una cuantización del modelo base Qwen/Qwen3.5-27B realizada por Xylolabs Inc. Los archivos GGUF se generaron con calibración imatrix, una técnica de cuantización con matrices de importancia que reparte de forma más eficiente los bits disponibles y reduce la degradación en los niveles bajos de precisión. Se ofrecen 18 variantes que cubren desde Q8_0 (29,047 GB) hasta IQ1_S (7,413 GB), pasando por los formatos K-quant e I-quant de llama.cpp.

Cada archivo incorpora los pesos nativos de MTP (multi-token prediction) del modelo base, presentes en las 18 variantes, orientados a decodificación especulativa sobre el mismo GGUF. El paquete incluye además proyectores de visión (mmproj) en Q8_0 y BF16 para la entrada de imágenes mediante llama-mtmd-cli. La model card no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento en el modelo base.

## Capacidades
- Generación de texto conversacional multirrondo, como indica la etiqueta conversational y el pipeline image-text-to-text.
- Comprensión de imágenes: el repositorio incluye el proyector de visión (mmproj) y ejemplos con llama-mtmd-cli; el caso de demostración describe gráficas y permite descripción de imágenes en general.
- Decodificación especulativa asistida por los pesos MTP incrustados en los GGUF.
- Razonamiento y código: son capacidades del modelo base Qwen3.5-27B, pero no se detallan en la model card de la cuantización.
- Búsqueda: no se ha publicado evidencia sobre esta capacidad en la model card de la cuantización.
- Multilingüismo: los metadatos no indican la lista de idiomas; el modelo base Qwen suele cubrir múltiples idiomas, pero el dato no está disponible aquí.
- Uso con agentes: la model card indica una pequeña instrucción para que un agente de código ejecute la cuantización con llama.cpp; no se detalla soporte de tool calling.

## Casos de uso
- Inferencia local en estación de trabajo: ejecutar el modelo con llama-cli -hf Xylolabs/Qwen3.5-27B-GGUF:Q4_K_M permite obtener un asistente conversacional de 27 mil millones de parámetros en GPUs de 24 GB o Mac de 32 GB de memoria unificada, sin depender de la API de un proveedor.
- Análisis de imágenes y gráficas: el flujo documentado en la model card usa llama-mtmd-cli con mmproj-Qwen3.5-27B-Q8_0.gguf para describir gráficas o capturas, útil para extraer información de informes, paneles de métricas o diagramas sin enviarlos a servicios externos.
- Comparativa de calidad frente a tamaño: la tabla de KL y top-1 frente a BF16 permite escoger entre calidad y huella de memoria (por ejemplo Q8_0 con 0,0033 de KL frente a Q4_K_M con 0,0159), útil en entornos con presupuesto de VRAM ajustado.
- Investigación reproductible de cuantización: los datos accuracy-by-size.csv y BENCHMARKS.md del repositorio facilitan la validación de la cuantización imatrix como referencia al comparar nuevos métodos de compresión.
- Despliegue con decodificación especulativa: los pesos MTP incrustados permiten activar la decodificación especulativa en llama.cpp usando el mismo GGUF, lo que mejora el throughput en servidores con margen de memoria para el árbol de candidatos.
- Sustitución de APIs en entornos aislados: licencia Apache 2.0 y formato GGUF permiten empaquetar el modelo en entornos sin acceso a red para tareas de resumen, redacción o clasificación de imágenes.
- Evaluación multimodal: para prototipar pipelines de visión-lenguaje en local con imagen de entrada y texto de salida, el repositorio entrega un model card con comandos reproducibles y artefactos de prueba (accuracy-mean-kl-dark.png).

## Benchmarks y rendimiento
La model card no publica resultados en benchmarks clásicos (MMLU, HumanEval, GSM8K). Publica, en cambio, la fidelidad respecto a la referencia en BF16: divergencia KL media y acuerdo top-1 en WikiText-2 (80 fragmentos de calibración y 40 held-out), ejecutado con -ngl 99 -c 512 en llama.cpp.

| Cuantizacion | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 29,047 GB | 0,0033 | 98,80% | 0,0007 | 98,72% |
| Q6_K | 22,431 GB | 0,0061 | 97,96% | 0,0019 | 98,06% |
| Q5_K_M | 19,536 GB | 0,0074 | 97,25% | 0,0041 | 97,19% |
| Q4_K_M | 16,811 GB | 0,0159 | 95,31% | 0,0138 | 95,47% |
| IQ4_NL | 15,948 GB | 0,0178 | 94,87% | 0,0186 | 94,54% |
| Q4_K_S | 15,825 GB | 0,0178 | 94,71% | 0,0166 | 95,23% |
| IQ4_XS | 15,309 GB | 0,0188 | 94,79% | 0,0185 | 94,35% |
| Q3_K_M | 13,501 GB | 0,0460 | 90,92% | 0,0556 | 91,36% |
| IQ3_M | 12,844 GB | 0,0538 | 90,53% | 0,0629 | 90,35% |
| IQ3_S | 12,683 GB | 0,0527 | 90,68% | 0,0622 | 90,30% |
| IQ3_XXS | 11,450 GB | 0,0987 | 87,36% | 0,0924 | 88,11% |
| Q2_K | 10,865 GB | 0,1215 | 85,60% | 0,1678 | 83,68% |
| IQ2_M | 10,268 GB | 0,1490 | 83,67% | 0,1743 | 83,57% |
| IQ2_S | 9,626 GB | 0,1980 | 81,47% | 0,2303 | 81,39% |
| IQ2_XS | 9,354 GB | 0,2096 | 80,97% | 0,2511 | 80,58% |
| IQ2_XXS | 8,696 GB | 0,2933 | 77,48% | 0,3326 | 76,82% |
| IQ1_M | 7,894 GB | 0,5008 | 70,72% | 0,5757 | 69,64% |
| IQ1_S | 7,413 GB | 0,7389 | 64,30% | 0,7864 | 64,64% |

## Requisitos de hardware
- VRAM estimada para inferencia: el propio autor indica que encaja en GPUs de 24 GB o más y en Apple Silicon de 32 GB o más con Q4_K_M (16,811 GB de pesos), y en 48 GB o más con Q8_0 (29,047 GB). Los niveles inferiores reducen la huella hasta 7,413 GB en IQ1_S, si bien con una caída de calidad sustancial (64,30% de top-1).
- GPU recomendadas: no se detallan modelos concretos; la indicación es por capacidad de memoria (24 GB o más para Q4_K_M, 48 GB o más para Q8_0). Tarjetas con 24 GB (RTX 4090, RTX 3090, L4) son el objetivo declarado; para Q8_0 se necesitan 48 GB o más.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB con los niveles Q4 e inferiores; los niveles Q5 y Q6 se acercan al límite de ese rango; Q8_0 no cabe en 24 GB y requiere 48 GB o más.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli para visión con mmproj), y cualquier runtime compatible con GGUF. Los metadatos del Hub incluyen la etiqueta endpoints_compatible.
- Latencia y throughput: no disponibles. La model card indica la inclusión de pesos MTP para decodificación especulativa, pero no publica cifras de rendimiento.

## Comparativa con modelos similares
No se dispone de datos de rendimiento de modelos alternativos en la información proporcionada, por lo que la comparativa se limita a lo verificable (formato, licencia y disponibilidad). Se incluyen los dos niveles del propio repositorio y el modelo base como referencias.

| Modelo | Parametros | Contexto | Renderimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-GGUF (Q8_0) | 27,3 mil millones | no disponible | KL 0,0033 / top-1 98,80% (WikiText-2) | Apache 2.0 | GGUF, llama.cpp (Fig. 29,047 GB) |
| Xylolabs/Qwen3.5-27B-GGUF (Q4_K_M) | 27,3 mil millones | no disponible | KL 0,0159 / top-1 95,31% (WikiText-2) | Apache 2.0 | GGUF, llama.cpp (Fig. 16,811 GB) |
| Qwen/Qwen3.5-27B (base) | 27.320.697.856 | no disponible | referencia BF16 | Apache 2.0 | Hugging Face (pesos originales) |
| Otros GGUF de modelos de 27-30 mil millones | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos: la model card no documenta sesgos del modelo base ni de la cuantización; al tratarse de una cuantización, la mitigación de sesgos es la del modelo Qwen/Qwen3.5-27B.
- Alucinación: no hay evaluación de alucinación publicada en la information de la cuantización. Los niveles IQ1_* y IQ2_* tienen una degradación medible (top-1 de 64,30% en IQ1_S y 77,48% en IQ2_XXS en WikiText-2), lo que agrava el riesgo de respuestas erróneas en usos de producción.
- Contexto e idioma: la longitud de contexto no está especificada en la información proporcionada; los metadatos de idiomas no listan idiomas.
- Licencia: Apache 2.0, con la restricción de mantener los avisos de copyright de Wxlolabs Inc. y del modelo base Qwen. Se pueden encontrar condiciones específicas en el archivo LICENSE del repositorio.
- Uso comercial: la licencia Apache 2.0 permite el uso comercial, con la condición de conservar avisos y declaraciones de licencia. Conviene revisar la licencia del modelo base Qwen/Qwen3.5-27B por si añade términos adicionales.
- Evaluación no estándar: los datos de precisión son de divergencia KL y top-1 sobre WikiText-2, no benchmarks de tareas (MMLU, HumanEval, GSM8K). No son comparables con los rankings habituales de modelos.
- Tamaño del repositorio: 251,1 GB completos; descargar únicamente los archivos necesarios con hf download, como sugiere la propia model card.
- Puntuación baja de comunidad: 1 like frente a 28.550 descargas; conviene validar la cuantización con datos públicos del autor (BENCHMARKS.md, accuracy-by-size.csv) antes de usarla en producción.
- Proyectores de visión: la ejecución de tareas de visión requiere descargar también el archivo mmproj-Qwen3.5-27B-Q8_0.gguf y usar llama-mtmd-cli; no funciona solo con el GGUF de texto.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Guía del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3.5-27b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Tensix BFP GPTQ de Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md dentro del repo: https://huggingface.co/Xylolabs/Qwen3.5-27B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv dentro del repo: https://huggingface.co/Xylolabs/Qwen3.5-27B-GGUF/blob/main/accuracy-by-size.csv
- Gráfica de divergencia KL: https://huggingface.co/Xylolabs/Qwen3.5-27B-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de top-1: https://huggingface.co/Xylolabs/Qwen3.5-27B-GGUF/resolve/main/accuracy-top1-dark.png
