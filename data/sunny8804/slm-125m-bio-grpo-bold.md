# Sunny8804/slm-125m-bio-grpo-bold

## Resumen

`Sunny8804/slm-125m-bio-grpo-bold` es un modelo de lenguaje de 125,8 millones de parametros entrenado desde cero por el usuario Sunny8804 para tareas de respuesta a preguntas sobre contexto biomedico. Se obtiene aplicando aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) sobre el checkpoint SFT de la misma familia (`slm-125m-bio-sft`), utilizando recompensas verificables deterministas en lugar de un modelo de recompensa aprendido.

El modelo pertenece a una ablacion de nueve checkpoints (base, sft, dpo, dpo_bold, grpo, grpo_bold, rlaif, rlaif_bold y raft) cuyo objetivo es estudiar la estabilidad del ajuste por refuerzo en modelos pequenos. La variante "bold" emplea un coeficiente KL mas laxo (`kl_coef=0.01`) que las variantes conservadoras, y frente a `dpo_bold` y `rlaif_bold` —que colapsaron a rechazos perezosos en el 100 % de los casos— `grpo_bold` evita el colapso por completo.

Su relevancia es metodologica: demuestra que, con una funcion de recompensa bien disenada (grounding numerico, correccion de rechazos, formato y diversidad), un modelo de 125 M puede mantener un 98,21 % de grounding numerico y un F1 de rechazo de 0,928 sin degradar la perplejidad de validacion (28,791, la mas baja entre las variantes RL). Es un modelo de investigacion y no debe usarse como asesoramiento medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (etiqueta `llama` en el Hub), entrenado desde cero |
| Parametros totales | 125.848.320 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama con plantilla de chat basada en tokens especiales (`<|bos|>`, `<|system|>`, `<|user|>`, `<|assistant|>`, `<|eos|>`), y fue inicializado desde `Sunny8804/slm-125m-bio-sft` con entrenamiento de parametros completos. El numero total de parametros es 125.848.320 y el tamano del repositorio en el Hub es de 0,3 GB. No se especifica el numero de tokens de preentrenamiento, la composicion del corpus ni la longitud de contexto.

La fase de ajuste por refuerzo usa GRPO con `group_size=4`, `kl_coef=0.01`, `lr=1e-5`, `max_new_tokens=96` y un conjunto de 516 prompts denominado Pool `B_rl`. La recompensa es determinista y combina cuatro componentes: grounding numerico, correccion de rechazos, formato y diversidad; no se emplea un modelo de recompensa aprendido (RM). La variante "bold" se distingue de la conservadora `grpo` (que usa `kl_coef=0.04`) por una regularizacion KL mas debil, lo que permite mayor desplazamiento respecto al checkpoint SFT manteniendo estabilidad, a diferencia de `dpo_bold` y `rlaif_bold`, que colapsaron a un hack de rechazo perezoso con 80/80 falsos positivos.

## Capacidades

- Generacion de texto en ingles orientada a respuesta a preguntas sobre contexto biomedico.
- Grounding numerico: extraccion y cita de cifras presentes en el contexto proporcionado (98,21 % de acierto en el conjunto de evaluacion single-doc).
- Rechazo calibrado cuando la respuesta no esta en el contexto (F1 de rechazo de 0,928, con `tn=71/80`).
- Cumplimiento de formato mediante tokens especiales de rol (`<|system|>`, `<|user|>`, `<|assistant|>`).
- Razonamiento en un solo paso sobre contexto corto; no se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No dispone de vision, audio ni modo de razonamiento explicito (etiquetas think).
- Capacidad de sintesis multi-documento limitada: F1 de 0,409 en el conjunto multi-doc, muy por debajo de la variante `raft` (0,724).

## Casos de uso

- Extraccion de cifras de abstracts biomedicos: dado un parrafo con datos experimentales (por ejemplo, numero de cultivos, concentraciones, dosis), el modelo devuelve la cifra solicitada con un 98,21 % de grounding numerico en evaluacion single-doc, lo que lo hace util como extractor ligero en pipelines de mineria de literatura.
- Filtrado previo de preguntas no respondibles: el F1 de rechazo de 0,928 permite usarlo como primera etapa para descartar consultas cuya respuesta no aparece en el contexto antes de invocar un modelo mayor, reduciendo coste y latencia.
- Prototipado rapido de asistentes documentales: con 125 M de parametros y pesos safetensors de 0,3 GB, se puede cargar en una CPU o en una GPU de gama baja para validar el diseno de prompts y plantillas de chat antes de escalar a modelos mayores.
- Evaluacion de tecnicas de RL en modelos pequenos: el modelo forma parte de una ablacion de nueve checkpoints con la misma receta, por lo que sirve como referencia reproducible para estudiar colapso de recompensa, efecto del coeficiente KL y diseno de recompensas verificables.
- Generacion de conjuntos de datos sinteticos de preguntas y respuestas con rechazo controlado: su calibracion de rechazo permite generar ejemplos etiquetados como "no hay informacion suficiente" con baja tasa de falsos positivos (9 de 80), utiles para entrenar modelos mayores.
- Docencia y formacion en IA: su tamano permite ejecutar y modificar el entrenamiento en hardware modesto, y la documentacion publica del pipeline (SFT, DPO, GRPO, RLAIF, RAFT) facilita explicar el ciclo completo de alineamiento.

