# patrickamadeus/Llama-3.2-3B-imagine-wm1ep-il1ep-r1

## Resumen

Llama-3.2-3B-imagine-wm1ep-il1ep-r1 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo de propósito general, sino de un modelo especializado en la tarea de WebShop (compra online simulada), entrenado con una metodología concreta denominada "implicit world modeling" (IWM) dentro del marco de "Early Experience". El objetivo es que el modelo aprenda a predecir las consecuencias reales de acciones alternativas antes de imitar a un experto, mejorando así la toma de decisiones multi-paso en entornos interactivos.

El modelo tiene 3.212.749.824 parámetros (aproximadamente 3,2 mil millones) y se distribuye en formato safetensors, con un tamaño de repositorio de 12,9 GB. La arquitectura subyacente es la de Llama 3.2, un transformer decoder-only denso con atención causal estándar, heredada directamente del modelo base de Meta. El contexto de entrenamiento declarado es de 4.096 tokens.

Su relevancia es acotada pero interesante para investigadores: demuestra empíricamente que el entrenamiento con modelado implícito del mundo (predecir resultados de acciones contrafactuales) mejora sustancialmente el rendimiento en tareas de agente con respecto a la imitación pura, tal y como reporta el paper citado en la model card (imitación 41,8 frente a 60,2 de IWM en la Tabla 1). Es, por tanto, un artefacto de investigación más que un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), denso, atención causal |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Metodo de ajuste | SFT full fine-tune (LlamaFactory) |
| Tamaño del repositorio | 12,9 GB |
| Descargas | 29 |
| Fecha de creacion | 2026-11-26 |
| Ultima actualizacion | 2026-12-04 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención causal, normalización RMSNorm, activaciones SwiGLU y embeddings rotatorios (RoPE). No incorpora mecanismos de mezcla de expertos ni atención lineal; es un modelo denso convencional. El ajuste se realizó con LlamaFactory mediante SFT de ajuste completo (no LoRA), con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento consta de dos etapas secuenciales sobre datos liberados de WebShop. La primera etapa (WM, 23.166 pasos, 1 época sobre 92.662 filas) entrena al modelo para predecir la siguiente observación real dado un estado y una acción, usando descripciones del siguiente página escritas por un LLM y recogidas mediante "rewind". La segunda etapa (IL, 3.920 pasos, 1 época sobre 15.678 filas) aplica imitación sobre filas de experto, partiendo de los pesos de la primera etapa. El batch efectivo es de 4 filas por paso en ambas etapas. La innovación principal es el uso de modelado implícito del mundo como preentrenamiento antes de la imitación, en lugar de imitación directa.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Llama-3.2-3B-Instruct.
- Toma de decisiones secuenciales en entornos interactivos tipo WebShop (selección de productos, navegación de catálogo, finalización de compra).
- Predicción de consecuencias de acciones (world modeling): dado un estado y una acción, estimar la siguiente observación.
- Imitación de trayectorias de experto en tareas de compra online.
- Soporte de tool calling y function calling: no confirmado en la información disponible; el modelo base lo soporta, pero el ajuste fino no lo documenta.
- Capacidades de agente multi-paso: sí, específicamente en el dominio WebShop.
- Capacidades multilingües: no documentadas en esta ficha; el modelo base es multilingüe, pero el ajuste se realizó sobre datos en inglés de WebShop.
- Modo thinking o vision/audio: no disponible.

## Casos de uso

- Investigación en aprendizaje por refuerzo y agentes: el modelo sirve como referencia reproducible para comparar imitación pura frente a modelado implícito del mundo en entornos de comercio electrónico simulado.
- Evaluación de metodologías de "Early Experience": útil para replicar los resultados del paper y analizar el efecto del preentrenamiento con world model sobre la tasa de éxito.
- Prototipado de agentes de compra online: puede integrarse en un entorno WebShop para probar políticas de navegación y selección de productos con 15 pasos de decisión.
- Generación de datos sintéticos de trayectorias: el modelo puede producir secuencias de acciones y observaciones que sirvan como datos de entrenamiento para otros agentes.
- Estudio de alineación y planificación: permite analizar cómo un modelo de 3B razona sobre consecuencias contrafactuales antes de actuar.
- Baseline en benchmarks de agentes: útil como punto de comparación en experimentos con WebShop y tareas similares de decisión secuencial, dado su rendimiento documentado (38,2% en goals 0-499 y 33,0% en clean set).
- Docencia y experimentación con fine-tuning completo: al ser un modelo de 3B, es viable reproducir el pipeline de LlamaFactory en una sola GPU de gama alta.

