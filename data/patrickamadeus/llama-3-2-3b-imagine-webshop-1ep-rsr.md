# patrickamadeus/Llama-3.2-3B-imagine-webshop-1ep-rsr

## Resumen

Llama-3.2-3B-imagine-webshop-1ep-rsr es un ajuste fino completo (full fine-tune) de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus. El modelo está especializado en la tarea WebShop, un entorno de compras online simulado donde un agente debe navegar por un catálogo, buscar productos y completar pedidos a partir de una instrucción en lenguaje natural. Se trata, por tanto, de un modelo de investigación orientado a agentes, no de un modelo de propósito general.

El entrenamiento se realizó con LlamaFactory en modalidad SFT (supervised fine-tuning) sobre filas expertas y filas de auto-reflexión liberadas del benchmark WebShop (Early Experience), con un total de 21.894 filas y una única época (5.474 pasos con batch efectivo de 4). La nomenclatura del repositorio codifica la configuración exacta: benchmark webshop, modelo Llama-3.2-3B, variante ARM SR (self-reflection), batch 4 y etapa ILSR.5474.5474 completada.

El interés del modelo reside en su enfoque metodológico: evaluar si el ajuste fino con datos de auto-reflexión mejora la capacidad de un modelo pequeño (3B parámetros) para actuar como agente en entornos interactivos. Los resultados publicados por el autor muestran un 40,8 % de éxito en el conjunto estándar y un 35,6 % en el conjunto limpio, cifras que deben interpretarse en el contexto del paper de referencia citado, donde la imitación alcanza 41,8, el modelado implícito del mundo 60,2 y la auto-reflexión 52,7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento; contexto nativo de Llama 3.2 3B: 128K) |
| Tipos de cuantizacion | no disponible en el repositorio (pesos en safetensors bf16) |
| Idiomas soportados | no disponible (heredados de Llama 3.2 Instruct: inglés principalmente, con soporte multilingüe limitado) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamaño del repositorio | 12,9 GB |
| Descargas | 42 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 3B Instruct: un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU, RoPE y atención con GQA (grouped-query attention). El ajuste es un full fine-tune (no LoRA ni adaptadores), por lo que todos los pesos del modelo base se actualizan.

El entrenamiento se realizó con LlamaFactory en modo SFT, con learning rate 1e-5, scheduler coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. Los datos consisten en filas expertas liberadas de WebShop más filas de reflexión liberadas, mezcladas y barajadas, sumando 21.894 filas recorridas en una sola época (5.474 pasos con batch efectivo de 4). No se menciona RLHF, DPO ni ninguna otra fase de alineamiento posterior. La innovación metodológica es el uso de datos de auto-reflexión (self-reflection) como señal de entrenamiento para un agente de navegación web.

## Capacidades

- Generación de texto y razonamiento en el dominio de compras online (WebShop): interpretación de instrucciones de producto, búsqueda en catálogo y selección de artículos.
- Ejecución de acciones de agente en un entorno interactivo simulado: clics, búsquedas y finalización de pedidos.
- Auto-reflexión: el modelo ha sido entrenado con filas de reflexión, lo que le permite generar razonamientos sobre sus propias acciones previas.
- Comprensión de instrucciones multi-paso dentro de una sesión de compra.
- Capacidades heredadas del modelo base Llama 3.2 3B Instruct: generación de texto, respuesta a preguntas y seguimiento de instrucciones generales, aunque degradadas por la especialización.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada (el modelo base lo soporta, pero no se documenta en este ajuste).
- Capacidades multilingües: no documentadas; se asumen las del modelo base, con predominio del inglés.
- Modo thinking: no disponible.

## Casos de uso