## Benchmarks y rendimiento

Los resultados provienen de la ablacion publicada por el autor sobre `D_eval` (single-doc `n=160` y multi-doc `n=120`). No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

| Modelo | Val PPL | Single num % | Single F1 | Multi-doc F1 | Notas |
|---|---:|---:|---:|---:|---|
| `base` | 23,715 | 76,52 % | 0,000 | 0,000 | Modelo base sin ajuste |
| `sft` | 28,826 | 98,00 % | 0,933 | 0,418 | Referencia single-doc |
| `dpo` | 28,827 | 98,00 % | 0,911 | 0,452 | Conservador (`beta=0,1`) |
| `dpo_bold` | 29,241 | colapso | 0,667 | 0,670 | 100 % de rechazos perezosos (`fp=80/80`) |
| `grpo` | 28,814 | 96,00 % | 0,933 | 0,418 | Conservador (`kl=0,04`) |
| **`grpo_bold`** | **28,791** | **98,21 %** | 0,928 | 0,409 | Sin colapso; mejor grounding |
| `rlaif` | 28,824 | 97,83 % | 0,895 | 0,468 | Conservador (`kl=0,08`) |
| `rlaif_bold` | 28,841 | colapso | 0,667 | 0,667 | 100 % de rechazos perezosos (`fp=80/80`) |
| `raft` | 28,284 | 90,91 % | 0,881 | **0,724** | Ganador multi-doc (`20W / 40T / 0L`) |

Ademas, frente al checkpoint `sft`, `grpo_bold` obtiene un 53,3 % ± 3,9 % (`5W / 54T / 1L`) en una evaluación con juez de posiciones intercambiadas, es decir, sin ventaja estadisticamente significativa sobre SFT en esa prueba.

## Requisitos de hardware

- VRAM estimada: unos 0,25 GB en bfloat16 o float16 para inferencia (125,8 M de parametros) y aproximadamente 0,1 GB en cuantizacion de 8 bits; el repositorio ocupa 0,3 GB en disco.
- GPU recomendadas: cabe en practicamente cualquier GPU, incluida una RTX 4090, una RTX 3060, una T4 o incluso una iGPU con 2 GB de VRAM; tambien es ejecutable en CPU.
- Despliegue: al cargarse con `transformers` (`AutoModelForCausalLM`, `torch_dtype=torch.bfloat16`, `device_map="auto"`), es compatible con Text Generation Inference y con Hugging Face Endpoints (etiquetas `text-generation-inference` y `endpoints_compatible`). No se documenta soporte directo en vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos publicados frente a modelos externos; la unica comparativa disponible es interna a la familia de ablacion del autor (mismos 125,8 M de parametros, misma receta base y licencia Apache 2.0).

| Modelo | Parametros | Contexto | Single F1 | Multi-doc F1 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| `grpo_bold` (este) | 125,8 M | No disponible | 0,928 | 0,409 | Apache 2.0 | Hugging Face, demo y repo |
| `sft` (referencia) | 125,8 M | No disponible | 0,933 | 0,418 | Apache 2.0 | Hugging Face |
| `raft` | 125,8 M | No disponible | 0,881 | 0,724 | Apache 2.0 | Hugging Face |
| `dpo_bold` | 125,8 M | No disponible | 0,667 | 0,670 | Apache 2.0 | Hugging Face |

Frente a alternativas de terceros del mismo tamano (por ejemplo, familias como SmolLM2-135M o Pythia-160M) no se ofrecen datos comparativos en la informacion disponible.

## Limitaciones y advertencias

- Modelo de investigacion: el propio autor advierte que no debe usarse como asesoramiento medico.
- Ventana de contexto no documentada, lo que impide garantizar comportamiento fiable con contextos largos; el ajuste se hizo con `max_new_tokens=96`.
- Solo soporta ingles; otros idiomas no estan cubiertos.
- Rendimiento debil en sintesis multi-documento (F1 de 0,409 frente a 0,724 de `raft`), por lo que no es adecuado para tareas que requieran combinar varios documentos.
- Riesgo de alucinacion presente: el grounding numerico es alto en evaluacion, pero el modelo no incorpora mecanismos de citacion verificable en produccion.
- En la comparativa con juez de posiciones intercambiadas no supera de forma significativa a `sft` (53,3 % ± 3,9 %), por lo que la mejora sobre la version SFT es limitada fuera de las metricas de recompensa especificas.
- La familia incluye dos checkpoints (`dpo_bold` y `rlaif_bold`) que colapsaron a rechazos sistematicos; conviene no confundirlos con esta variante.
- Licencia Apache 2.0, que permite uso comercial, aunque no se ofrecen garantias sobre sesgos ni sobre el cumplimiento de requisitos regulatorios en aplicaciones clinicas.
- Sesgos conocidos: no disponibles, ya que no se documenta el corpus de preentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sunny8804/slm-125m-bio-grpo-bold
- Checkpoint base usado para la inicializacion: https://huggingface.co/Sunny8804/slm-125m-bio-sft
- Checkpoint de preentrenamiento: https://huggingface.co/Sunny8804/slm-125m-bio-base
- Demo en vivo con los nueve checkpoints: https://slm-125m-bio.sunny-ml.workers.dev
- Repositorio en GitHub: https://github.com/sunnypandey00/slm-125m-bio
