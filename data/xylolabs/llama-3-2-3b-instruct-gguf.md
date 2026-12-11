# Xylolabs/Llama-3.2-3B-Instruct-GGUF

## Resumen

Llama-3.2-3B-Instruct-GGUF es una colección de cuantizaciones en formato GGUF del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer decoder-only de 3.212.749.888 parámetros desarrollado por Meta, ajustado con instrucciones y destinado a generación de texto conversacional. Esta ficha describe la distribución cuantizada, no el modelo original.

La aportación de Xylolabs consiste en una escalera de cuantizaciones calibradas con imatrix que abarca desde Q2_K hasta Q8_0, además de una serie propia de cuantizaciones IQ (de IQ1_S a IQ4_NL) pensadas para entornos con memoria limitada. Cada variante incluye métricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite elegir el equilibrio entre tamaño y fidelidad con datos objetivos.

El interés actual de esta distribución radica en que permite ejecutar un modelo de 3B parámetros con ventana de contexto de 32K en hardware de consumo, desde GPUs de 24 GB hasta equipos con 8 GB o menos usando las variantes IQ de menor precisión. La licencia Llama 3.2 Community License se mantiene heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K (128K en el modelo base segun Meta; la model card de esta distribucion documenta 32K) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base de Meta soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de tipo Llama 3.2, con 3.212.749.888 parámetros y atención por grupos (GQA) según la arquitectura estándar de la familia Llama 3.2. Meta lo entrenó sobre un corpus multilingüe y lo ajustó con instrucciones y preferencias humanas (RLHF/DPO) para comportamiento conversacional. La model card de esta distribución no detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

Xylolabs no reentrena el modelo: convierte los pesos originales (commit `0cb88a4f`) a GGUF y aplica cuantización con calibración imatrix, que ajusta los parámetros de cuantización por tensor usando estadísticas de activaciones sobre un corpus de calibración. Las variantes IQ emplean cuantización de tipo importance-matrix con bloques de menor número de bits, lo que permite bajar de 4,5 bits por peso (bpw) manteniendo una degradación controlada. Las cuantizaciones marcadas como "pending" en la model card no tienen todavía evaluación KL publicada.

## Capacidades

- Generación de texto conversacional multi-turno, con formato de chat instructivo del modelo base.
- Razonamiento básico, respuesta a preguntas y resumen de documentos.
- Generación de código y explicación de fragmentos de código.
- Aritmética y problemas matemáticos de complejidad moderada.
- Soporte de tool calling / function calling heredado del modelo base de Meta.
- Capacidades multilingües limitadas al modelo base (ocho idiomas oficiales según Meta; no verificado en esta cuantización).
- No dispone de visión, audio ni modo de razonamiento extendido (thinking).
- Tamaño reducido que permite despliegue en CPU y GPU de gama baja.

## Casos de uso

- Asistente conversacional local: desplegado con llama.cpp u Ollama en un portátil o mini-PC, el modelo gestiona diálogos multi-turno con contexto de hasta 32K tokens, suficiente para conversaciones largas o documentos adjuntos de extensión media.
- Generación de código en entornos sin conectividad: la variante Q5_K_M o Q6_K ofrece una fidelidad del 94-96% top-1 frente a BF16, adecuada para autocompletado y explicación de código en estaciones de trabajo aisladas.
- Clasificación y extracción de información: con Q4_K_M (2,02 GB) se puede ejecutar en una GPU de 8 GB y procesar lotes de documentos para extraer entidades o clasificar tickets, manteniendo un 90,67% de acuerdo top-1.
- Prototipado rápido de agentes: el soporte de tool calling permite construir agentes sencillos de un solo paso o de varios pasos con llamadas a APIs, útil en pruebas de concepto antes de migrar a modelos mayores.
- Chatbot de atención al cliente en edge: las variantes IQ2 e IQ3 (1,0-1,6 GB) caben en dispositivos con 4 GB de RAM y permiten respuestas predefinidas o FAQ dinámicas en entornos con recursos muy limitados.
- Traducción y reescritura de textos: el modelo base cubre varios idiomas europeos, por lo que sirve para tareas de traducción informal o adaptación de tono en herramientas internas.
- Filtrado y moderación de contenido: con Q8_0 (3,42 GB, 98,68% top-1) se obtiene una fidelidad casi idéntica al modelo original para tareas de clasificación sensibles a la precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card proporciona métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,36 GB | 0,325052 | 74,29% | 0,491366 | 66,85% |
| Q3_K_M | 1,69 GB | 0,059207 | 88,29% | 0,090798 | 84,63% |
| IQ4_XS | 1,83 GB | 0,026521 | 91,81% | 0,041784 | 89,55% |
| Q4_K_S | 1,93 GB | 0,022471 | 92,53% | 0,033763 | 90,36% |
| Q4_K_M | 2,02 GB | 0,020474 | 92,72% | 0,031131 | 90,67% |
| Q5_K_M | 2,32 GB | 0,007542 | 95,61% | 0,012022 | 94,28% |
| Q6_K | 2,64 GB | 0,003542 | 97,02% | 0,005878 | 95,75% |
| Q8_0 | 3,42 GB | 0,000587 | 98,68% | 0,001137 | 98,23% |

Las cuantizaciones IQ propias (IQ1_M a IQ4_NL) figuran como "pending" y no tienen métricas publicadas.

## Requisitos de hardware

- VRAM estimada: desde aproximadamente 1 GB para IQ1_S (0,868 GB de pesos) hasta 3,5 GB para Q8_0, más el espacio de caché KV para el contexto.
- GPU recomendadas según la model card: RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB) y Mac Studio M5 Max (128 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o más puede ejecutar Q4_K_M; las variantes IQ2 e IQ3 caben en equipos con 2-4 GB de memoria.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Llama-3.2-3B-Instruct-GGUF (Xylolabs) | 3,21B | 32K | Llama 3.2 Community | GGUF | Calibracion imatrix, escalera IQ propia |
| Llama-3.2-3B-Instruct (Meta, original) | 3,21B | 128K | Llama 3.2 Community | safetensors | Requiere GPU de mayor memoria; sin cuantizar |
| Qwen2.5-3B-Instruct | 3,09B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa con licencia permisiva |
| Phi-3.5-mini-instruct | 3,82B | 128K | MIT | safetensors, GGUF | Mayor contexto, licencia MIT |

La comparativa se limita a datos públicos de arquitectura y licencia; no se dispone de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones de baja precisión (Q2_K, IQ1, IQ2) degradan notablemente la calidad: Q2_K baja al 66,85% de acuerdo top-1 en held-out, lo que puede producir respuestas incoherentes o repetitivas.
- Las variantes IQ marcadas como "pending" no tienen evaluación de fidelidad publicada; su calidad es incierta hasta que el autor publique métricas.
- Riesgo de alucinación inherente a un modelo de 3B parámetros, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Contexto efectivo limitado a 32K en esta distribución, frente a los 128K del modelo base de Meta.
- Idiomas soportados no documentados en esta distribución; el rendimiento fuera de los ocho idiomas oficiales del modelo base puede ser deficiente.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial (umbral de 700 millones de usuarios mensuales) y obliga a incluir el aviso "Built with Llama" y la política de uso aceptable.
- El repositorio ocupa 29,9 GB por incluir todas las variantes; conviene descargar solo el archivo necesario.
- No apto para tareas que requieran visión, audio o razonamiento extendido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Politica de uso aceptable: https://www.llama.com/llama3_2/use-policy/
