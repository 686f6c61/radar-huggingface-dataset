# Xylolabs/MiniCPM5-1B-GGUF

## Resumen

MiniCPM5-1B-GGUF es la distribucion en formato GGUF del modelo MiniCPM5-1B de OpenBMB, publicada por Xylolabs. Se trata de un modelo conversacional de 1.080.632.832 parametros (aproximadamente 1,08 mil millones) disenado para ejecucion local en hardware de consumo, con una ventana de contexto de 32.768 tokens segun los ejemplos de uso de la model card.

El valor anadido de esta publicacion no es el modelo base, sino el conjunto de cuantizaciones: Xylolabs ofrece desde BF16 (2,167 GB) hasta IQ2_XXS (0,389 GB), incluyendo variantes "MIX" propias, con una evaluacion detallada de la degradacion de calidad medida en KL divergence y top-1 accuracy frente a los logits en BF16. Es relevante ahora porque permite desplegar un modelo conversacional de 1B en GPUs consumer, portatiles o incluso CPU, con datos objetivos para elegir el equilibrio entre tamano y fidelidad.

La licencia es Apache 2.0, lo que facilita el uso comercial, y el repo esta etiquetado como compatible con endpoints. El modelo base es openbmb/MiniCPM5-1B y la model card referencia cuatro articulos en arXiv.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible) |
| Parametros totales | 1.080.632.832 (aproximadamente 1,08B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 32.768 tokens (segun ejemplo de ejecucion con `-c 32768`) |
| Tipos de cuantizacion | BF16, Q8_0, MIX-Q6_K, MIX-Q4_K_M, MIX-IQ4_NL, MIX-IQ4_XS, MIX-Q3_K_M, MIX-Q3_K_S, MIX-IQ3_XS, Q5_K_M, IQ3_XXS, IQ3_M, IQ2_M, IQ2_XXS, IQ2_S, Q4_K_S, IQ3_S, IQ2_XS |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo por cuantizacion) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base MiniCPM5-1B (tipo de atencion, uso de atencion lineal, decodificacion especulativa u otras innovaciones), ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. La model card de esta publicacion se centra exclusivamente en el proceso de cuantizacion y su evaluacion.

Lo que si se documenta es la metodologia de cuantizacion de Xylolabs: las variantes "MIX" combinan distintos tipos de cuantizacion por capa, y todas se evaluaron contra los logits en BF16 usando tres particiones de texto con igual peso (Wiki, Chat y Held), midiendo KL divergence y top-1 accuracy por particion, ademas de una evaluacion de respuestas con grading estricto (full-match) y por palabra clave. Para cuantizaciones de 4,5 bits por peso o superiores, el criterio de aceptacion exige retener todos los items correctos en BF16; por debajo de 4,5 bits se exige retener el 80% a partir de 3 bits y el 60% por debajo de 3 bits.

## Capacidades

- Generacion de texto conversacional multi-turno (el repo esta etiquetado como `conversational`).
- Razonamiento y respuesta a instrucciones en el rango propio de un modelo de 1B.
- Capacidad de codigo y matematicas: no confirmada explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan listados).
- Capacidades especiales (vision, audio, modo thinking): no disponible; el modelo base es de texto segun la informacion del repo.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistente conversacional local en portatil: con la cuantizacion MIX-Q4_K_M (688 MB) el modelo cabe en cualquier GPU integrada o en CPU con 8 GB de RAM, permitiendo un chatbot privado sin conexion a internet.
- Clasificacion y etiquetado de texto a gran escala: el bajo coste por token de un modelo de 1B permite procesar volumenes elevados de documentos en pipelines batch, reservando los modelos grandes para casos ambiguos.
- Generacion de respuestas en entornos con memoria limitada: las variantes IQ2_XXS (389 MB) e IQ2_M (460 MB) estan pensadas para dispositivos embebidos o moviles donde el presupuesto de memoria es critico, aceptando la perdida de fidelidad documentada.
- Prototipado rapido de aplicaciones LLM: los desarrolladores pueden iterar sobre prompts y flujos de agente con un modelo que arranca en segundos en llama.cpp, antes de migrar a un modelo mayor.
- Fine-tuning ligero y destilacion: al ser un modelo de 1B con licencia Apache 2.0, sirve como base para ajuste con LoRA en una unica GPU consumer y para generar datos sinteticos.
- Evaluacion comparativa de cuantizaciones: el repo incluye BENCHMARKS.md y accuracy-by-size.csv, utiles para equipos que necesitan justificar la eleccion de una cuantizacion concreta en produccion.
- Inferencia en el borde (edge computing): con contexto de 32K y pesos por debajo de 1 GB, es viable en mini-PCs, Raspberry Pi con RAM suficiente o GPUs de 4-8 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K, etc.). La model card solo proporciona metricas de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Tamano | Mean KL | Wiki top-1 | Chat top-1 | Held top-1 | bpw |
|---|---|---|---|---|---|---|
| BF16 | 2,167 GB | 0,0000 | 100,000% | 100,000% | 100,000% | 16,04 |
| Q8_0 | 1,153 GB | 0,0013 | 97,270% | 98,235% | 97,686% | 8,54 |
| MIX-Q6_K | 0,892 GB | 0,0042 | 95,471% | 96,594% | 96,078% | 6,60 |
| MIX-Q4_K_M | 0,688 GB | 0,0314 | 89,108% | 91,393% | 89,686% | 5,09 |
| MIX-IQ4_NL | 0,666 GB | 0,0425 | 87,735% | 89,680% | 88,343% | 4,93 |
| MIX-IQ4_XS | 0,639 GB | 0,0469 | 86,696% | 89,350% | 87,755% | 4,75 |
| MIX-Q3_K_M | 0,583 GB | 0,1620 | 76,706% | 79,828% | 76,103% | 4,32 |
| MIX-Q3_K_S | 0,548 GB | 0,2695 | 70,431% | 75,515% | 69,865% | 4,06 |
| MIX-IQ3_XS | 0,533 GB | 0,2858 | 70,108% | 74,363% | 69,363% | 3,95 |

