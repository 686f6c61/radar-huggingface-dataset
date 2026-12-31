# SlowGuess/ABForge-Qwen3-8B-SFT

## Resumen

ABForge-Qwen3-8B-SFT es un modelo de 8.190.735.360 parametros (8,19 B) desarrollado por SlowGuess consistente en la etapa de fine-tuning supervisado (SFT) de ABForge, un trabajo de investigacion sobre razonamiento experimental en modelos de lenguaje presentado como "ABForge: Advancing Experimental Reasoning in LLMs from Verification Targets to Controlled Ablation Design". Parte de Qwen/Qwen3-8B y se especializa en dos tareas ligadas al diseno de ablaciones cientificas: identificar los objetivos de ablacion que un articulo deberia investigar cuando se le entrega su metodologia con el contenido de ablacion eliminado, y sintetizar un plan experimental riguroso para cada objetivo.

El modelo resuelve un problema especifico de automatizacion de revision metodologica: dado un paper al que se le ha retirado su seccion de ablaciones, propone que ablaciones faltan y como disenarlas. Es relevante porque se publica como fila "solo SFT" del estudio de ablation de post-entrenamiento del proyecto, junto a un checkpoint entrenado solo con RL y al modelo final entrenado con SFT seguido de GRPO, lo que permite comparar el efecto aislado de cada fase sobre el mismo backbone.

