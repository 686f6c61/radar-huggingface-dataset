# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.1000.2283

## Resumen

scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.1000.2283 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus y publicado en Hugging Face. El modelo está especializado en la resolución de tareas del entorno ScienceWorld, un benchmark de razonamiento científico interactivo basado en texto donde un agente debe ejecutar acciones en un laboratorio simulado para completar experimentos. La nomenclatura del repositorio codifica la receta de entrenamiento: benchmark `scienceworld`, modelo base Llama-3.2-3B, variante `SR` (self-reflection con experiencia temprana), batch efectivo de 32 filas por paso y un checkpoint intermedio en el paso 1.000 de una programación de 2.283 pasos.

El modelo parte de la arquitectura transformer decoder-only de Llama 3.2 con 3.606.752.256 parámetros totales (3,6 mil millones), contexto nativo de 128.000 tokens en la familia Llama 3.2 (aunque el entrenamiento se realizó con longitud máxima de 4.096 tokens) y licencia Llama 3.2. El ajuste incorpora una innovación metodológica: además de filas de experto, entrena sobre "reflexiones" liberadas por el propio modelo, sustituyendo respuestas anteriores por su reflexión publicada cuando existe, lo que constituye una forma de aprendizaje por auto-reflexión (self-reflection) sobre experiencia previa.

Su relevancia es acotada y muy específica: se trata de un artefacto de investigación sobre entrenamiento de agentes con auto-reflexión en entornos científicos, no de un modelo de propósito general. El checkpoint publicado es un snapshot intermedio (paso 1.000 de 2.283, equivalente a 0,44 épocas sobre 73.044 filas), por lo que representa un estado parcial de la programación de entrenamiento y no el modelo final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en la familia Llama 3.2; entrenado con longitud máxima de 4.096 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible en la informacion proporcionada (heredados del modelo base Llama 3.2, sin lista explicita) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Llama-3.2-3B-Instruct, un transformer decoder-only denso con 3,6 mil millones de parámetros. El entrenamiento se realizó con LlamaFactory en modalidad SFT (supervised fine-tuning), con learning rate 1e-5, programación coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo fue de 32 filas por paso, donde un paso equivale a una actualización del optimizador.

La innovación metodológica reside en la composición del dataset de la etapa 1 (`ILSR`): se combinan 38.119 filas de experto con 34.925 reflexiones liberadas como objetivos, barajadas conjuntamente, sustituyendo las respuestas anteriores por su reflexión publicada cuando existe. El historial se presenta como `swB_expert_refl`. En total, 73.044 filas, de las cuales el checkpoint publicado cubre el paso 1.000 de 2.283 (0,44 épocas). El nombre `SR` indica self-reflection (Early Experience), una técnica de entrenamiento de agentes donde el modelo aprende de sus propias reflexiones sobre experiencias previas en el entorno. Los pesos publicados corresponden únicamente al modelo; el estado del optimizador no se incluye.

## Capacidades

- Generación de texto y razonamiento en el dominio de tareas científicas interactivas del entorno ScienceWorld.
- Ejecución de acciones de agente en entornos textuales de laboratorio (manipulación de objetos, realización de mediciones, experimentos).
- Razonamiento multi-paso orientado a la consecución de objetivos dentro de un episodio de agente.
- Auto-reflexión entrenada: el modelo ha sido ajustado sobre reflexiones propias liberadas, lo que favorece la reconsideración de acciones previas.
- Capacidades heredadas del modelo base Llama-3.2-3B-Instruct: generación de texto general, código y matemáticas básicas, aunque el ajuste fino puede haber desplazado su distribución hacia el dominio ScienceWorld.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para este ajuste concreto (el modelo base lo soporta parcialmente).
- Capacidades multilingües: no documentadas en la informacion proporcionada.
- Modo thinking explícito, visión o audio: no disponible en este ajuste.

## Casos de uso

