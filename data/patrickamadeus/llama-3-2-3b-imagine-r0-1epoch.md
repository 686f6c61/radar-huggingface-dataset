# patrickamadeus/Llama-3.2-3B-imagine-r0-1epoch

## Resumen

Llama-3.2-3B-imagine-r0-1epoch es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está entrenado mediante aprendizaje por imitación (imitation learning) sobre el conjunto de datos WebShop, un entorno de compras online donde un agente debe navegar por un sitio web simulado para localizar y adquirir productos a partir de una descripción en lenguaje natural. El objetivo es que el modelo aprenda a mapear estados de la web (observaciones HTML/texto) a acciones concretas (clic, búsqueda, selección), actuando como política de un agente.

El nombre del repositorio refleja su procedencia experimental: `webshop_Llama-3.2-3B_IL_bs4_IL.3920.3920`, donde `IL` indica imitation learning, `bs4` un batch efectivo de 4 filas y `IL.3920.3920` una etapa completada de 3.920 pasos sobre 15.678 filas (1 epoch). Se trata de un modelo de investigación con 3.212.749.824 parámetros, derivado de la arquitectura Llama 3.2 de 3B, con licencia llama3.2 y publicado en formato safetensors. Su relevancia es acotada: sirve como referencia reproducible de un baseline de imitación en WebShop y como punto de partida para experimentos de agentes con modelos pequeños.

El modelo no incluye una model card convencional con especificaciones de inferencia, idiomas o benchmarks generales; la información disponible se limita al proceso de entrenamiento y a los resultados de éxito en WebShop. Cualquier dato no cubierto en la información proporcionada se indica como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento; contexto nativo de Llama 3.2 3B no confirmado en la información) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, sin confirmación en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamaño del repositorio | 12,9 GB |
| Descargas | 56 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.200 millones de parámetros. Sobre esa base se realiza un ajuste fino completo (no LoRA ni QLoRA) mediante LlamaFactory SFT, con learning rate 1e-5, scheduler coseno con un 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El entrenamiento es una única etapa de imitation learning sobre las filas de experto publicadas de WebShop: 15.678 filas, batch efectivo de 4, 3.920 pasos de optimizador, equivalente a 1 epoch completo. Cada fila es un par (estado, acción) donde el estado es la observación del entorno web y la acción es la operación del experto.

No se documenta en la información proporcionada el uso de RLHF, DPO, decodificación especulativa ni innovaciones de atención. El interés técnico reside en el protocolo de entrenamiento reproducible y en la nomenclatura del checkpoint, que codifica benchmark, modelo, algoritmo, batch y estado de la etapa, permitiendo distinguir entre etapas finalizadas y snapshots intermedios. No se especifica la composición del dataset más allá de las filas de experto de WebShop.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Llama-3.2-3B-Instruct.
- Actuación como política de agente en entornos web: dado un estado (observación de la página de compras) produce una acción de navegación.
- Seguimiento de instrucciones en el dominio WebShop: búsqueda de productos, selección de resultados y finalización de la compra.
- Soporte de tool calling / function calling: no confirmado en la información proporcionada (el modelo base lo soporta, pero el ajuste fino puede haber alterado este comportamiento).
- Razonamiento multi-paso: entrenado para secuencias de hasta 15 pasos de interacción en WebShop durante la evaluación.
- Capacidades multilingües: no disponibles; el ajuste se realiza sobre un dataset en inglés.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Baseline de investigación en agentes web: sirve como referencia de imitation learning sobre WebShop para comparar con métodos de modelado del mundo implícito o auto-reflexión, tal y como se hace en el paper Early Experience.
- Evaluación de políticas de navegación: permite medir la tasa de éxito de un agente de 3B parámetros en un entorno de compras simulado con objetivos estándar y conjuntos limpios, útil para estudiar generalización.
- Punto de partida para ajuste con RL: al ser un checkpoint de imitación completo, puede inicializar etapas posteriores de refuerzo o DPO sobre el mismo entorno.
- Estudio de reproducibilidad: el nombre del checkpoint y los hiperparámetros documentados permiten replicar el entrenamiento con LlamaFactory y verificar resultados.
- Prototipado de agentes ligeros en local: con 3,2B parámetros, es viable desplegarlo en una GPU de consumo para experimentar con políticas de navegación sin depender de APIs externas.
- Docencia y experimentación con SFT: sirve como ejemplo didáctico de ajuste fino completo, nomenclatura de checkpoints y evaluación con intervalos de confianza en un benchmark de agentes.

## Benchmarks y rendimiento

Resultados de tasa de éxito (%) en WebShop, temperatura 0,4, 15 pasos, con intervalo de confianza al 95%:

| Conjunto de prueba | Tasa de éxito |
|---|---|
| Objetivos estándar 0-499 | 36,6 (32,4-40,8) |
| Conjunto limpio (500 objetivos sin tarea de entrenamiento publicada) | 28,0 (24,2-32,0) |

Referencia del paper Early Experience (Tabla 1, Llama-3.2-3B, WebShop): imitación 41,8; modelado del mundo implícito 60,2; auto-reflexión 52,7. El modelo aquí descrito obtiene un rendimiento inferior al baseline de imitación del paper en el conjunto estándar.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5-7 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 y, con cuantización, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (requiere conversión a GGUF, no publicada), transformers con PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WebShop (éxito) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-imagine-r0-1epoch | 3,21B | 4.096 (entrenamiento) | 36,6 estándar / 28,0 limpio | llama3.2 | Hugging Face |
| Llama-3.2-3B-Instruct (base) | 3,21B | 128K (nativo) | no evaluado como agente | llama3.2 | Hugging Face |
| Baseline de imitación del paper Early Experience (Llama-3.2-3B) | 3,21B | no disponible | 41,8 | llama3.2 | no disponible |
| Modelado del mundo implícito del paper (Llama-3.2-3B) | 3,21B | no disponible | 60,2 | llama3.2 | no disponible |

## Limitaciones y advertencias

- El modelo está especializado en WebShop; su rendimiento fuera de ese entorno no está documentado y probablemente degrade sus capacidades generales de conversación.
- Tasa de éxito moderada: 36,6% en objetivos estándar y 28,0% en el conjunto limpio, por debajo del baseline de imitación del paper (41,8%).
- Riesgo de alucinación en acciones: puede generar acciones inválidas o no presentes en la página observada, especialmente fuera de la distribución de entrenamiento.
- Entrenado sobre datos en inglés; no se garantiza comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto de entrenamiento limitada a 4.096 tokens, inferior al contexto nativo del modelo base.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- Modelo de investigación con 56 descargas y 0 likes; no hay evidencia de validación externa ni mantenimiento.
- No se publican versiones cuantizadas, por lo que el despliegue eficiente requiere conversión manual.
- No se documentan sesgos específicos; al heredar el modelo base, arrastra los sesgos de Llama 3.2.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/Llama-3.2-3B-imagine-r0-1epoch
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- WebShop (entorno y datos): no disponible en la información proporcionada
- Paper Early Experience (referencia citada en la model card): no disponible en la información proporcionada
- LlamaFactory (herramienta de entrenamiento): no disponible en la información proporcionada
