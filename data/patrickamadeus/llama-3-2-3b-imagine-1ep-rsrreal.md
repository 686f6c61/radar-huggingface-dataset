# patrickamadeus/Llama-3.2-3B-imagine-1ep-rsrreal

## Resumen

Llama-3.2-3B-imagine-1ep-rsrreal es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo de propósito general, sino de un checkpoint especializado en la tarea de WebShop (compra online simulada), entrenado con una única época sobre 21.894 filas que combinan datos expertos del benchmark WebShop con filas de autorreflexión generadas por el propio Llama-3.2-3B. El nombre técnico interno del modelo es webshop_Llama-3.2-3B_SRreal_bs4_ILSR.5474.5474.

El modelo parte de la arquitectura transformer decoder-only de Llama 3.2 con 3.212.749.824 parámetros totales, y se ha entrenado mediante SFT con LlamaFactory en precisión bf16, learning rate 1e-5, schedule coseno con 3% de warmup, AdamW 8-bit paginado y longitud máxima de 4.096 tokens. El objetivo declarado es el aprendizaje por imitación combinado con autorreflexión (self-reflection) para mejorar la tasa de éxito en tareas de navegación y compra dentro de WebShop, un entorno de referencia para agentes que interactúan con páginas web.

Su relevancia es acotada: se trata de un artefacto de investigación con 44 descargas y sin likes, orientado a reproducir experimentos de la línea de trabajo "Early Experience" sobre agentes con autorreflexión. No está pensado como modelo generalista de chat, código o razonamiento abierto, y su licencia llama3.2 impone las restricciones de uso de la familia Llama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parámetros totales | 3.212.749.824 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantización | no disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | no disponible (heredados de Llama-3.2-3B-Instruct, no declarados) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamaño del repositorio | 12,9 GB |
| Benchmark de entrenamiento | WebShop (datos Early Experience) |
| Batch efectivo | 4 filas por paso |
| Pasos de entrenamiento | 5.474 (1,00 época sobre 21.894 filas) |
| Precisión de entrenamiento | bf16 |
| Optimizador | paged AdamW 8-bit |
| Learning rate | 1e-5, coseno con 3% warmup |
| Semilla | 0 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Llama-3.2-3B-Instruct, un transformer decoder-only con atención causal estándar, sin modificaciones arquitectónicas respecto al modelo base. El entrenamiento se realizó con LlamaFactory en modo SFT, sobre una única etapa denominada ILSR (imitation learning + self-reflection) que mezcla filas expertas liberadas de WebShop con filas de reflexión escritas por el propio Llama-3.2-3B siguiendo el prompt B.1 del paper de referencia. La etapa cubre 5.474 pasos de optimizador con batch efectivo de 4, lo que equivale a una época completa sobre 21.894 filas.

La innovación técnica declarada es el uso de autorreflexión generada por el propio modelo (self-reflection, ARM "SRreal") como datos de entrenamiento adicionales, en lugar de reflexiones escritas por un modelo más grande o por humanos. El checkpoint está completo (los dos números de la etapa son iguales: 5.474 de 5.474), por lo que no se trata de una instantánea intermedia. No se documentan técnicas de RLHF, DPO ni decodificación especulativa en la información disponible.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en el entorno WebShop: navegación por catálogo, búsqueda de productos, selección de opciones y finalización de compra.
- Aprendizaje por imitación de trayectorias expertas en WebShop.
- Autorreflexión sobre acciones previas (capacidad inducida por los datos de entrenamiento con reflexiones).
- Soporte de instrucciones en formato chat de Llama 3.2 (heredado del modelo base).
- Capacidades multilingües: no documentadas específicamente para este ajuste.
- Tool calling / function calling: no documentado para este ajuste.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Reproducción de experimentos de agentes con autorreflexión en WebShop: el modelo sirve como checkpoint de referencia para comparar la estrategia SRreal frente a imitación pura (41,8%) o modelado implícito del mundo (60,2%) según la Tabla 1 del paper.
- Investigación en aprendizaje por imitación con datos sintéticos: permite estudiar el efecto de añadir reflexiones generadas por el propio modelo a un dataset experto de 21.894 filas.
- Evaluación de agentes de compra online: útil como baseline en entornos simulados de e-commerce antes de escalar a modelos mayores.
- Estudio de la brecha entre entrenamiento y generalización: el conjunto limpio de 500 objetivos sin tarea de entrenamiento liberada permite medir sobreajuste (30,8% frente a 34,2% en el conjunto estándar).
- Fine-tuning posterior sobre dominios de agentes web: al ser un full fine-tune de 3B, se puede reajustar con recursos moderados para otras tareas de navegación.
- Docencia y formación en agentes LLM: ejemplo compacto y reproducible de pipeline SFT con LlamaFactory sobre un benchmark concreto.
- Análisis de robustez de la autorreflexión: comparar el comportamiento del modelo en objetivos estándar y en objetivos no vistos para estudiar la transferencia de la reflexión.

