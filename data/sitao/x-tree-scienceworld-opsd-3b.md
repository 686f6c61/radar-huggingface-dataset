# sitao/X-Tree-ScienceWorld-OPSD-3B

## Resumen

X-Tree-ScienceWorld-OPSD-3B es un modelo de lenguaje de 3.085.938.688 parámetros (aproximadamente 3,09 mil millones) especializado en actuación como agente en el entorno ScienceWorld. Lo publica el usuario sitao (Cheng, Sitao y colaboradores) como parte del artículo de ICLR 2027 titulado "X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization". Se construye mediante ajuste fino sobre Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de la familia Qwen2 con ventana de contexto de 32.768 tokens en su versión base.

El modelo resuelve un problema concreto: la generalización eficiente de agentes entrenados con refuerzo en tareas científicas simuladas. Para ello, X-Tree extrae sin llamadas a un LLM las rutinas que se repiten en las trayectorias del agente, las organiza en un árbol de habilidades reutilizables y usa ese árbol para guiar el entrenamiento mediante destilación propia on-policy (OPSD) combinada con GRPO. El resultado es un checkpoint de 3B parámetros que ejecuta tareas de ScienceWorld sin necesidad de incluir la tarjeta de habilidades en el prompt, algo que sí requiere el profesor congelado durante el entrenamiento.

Es relevante ahora porque demuestra que la destilación de experiencia estructurada (un árbol de habilidades) puede transferirse a un estudiante pequeño que solo ve la tarea, reduciendo la dependencia de prompts largos y de modelos profesores en tiempo de inferencia. El repositorio ocupa 6,2 GB en formato safetensors y se distribuye bajo licencia qwen-research.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | qwen-research (licencia "other" con nombre qwen-research) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 6,2 GB |
| Dataset de entrenamiento | sitao/X-Tree |
| Fecha de creacion | 2026-12-18 |
| Fecha de actualizacion | 2026-12-18 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only denso de 3,09 mil millones de parámetros con atención de causalidad estándar y tokenizador de Qwen. Sobre esa base se aplica un ajuste fino en tres fases descritas en la model card. Primero, un calentamiento SFT sobre 200 trayectorias. Segundo, destilación propia on-policy (OPSD) guiada por el banco de habilidades de X-Tree. Tercero, GRPO sobre la recompensa de resultado con un término adicional de destilación: 0,01 × media sobre t de g_t (log π_teacher − log π_student), donde g_t = sigmoid(5 (δ_t − 0,1)) y δ_t es el mismo log-ratio mantenido fijo. El profesor es la política SFT congelada que lee la tarjeta de habilidades X-Tree de la tarea en su prompt; el estudiante solo ve la tarea.

El entrenamiento se realizó durante 100 pasos de GRPO con 8 rollouts por tarea sobre el arnés ScienceWorld de RLVMR, usando los tipos de tarea vistos (configuración de pliegues G0/G1). El checkpoint publicado es una de las tres semillas de entrenamiento que componen la media del artículo, concretamente la más cercana a esa media. La innovación técnica destacable es el propio método X-Tree: minar rutinas recurrentes en trayectorias de agente sin llamadas a LLM, tokenizarlas en un árbol de habilidades reutilizables y usarlas como señal de destilación para que un estudiante pequeño generalice sin necesitar el árbol en inferencia. La receta completa está en `sciworld/scripts/run_opsd.sh` del repositorio de código con `SCALE=3b FOLD=g01`.

## Capacidades

- Generación de texto en inglés orientada a la toma de decisiones secuencial en entornos simulados.
- Actuación como agente en ScienceWorld: interpreta observaciones del entorno y emite acciones válidas en el formato de prompt de RLVMR.
- Razonamiento multi-paso: el protocolo de evaluación permite hasta 30 acciones por episodio, lo que exige planificación y seguimiento de estado a lo largo de la trayectoria.
- Generalización a variaciones nuevas de tipos de tarea vistos (pliegue G1), según el diseño experimental del artículo.
- Ejecución sin tarjeta de habilidades en el prompt: el estudiante no necesita el árbol X-Tree en inferencia, a diferencia del profesor durante el entrenamiento.
- No se documentan capacidades de tool calling, function calling, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.
- Capacidad multilingüe limitada al inglés según el campo `language` del repositorio.

## Casos de uso

