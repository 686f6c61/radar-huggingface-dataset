# Rachitvig/SmolLM2-SQL-SFT

## Resumen

SmolLM2-SQL-SFT es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base SmolLM2-135M de Hugging Face, desarrollado por Rachit Vig. Su proposito concreto es la generacion de consultas SQL a partir de un esquema de base de datos y una pregunta en lenguaje natural, es decir, la tarea conocida como Text-to-SQL. No se trata de un modelo preentrenado desde cero, sino de un experimento de ajuste eficiente de parametros (PEFT) sobre un modelo muy pequeno.

El modelo base, SmolLM2-135M, es un transformer decoder-only de 135 millones de parametros entrenado por Hugging Face. El adaptador se entrena durante 2 epocas sobre el dataset tjaffri/NSText2SQL-generate con LoRA, actualizando solo un subconjunto reducido de pesos. El resultado es un artefacto ligero (tamano del repositorio de 0.0 GB, ya que solo contiene los pesos del adaptador) que requiere cargar el modelo base por separado para su uso.

La relevancia de esta ficha es acotada: se trata de un proyecto experimental con cero descargas y cero likes en el momento de la consulta, sin licencia declarada de forma explicita y con una evaluacion limitada a 100 ejemplos. Resulta util como referencia para quien quiera replicar un pipeline de SFT con LoRA para Text-to-SQL sobre modelos pequenos, pero no como solucion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-135M) con adaptador LoRA |
| Parametros totales | 135M (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; consultar model card de SmolLM2-135M) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible (el modelo base es predominantemente ingles) |
| Licencia | no disponible de forma explicita; el autor indica que el adaptador sigue los terminos del modelo base |
| Formato de pesos | safetensors (adaptador LoRA, cargado con PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-135M, un transformer decoder-only autorregresivo. El entrenamiento consiste en SFT con LoRA, lo que implica congelar los pesos del modelo base e insertar matrices de baja dimension que se actualizan durante el ajuste. Se entrenaron 2 epocas sobre el dataset tjaffri/NSText2SQL-generate usando Hugging Face Transformers y PEFT. La perdida de entrenamiento registrada es 0.2225 y la de validacion 0.214262.

No se especifica en la informacion disponible el rango de LoRA, el alpha, la tasa de aprendizaje, el tamano de batch ni el numero de tokens de entrenamiento. Tampoco se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El autor menciona como trabajo futuro el uso de aprendizaje por refuerzo con GRPO y funciones de recompensa mejoradas, lo que confirma que la version actual es unicamente SFT supervisado.

## Capacidades

- Generacion de consultas SQL a partir de un esquema DDL y una pregunta en lenguaje natural.
- Comprension de esquemas con tablas, columnas y tipos de datos basicos (el ejemplo de la model card usa una tabla con columnas INTEGER y TEXT).
- Generacion de texto autorregresiva limitada al dominio Text-to-SQL para el que fue ajustado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue; el modelo base esta orientado al ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prototipado rapido de interfaces Text-to-SQL: el adaptador permite experimentar con la traduccion de preguntas a SQL en entornos de desarrollo con recursos muy limitados, cargando el modelo base de 135M en CPU o en una GPU consumer pequena.
- Educacion y demostraciones de PEFT: sirve como ejemplo reproducible de como ajustar un modelo pequeno con LoRA para una tarea concreta, util en cursos y talleres sobre fine-tuning.
- Generacion de borradores de consultas en herramientas internas: un analista puede escribir una pregunta en lenguaje natural y obtener un borrador de SQL que luego revisa manualmente antes de ejecutarlo.
- Evaluacion de pipelines de datos sinteticos: el modelo puede generar consultas de prueba sobre esquemas de ejemplo para validar parsers o linters SQL en un pipeline de CI.
- Asistente de exploracion de bases de datos de baja criticidad: en entornos de staging con esquemas simples, puede sugerir consultas de lectura sobre tablas pequenas, siempre con validacion humana previa.
- Base para experimentos de RL posterior: dado que el autor planea GRPO y evaluacion basada en ejecucion, este adaptador puede servir como punto de partida para quienes quieran continuar esa linea de investigacion.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Exact-Match Accuracy | 37% (37/100) | Sobre un conjunto de evaluacion de 100 ejemplos registrado por el autor |
| Training loss | 0.2225 | SFT, 2 epocas |
| Validation loss | 0.214262 | SFT, 2 epocas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, Spider, BIRD) en la informacion disponible. El autor advierte que la exactitud exact-match no captura consultas semanticamente equivalentes y que los resultados corresponden al experimento de SFT, sin garantia sobre datasets no vistos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 135M en fp16 ocupa aproximadamente 270 MB de pesos; en fp32, unos 540 MB. El adaptador LoRA anade una cantidad marginal. La VRAM total con overhead de runtime suele quedar por debajo de 1-2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU para inferencia puntual.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: Transformers con PEFT (metodo documentado por el autor), llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, y vLLM o TGI si se fusionan los pesos y se sirve el modelo completo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-SQL-SFT | 135M (base) + LoRA | no disponible | Text-to-SQL via SFT + LoRA | no disponible (hereda del base) | Hugging Face, 0 descargas |
| SmolLM2-135M (base) | 135M | no disponible en esta ficha | Modelo de lenguaje general | Apache 2.0 (segun su model card) | Hugging Face |
| CodeLlama-7B | 7B | no disponible en esta ficha | Generacion de codigo y SQL | Llama 2 Community License | Hugging Face |
| Qwen2.5-Coder-1.5B | 1.5B | no disponible en esta ficha | Codigo y SQL | Apache 2.0 | Hugging Face |

La comparativa es orientativa: los modelos de mayor tamano ofrecen previsiblemente mejor calidad en Text-to-SQL, pero requieren mas VRAM. SmolLM2-SQL-SFT destaca solo por su huella minima y su caracter experimental, no por rendimiento.

## Limitaciones y advertencias

- El modelo base es muy pequeno (135M parametros), lo que limita la calidad y robustez de las consultas generadas.
- El SQL generado puede contener errores de sintaxis o de semantica; el autor recomienda validarlo antes de ejecutarlo.
- La evaluacion se limita a 100 ejemplos con exact-match, metrica que no captura equivalencia semantica entre consultas.
- El rendimiento puede variar mucho segun el esquema de base de datos y la complejidad de la consulta.
- No hay licencia declarada de forma explicita para el adaptador; el autor remite a los terminos del modelo base, lo que introduce incertidumbre para uso comercial.
- No se documentan sesgos conocidos, pero el modelo base puede arrastrar sesgos de sus datos de preentrenamiento.
- Riesgo de alucinacion presente: puede inventar tablas o columnas no presentes en el esquema proporcionado.
- El modelo esta orientado al ingles; el soporte de otros idiomas no esta documentado.
- Proyecto experimental con cero descargas y cero likes: no hay evidencia de uso en produccion ni de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rachitvig/SmolLM2-SQL-SFT
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset de entrenamiento: https://huggingface.co/datasets/tjaffri/NSText2SQL-generate
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria Transformers: https://github.com/huggingface/transformers