## Benchmarks y rendimiento

Tasa de éxito en WebShop (%), temperatura 0,4, 15 pasos, con intervalo de confianza del 95%:

| Conjunto de test | Tasa de éxito |
|---|---|
| Objetivos estándar 0-499 | 34,2 (30,0-38,4) |
| Conjunto limpio (500 objetivos sin tarea de entrenamiento liberada) | 30,8 (26,8-35,0) |

Referencia del paper (Early Experience, Tabla 1, Llama-3.2-3B, WebShop):

| Estrategia | Tasa de éxito |
|---|---|
| Imitación | 41,8 |
| Modelado implícito del mundo | 60,2 |
| Autorreflexión | 52,7 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5-7 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 10-12 GB para contexto completo de 4.096 tokens.
- Cuantización a 8 bits: unos 3,5 GB de pesos; a 4 bits: unos 1,8-2 GB. El repositorio no incluye versiones GGUF ni cuantizadas, por lo que habría que generarlas.
- GPU recomendadas: RTX 4090 (24 GB) o A100/H100 para entrenamiento o evaluación a gran escala; para inferencia basta una RTX 3090, RTX 4080 o incluso una GPU consumer de 12 GB en bf16 con contexto reducido.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 en bf16; en 4 bits cabría en GPUs de 6-8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión) y transformers con accelerate. No se documentan configuraciones oficiales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-imagine-1ep-rsrreal | 3,21B | 4.096 | WebShop (agente) | llama3.2 | Hugging Face, 44 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K (modelo base) | Propósito general | llama3.2 | Hugging Face, ampliamente disponible |
| Checkpoints de imitación del paper (Early Experience) | 3,21B | 4.096 | WebShop | no disponible | no disponible |

La comparación directa con alternativas del mismo benchmark no está disponible más allá de las cifras del paper citadas en la sección de benchmarks. El modelo base Llama-3.2-3B-Instruct es la referencia natural por arquitectura y tamaño, pero no es directamente comparable en la tarea WebShop sin un ajuste específico.

## Limitaciones y advertencias

- Modelo especializado: su rendimiento fuera de WebShop no está evaluado y probablemente sea inferior al del modelo base en tareas generales.
- Tasa de éxito modesta: 34,2% en objetivos estándar y 30,8% en el conjunto limpio, por debajo de las estrategias de imitación (41,8%), modelado implícito del mundo (60,2%) y autorreflexión (52,7%) reportadas en el paper para Llama-3.2-3B.
- Brecha de generalización: la caída de 34,2% a 30,8% en objetivos no vistos sugiere cierto sobreajuste a las tareas de entrenamiento.
- Riesgo de alucinación: como todo LLM, puede inventar productos, precios o acciones no válidas en el entorno; no se documentan mitigaciones específicas.
- Sesgos: no documentados; hereda los del modelo base Llama-3.2-3B-Instruct, no evaluados en este ajuste.
- Idiomas: no se declaran idiomas soportados para este ajuste; el entrenamiento se realizó sobre WebShop, en inglés.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos de la licencia Llama 3.2 antes de cualquier despliegue en producción.
- Contexto limitado a 4.096 tokens en entrenamiento, aunque el modelo base soporta ventanas mayores; el comportamiento más allá de esa longitud no está validado.
- Repositorio con muy poca tracción (44 descargas, 0 likes) y sin pipeline declarado; no hay garantías de mantenimiento ni soporte.
- No se incluyen pesos cuantizados ni formatos GGUF en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/Llama-3.2-3B-imagine-1ep-rsrreal
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- WebShop (benchmark): https://webshop-pnlp.github.io/
- Paper de referencia "Early Experience" (citado en la model card): no disponible como enlace directo en la información proporcionada.