## Benchmarks y rendimiento

Resultados reportados en la model card para WebShop (tasa de éxito en %, temperatura 0,4, 15 pasos, con intervalo de confianza del 95%):

| Conjunto de prueba | Tasa de éxito |
|---|---|
| Goals estándar 0-499 | 38,2 (33,8-42,6) |
| Clean set (500 goals sin tarea de entrenamiento liberada) | 33,0 (29,0-37,2) |

Comparación con el paper "Early Experience" (Tabla 1, Llama-3.2-3B, WebShop):

| Método | Tasa de éxito (%) |
|---|---|
| Imitación | 41,8 |
| Implicit world modeling (IWM) | 60,2 |
| Self-reflection | 52,7 |

Nota: los resultados del paper corresponden a la configuración del paper, no necesariamente a este checkpoint concreto; la model card no aclara la correspondencia exacta entre ambos conjuntos de cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos, más memoria para KV cache y activaciones; en la práctica, entre 8 y 10 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, alrededor de 2-2,5 GB (aunque no se distribuyen pesos cuantizados oficialmente; habría que generarlos).
- GPU recomendadas: A100 40/80 GB, H100, L40S para entrenamiento o inferencia de alta concurrencia; RTX 4090, RTX 3090, RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB y superiores, siempre que se use cuantización o se limite el contexto.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF), transformers con accelerate.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-imagine-wm1ep-il1ep-r1 | 3,2 B | 4.096 | 38,2% (goals 0-499) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 (modelo base) | no disponible (sin ajuste WebShop) | llama3.2 | Hugging Face |
| Implicit world modeling del paper (Llama-3.2-3B) | 3,2 B | 4.096 | 60,2% | no disponible | no disponible |

La comparación directa con el modelo base no es posible en WebShop porque no ha sido ajustado para esa tarea; la referencia más cercana es la configuración del paper, que reporta un rendimiento superior al de este checkpoint. No se dispone de información sobre otros modelos comparables de la misma categoría (agentes para WebShop) en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo de investigación altamente especializado: su rendimiento fuera del dominio WebShop no está documentado y probablemente sea inferior al del modelo base.
- Riesgo de alucinación: como todo LLM, puede generar observaciones o acciones plausibles pero incorrectas; el world model aprende descripciones escritas por un LLM, lo que puede introducir sesgos.
- Contexto limitado a 4.096 tokens, insuficiente para tareas que requieran historiales largos.
- Idiomas: el ajuste se realizó sobre datos en inglés de WebShop; el soporte multilingüe no está garantizado.
- Licencia llama3.2: impone restricciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; revisar los términos antes de cualquier despliegue en producción.
- Solo se distribuyen pesos safetensors en bf16; no hay versiones GGUF ni cuantizadas oficiales, lo que obliga a convertirlas manualmente.
- El checkpoint corresponde a un snapshot con ambas etapas completadas (WM.23166.23166 e IL.3920.3920), pero la model card no detalla la correspondencia exacta entre los resultados reportados y este artefacto concreto.
- Sin pipeline declarado ni idiomas documentados en los metadatos de Hugging Face; la información disponible es escasa y proviene únicamente de la model card.
- No apto para producción general: su uso previsto es la experimentación en agentes y la replicación de resultados académicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/Llama-3.2-3B-imagine-wm1ep-il1ep-r1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper "Early Experience" (referenciado en la model card): no disponible como enlace directo en la información proporcionada
- Repositorio LlamaFactory: no disponible como enlace en la información proporcionada
- Entorno WebShop: no disponible como enlace en la información proporcionada
