# sitao/X-Tree-ScienceWorld-OPSD-7B

## Resumen

X-Tree-ScienceWorld-OPSD-7B es un modelo de lenguaje de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) especializado en agentes para entornos interactivos, desarrollado por el autor sitao (Sitao Cheng y colaboradores) como parte del artículo *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization*, aceptado en ICLR 2027. Se construye mediante ajuste fino supervisado (SFT) y destilación en política (OPSD) con refuerzo GRPO sobre el modelo base Qwen/Qwen2.5-7B-Instruct, y está diseñado específicamente para resolver tareas del entorno ScienceWorld mediante razonamiento multi-paso y ejecución de acciones.

El modelo incorpora una innovación clave del trabajo: un banco de habilidades reutilizables representado como árbol (X-Tree), extraído de trayectorias de agente sin llamadas a LLM, que actúa como profesor durante el entrenamiento para guiar al estudiante sin que este vea la tarjeta de habilidades en inferencia. El resultado es un agente que generaliza a nuevas variaciones de tareas vistas con solo 100 pasos de GRPO y 8 rollouts por tarea, lo que lo hace relevante para investigación en eficiencia de entrenamiento de agentes y en generalización a partir de experiencia reutilizable.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors, y está orientado exclusivamente a inglés. Su contexto, cuantizaciones y benchmarks no están detallados en la información disponible, por lo que esta ficha refleja únicamente los datos verificables de la model card y los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, según tag `qwen2` y modelo base Qwen/Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de aproximadamente 7,6 mil millones de parámetros. El entrenamiento se realiza en tres fases: primero un calentamiento SFT sobre 200 trayectorias; después destilación en política (OPSD) guiada por el banco de habilidades X-Tree; y finalmente GRPO sobre la recompensa de resultado combinado con un término de destilación de 0,01 × media de g_t (log π_teacher − log π_student), donde g_t = sigmoid(5 (δ_t − 0,1)) y δ_t es el mismo log-ratio mantenido fijo. El profesor es la política SFT congelada que lee la tarjeta de habilidades X-Tree de la tarea en su prompt, mientras que el estudiante solo ve la tarea, de modo que la habilidad se internaliza sin necesidad de recuperación explícita en inferencia.

El entrenamiento se ejecuta durante 100 pasos de GRPO con 8 rollouts por tarea sobre el harness de ScienceWorld de RLVMR, en el ajuste de tipos de tarea vistos (fold G0/G1). El checkpoint publicado es una de las tres semillas de entrenamiento que componen la media del artículo, concretamente la más cercana a esa media. La innovación técnica destacable es la extracción de rutinas recurrentes en trayectorias de agente para formar un árbol de habilidades reutilizables sin llamadas a LLM, que se usa como señal de destilación en política.

## Capacidades

- Generación de texto en inglés con formato conversacional (pipeline `text-generation`, tag `conversational`).
- Ejecución de agentes en entornos interactivos: el modelo está entrenado para el harness de ScienceWorld de RLVMR, con hasta 30 acciones por episodio en evaluación.
- Razonamiento multi-paso orientado a objetivos: la recompensa de resultado (éxito = puntuación de tarea 100) incentiva cadenas de acciones correctas.
- Aprendizaje por refuerzo con GRPO y destilación en política (OPSD) como parte del proceso de entrenamiento, no como capacidad de inferencia.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de agentes en ScienceWorld: el modelo se usa directamente con el prompt de RLVMR y el script `sciworld/eval/run_eval.sh` para medir éxito en los folds G0 (tipos de tarea vistos) y G1 (tipos vistos con nuevas variaciones), con decodificación greedy y hasta 30 acciones.
- Investigación en destilación en política para agentes: sirve como referencia reproducible del método OPSD con banco de habilidades X-Tree, ejecutable con `sciworld/scripts/run_opsd.sh` (`SCALE=7b FOLD=g01`).
- Línea base para generalización a nuevas variaciones de tareas: al entrenarse solo con tipos vistos y evaluarse en G1, permite medir cuánto generaliza un agente de 7B cuando internaliza habilidades reutilizables en lugar de recuperarlas.
- Experimentos de eficiencia de entrenamiento de agentes: con 100 pasos de GRPO y 8 rollouts por tarea, el modelo es adecuado para comparar recetas de RL de bajo coste frente a enfoques con más pasos o más rollouts.
- Estudio de extracción de habilidades sin LLM: el modelo y el dataset `sitao/X-Tree` permiten reproducir el pipeline de minería de rutinas recurrentes en trayectorias y analizar su impacto en la política estudiante.
- Integración en pipelines de investigación con transformers: al publicarse en safetensors y con `library_name: transformers`, se carga con la API estándar de transformers y se integra en harnesses de evaluación propios basados en RLVMR.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card describe el protocolo de evaluación (decodificación greedy, máximo 30 acciones, éxito = puntuación de tarea 100, folds G0 y G1) y remite al artículo para los resultados, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general para un modelo de 7,6 mil millones de parámetros en safetensors, el repositorio ocupa 15,2 GB, lo que sugiere pesos en precisión de 16 bits (aproximadamente 2 bytes por parámetro).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: la model card indica `library_name: transformers` y los tags incluyen `text-generation-inference` y `endpoints_compatible`, por lo que el despliegue previsto es mediante transformers y TGI. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-ScienceWorld-OPSD-7B | 7.615.616.512 | no disponible | apache-2.0 | Agente ScienceWorld con OPSD y banco de habilidades X-Tree | Hugging Face (sitao) |
| Qwen/Qwen2.5-7B-Instruct | no disponible en la información proporcionada | no disponible | no disponible en la información proporcionada | Modelo base instructivo generalista | Hugging Face (Qwen) |
| Otros agentes ScienceWorld de 7B | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable directo identificable en la información proporcionada es el modelo base Qwen/Qwen2.5-7B-Instruct, del que este checkpoint es un ajuste fino especializado para ScienceWorld. No se dispone de datos de rendimiento ni de otros agentes comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al derivar de Qwen2.5-7B-Instruct, hereda los sesgos del modelo base, no evaluados en la model card.
- Riesgo de alucinación: no se reporta una evaluación específica; en un agente de entorno interactivo, las acciones inválidas o fuera de vocabulario del entorno pueden provocar fallos de episodio.
- Limitaciones de contexto e idioma: el modelo solo declara inglés y no se especifica la longitud de contexto; el prompt de evaluación está fijado al formato de RLVMR para ScienceWorld, por lo que su uso fuera de ese formato no está validado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales en la model card.
- Caveats para producción: el checkpoint es una de tres semillas de entrenamiento y está especializado en ScienceWorld con tipos de tarea vistos (fold G0/G1); no hay evidencia en la información disponible de generalización a entornos distintos ni de robustez fuera del harness RLVMR. El número de descargas y likes es 0 en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El repositorio ocupa 15,2 GB, lo que condiciona el almacenamiento y la carga en memoria durante la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/sitao/X-Tree-ScienceWorld-OPSD-7B
- Artículo (arXiv): https://arxiv.org/abs/2609.32993
- Página del artículo en Hugging Face: https://huggingface.co/papers/2609.32993
- Código: https://github.com/sitaocheng/X-Tree
- Página del proyecto: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