El checkpoint es una instantanea intermedia: sirve como inicializacion de la fase GRPO del modelo ABForge-Qwen3-8B final y como referencia de control en la evaluacion. Segun la model card, el SFT se realizo un unico epoch sobre una mezcla 1:1 de las dos tareas, sin RL, con plantillas de prompt especificas del repositorio de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3-8B (transformer denso segun el modelo base; la model card no detalla la arquitectura interna) |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | No aplica: modelo denso (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el repo publica pesos en safetensors y los ejemplos de inferencia usan bf16 |
| Idiomas soportados | Ingles (`language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,4 GB en el Hub) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning supervisado (SFT) de Qwen3-8B, de 8.190.735.360 parametros, entrenado durante un unico epoch sobre una mezcla 1:1 de dos tareas de razonamiento experimental definidas en el proyecto ABForge. No se aplica RL en esta etapa: la model card indica explicitamente que es el checkpoint "SFT only" de la ablation de post-entrenamiento del paper y que inicializa la fase GRPO de ABForge-Qwen3-8B. Los datos provienen del split de SFT del dataset SlowGuess/abforge-data, una unica tabla bajo `train/` con una fila por articulo cientifico; el paper describe las dos tareas como identificacion de objetivos de ablacion (Task 1) y sintesis de planes de experimento de ablacion (Task 2).

El entrenamiento utiliza las plantillas de prompt del repositorio de codigo y produce salidas con estructura marcada por etiquetas; la evaluacion espera los cierres `</Result>` en Task 1 y `</Proposed_Plan>` en Task 2 como criterio de parada. No se documentan en la informacion disponible innovaciones tecnicas adicionales (decodificacion especulativa, attention lineal, etc.) ni el volumen total de tokens de entrenamiento. La evaluacion se realiza con decodificacion greedy (temperatura 0.0) y un LLM juez (Qwen4-35B-A3B con modo thinking activado) sobre `eval/ablationbench_200.jsonl`, un conjunto de 200 articulos.

## Capacidades

- Generacion de texto en ingles orientada a razonamiento cientifico y metodologico.
- Identificacion de objetivos de ablacion (Task 1): dado un paper sin su contenido de ablacion, propone que experimentos de ablacion deberia investigar.
- Sintesis de planes experimentales (Task 2): disena un procedimiento de ablacion controlado para cada objetivo propuesto, con estructura de salida cerrada por etiquetas `</Proposed_Plan>`.
- Capacidad conversacional declarada en los tags del model card (`conversational`).
- Salida estructurada mediante etiquetas, con plantillas de prompt proporcionadas en el repositorio de codigo.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio o multilingues mas alla del ingles.
- No se documenta un modo thinking propio; las etiquetas think corresponden al juez utilizado en la evaluacion, no al modelo.

## Casos de uso

- Revision metodologica asistida: ante el borrador de un articulo, retirar su seccion de ablaciones y pasar el resto por el modelo para obtener objetivos de ablacion candidatos; sirve como lista de comprobacion para autores y revisores antes del envio.
- Generacion de planes de experimento: extender el modelo a Task 2 para producir un diseno de ablacion controlado por cada objetivo, con variables, condiciones y metricas, reutilizable como plantilla de protocolo experimental.
- Analisis retrospectivo de literatura: tomar articulos publicados, ocultar sus ablaciones y comparar las propuestas del modelo con las ablaciones efectivamente publicadas para detectar omisiones experimentales.
- Investigacion sobre post-entrenamiento: usar este checkpoint como punto de control "solo SFT" para aislar el efecto del RL frente al SFT en tareas de razonamiento de diseno experimental.
- Construccion de conjuntos de datos de evaluacion: generar propuestas de ablacion etiquetadas por rubrica para ampliar bancos de evaluacion de razonamiento cientifico en modelos de lenguaje.
- Prototipado de asistentes de escritura cientifica local: al estar bajo Apache 2.0 y pesar 8,19 B parametros, puede desplegarse en infraestructura propia para flujos internos de I+D donde no se quieran enviar borradores a servicios externos.
- Base para RL posterior: inicializar experimentos GRPO con el modelo final como referencia, reproduciendo el pipeline del paper.

## Benchmarks y rendimiento

Evaluacion Ablation-Eval con LLM juez por rubrica sobre `eval/ablationbench_200.jsonl` (200 articulos; juez Qwen4-35B-A3B con thinking activado). Task 1 es identificacion de objetivos de ablacion (`paper_score`); Task 2 es sintesis de planes de experimento de ablacion (`design_score`, multiplicado por 100).

| Modelo | Task 1 | Task 2 |
|---|---|---|
| Qwen3-8B (base) | 45,8 | 51,8 |
| ABForge-Qwen3-8B-SFT (este modelo) | 40,5 | 57,6 |
| ABForge-Qwen3-8B-RL (solo RL) | 53,8 | 61,3 |
| ABForge-Qwen3-8B (SFT -> GRPO) | 59,2 | 67,8 |

Dato relevante: el SFT aislado mejora Task 2 respecto al base (57,6 frente a 51,8) pero empeora Task 1 (40,5 frente a 45,8); ambas tareas solo superan al base con el checkpoint de RL o con el modelo completo SFT -> GRPO. No se han publicado resultados de benchmarks habituales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en bf16: aproximadamente 16-17 GB de VRAM solo para pesos, mas overhead de activaciones y cache KV; el repositorio del Hub pesa 16,4 GB.
- GPU recomendadas para bf16 completo: A100 40/80 GB, H100, L40S 48 GB o dos RTX 4090 de 24 GB con reparto de dispositivo (`--device-map auto`).
- Consumer GPU: cabe en una RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16 con holgura ajustada; en cuantizaciones de 8 bits o inferiores previsiblemente cabria en GPUs de 12-16 GB, aunque la informacion proporcionada no lista cuantizaciones publicadas para este checkpoint.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` y endpoints compatibles (tags del Hub), junto con el script `run_inference_local.py` del repositorio de codigo; llama.cpp/Ollama requeririan convertir los safetensors a GGUF, no publicado por el autor.
- Configuracion de referencia del autor: `--dtype bf16 --device-map auto --max-new-tokens 5120 --temperature 0.0 --stop-on '</Result>'` (Task 1) y `--stop-on '</Proposed_Plan>'` (Task 2).
- Latencia y throughput: no disponibles en la informacion proporcionada. Los 5120 tokens maximos por generacion en la configuracion de referencia indican salidas largas que dominan el coste de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Task 1 | Task 2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-8B (base) | 8,19 B | No disponible aqui | 45,8 | 51,8 | Apache 2.0 | Publico en el Hub del autor original |
| ABForge-Qwen3-8B-SFT (este) | 8,19 B | No disponible | 40,5 | 57,6 | Apache 2.0 | Publico, 61 descargas |
| ABForge-Qwen3-8B-RL | 8,19 B | No disponible | 53,8 | 61,3 | Apache 2.0 (declarada en el proyecto) | Publico en SlowGuess |
| ABForge-Qwen3-8B (SFT -> GRPO) | 8,19 B | No disponible | 59,2 | 67,8 | Apache 2.0 (declarada en el proyecto) | Publico en SlowGuess |

La comparativa natural es frente a los otros checkpoints del propio proyecto, que comparten backbone y datos y difieren solo en el esquema de post-entrenamiento. No hay otros modelos comparables de razonamiento de diseno experimental documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Es una instantanea intermedia de investigacion: la model card la describe como inicializacion de la fase GRPO y fila de control de la ablation; no es el checkpoint recomendado para uso final.
- Degradacion en Task 1: el SFT aislado baja de 45,8 a 40,5 respecto a Qwen3-8B base, por lo que no conviene usarlo para identificacion de objetivos de ablacion sin un segundo entrenamiento.
- Evaluacion dependiente de plantilla: el modelo esta entrenado con las plantillas del repositorio y el evaluador espera la estructura de salida correspondiente; cambios en el prompt o en las etiquetas de cierre degradan las metricas.
- Evaluacion con LLM juez: los resultados de Ablation-Eval son puntuaciones automaticas por rubrica con Qwen4-35B-A3B, no evaluaciones humanas; no se reportan intervalos de confianza ni varianza entre ejecuciones.
- Idioma: solo ingles; su rendimiento en otros idiomas, incluido el castellano, no esta documentado.
- Riesgo de alucinacion: el modelo genera propuestas de ablacion y planes experimentales, no verificaciones empiricas; las salidas deben revisarse por especialistas antes de convertirse en protocolos reales.
- Contexto: no se documenta la ventana de contexto efectiva en la ficha; papers largos pueden requerir truncado o sumarizacion previa.
- Licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-8B, que deben revisarse.
- Adopcion minima: 61 descargas y 0 likes en el Hub; no hay evidencia de uso en produccion ni reportes de terceros.
- La referencia ArXiv del model card aparece con identificador placeholder (`XXXX.XXXXX`), por lo que la version citable del paper es la entrada bibtex proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlowGuess/ABForge-Qwen3-8B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Codigo: https://github.com/SlowGuess/Abforge
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/SlowGuess/abforge-data
- Modelo final (SFT -> GRPO): https://huggingface.co/SlowGuess/ABForge-Qwen3-8B
- Checkpoint solo RL: https://huggingface.co/SlowGuess/ABForge-Qwen3-8B-RL
- Coleccion del proyecto: https://huggingface.co/collections/SlowGuess/abforge-6a2ac561d0e97f11e409dd75
- ArXiv (enlace placeholder en la model card, no resuelve): https://arxiv.org/abs/XXXX.XXXXX
