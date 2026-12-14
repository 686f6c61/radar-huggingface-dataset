# Xylolabs/Qwen3-4B-Instruct-2507-GGUF

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-GGUF es una colección de cuantizaciones GGUF del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución optimizada del checkpoint oficial de Qwen con distintos niveles de compresión (desde Q8_0 hasta IQ1_S), pensada para ejecución local en hardware con memoria limitada.

El modelo base es un transformer denso de 4.022 millones de parámetros (aproximadamente 4B), perteneciente a la familia Qwen3 en su variante Instruct de julio de 2025. La relevancia de esta publicación radica en que incluye una tabla de precisión medida frente a la referencia BF16 (divergencia KL y acuerdo top-1 sobre WikiText-2, datos de chat y conjuntos retenidos), lo que permite elegir el nivel de cuantización con criterios cuantitativos en lugar de estimaciones.

La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial. El repositorio ocupa 37 GB e incluye tanto cuantizaciones estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K) como una serie IQ con matrices de importancia (imatrix), algunas de ellas marcadas como pendientes de validación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507) |
| Parámetros totales | 4.022.468.096 (4B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server de la model card) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K, IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_M, IQ1_S |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); matrices imatrix incluidas |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 4B parámetros de la familia Qwen3, en su iteración Instruct-2507. La model card de esta publicación no documenta detalles sobre el entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF o DPO), por lo que esa información debe consultarse en la model card oficial de Qwen.

La contribución técnica de Xylolabs es el proceso de cuantización: genera archivos GGUF con distintos esquemas (K-quants clásicos e I-quants con matrices de importancia) y valida cada uno midiendo la divergencia KL y el acuerdo top-1 frente a una referencia BF16 del mismo modelo, evaluada con llama.cpp en tres conjuntos (WikiText-2, chat y datos retenidos de 512 tokens). Según las actualizaciones, la versión Q8_0 fue regenerada el 2026-12-06 con OBS/GPTQ, y todas las filas se re-puntuaron sobre una nueva referencia BF16 el 2026-11-30.

## Capacidades

- Generación de texto conversacional en modo instruct, con soporte de plantillas de chat (se recomienda `--jinja` en llama-server).
- Razonamiento y respuesta a instrucciones propias de la familia Qwen3-Instruct.
- Generación de código y tareas de matemáticas básicas e intermedias, heredadas del modelo base.
- Soporte multilingüe según el modelo base (los idiomas concretos no se detallan en esta publicación).
- Ejecución local en CPU, CUDA y Metal mediante llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Las cuantizaciones IQ incorporan matrices de importancia para preservar precisión a bajos bits por peso.
- No se documentan en esta publicación capacidades de visión, audio, tool calling ni modo thinking extendido; deben verificarse en la model card del modelo base.

## Casos de uso

