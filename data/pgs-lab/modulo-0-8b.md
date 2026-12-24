# pgs-lab/Modulo-0.8B

## Resumen
Modulo-0.8B es un ajuste fino (finetune) del modelo Qwen/Qwen3.5-0.8B publicado por el laboratorio pgs-lab. Se trata de un modelo de 873.438.784 parámetros orientado a tareas de agentes, generación de código y razonamiento, con un pipeline declarado de reinforcement-learning y etiquetas que indican entrenamiento con optimización de preferencias y una fase denominada "palingenesis".

El modelo está afinado específicamente para inglés e italiano, con soporte declarado para ambos idiomas, y se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors. Su base es la arquitectura qwen3_5, lo que lo sitúa en la familia Qwen 3.5 de Alibaba, aunque la información disponible no detalla la longitud de contexto ni los datos exactos de entrenamiento empleados en el ajuste.

Su relevancia radica en ser un modelo pequeño (sub-1B) especializado en razonamiento, código y uso agéntico con foco en italiano, un nicho poco cubierto en modelos abiertos de este tamaño. El acceso está restringido (gated) en Hugging Face y requiere aceptar las condiciones del autor. A fecha de la ficha cuenta con 2 descargas y 1 like, lo que indica que es un modelo recién publicado (16 de diciembre de 2026) y sin adopción comunitaria significativa todavía.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer decoder-only, según modelo base Qwen3.5-0.8B) |
| Parámetros totales | 873.438.784 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; no se listan cuantizaciones publicadas) |
| Idiomas soportados | inglés (en), italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Tamaño del repositorio | 21,5 GB |
| Acceso | restringido (gated) |
| Pipeline declarado | reinforcement-learning |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura qwen3_5 del checkpoint base Qwen/Qwen3.5-0.8B, es decir, un transformer decoder-only con 873.438.784 parámetros. Los metadatos de Hugging Face lo etiquetan como "finetune" del modelo base y como "base_model:Qwen/Qwen3.5-0.8B", por lo que no se trata de un entrenamiento desde cero.

El ajuste se ha realizado con técnicas de aprendizaje por refuerzo y optimización de preferencias, según las etiquetas "reinforcement-learning", "preference-optimization" y el pipeline declarado "reinforcement-learning". También aparece la etiqueta "palingenesis", que en el contexto de este autor parece referirse a una metodología propia de reconstrucción o refinamiento iterativo, aunque no se proporciona documentación técnica que la describa. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni si se empleó DPO, PPO u otro algoritmo concreto. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto en inglés e italiano.
- Razonamiento multi-paso y modo de pensamiento (el autor incluye la etiqueta "reasoning"; no se detalla si usa etiquetas think internas).
- Generación de código y asistencia de programación ("coding").
- Uso agéntico y orquestación de tareas ("agent"), con capacidad esperada de tool calling aunque no se documenta explícitamente el esquema de funciones soportado.
- Capacidades derivadas del entrenamiento con refuerzo y optimización de preferencias, orientadas a alinear respuestas con instrucciones.
- No se declaran capacidades de visión, audio ni multimodalidad.
- Capacidad multilingüe limitada a inglés e italiano según los metadatos; no se listan otros idiomas.