- Investigación en agentes de navegación web: el modelo sirve como punto de comparación reproducible para estudiar el efecto de la auto-reflexión en tareas de compra simuladas, ya que la configuración de entrenamiento está completamente codificada en el nombre del repositorio.
- Reproducción de experimentos de WebShop: permite replicar y extender los resultados del paper Early Experience con un checkpoint público de 3B parámetros y una única época de entrenamiento.
- Evaluación de estrategias de SFT en modelos pequeños: útil para medir cuánto rendimiento se obtiene en tareas de agente con un modelo de 3B frente a alternativas mayores.
- Prototipado de asistentes de compra en entornos controlados: se puede integrar en un simulador de tienda para probar flujos de búsqueda y selección de productos antes de escalar a modelos mayores.
- Estudio de la brecha entre imitación y auto-reflexión: el checkpoint permite analizar por qué el ajuste con reflexión (40,8 %) queda por debajo de las cifras del paper (52,7 %), aislando variables como el número de épocas o la mezcla de datos.
- Base para ajustes posteriores en dominios de e-commerce: al ser un full fine-tune de Llama 3.2 3B, puede servir como inicialización para tareas relacionadas con atención al cliente o recomendación de productos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (WebShop success rate, temperatura 0,4, 15 pasos, IC 95 %):

| Conjunto de test | Éxito (%) | IC 95 % |
|---|---|---|
| Objetivos estándar 0-499 | 40,8 | 36,4-45,2 |
| Conjunto limpio (500 objetivos sin tarea de entrenamiento liberada) | 35,6 | 31,4-39,8 |

Referencia del paper citado (Early Experience, Table 1, Llama-3.2-3B, WebShop):

| Método | Éxito (%) |
|---|---|
| Imitación | 41,8 |
| Modelado implícito del mundo | 60,2 |
| Auto-reflexión | 52,7 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 8-10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: unos 3,5-4 GB de pesos.
- VRAM estimada en cuantización de 4 bits: unos 2-2,5 GB de pesos.
- GPU recomendadas: A100 40 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB y superiores, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate. Al ser un full fine-tune de Llama 3.2 3B, es compatible con las herramientas estándar para esa arquitectura.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WebShop (éxito) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-imagine-webshop-1ep-rsr | 3,2B | 4.096 (entrenamiento) | 40,8 % estándar / 35,6 % limpio | llama3.2 | Hugging Face (42 descargas) |
| Llama-3.2-3B-Instruct (base) | 3,2B | 128K | no disponible | llama3.2 | Hugging Face |
| Referencia del paper: imitación Llama-3.2-3B | 3,2B | no disponible | 41,8 % | no disponible | no disponible |
| Referencia del paper: auto-reflexión Llama-3.2-3B | 3,2B | no disponible | 52,7 % | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría (agentes WebShop de 3B) en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado en WebShop: su rendimiento fuera de ese dominio será inferior al del Llama 3.2 3B Instruct original.
- El éxito en el conjunto limpio (35,6 %) es notablemente inferior al del conjunto estándar (40,8 %), lo que sugiere cierta memorización de las tareas de entrenamiento.
- Los resultados quedan por debajo de las cifras de auto-reflexión del paper (52,7 %), probablemente por diferencias en el número de épocas, la mezcla de datos o la configuración de evaluación; el autor no ofrece un análisis de esta brecha.
- Riesgo de alucinación en la selección de productos y en la generación de acciones: el modelo puede inventar identificadores o pasos no válidos en el entorno.
- Contexto de entrenamiento limitado a 4.096 tokens, aunque el modelo base soporta 128K; no se garantiza un buen comportamiento más allá de esa longitud.
- Idiomas: no documentados; el entrenamiento se realizó presumiblemente en inglés, por lo que el rendimiento en castellano no está validado.
- Licencia Llama 3.2 Community License: permite uso comercial con restricciones (umbral de 700 millones de usuarios mensuales, obligación de atribución y de nombrar el modelo "Llama"), pero conviene revisar los términos completos antes de producción.
- Solo 42 descargas y 0 likes: modelo de investigación sin validación comunitaria ni mantenimiento aparente.
- No se documentan sesgos específicos; se heredan los del modelo base y los del dataset WebShop.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/Llama-3.2-3B-imagine-webshop-1ep-rsr
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Paper de referencia citado (Early Experience, Table 1): no disponible como enlace directo en la información proporcionada
- Repositorio de LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- Benchmark WebShop: no disponible como enlace directo en la información proporcionada
