# sitao/X-Tree-ScienceWorld-RLVR-7B

## Resumen

X-Tree-ScienceWorld-RLVR-7B es un modelo de lenguaje de 7.615.616.512 parámetros, ajustado a partir de Qwen/Qwen2.5-7B-Instruct, desarrollado por el autor sitao (Sitao Cheng y colaboradores) y asociado al artículo *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization* (ICLR 2027). El modelo está especializado en actuar como agente en el entorno ScienceWorld, un benchmark de razonamiento científico y resolución de tareas interactivas.

La propuesta técnica central es X-Tree, un método que extrae de forma automática (sin llamadas a un LLM) las rutinas que se repiten en las trayectorias de un agente y las organiza en un árbol de habilidades reutilizables. Ese árbol se emplea para guiar el entrenamiento mediante refuerzo (RLVR con GRPO), otorgando una bonificación de recompensa cuando el episodio ejecuta habilidades minadas mientras la puntuación de la tarea aumenta.

Su relevancia radica en que demuestra que el descubrimiento de habilidades reutilizables sin supervisión puede mejorar la generalización de agentes en tareas de razonamiento científico, con un coste de entrenamiento reducido (100 pasos de GRPO, 8 rollouts por tarea) sobre un modelo base de 7B. El contexto y la arquitectura heredan las características de Qwen2.5-7B-Instruct; los detalles específicos de longitud de contexto no se indican en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, decoder-only), heredada de Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 15,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.615.616.512 parámetros con arquitectura Qwen2. El ajuste se realiza en dos fases: primero un calentamiento SFT sobre 200 trayectorias, y después un entrenamiento de refuerzo con verificación (RLVR) usando GRPO durante 100 pasos, con 8 rollouts por tarea, sobre el arnés ScienceWorld de RLVMR con los tipos de tarea vistos (configuración fold G0/G1).

La innovación principal es la recompensa basada en X-Tree: la recompensa de un episodio combina el resultado final de la tarea con una bonificación por cada habilidad del árbol X-Tree que el episodio ejecuta mientras la puntuación de la tarea sube. El peso de la bonificación decrece a medida que aumentan los aciertos; a esta escala, el peso refleja el resultado del propio rollout. El árbol de habilidades se mina de las trayectorias recurrentes sin invocar a un LLM. El checkpoint publicado es una de las tres semillas de entrenamiento del artículo (la más cercana a la media reportada).

## Capacidades

- Generación de texto en inglés orientada a diálogo conversacional.
- Actuación como agente interactivo en el entorno ScienceWorld: ejecución de secuencias de acciones para completar tareas científicas (experimentos, clasificación de materiales, mediciones, etc.).
- Razonamiento multi-paso y seguimiento de instrucciones en formato de prompt específico de RLVMR ScienceWorld.
- Ejecución de habilidades reutilizables aprendidas mediante el árbol X-Tree.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes de razonamiento científico: el modelo sirve como punto de partida para reproducir y extender los resultados del artículo X-Tree en ScienceWorld, evaluando la generalización a variaciones nuevas de tareas (fold G1).
- Entrenamiento y evaluación de políticas RLVR: útil como referencia para comparar métodos de recompensa basados en habilidades reutilizables frente a recompensas de resultado puro en entornos de simulación.
- Generación de trayectorias de agente para minería de habilidades: el modelo puede generar rollouts que alimenten pipelines de extracción de rutinas (X-Tree) sin coste de LLM adicional.
- Desarrollo de entornos de simulación educativa: integración en plataformas de aprendizaje de ciencias donde el agente guía al usuario por experimentos paso a paso.
- Benchmarking de agentes de 7B: comparación de la eficiencia de ajuste con GRPO sobre modelos base Qwen2.5-7B-Instruct en tareas de razonamiento interactivo.
- Base para fine-tuning posterior en dominios científicos: al estar bajo Apache 2.0, puede adaptarse a otros entornos de agentes con requisitos similares de razonamiento multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card indica que la evaluación se realiza con decodificación greedy, un máximo de 30 acciones y éxito si la puntuación de la tarea es 100, sobre los folds G0 (tipos de tarea vistos) y G1 (tipos vistos con variaciones nuevas), pero no incluye las cifras obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 15,2 GB de pesos, por lo que se recomienda al menos 16-24 GB de VRAM; en cuantización de 8 bits, en torno a 8 GB; en 4 bits, en torno a 4-5 GB (estimaciones basadas en el tamaño de pesos, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para fp16; RTX 3090/4080 o inferiores con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 en fp16 (24 GB) y en GPUs de 8-12 GB con cuantización de 4-8 bits.
- Opciones de despliegue: transformers (librería indicada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp u Ollama no están confirmados en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-ScienceWorld-RLVR-7B | 7,6B | No disponible | Agente ScienceWorld (RLVR + X-Tree) | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | No disponible en la información | Instrucción general | Apache 2.0 | Hugging Face |
| Agentes ScienceWorld de RLVMR | No disponible | No disponible | Agente ScienceWorld | No disponible | No disponible |

El modelo base Qwen2.5-7B-Instruct es la alternativa natural para comparar el efecto del ajuste RLVR con X-Tree; ambos comparten arquitectura y licencia. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al derivar de Qwen2.5-7B-Instruct, hereda los sesgos del modelo base.
- Riesgo de alucinación: presente como en cualquier LLM; en entornos de agente, puede generar acciones inválidas o no alcanzar la puntuación de éxito.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada en la ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución del modelo base y del artículo.
- Caveats para producción: el modelo está especializado en ScienceWorld y su formato de prompt (RLVMR); fuera de ese entorno su rendimiento general no está evaluado. El checkpoint corresponde a una única semilla de entrenamiento y no se han publicado cifras de benchmarks. El número de descargas y likes es 0, lo que indica un modelo recién publicado y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/sitao/X-Tree-ScienceWorld-RLVR-7B
- Paper (arXiv): https://arxiv.org/abs/2609.32993
- Página del paper en Hugging Face: https://huggingface.co/papers/2609.32993
- Código: https://github.com/sitaocheng/X-Tree
- Project page: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