## Casos de uso
- Atención al cliente en italiano: el modelo puede gestionar conversaciones multi-turno y responder con corrección idiomática gracias a su ajuste específico sobre italiano, aunque la ventana de contexto no está documentada y habría que validarla empíricamente antes de fijar el tamaño máximo de conversación.
- Generación de código con asistencia de razonamiento: el uso de RL y optimización de preferencias sobre una base orientada a código lo hace adecuado para autocompletado, explicación de fragmentos y generación de tests en pipelines de desarrollo.
- Agentes locales en entornos con recursos limitados: con menos de 1.000 millones de parámetros, puede desplegarse en GPUs de consumo y servir como planificador de tareas o selector de herramientas en un bucle agéntico más grande.
- Procesamiento de documentación técnica en italiano: extracción de información estructurada, resúmenes y transformación de texto en el idioma del país, aprovechando la cobertura declarada en italiano.
- Prototipado de asistentes de razonamiento en investigación: sirve como punto de partida para estudiar técnicas de RL aplicadas a modelos pequeños, comparando con el checkpoint base Qwen3.5-0.8B.
- Evaluación de técnicas de post-entrenamiento: al estar publicado con etiquetas explícitas de RL, optimización de preferencias y palingenesis, es útil como referencia para reproducir o criticar dichos métodos en un laboratorio.
- Sistema de preguntas y respuestas sobre código en inglés e italiano: puede integrarse en IDE o chats internos para responder dudas sobre APIs y librerías.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Ni la model card resumida en los metadatos ni los datos del Hub incluyen cifras de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia en precisión completa (FP32): aproximadamente 3,5 GB solo para pesos (873 millones de parámetros), más activaciones y caché KV.
- VRAM estimada en FP16/BF16: aproximadamente 1,8 GB para pesos; viable en cualquier GPU de consumo con al menos 4 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 0,6-0,8 GB para pesos; cabe en GPUs de portátil y en sistemas con poca memoria.
- GPU recomendadas para uso cómodo: NVIDIA RTX 3060, RTX 4060, RTX 4090, y GPUs de datacenter como A100 o H100 para servicio concurrente con batching.
- Cabe en GPU de consumo: sí, con practicamente cualquier GPU con 4-8 GB de VRAM en FP16; también en CPU con cuantización.
- Opciones de despliegue: llama.cpp, Ollama y plataformas compatibles con safetensors y arquitectura Qwen 3.5; para vLLM o TGI habría que confirmar el soporte de la arquitectura qwen3_5 en la versión instalada.
- Latencia y throughput estimados: no disponible (no se publican mediciones).
- Nota: el repositorio ocupa 21,5 GB, muy superior a los ~1,8 GB de pesos en FP16, lo que sugiere la presencia de checkpoints intermedios o artefactos de entrenamiento adicionales; conviene revisar qué archivos se descargan antes de usarlo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| pgs-lab/Modulo-0.8B | 873 M | no disponible | en, it | Apache 2.0 | benchmarks no disponibles | gated en HF |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | no disponible en esta ficha | no disponible en esta ficha | benchmarks no disponibles | no disponible en esta ficha |
| No disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información de otros modelos aptos para una comparación fiable con datos verificables. La única referencia sólida es el checkpoint base Qwen/Qwen3.5-0.8B, del que hereda arquitectura y tamaño.

## Limitaciones y advertencias
- Tamaño reducido (873 millones de parámetros): cabe esperar un rendimiento inferior al de modelos de 7B o más en tareas complejas de razonamiento y matemáticas, aunque no haya benchmarks que lo cuantifiquen.
- Riesgo de alucinación inherente a modelos de esta escala y al ajuste con preferencias, que puede amplificar respuestas seguras pero incorrectas.
- Ventana de contexto no documentada: no se puede garantizar soporte para conversaciones largas ni el uso de contexto extendido típico de la familia Qwen 3.5.
- Cobertura lingüística restringida a inglés e italiano: no hay soporte declarado de castellano, por lo que su uso en español no está garantizado y requeriría evaluación previa.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que el modelo base Qwen3.5-0.8B tenga condiciones compatibles y consultar los términos del acceso gated en Hugging Face, que pueden añadir restricciones de uso.
- Repositorio de 21,5 GB frente a ~1,8 GB de pesos en FP16: el tamaño sugiere la inclusión de artefactos adicionales o checkpoints de entrenamiento; descargarlo completo puede ser costoso en disco y ancho de banda.
- Adopción mínima (2 descargas, 1 like): no hay comunidad ni issues públicos que permitan contrastar calidad, estabilidad o fiabilidad en producción.
- Metodología "palingenesis" sin documentación técnica: el término aparece como etiqueta pero no se explica, lo que impide auditar cómo afecta al comportamiento del modelo.
- Estado experimental probable: al ser un modelo recién publicado, debe tratarse con cautela antes de integrarlo en sistemas productivos.

## Enlaces
- Hugging Face: https://huggingface.co/pgs-lab/Modulo-0.8B
- Modelo base: Qwen/Qwen3.5-0.8B (referencia en Hugging Face, según metadatos; enlace directo no disponible en la información proporcionada)