La degradacion es moderada hasta 4,5 bpw y se acelera por debajo de Q3. Las cuantizaciones Q5_K_M, IQ3_XXS, IQ3_M, IQ2_M, IQ2_XXS, IQ2_S, Q4_K_S, IQ3_S e IQ2_XS figuran como "pending" en la model card, sin metricas publicadas.

## Requisitos de hardware

- VRAM estimada: desde 0,4 GB (IQ2_XXS) hasta 2,2 GB (BF16) solo para los pesos; anadir margen para el contexto KV (32K tokens incrementan el consumo de forma apreciable).
- GPU recomendadas segun la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), GPUs de 48 GB, H100 (80 GB), RTX PRO 6000 (96 GB), DGX Spark (128 GB), Mac Studio M5 Max (128 GB), GPU de datacenter de 141 GB, B200 (192 GB), Mac Studio M5 Ultra (256 GB y 512 GB) y B300 (288 GB), todos ellos ejecutando BF16 con contexto de 32K.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas usando cuantizaciones Q4 o inferiores; en BF16 requiere al menos 8 GB considerando el contexto.
- Opciones de despliegue: llama.cpp (version b12847 o superior segun la model card), y por extension cualquier runtime compatible con GGUF (Ollama, LM Studio, llama-cpp-python); la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base en la informacion proporcionada, por lo que no es posible comparar rendimiento con alternativas. A modo de referencia estructural, los modelos comparables en la categoria de 1B parametros con licencia permisiva y soporte GGUF serian Llama 3.2 1B, Qwen2.5-1.5B y Gemma 3 1B, pero no se han encontrado datos en la busqueda que permitan una comparacion cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| MiniCPM5-1B-GGUF | 1,08B | 32K | Apache 2.0 | Si |
| Llama 3.2 1B | 1,2B | 128K | Llama 3.2 Community | Si |
| Qwen2.5-1.5B | 1,5B | 32K | Apache 2.0 | Si |
| Gemma 3 1B | 1B | 32K | Gemma Terms | Si |

Los datos de contexto y licencia de los modelos comparados son de conocimiento general y no provienen de la informacion proporcionada en esta busqueda.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a un modelo de 1B parametros; no se aportan evaluaciones de factualidad.
- Limitaciones de contexto: la ventana es de 32K tokens, inferior a la de modelos mas recientes de su categoria; ademas, el consumo de memoria del KV cache a 32K puede dominar el presupuesto en GPUs pequenas.
- Idiomas: no se especifican los idiomas soportados, por lo que el rendimiento fuera del ingles o chino no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones relevantes, pero el modelo base debe verificarse por separado.
- Caveats de cuantizacion: las variantes por debajo de 4,5 bpw (Q3, IQ3, IQ2) pierden entre un 20% y un 30% de top-1 accuracy frente a BF16 y estan marcadas como "for memory-limited use"; no deben usarse en produccion cuando la precision importa.
- Archivos pendientes: nueve cuantizaciones anunciadas en la tabla no tienen metricas ni ficheros publicados todavia.
- El repo ocupa 12,6 GB en total, lo que puede ser relevante para entornos con cuota de almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Articulos arXiv referenciados en las etiquetas: arxiv:2506.07900, arxiv:2602.09003, arxiv:2512.16649, arxiv:2604.13016
- Documentacion de llama.cpp: https://github.com/ggerganov/llama.cpp