- Evaluación de agentes en ScienceWorld: el modelo se usa directamente con el arnés RLVMR y el prompt de ScienceWorld para medir tasa de éxito (puntuación de tarea 100) en los pliegues G0 y G1, tal como indica el comando de evaluación de la model card.
- Investigación en destilación de experiencia para agentes: sirve como estudiante de referencia para reproducir el método OPSD con banco de habilidades X-Tree y comparar con el profesor congelado que sí lee la tarjeta de habilidades.
- Línea base de agentes de 3B parámetros: al ser un checkpoint pequeño y denso, permite comparar recetas de RL (GRPO con y sin destilación) frente a modelos mayores en el mismo entorno.
- Experimentos de generalización a variaciones de tarea: el pliegue G1 (tipos vistos, variaciones nuevas) lo convierte en una herramienta para estudiar hasta qué punto las rutinas minadas por X-Tree transfieren a configuraciones no vistas durante el entrenamiento.
- Reproducción de semillas: al ser la semilla más cercana a la media del artículo, es el punto de partida natural para replicar los resultados publicados antes de lanzar las otras dos semillas.
- Integración en pipelines de evaluación con text-generation-inference: el repositorio está marcado como compatible con endpoints, lo que facilita servir el modelo tras un endpoint HTTP para barridos de evaluación automatizados.
- Estudio de prompts de agente: permite analizar cómo el formato de prompt de RLVMR (construido por `sciworld/eval/eval_sciworld.py`) afecta al rendimiento de un estudiante que no dispone de la tarjeta de habilidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el protocolo de evaluación (decodificación greedy, como máximo 30 acciones, éxito = puntuación de tarea 100, pliegues G0 y G1) y el comando para ejecutarlo, pero no incluye cifras numéricas de rendimiento en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño (3,09 mil millones de parámetros), en FP16/BF16 los pesos ocupan aproximadamente 6,2 GB, por lo que se necesitan del orden de 7-8 GB de VRAM contando caché KV y overhead; en cuantización de 8 bits bajaría a unos 3,5-4 GB y en 4 bits a unos 2-2,5 GB. Estas cifras son estimaciones por tamaño, no datos publicados del modelo.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 en BF16, y en GPUs de datacenter como A100, H100 o L40S con holgura.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM en BF16 y en GPUs de 4-6 GB con cuantización, aunque no hay confirmación publicada.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (marcado como endpoints_compatible) y, por el formato safetensors del repositorio, cualquier runtime que cargue safetensors de Qwen2; no se documentan recetas específicas para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-ScienceWorld-OPSD-3B | 3,09 mil millones | No disponible (base Qwen2.5-3B: 32.768 tokens) | Agente ScienceWorld con OPSD y GRPO | qwen-research | Hugging Face, safetensors |
| Qwen/Qwen2.5-3B-Instruct | 3,09 mil millones | 32.768 tokens | Instrucción generalista | qwen-research (según enlace de licencia del modelo base) | Hugging Face |
| Modelos de agente ScienceWorld de mayor tamaño | No disponible | No disponible | Agentes RL en ScienceWorld | No disponible | No disponible |

La comparación directa más pertinente es con el modelo base Qwen/Qwen2.5-3B-Instruct: mismo número de parámetros y misma arquitectura, pero el checkpoint X-Tree está ajustado específicamente para ScienceWorld mediante SFT, OPSD y GRPO, mientras que el base es un modelo de instrucción generalista. No se dispone de cifras de benchmark del checkpoint X-Tree para cuantificar la diferencia. No se identifican en la información proporcionada otros modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente para el entorno ScienceWorld en inglés; su comportamiento fuera de ese dominio no está documentado y previsiblemente será pobre.
- Idioma: solo inglés según el campo `language` del repositorio; no hay soporte multilingüe declarado.
- Licencia: qwen-research, con enlace a la licencia de Qwen2.5-3B-Instruct. Es una licencia de investigación, no una licencia permisiva estándar; el uso comercial requiere revisar los términos del enlace de licencia antes de desplegar.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad fuera de ScienceWorld; en tareas abiertas el riesgo de generar acciones o texto incorrectos no está cuantificado.
- Dependencia del formato de prompt: la evaluación usa el formato de prompt de RLVMR construido por `sciworld/eval/eval_sciworld.py`; desviarse de ese formato puede degradar el rendimiento de forma no documentada.
- Contexto: la longitud de contexto efectiva del checkpoint no está declarada en la información proporcionada; solo se conoce la del modelo base.
- Reproducibilidad: el checkpoint es una de tres semillas; los resultados individuales pueden diferir de la media publicada en el artículo.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-18), por lo que no hay evidencia comunitaria de uso en producción.
- Sin datos de cuantización ni de despliegue en runtimes alternativos: no hay recetas publicadas para vLLM, llama.cpp u Ollama, lo que limita las opciones de serving de baja latencia.

## Enlaces

- Hugging Face: https://huggingface.co/sitao/X-Tree-ScienceWorld-OPSD-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Articulo (arXiv): https://arxiv.org/abs/2609.32993
- Pagina del articulo en Hugging Face: https://huggingface.co/papers/2609.32993
- Codigo: https://github.com/sitaocheng/X-Tree
- Pagina del proyecto: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
