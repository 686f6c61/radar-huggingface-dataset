# Xylolabs/Llama-3.2-3B-Instruct-GGUF

## Resumen

Llama-3.2-3B-Instruct-GGUF es una colección de cuantizaciones en formato GGUF del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de 3.212.749.888 parámetros desarrollado por Meta dentro de la familia Llama 3.2, ajustado con instrucciones y orientado a generación de texto conversacional. Esta versión no introduce cambios arquitectónicos: su valor está en ofrecer una escalera de cuantizaciones calibradas con imatrix, desde Q2_K (1,36 GB) hasta Q8_0 (3,42 GB), con métricas de divergencia KL frente a la referencia BF16.

El interés práctico reside en la posibilidad de ejecutar un modelo de 3B parámetros en hardware de consumo, incluyendo GPUs con 8-12 GB de VRAM y equipos Apple Silicon, manteniendo una calidad cercana al original en las cuantizaciones de 4 bits o superiores. La model card reporta una retención de top-1 del 92,72 % en WikiText-2 para Q4_K_M, lo que permite evaluar el compromiso entre tamaño y fidelidad antes de desplegar en producción.

La licencia es la Llama 3.2 Community License, heredada del modelo base, con su correspondiente Acceptable Use Policy. El repositorio incluye además cuantizaciones IQ experimentales (IQ1_S a IQ4_NL) marcadas como pendientes de validación, orientadas a entornos con memoria muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2), decodificador autorregresivo |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; ademas IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ1_S, IQ2_XXS, IQ2_S, IQ2_XS, IQ1_M (experimentales, pendientes) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de tipo decoder-only perteneciente a la familia Llama 3.2 de Meta, con 3.212.749.888 parámetros. La model card de esta cuantización no detalla la composición del dataset de preentrenamiento ni el proceso de alineación (RLHF/DPO) del modelo original; esa información corresponde a la model card oficial de meta-llama/Llama-3.2-3B-Instruct y no se reproduce aquí.

La contribución técnica de Xylolabs es el proceso de cuantización: conversión de los pesos a GGUF y generación de una escalera de cuantizaciones calibradas con imatrix (importance matrix), evaluadas mediante divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada. Las cuantizaciones por debajo de 4,5 bits por peso se etiquetan explícitamente como destinadas a entornos con memoria limitada, y las variantes IQ experimentales figuran como pendientes de validación. El repositorio se construyó sobre el commit `0cb88a4f` del modelo base.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones, heredadas del ajuste Instruct del modelo base.
- Razonamiento de propósito general y respuesta a preguntas en formato multi-turno.
- Generación de código y tareas básicas de matemáticas, dentro de las capacidades de un modelo de 3B parámetros.
- Soporte de contexto largo de hasta 32K tokens según la tabla de hardware de la model card.
- Compatibilidad con el ecosistema llama.cpp: `llama-cli`, `llama-server` y endpoints compatibles (tag `endpoints_compatible`).
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling, function calling, modo thinking o visión: no disponible en la información proporcionada para esta cuantización.

## Casos de uso

