# NexaNLP/llama3.2-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed2026

## Resumen

Este repositorio contiene un ajuste fino completo (full fine-tuning) del modelo Llama 3.2 3B Instruct de Meta, publicado por el usuario NexaNLP. El modelo se ha entrenado sobre el conjunto de datos `fahmidiqbal/crossre_without_instructions_news-politics`, una variante del corpus CrossRE orientada a la detección de relaciones en textos de noticias y política, en la que las entradas no incluyen prefijos ni instrucciones explícitas. La variante presentada corresponde a un entrenamiento autorregresivo con semilla 2026.

Se trata de un modelo de 3.212.749.824 parámetros totales, derivado directamente de Llama 3.2 3B Instruct, por lo que hereda su arquitectura transformer de tipo decoder-only y su tokenizador. El interés práctico de este tipo de ajustes radica en que demuestra cómo un modelo generalista de 3B parámetros puede especializarse en una tarea concreta de extracción de relaciones cuando se le aporta un corpus de dominio reducido y muy específico, manteniéndose dentro de un rango de tamaño que puede ejecutarse en hardware de consumo.

El repositorio es de reciente creación y no presenta descargas ni interacciones registradas. Su valor principal es experimental y de reproducibilidad para la tarea de detección de relaciones (RE) en el ámbito de noticias y política.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Llama 3.2 3B Instruct; no confirmada en el repositorio) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (el autor indica "follow its applicable license", es decir, la del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer denso de tipo decoder-only con 3.212.749.824 parámetros. El ajuste realizado es un full fine-tuning, es decir, se actualizan todos los pesos del modelo base, tal como indica la descripción del repositorio.

El entrenamiento se realizó sobre `fahmidiqbal/crossre_without_instructions_news-politics`, una variante del benchmark CrossRE centrada en los dominios de noticias y política y en el que las entradas se presentan sin instrucciones ni prefijos auxiliares. La variante corresponde a un régimen autorregresivo y a la semilla 2026. El autor indica que las diez condiciones de evaluación se guardan en el directorio `evaluation/` del repositorio. No se dispone de información sobre número de tokens de entrenamiento, composición exacta del dataset, uso de RLHF o DPO, ni hiperparámetros del ajuste.

Como innovación técnica, cabe señalar únicamente la configuración experimental del entrenamiento (eliminación de instrucciones y de prefijos tipo "Sentence:"), destinada a evaluar la capacidad del modelo para resolver la tarea de relación sin guiones adicionales. No se describen innovaciones arquitectónicas propias.

## Capacidades

- Generación de texto autoregresiva en inglés (heredada del modelo base; el repositorio no declara idiomas adicionales).
- Detección y extracción de relaciones en textos de noticias y política, tarea objetivo del dataset CrossRE.
- Especialización en entradas sin instrucciones explícitas ni prefijos de tipo "Sentence:".
- Capacidades generales heredadas de Llama 3.2 3B Instruct: razonamiento básico, generación de código, matemáticas elementales y seguimiento de instrucciones.
- No consta soporte específico de tool calling, agentes o modo de razonamiento extendido en el repositorio.
- Las capacidades de visión de Llama 3.2 no están confirmadas en este ajuste.

## Casos de uso

- Extracción de relaciones en noticias: el modelo puede procesar titulares o párrafos de noticias y devolver la relación entre entidades identificadas, aprovechando el ajuste específico sobre el corpus CrossRE de noticias y política.
- Análisis de contenido político automatizado: permite clasificar relaciones entre actores políticos en discursos, declaraciones y artículos de prensa sin necesidad de instrucciones adicionales en la entrada.
- Construcción de grafos de conocimiento: los resultados del modelo pueden alimentar pipelines de extracción de entidades y relaciones para construir grafos temáticos de actualidad.
- Investigación en procesamiento de lenguaje natural: sirve como punto de partida para reproducir experimentos sobre variantes del benchmark CrossRE y comparar el efecto de eliminar instrucciones en el entrenamiento.
- Prototipado en entornos con recursos limitados: al ser un modelo de 3B parámetros, puede ejecutarse en una GPU de consumo para validar ideas de extracción de relaciones antes de escalar a modelos mayores.
- Evaluación de robustez ante formatos de entrada: al haberse entrenado sin prefijos ni instrucciones, resulta útil para estudiar cómo afecta la ausencia de guiones al rendimiento en tareas de relación.
- Ajuste adicional para dominios concretos: puede servir como base para nuevos fine-tunings sobre corpus periodísticos o políticos más específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona que las diez condiciones de evaluación están guardadas en el directorio `evaluation/` del repositorio, pero no se han incluido las métricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en precisión nativa (fp16/bf16) para 3.212.749.824 parámetros; en torno a 2-3 GB con cuantización de 4 bits.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para uso en estación de trabajo.
- Compatibilidad con GPU de consumo: sí, cabe en tarjetas con 8 GB o más en fp16 y en tarjetas con 6 GB o más en cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con pesos safetensors. Dado que no se publican conversiones GGUF, sería necesario generarlas localmente para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.
- Tamaño del repositorio: 6,4 GB, coherente con pesos en fp16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexaNLP/llama3.2-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed2026 | 3.212.749.824 | no disponible | no disponible | no disponible (remite a la del modelo base) | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 131.072 tokens (según la ficha oficial del modelo base) | no disponible en esta ficha | Llama 3.2 Community License | Hugging Face |
| fahmidiqbal/crossre (u otros ajustes del mismo autor) | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa posible es con el modelo base, del que este ajuste hereda arquitectura y tamaño, diferenciándose únicamente por el fine-tuning sobre el corpus CrossRE de noticias y política.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos de 3B parámetros, especialmente en tareas de extracción de relaciones cuando las entidades no aparecen de forma explícita.
- Sesgos conocidos del modelo base Llama 3.2, que se trasladan al ajuste.
- Especialización muy estrecha: el modelo está orientado a una tarea y unos dominios concretos (noticias y política) y su comportamiento fuera de ese ámbito no está documentado.
- La ausencia de instrucciones en el entrenamiento implica que el modelo no debe usarse como asistente conversacional general.
- La licencia no está declarada explícitamente en el repositorio; el autor remite a la del modelo base, por lo que conviene verificar las condiciones de la Llama 3.2 Community License antes de cualquier uso comercial.
- No se publican métricas de evaluación en la información disponible, lo que impide validar el rendimiento real del ajuste.
- El repositorio no registra descargas ni interacciones, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/NexaNLP/llama3.2-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed2026
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
