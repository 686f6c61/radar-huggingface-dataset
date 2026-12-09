# patrickamadeus/Llama-3.2-3B-imagine-alf-wm0.11ep-il1ep-r1bm

## Resumen

Llama-3.2-3B-imagine-alf-wm0.11ep-il1ep-r1bm es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la resolución de tareas de ALFWorld, un entorno de referencia basado en TextWorld que plantea tareas domésticas en lenguaje natural (por ejemplo, "calienta una manzana y ponla en el frigorífico") que requieren navegación, manipulación de objetos y razonamiento secuencial multi-paso. No es un modelo de propósito general, sino un artefacto de investigación para el estudio de agentes basados en modelos de lenguaje en entornos interactivos.

El entrenamiento sigue el esquema denominado "implicit world modeling" (IWM) descrito en el artículo Early Experience: en una primera etapa el modelo aprende a predecir las consecuencias reales de acciones alternativas (pares estado-acción-observación siguiente) y en una segunda etapa se realiza imitación sobre trayectorias de experto. El nombre del repositorio codifica ambas etapas con sus pasos de entrenamiento (WM.1334.1334 e IL.1334.1334), lo que indica que ambas finalizaron según el calendario previsto.

El modelo tiene 3.212.749.824 parámetros en formato safetensors (12,9 GB de repositorio), una ventana de contexto de entrenamiento de 4096 tokens y licencia Llama 3.2. Su relevancia es acotada: sirve como referencia reproducible para investigar el aprendizaje por experiencia temprana en agentes, no como modelo de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible en el repositorio (pesos en safetensors bf16) |
| Idiomas soportados | no disponible (el modelo base soporta principalmente inglés y varios idiomas, pero la model card no lo detalla) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.212 millones de parámetros, y se realiza un ajuste fino completo con LlamaFactory SFT. La configuración es: learning rate 1e-5, scheduler coseno con un 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4096 tokens y semilla 0. El batch efectivo es de 16 filas por paso, donde un paso equivale a una actualización del optimizador.

El entrenamiento consta de dos etapas secuenciales. La etapa 1 (world model) usa 192.008 filas publicadas del conjunto osunlp/early-experience (alfworld/), con pares (estado, acción) → observación siguiente, y se ejecuta durante 1.334 pasos, lo que corresponde a 0,11 épocas sobre ese conjunto. La etapa 2 (imitation learning) usa 21.335 filas de experto y se ejecuta durante otros 1.334 pasos, equivalentes a 1,00 época completa. La innovación metodológica es el modelado implícito del mundo: en lugar de aprender únicamente por imitación de trayectorias, el modelo primero aprende a predecir los resultados reales de acciones alternativas recogidas mediante rewind, y después se ajusta por imitación sobre las trayectorias de experto. Los datos se usan sin modificaciones respecto al conjunto original.

## Capacidades

- Generación de texto y razonamiento secuencial orientado a la resolución de tareas domésticas en ALFWorld.
- Planificación multi-paso con acciones de navegación, examen, recogida, colocación y transformación de objetos en entornos TextWorld.
- Predicción de consecuencias de acciones (modelado implícito del mundo) como habilidad adquirida en la primera etapa de entrenamiento.
- Seguimiento de instrucciones en lenguaje natural dentro de episodios de hasta 50 pasos.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte de agentes genéricos fuera del entorno ALFWorld.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Sin modo thinking explícito, visión ni audio.

## Casos de uso

- Investigación en agentes basados en modelos de lenguaje: el modelo sirve como punto de comparación reproducible para estudiar el efecto del modelado implícito del mundo frente a la imitación pura en ALFWorld, con métricas de éxito publicadas por split (valid_seen y valid_unseen).
- Reproducción de experimentos del artículo Early Experience: permite reentrenar o evaluar las dos etapas (world model e imitation) con los mismos hiperparámetros y datos publicados, facilitando la verificación de resultados.
- Evaluación de estrategias de recogida de datos con rewind: al haber sido entrenado con pares estado-acción-observación de acciones alternativas, es útil para medir cuánto aporta esta señal frente a las trayectorias de experto.
- Benchmark de planificación a largo plazo: con episodios de hasta 50 pasos y 140/134 partidas por split, sirve para medir la degradación del razonamiento en horizontes largos y la robustez ante entornos no vistos (valid_unseen).
- Estudio de ajuste fino completo en modelos pequeños: al ser un full fine-tune de 3B con bf16 y paged AdamW 8-bit, es un caso práctico para analizar costes de entrenamiento y estabilidad en GPUs de gama alta consumer o profesional.
- Base para experimentos de destilación o currículos: las dos etapas etiquetadas con sus pasos permiten reutilizar los checkpoints intermedios como inicialización para variantes con otras proporciones de datos de mundo frente a datos de imitación.