- Asistente conversacional local: desplegar Q4_K_M (2,02 GB) con `llama-server` en un portátil o mini-PC para un chatbot de uso personal o interno, sin dependencia de la nube y con latencia baja gracias al reducido tamaño del modelo.
- Prototipado rápido de aplicaciones LLM: usar la variante Q8_0 (3,42 GB) como referencia de calidad casi BF16 durante el desarrollo, y bajar a Q4_K_M o IQ4_XS para la versión final sin cambiar de pipeline.
- Generación de texto en entornos con memoria restringida: las variantes IQ1_S (0,868 GB) e IQ2_XXS (1,018 GB) permiten ejecutar el modelo en dispositivos con menos de 2 GB de VRAM o en Raspberry Pi y SBCs, aceptando la pérdida de fidelidad documentada.
- Clasificación y extracción de información: procesar lotes de documentos con prompts de extracción estructurada, aprovechando el contexto de 32K para incluir documentos largos en una sola pasada.
- Educación e investigación: servir como modelo de referencia para estudiar el efecto de la cuantización, ya que la model card publica métricas KL y top-1 por cada nivel, lo que facilita experimentos reproducibles.
- Backend de bajo coste para demos y entornos de staging: al caber en una RTX 3090 o 4090 con Q8_0 y contexto completo, se puede dedicar una GPU de consumo a un servicio interno de generación de texto sin competir por recursos de clúster.
- Generación de borradores y resúmenes en herramientas de escritorio: integrar el GGUF en aplicaciones tipo Obsidian, VS Code o similar mediante llama.cpp para resumir notas o redactar borradores offline.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,36 GB | 0,325052 | 74,29 % | 0,491366 | 66,85 % |
| Q3_K_M | 1,69 GB | 0,059207 | 88,29 % | 0,090798 | 84,63 % |
| IQ4_XS | 1,83 GB | 0,026521 | 91,81 % | 0,041784 | 89,55 % |
| Q4_K_S | 1,93 GB | 0,022471 | 92,53 % | 0,033763 | 90,36 % |
| Q4_K_M | 2,02 GB | 0,020474 | 92,72 % | 0,031131 | 90,67 % |
| Q5_K_M | 2,32 GB | 0,007542 | 95,61 % | 0,012022 | 94,28 % |
| Q6_K | 2,64 GB | 0,003542 | 97,02 % | 0,005878 | 95,75 % |
| Q8_0 | 3,42 GB | 0,000587 | 98,68 % | 0,001137 | 98,23 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde menos de 1 GB con IQ1_S (0,868 GB) hasta 3,42 GB con Q8_0; el contexto de 32K requiere memoria adicional para la caché KV.
- GPU de consumo: cualquier GPU con 4-8 GB de VRAM puede ejecutar Q4_K_M o Q5_K_M; Q8_0 cabe en tarjetas de 8 GB o más.
- GPU profesionales: la model card lista RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB), todas con Q8_0 y contexto de 32K.
- Apple Silicon: Mac Studio M5 Max con 128 GB validado con Q8_0 y 32K de contexto.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio; el tag `endpoints_compatible` sugiere compatibilidad con APIs de tipo OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada; con un modelo de 3B parámetros en Q4_K_M sobre GPU de consumo se espera un throughput alto, pero no hay cifras publicadas en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-GGUF | 3,21 B | 32K | GGUF (Q2_K a Q8_0 + IQ) | Llama 3.2 Community | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128K (según model card oficial) | safetensors | Llama 3.2 Community | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09 B | 32K (128K con YaRN) | safetensors, GGUF (comunidad) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,82 B | 128K | safetensors, GGUF (comunidad) | MIT | Hugging Face |

La ventaja de esta publicación frente a otras cuantizaciones comunitarias del mismo modelo base es la calibración con imatrix y la publicación de métricas KL y top-1 por nivel, que permiten elegir la cuantización con criterio. Frente a Qwen2.5-3B-Instruct y Phi-3.5-mini, la diferencia principal es la licencia: Llama 3.2 Community impone restricciones adicionales que Apache 2.0 y MIT no tienen. Los datos de rendimiento comparativo en benchmarks de tareas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados en la model card de esta cuantización; el modelo base hereda los sesgos de los datos de preentrenamiento de Llama 3.2, no evaluados aquí.
- Alucinación: riesgo inherente a un modelo de 3B parámetros; la cuantización agresiva (Q2_K, IQ1_S, IQ2_XXS) degrada la fidelidad de forma notable, con top-1 del 74,29 % en Q2_K y del 66,85 % en prosa reservada.
- Las cuantizaciones IQ por debajo de 4,5 bits por peso están marcadas como pendientes de validación y destinadas a entornos con memoria limitada; no se recomiendan para producción sin evaluación propia.
- Idiomas soportados: no disponible; el comportamiento multilingüe no está verificado en esta publicación.
- Licencia: Llama 3.2 Community License, con Acceptable Use Policy asociada; el uso comercial está sujeto a los términos de Meta, incluida la cláusula de denominación para productos con más de 700 millones de usuarios mensuales.
- El repositorio ocupa 29,9 GB por incluir todas las variantes; conviene descargar solo el archivo necesario.
- No hay datos de benchmarks de tareas publicados para esta cuantización; las métricas KL miden fidelidad respecto al BF16, no calidad absoluta del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Llama 3.2 Community License: incluida en `LICENSE.txt` del repositorio
- Acceptable Use Policy: incluida en `USE_POLICY.md` del repositorio
