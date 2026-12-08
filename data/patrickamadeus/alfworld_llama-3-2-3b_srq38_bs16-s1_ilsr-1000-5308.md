# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.1000.5308

## Resumen

alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.1000.5308 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre codifica el contexto de entrenamiento: un experimento sobre ALFWorld (entorno de tareas agénticas de texto), con identificador de ejecución srralfq38_s1, brazo SRreal, batch size 16 y paso 1.000 dentro de un calendario de 5.308 pasos. No se trata de un modelo nuevo entrenado desde cero, sino de pesos intermedios de un proceso de investigación sobre razonamiento y planificación en agentes.

El modelo hereda la arquitectura y las capacidades del Llama 3.2 3B Instruct de Meta: un transformer decoder-only denso de 3.606.752.256 parámetros, con una ventana de contexto de 128.000 tokens en su versión original. El ajuste se orienta presumiblemente a mejorar el comportamiento en tareas de manipulación de entornos tipo ALFWorld, donde el modelo debe interpretar observaciones textuales, planificar acciones y ejecutar comandos multi-paso.

La relevancia de esta ficha es limitada para producción: se trata de un checkpoint de investigación con 0 descargas y 0 likes, sin model card descriptiva más allá de metadatos de entrenamiento, y sin benchmarks publicados. Es útil para quien quiera reproducir o inspeccionar el experimento, no como modelo listo para despliegue. El repositorio ocupa 7,2 GB e incluye únicamente pesos en safetensors, además de una carpeta `resume/` con configuración de entrenamiento, hashes del dataset y commit de git.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponibles (heredados del modelo base, sin documentar en esta ficha) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del Llama 3.2 3B Instruct, un transformer decoder-only denso con atención multi-cabeza estándar, normalización RMSNorm y activación SwiGLU, tal como corresponde a la familia Llama 3.2. No hay innovaciones arquitectónicas propias de este checkpoint: la arquitectura es la del modelo base de Meta. El tamaño del repositorio (7,2 GB) es coherente con pesos en precisión bf16/fp16 para 3.606 millones de parámetros.

El entrenamiento se realizó sobre el entorno ALFWorld, un benchmark de tareas de texto donde un agente debe navegar por habitaciones, recoger objetos y completar instrucciones de alto nivel mediante comandos. El nombre del checkpoint indica un schedule de 5.308 pasos, batch size 16 y la publicación de los pesos en el paso 1.000, es decir, un checkpoint intermedio y no el final del entrenamiento. La carpeta `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git del repositorio github.com/patrickamadeus/imagined-experience, lo que permite reproducir el experimento. No se documentan en la información disponible detalles sobre el dataset exacto, el número de tokens de entrenamiento, ni si hubo RLHF o DPO; el nombre "ILSR" y "SRreal" sugiere alguna variante de aprendizaje por refuerzo o imitación, pero no se confirma en la model card.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del Llama 3.2 3B Instruct.
- Ejecución de tareas agénticas en entornos textuales tipo ALFWorld: interpretación de observaciones, planificación de acciones y emisión de comandos.
- Soporte de tool calling y function calling, presumiblemente heredado del modelo base, aunque no se documenta explícitamente en esta ficha.
- Capacidades multilingües heredadas del modelo base, sin documentar en este checkpoint.
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Investigación en agentes textuales: el checkpoint permite reproducir y analizar el comportamiento en ALFWorld en el paso 1.000, comparándolo con checkpoints posteriores del mismo schedule para estudiar la curva de aprendizaje.
- Evaluación de estrategias de entrenamiento: al conservar la carpeta `resume/` con configuración, hashes y commit, se puede auditar la receta y replicar el experimento en un entorno controlado.
- Estudio de razonamiento multi-paso: útil para analizar cómo un modelo de 3B planifica secuencias de acciones en entornos con estado, sin necesidad de infraestructura grande.
- Baseline para comparativas de fine-tuning: sirve como referencia intermedia frente al Llama 3.2 3B Instruct original en tareas de manipulación de entornos.
- Docencia y experimentación académica: su tamaño (3,6B parámetros, 7,2 GB en safetensors) permite cargarlo en una GPU de gama alta de consumo para prácticas de ajuste fino.
- Depuración de pipelines de entrenamiento: al ser un checkpoint intermedio, ayuda a detectar divergencias o colapsos tempranos en el schedule antes de llegar al paso final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB para pesos; en 4 bits, alrededor de 2,5 GB, aunque no se publican variantes GGUF oficiales.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para bf16 sin problemas; A100 o H100 para despliegue con contextos largos o batch alto.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 12 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama, siempre que se conviertan los pesos safetensors a los formatos correspondientes; no se publican GGUF en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.1000.5308 | 3,6B | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | Apache 2.0 | Hugging Face, muy extendido |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face, muy extendido |

La comparativa es estructural: no hay benchmarks publicados de este checkpoint que permitan comparar rendimiento real frente a las alternativas. La principal diferencia es que este modelo es un fine-tuning de investigación sobre ALFWorld, no un modelo generalista listo para producción.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 1.000 de 5.308): no representa el resultado final del entrenamiento y puede tener un rendimiento inferior al modelo base en tareas generales.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora sobre el Llama 3.2 3B Instruct en ALFWorld ni en otras tareas.
- Model card mínima: no se documentan datos de entrenamiento, composición del dataset, ni metodología de ajuste más allá de los metadatos del run.
- Riesgo de alucinación y de sobreajuste al entorno ALFWorld: el fine-tuning puede degradar capacidades generales del modelo base.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos de Meta antes de cualquier despliegue.
- Idiomas no documentados: aunque el modelo base es multilingüe, no se confirma el comportamiento en castellano tras el fine-tuning.
- Sin variantes cuantizadas oficiales: para usar en llama.cpp u Ollama hay que convertir los pesos manualmente.
- 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.1000.5308
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal, según la model card)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- ALFWorld (benchmark): no se proporciona enlace en la información disponible.