- Asistente conversacional local en portátil: con el archivo Q4_K_M (2,50 GB) o IQ4_XS (2,27 GB) se puede servir un chatbot multi-turno en CPU o en una GPU de consumo, manteniendo el 92-93 % de acuerdo top-1 con la referencia BF16.
- Despliegue en equipos con poca VRAM: los archivos IQ2 e IQ1 (1,05-1,67 GB) permiten ejecutar el modelo en GPUs integradas o sistemas con 4 GB de memoria, a costa de una degradación notable (Q2_K baja al 76,89 % de top-1 en WikiText-2).
- Prototipado de pipelines RAG: la ventana de 32.768 tokens permite incluir varios documentos recuperados en el contexto; conviene usar Q5_K_M o superior para no degradar la fidelidad de la respuesta.
- Generación de código en entornos de desarrollo locales: integrable en plugins de editor o scripts CLI mediante llama-server con la plantilla de chat de Qwen3.
- Evaluación comparativa de cuantizaciones: el repositorio incluye BENCHMARKS.md con métricas KL y top-1, útil para investigar el impacto de la compresión en modelos de 4B.
- Servicio de bajo coste en servidores sin GPU: el formato GGUF con llama.cpp permite ejecutar en CPU con cuantizaciones Q4/Q5 y obtener latencias aceptables para tareas por lotes (resúmenes, clasificación, extracción).
- Fine-tuning ligero o destilación: el modelo base (no la versión GGUF) puede servir como profesor o alumno en pipelines de destilación, dado su tamaño contenido y licencia permisiva.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (no benchmarks de tareas como MMLU o HumanEval). Se miden divergencia KL y acuerdo top-1 frente a la referencia BF16, con llama.cpp cd959ba, sobre WikiText-2 (40 fragmentos), chat (20) y datos retenidos (20 fragmentos de 512 tokens).

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Retenido KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,28 GB | 0,001135 | 97,98 % | 0,001029 | 98,41 % | 0,001171 | 98,33 % |
| Q6_K | 3,31 GB | 0,003562 | 96,83 % | 0,003293 | 97,08 % | 0,004247 | 96,92 % |
| Q5_K_M | 2,89 GB | 0,008654 | 95,78 % | 0,007662 | 96,33 % | 0,008508 | 96,00 % |
| Q4_K_M | 2,50 GB | 0,025232 | 93,22 % | 0,025308 | 93,20 % | 0,028534 | 92,49 % |
| Q4_K_S | 2,38 GB | 0,029255 | 92,78 % | 0,029378 | 92,65 % | 0,033345 | 91,88 % |
| IQ4_XS | 2,27 GB | 0,034747 | 91,75 % | 0,031469 | 92,41 % | 0,038051 | 91,33 % |
| Q3_K_M | 2,08 GB | 0,091507 | 86,67 % | 0,095613 | 87,41 % | 0,122130 | 84,41 % |
| Q2_K | 1,67 GB | 0,318030 | 76,89 % | 0,299582 | 78,16 % | 0,425826 | 70,82 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamaño del archivo más el contexto. Q8_0 requiere ~4,3 GB de pesos; Q4_K_M ~2,5 GB; IQ2_XXS ~1,25 GB. Añadir entre 0,5 y 2 GB según la longitud de contexto (32K tokens consume memoria KV adicional).
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 y superiores para Q8_0 con contexto largo; RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q5/Q6 con contexto completo; GPUs de 8 GB suficientes para Q4_K_M.
- Cabe en GPU de consumo: sí, todas las cuantizaciones Q4 e inferiores caben en GPUs de 8 GB o menos; las IQ1/IQ2 caben en 4 GB.
- Despliegue: llama.cpp (llama-server o llama-cli), con soporte CUDA, Metal y CPU. No se documenta soporte para vLLM, TGI u Ollama en esta publicación, aunque el formato GGUF es compatible con Ollama si se importa manualmente.
- Latencia y throughput: no disponibles en la información proporcionada.
- Comando de referencia de la model card: `llama-server -m Qwen3-4B-Instruct-2507-Q4_K_M.gguf --jinja -ngl 99 -c 32768`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-GGUF | 4B | 32K (ejemplo) | GGUF | Apache 2.0 | Cuantizaciones validadas con KL y top-1 |
| Qwen/Qwen3-4B-Instruct-2507 (original) | 4B | No disponible en esta ficha | safetensors | Apache 2.0 | Referencia BF16 de la que derivan estas cuantizaciones |
| Otras cuantizaciones GGUF de Qwen3-4B-Instruct-2507 | 4B | 32K | GGUF | Apache 2.0 | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas de otros fabricantes (por ejemplo, Llama 3.2 3B o Gemma 3 4B) en términos de rendimiento medido; los datos de la model card solo cubren fidelidad de cuantización frente a la referencia BF16.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bits por peso (marcadas con asterisco en la model card) están pensadas para entornos con memoria limitada y presentan degradación significativa: Q2_K cae al 76,89 % de top-1 en WikiText-2 y al 70,82 % en datos retenidos.
- Varios archivos IQ (IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_M, IQ1_S) figuran como "pending" en la model card, lo que implica que su validación de precisión aún no está publicada.
- No se documentan sesgos específicos del modelo base en esta publicación; deben consultarse en la model card de Qwen.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en cuantizaciones bajas y en tareas de razonamiento largo.
- La lista de idiomas soportados no está disponible en esta ficha; la cobertura multilingüe depende del modelo base.
- El contexto de 32K es el usado en el ejemplo de la model card; no se confirma que sea el máximo del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el archivo NOTICE y la atribución correspondiente.
- El repositorio ocupa 37 GB; descargar solo el archivo GGUF necesario en lugar del repositorio completo.
- Requiere llama.cpp build `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior; versiones anteriores pueden no cargar correctamente las plantillas de chat.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-GGUF/blob/main/BENCHMARKS.md
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
