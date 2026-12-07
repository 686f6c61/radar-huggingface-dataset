# patrickamadeus/Llama-3.2-3B-imagine-1ep-r0

## Resumen

Llama-3.2-3B-imagine-1ep-r0 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus. El modelo está especializado en la tarea de compra online simulada del benchmark WebShop, donde un agente debe navegar por un entorno web y ejecutar acciones (buscar, hacer clic, comprar) para satisfacer un objetivo de compra expresado en lenguaje natural. Se entrenó mediante aprendizaje por imitación (imitation learning) sobre filas de experto (estado -> acción) del conjunto de datos Early Experience de WebShop.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 con 3.212.749.824 parámetros y una ventana de contexto de 128.000 tokens heredada del modelo base. El entrenamiento consistió en una única época (3.920 pasos de optimizador con batch efectivo de 4) sobre 15.678 filas de experto, con una longitud máxima de 4.096 tokens. El nombre del repositorio refleja la convención de nomenclatura del autor: `webshop_Llama-3.2-3B_IL_bs4_IL.3920.3920`.

Es relevante ahora porque forma parte de una línea de trabajo sobre modelos pequeños (3B) aplicados a agentes que interactúan con entornos web, y porque publica resultados con intervalos de confianza del 95% en dos conjuntos de evaluación (estándar y limpio), lo que permite comparar de forma rigurosa con las cifras del paper de referencia. El modelo tiene 56 descargas y 0 likes en Hugging Face, lo que indica una adopción muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; el entrenamiento usó max length 4.096) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible (el modelo base soporta oficialmente 8 idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con normalización RMSNorm, activación SwiGLU, atención con RoPE y GQA (grouped-query attention), tal como corresponde a la familia Llama 3.2. No se ha modificado la arquitectura del modelo base: se trata de un full fine-tune de todos los 3.212.749.824 parámetros. El entrenamiento se realizó con LlamaFactory SFT, learning rate 1e-5, schedule coseno con 3% de warmup, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

Los datos de entrenamiento son las filas de experto liberadas del benchmark WebShop (Early Experience), un total de 15.678 filas de pares (estado -> acción) sobre las que se completó exactamente 1 época (3.920 pasos con batch efectivo de 4). No se reporta RLHF, DPO ni ninguna etapa de alineación adicional; el entrenamiento es puramente de imitación supervisada. La innovación técnica destacable es la propia convención de nomenclatura del repositorio, que codifica en el nombre del modelo el benchmark, el modelo base, el algoritmo (IL = imitation learning), el batch, la etapa y el checkpoint, lo que facilita la trazabilidad de experimentos.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecución de acciones en el entorno WebShop: búsqueda, clic en resultados, navegación entre páginas de producto y compra.
- Seguimiento de instrucciones multi-turno dentro de un episodio de agente (hasta 15 pasos de interacción según la configuración de evaluación).
- Razonamiento de múltiples pasos orientado a objetivos de compra expresados en lenguaje natural.
- Capacidades multilingües heredadas del modelo base (8 idiomas oficiales), aunque el ajuste fino se realizó únicamente sobre datos en inglés de WebShop.
- No se documenta soporte específico de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Evaluación de agentes en WebShop: el modelo sirve como política de referencia para medir la tasa de éxito en el benchmark de compra online, con resultados publicados (36,6% en el conjunto estándar y 28,0% en el conjunto limpio).
- Investigación en aprendizaje por imitación: permite reproducir y extender el experimento de imitación sobre filas de experto con un modelo de 3B, comparando con las cifras del paper de referencia (41,8% de imitación).
- Baseline para comparación de algoritmos de agente: al ser un full fine-tune con hiperparámetros documentados (lr, batch, schedule, semilla), se puede usar como punto de partida para comparar con RL, modelado implícito del mundo o auto-reflexión.
- Estudio de generalización: el conjunto limpio (500 objetivos sin tarea de entrenamiento liberada) permite analizar la brecha entre rendimiento en distribución y fuera de distribución (36,6% vs 28,0%).
- Prototipado de asistentes de compra: el modelo puede integrarse en un entorno simulado de comercio electrónico para probar estrategias de navegación y selección de productos antes de desplegar en un entorno real.
- Análisis de robustez de agentes pequeños: con 3B parámetros, permite estudiar el equilibrio entre coste computacional y capacidad de agente en tareas de interacción web, útil para decidir si un modelo mayor está justificado.

## Benchmarks y rendimiento

Tasa de éxito (%) en WebShop, temperatura 0,4, 15 pasos, con intervalo de confianza del 95%:

| Conjunto de prueba | Tasa de éxito | IC 95% |
|---|---|---|
| Objetivos estándar 0-499 | 36,6 | 32,4-40,8 |
| Conjunto limpio (500 objetivos sin tarea de entrenamiento liberada) | 28,0 | 24,2-32,0 |

Referencia del paper (Early Experience, Tabla 1, Llama-3.2-3B, WebShop):

| Método | Tasa de éxito (%) |
|---|---|
| Imitación | 41,8 |
| Modelado implícito del mundo | 60,2 |
| Auto-reflexión | 52,7 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos (3,21B parámetros x 2 bytes), más overhead de activaciones y caché KV; en la práctica, unos 8-10 GB para secuencias cortas.
- En cuantización de 8 bits: unos 3,2 GB de pesos; en 4 bits: unos 1,6 GB de pesos, más overhead.
- GPU recomendadas: A100 (40/80 GB) o H100 para evaluación por lotes con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia individual sin problemas.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 8 GB con cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF), Transformers con accelerate.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WebShop (éxito) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-imagine-1ep-r0 | 3,21B | 128k | 36,6% (estándar) / 28,0% (limpio) | llama3.2 | Hugging Face |
| Llama-3.2-3B-Instruct (base) | 3,21B | 128k | no disponible (sin ajuste a WebShop) | llama3.2 | Hugging Face |
| Imitación del paper (Llama-3.2-3B) | 3,21B | 128k | 41,8% | llama3.2 | No publicada como checkpoint en la información disponible |

## Limitaciones y advertencias

- El modelo está especializado en WebShop; su rendimiento en tareas generales de conversación o código puede degradarse respecto al modelo base tras el full fine-tune.
- La brecha entre el conjunto estándar (36,6%) y el conjunto limpio (28,0%) indica una generalización limitada a objetivos no vistos durante el entrenamiento.
- El resultado de 36,6% está por debajo del 41,8% de imitación reportado en el paper de referencia para el mismo modelo base, lo que sugiere que este checkpoint concreto no reproduce exactamente la configuración del paper.
- Riesgo de alucinación inherente a los modelos de 3B, especialmente en la selección de acciones y en la interpretación de páginas de producto.
- El ajuste fino se realizó solo con datos en inglés; el comportamiento multilingüe en WebShop no está evaluado.
- La licencia llama3.2 impone restricciones de uso comercial y requiere el cumplimiento de la política de uso aceptable de Meta; es necesario revisar los términos antes de un despliegue en producción.
- El modelo tiene 56 descargas y 0 likes, sin pipeline declarado ni documentación adicional sobre sesgos o evaluación de seguridad.
- No se han publicado datos de latencia, throughput ni requisitos de hardware específicos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/Llama-3.2-3B-imagine-1ep-r0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper de referencia (Early Experience, WebShop): no disponible como enlace en la información proporcionada
- Repositorio del benchmark WebShop: no disponible como enlace en la información proporcionada
