# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.5474.5474

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4_ILSR.5474.5474 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus. El modelo está especializado en la tarea de WebShop, un entorno de compras online en el que un agente debe navegar por un catálogo, buscar productos y completar objetivos de compra expresados en lenguaje natural. El nombre codifica la receta de entrenamiento: benchmark WebShop, variante SRreal (self-reflection con reflexiones generadas por el propio Llama-3.2-3B), batch efectivo de 4 y una única etapa de entrenamiento ILSR completada hasta el paso 5.474 de 5.474.

Se trata de un modelo de 3.212.749.824 parámetros con arquitectura transformer decoder-only heredada de Llama 3.2, entrenado mediante SFT con LlamaFactory sobre 21.894 filas que combinan ejemplos expertos de WebShop y filas de reflexión autogeneradas. Su relevancia es acotada: es un artefacto de investigación centrado en reproducir experimentos de auto-reflexión en agentes, no un modelo de propósito general. La licencia Llama 3.2 permite uso comercial bajo sus términos, pero el modelo está claramente orientado a evaluación en el benchmark WebShop.

El interés técnico reside en que documenta de forma explícita la receta de entrenamiento (learning rate, schedule, precisión, seed) y reporta tasas de éxito con intervalos de confianza al 95%, algo poco habitual en ajustes finos de este tamaño. No obstante, sus resultados quedan por debajo de las cifras de referencia del paper citado para el mismo modelo base en WebShop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo de Llama 3.2-3B: 128.000 tokens |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16/fp32) |
| Idiomas soportados | no disponible (heredados de Llama 3.2-Instruct, sin confirmación del autor) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 3.212.749.824 parámetros, inicializado desde meta-llama/Llama-3.2-3B-Instruct y sometido a un ajuste fino completo (no LoRA). El entrenamiento se realizó con LlamaFactory en modalidad SFT, con learning rate 1e-5, schedule coseno con 3% de warmup, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y seed 0.

La etapa única ILSR.5474.5474 combina filas expertas liberadas de WebShop con filas de reflexión escritas por el propio Llama-3.2-3B (prompt B.1 del paper de referencia), mezcladas y barajadas. Se completó una época sobre 21.894 filas con batch efectivo de 4, lo que equivale a 5.474 pasos de optimizador. La variante SRreal se distingue por usar reflexiones generadas por el propio modelo en lugar de reflexiones humanas o de otro modelo, un diseño habitual en experimentos de self-reflection para agentes. No se documenta uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecución de tareas de compra en el entorno WebShop: búsqueda de productos, navegación por resultados y selección de artículos para cumplir un objetivo.
- Auto-reflexión: el modelo fue entrenado con filas de reflexión generadas por sí mismo, por lo que está expuesto a ese formato de razonamiento.
- Seguimiento de instrucciones en formato chat (plantilla de Llama 3.2-Instruct).
- Soporte de tool calling y function calling: no confirmado específicamente para este ajuste, aunque el modelo base lo soporta.
- Capacidades multilingües: no documentadas para este ajuste.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes de compra: reproducción y comparación de experimentos de self-reflection en WebShop, usando el modelo como política entrenada y midiendo la tasa de éxito frente a las referencias del paper.
- Evaluación de recetas de SFT: el nombre y la model card documentan de forma completa hiperparámetros y número de pasos, lo que permite replicar o variar la receta (batch, learning rate, número de épocas) y comparar resultados.
- Baseline para agentes web: sirve como punto de partida para experimentos de navegación en entornos simulados con objetivos en lenguaje natural, antes de escalar a modelos mayores.
- Estudio de auto-reflexión: al haberse entrenado con reflexiones autogeneradas, permite analizar si ese formato mejora la resolución de tareas frente a imitación pura.
- Prototipado de asistentes de compra en entornos controlados: con 3.200 millones de parámetros, se puede desplegar en una GPU de consumo para pruebas de concepto de diálogo orientado a objetivos.
- Comparación de ajustes finos: útil como uno de varios checkpoints de una misma familia (distintas variantes de reflexión) para analizar el efecto de la receta sobre la tasa de éxito.

## Benchmarks y rendimiento

El autor reporta la tasa de éxito en WebShop con temperatura 0,4 y 15 pasos, con intervalos de confianza al 95%:

| Conjunto de test | Tasa de éxito (%) |
|---|---|
| Objetivos estándar 0-499 | 34,2 (30,0-38,4) |
| Conjunto limpio (500 objetivos sin tarea de entrenamiento liberada) | 30,8 (26,8-35,0) |

Referencia del paper citado (Early Experience, Table 1, Llama-3.2-3B, WebShop):

| Método | Tasa de éxito (%) |
|---|---|
| Imitación | 41,8 |
| Modelado implícito del mundo | 60,2 |
| Self-reflection | 52,7 |

El ajuste reportado queda por debajo de las tres referencias del paper para el mismo modelo base. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 7 y 9 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: unos 3,2 GB de pesos; en 4 bits, unos 1,6 GB (requiere convertir los safetensors a GGUF, no incluido en el repo).
- GPU recomendadas: A100 o H100 para evaluación a gran escala con batch alto; RTX 4090, RTX 3090 o L40S para inferencia individual en bf16.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bf16; en cuantización de 4 u 8 bits cabría en GPUs de 8-12 GB, previa conversión.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF; transformers con la plantilla de chat de Llama 3.2.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal (este modelo) | 3,21 B | 4.096 (entrenamiento) | WebShop, self-reflection | llama3.2 | Hugging Face, 44 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 | Propósito general, chat | llama3.2 | Hugging Face, ampliamente disponible |
| Llama-3.2-3B con imitación (paper) | 3,21 B | no disponible | WebShop, imitación | llama3.2 (base) | Referencia en paper, no necesariamente liberado |
| Llama-3.2-3B con self-reflection (paper) | 3,21 B | no disponible | WebShop, self-reflection | llama3.2 (base) | Referencia en paper, no necesariamente liberado |

La comparación directa con las variantes del paper es la más relevante: este ajuste reporta 34,2% en objetivos estándar frente al 41,8% de imitación y el 52,7% de self-reflection del paper, aunque las condiciones de evaluación pueden no ser idénticas.

## Limitaciones y advertencias

- Rendimiento por debajo de las referencias del paper para el mismo modelo base en WebShop, lo que sugiere que la receta no reproduce los resultados publicados.
- Especialización estrecha: el ajuste está orientado a WebShop y puede degradar capacidades generales del modelo base fuera de ese dominio.
- Riesgo de alucinación en la selección de productos y en la generación de reflexiones, especialmente con temperatura 0,4 y objetivos ambiguos.
- Contexto de entrenamiento limitado a 4.096 tokens, muy por debajo del contexto nativo de Llama 3.2-3B; no se garantiza buen comportamiento más allá de esa longitud.
- Idiomas soportados no documentados; el entrenamiento se realizó presumiblemente en inglés (WebShop), por lo que el rendimiento en castellano no está validado.
- Sesgos heredados del modelo base y de los datos de WebShop, no evaluados por el autor.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta, incluida la obligación de atribución y las restricciones de la política de uso aceptable.
- Artefacto de investigación con 44 descargas y sin pipeline declarado; no hay garantías de mantenimiento ni soporte.
- No se incluyen pesos cuantizados en el repositorio; cualquier despliegue ligero requiere conversión previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.5474.5474
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Paper de referencia citado (Early Experience, Table 1, WebShop): no disponible el enlace exacto en la información proporcionada
- Repositorio WebShop: no disponible el enlace en la información proporcionada
- LlamaFactory: no disponible el enlace en la información proporcionada