- Investigación en agentes basados en lenguaje: el modelo sirve como sujeto experimental para estudiar cómo el entrenamiento con auto-reflexión afecta la tasa de éxito en tareas de agente, comparando el checkpoint del paso 1.000 con el modelo base y con el checkpoint final.
- Reproducción de experimentos de ScienceWorld: permite replicar la evaluación del autor (200 partidas de test de AgentGym y 139 no vistas, 30 rondas, temperatura 0,4) y verificar la tasa de éxito reportada de 52,5.
- Evaluación de metodologías de self-reflection: útil para investigadores que quieran analizar la composición del dataset ILSR (filas de experto más reflexiones liberadas) y su efecto sobre el comportamiento del agente.
- Generación de trayectorias de agente para aumento de datos: el modelo puede producir secuencias de acciones en el entorno simulado que sirvan como datos de entrenamiento para modelos posteriores.
- Estudio de checkpoints intermedios: al ser un snapshot en el paso 1.000 de 2.283, permite analizar la evolución del rendimiento a mitad de la programación y la dinámica de convergencia del ajuste fino.
- Prototipado de agentes científicos en entornos textuales: con 3,6 mil millones de parámetros y pesos en safetensors, puede desplegarse en una GPU de consumo para iterar rápidamente sobre políticas de agente antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ScienceWorld (AgentGym, 200 partidas de test y 139 no vistas) | 52,5 de éxito | 30 rondas, temperatura 0,4, pesos en la actualización 1.000 de 2.283 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general para este ajuste concreto.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- Cuantización a 8 bits: alrededor de 3,6 GB de pesos, desplegable en GPUs de 8 GB.
- Cuantización a 4 bits: alrededor de 1,8-2 GB de pesos, viable en GPUs de consumo de 4-6 GB para contextos cortos.
- GPUs recomendadas: A100, H100 o L40S para entrenamiento e inferencia de alta concurrencia; RTX 4090, RTX 3090, RTX 4080 o RTX 4070 para inferencia en una sola GPU.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB o superiores con cuantización; en bf16 requiere al menos 10-12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al ser un modelo Llama 3.2 estándar, es compatible con el ecosistema habitual.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR (este modelo) | 3,6 B | 128k (entrenado a 4k) | 52,5 de éxito | llama3.2 | Hugging Face, 34 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | 128k | No disponible en la informacion proporcionada | llama3.2 | Hugging Face, ampliamente disponible |
| Otros ajustes ScienceWorld de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados comparables de otros modelos en ScienceWorld bajo las mismas condiciones de evaluación (30 rondas, temperatura 0,4).

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.000 de 2.283 (0,44 épocas), por lo que el modelo no ha completado su programación de entrenamiento y su rendimiento puede ser inferior al del checkpoint final.
- Especialización estrecha: el ajuste está orientado al entorno ScienceWorld; su rendimiento en tareas generales de conversación, código o matemáticas puede haberse degradado respecto al modelo base.
- Sin estado del optimizador: el repositorio solo contiene los pesos, lo que impide reanudar el entrenamiento desde este punto sin reinicializar el optimizador.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar acciones o afirmaciones plausibles pero incorrectas dentro del entorno simulado; la tasa de éxito de 52,5 implica que falla en casi la mitad de las partidas.
- Sesgos: no documentados en la informacion proporcionada; hereda los sesgos del corpus de entrenamiento del modelo base Llama 3.2.
- Idioma: no se documenta la cobertura multilingüe de este ajuste concreto; el entrenamiento se realizó presumiblemente en inglés (entorno ScienceWorld).
- Licencia Llama 3.2: el uso comercial está sujeto a los términos de la licencia de Meta, que incluyen restricciones y obligaciones de atribución; conviene revisarla antes de cualquier despliegue en producción.
- Trazabilidad limitada: el repositorio tiene 0 likes y 34 descargas, sin pipeline declarado ni documentación adicional más allá de la model card; la reproducibilidad depende de la información publicada por el autor.
- Longitud de contexto efectiva: aunque la familia soporta 128k tokens, el entrenamiento se realizó con 4.096 tokens, por lo que el rendimiento más allá de esa longitud no está validado para este ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.1000.2283
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