## Benchmarks y rendimiento

Tasa de éxito (%) en ALFWorld, 3 episodios por partida, temperatura 0,4, top_p 1,0, 50 pasos, media sobre partidas con intervalo de confianza del 95 %:

| Split | Media de 3 muestras | Primera muestra |
|---|---|---|
| valid_seen (140 partidas) | 73,3 (67,1-79,0) | 73,6 (66,4-80,7) |
| valid_unseen (134 partidas) | 64,4 (58,2-70,6) | 64,2 (56,0-72,4) |

Referencia del artículo Early Experience (tabla 4, Llama-3.2-3B, ALFWorld): imitación 78,1; modelado implícito del mundo 83,6; auto-reflexión 85,9. Estos valores corresponden al artículo y no a este checkpoint concreto; el modelo publicado obtiene cifras inferiores a las del artículo, probablemente por diferencias en el número de épocas y en la evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,5-7 GB solo para pesos, más memoria para el contexto (hasta 4096 tokens) y el estado de la caché KV; en la práctica, 10-12 GB para ejecución cómoda.
- Cuantización a 8 bits: aproximadamente 3,5-4 GB de pesos; a 4 bits, en torno a 2-2,5 GB, aunque el repositorio no publica versiones cuantizadas.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o A10G para inferencia en bf16.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB), RTX 3090 (24 GB) y, con cuantización, en GPUs de 8-12 GB como RTX 3060/4060 Ti.
- Opciones de despliegue: transformers con safetensors, vLLM, TGI y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Llama-3.2-3B IWM ALFWorld) | 3.212 M | 4096 | Agentes en ALFWorld (IWM + imitación) | llama3.2 | Hugging Face, 37 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212 M | 128k (modelo base) | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| Variantes de imitación pura sobre Llama-3.2-3B (artículo Early Experience) | 3.212 M | 4096 | Agentes en ALFWorld (solo imitación) | llama3.2 | Según el artículo, no necesariamente publicadas |
| Variantes de auto-reflexión sobre Llama-3.2-3B (artículo Early Experience) | 3.212 M | 4096 | Agentes en ALFWorld (self-reflection) | llama3.2 | Según el artículo, no necesariamente publicadas |

## Limitaciones y advertencias

- Modelo de investigación altamente especializado: su rendimiento fuera de ALFWorld no está evaluado y probablemente sea inferior al del modelo base en tareas generales.
- Los resultados publicados (73,3 % en valid_seen y 64,4 % en valid_unseen) quedan por debajo de las cifras del artículo para las mismas variantes (78,1 % imitación, 83,6 % IWM, 85,9 % auto-reflexión), lo que sugiere diferencias de configuración o evaluación que conviene tener en cuenta.
- Riesgo de alucinación en la predicción de observaciones del mundo: la primera etapa entrena al modelo para predecir resultados de acciones, habilidad que puede producir observaciones plausibles pero incorrectas si se usa fuera de distribución.
- Idiomas: la model card no especifica cobertura lingüística; el entrenamiento se realizó sobre datos en inglés de ALFWorld.
- Ventana de contexto limitada a 4096 tokens, insuficiente para tareas que requieran historiales muy largos.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia comunitaria de Llama 3.2, que incluyen restricciones y obligaciones de atribución; conviene revisarla antes de cualquier despliegue en producción.
- Sin datos de sesgos, evaluación de seguridad ni robustez adversarial en la información disponible.
- El repositorio tiene 37 descargas y 0 likes, por lo que no cuenta con validación comunitaria significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/Llama-3.2-3B-imagine-alf-wm0.11ep-il1ep-r1bm
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Conjunto de datos: https://huggingface.co/datasets/osunlp/early-experience
- Artículo Early Experience (referenciado en la model card): no disponible como enlace en la información proporcionada
- Repositorio de LlamaFactory (herramienta de entrenamiento): no disponible como enlace en la información proporcionada
