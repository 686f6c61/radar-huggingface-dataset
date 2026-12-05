# YSRI1029/tensor-micro

## Resumen

tensor-micro es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-0.5B-Instruct, publicado por el usuario YSRI1029 en Hugging Face. Se presenta como un modelo de generacion de codigo ligero, disenado para ejecutarse en portatiles convencionales y CPUs, con el foco puesto en la generacion, explicacion y depuracion de codigo Python. Su tamano de aproximadamente 0,5 mil millones de parametros lo situa en la categoria de modelos ultraligeros.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only) del modelo base de Alibaba, y ha sido ajustado sobre un subconjunto muy reducido del dataset iamtarun/python_code_instructions_18k_alpaca: concretamente 400 muestras barajadas. Segun la model card, el entrenamiento consistio en 10 pasos con un batch de 1, una longitud maxima de truncado de 256 tokens y un max_length de 64, lo que constituye un ajuste muy superficial sobre el modelo original.

Su relevancia practica es limitada pero clara: ofrece un punto de partida reproducible y de bajo coste para experimentar con ajuste fino de modelos de codigo en entornos sin GPU, con licencia Apache 2.0 y pesos en formato safetensors. No obstante, el caracter minimo del entrenamiento hace que sus capacidades sean esencialmente las del modelo base, con un posible sesgo hacia el formato del dataset de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 (~0,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el modelo base Qwen2.5-Coder-0.5B-Instruct soporta 32.768 tokens, pero el ajuste se realizo con max_length de 64 y truncado a 256 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar via transformers/bitsandbytes, aunque no se documenta) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del base Qwen2.5-Coder-0.5B-Instruct: un transformer decoder-only con atencion causal estandar, sin mezcla de expertos ni mecanismos hibridos. El ajuste fino se realizo con la libreria transformers (Trainer) sobre la columna `prompt` del dataset iamtarun/python_code_instructions_18k_alpaca, tras barajar con semilla 42 y seleccionar 400 muestras. El tokenizador es el del modelo base, con pad_token asignado al eos_token.

El entrenamiento fue extremadamente breve: max_steps=10, per_device_train_batch_size=1, sin estrategia de guardado intermedio y sin validacion. El truncado se fijo en 256 tokens y la model card menciona un max_length de 64, lo que sugiere que las secuencias efectivas fueron muy cortas. No se documenta uso de RLHF, DPO, decodificacion especulativa ni ninguna innovacion tecnica adicional. En la practica, el ajuste apenas modifica los pesos del modelo base y no incorpora datos nuevos mas alla de esas 400 muestras.

## Capacidades

- Generacion de codigo Python para funciones cortas y tareas directas.
- Explicacion y depuracion de fragmentos de codigo, segun la model card.
- Conversacion basica de asistencia a la programacion (hereda el formato instruct del base).
- Generacion de texto en ingles; no se documenta soporte multilingue.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de vision, audio ni modo thinking.
- Capacidad de contexto practica limitada por el entrenamiento con secuencias muy cortas.

## Casos de uso

- Prototipado rapido en portatil: generar funciones Python sencillas (invertir una cadena, ordenar listas, validaciones basicas) en un equipo sin GPU, aprovechando el bajo consumo de un modelo de 0,5B.
- Docencia y aprendizaje: usar el modelo como ejemplo reproducible de pipeline de ajuste fino con transformers, ya que la model card incluye el script completo de entrenamiento.
- Autocompletado ligero en editores: integrar el modelo en un plugin local para sugerencias de una o dos lineas en Python, donde la latencia baja importa mas que la calidad.
- Generacion de snippets en scripts de automatizacion: crear fragmentos de codigo para tareas de scripting (lectura de ficheros, transformaciones de datos) que luego se revisan manualmente.
- Experimentacion con cuantizacion: servir como banco de pruebas para medir el impacto de tecnicas de cuantizacion en modelos ultraligeros antes de aplicarlas a modelos mayores.
- Filtrado o clasificacion de prompts de codigo: usar el modelo como componente barato en pipelines donde se necesita una respuesta rapida y aproximada sobre texto tecnico en ingles.
- Base para nuevos fine-tunes: partir de estos pesos para ajustes posteriores con datasets mayores, dado que la licencia Apache 2.0 lo permite sin restricciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni ninguna otra evaluacion, y el entrenamiento de 10 pasos no permite inferir mejoras medibles sobre el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB para los pesos (0,5B parametros), mas overhead de activaciones y cache KV; en la practica, entre 1,5 y 2,5 GB.
- En cuantizacion de 8 bits: alrededor de 0,5 GB de pesos; en 4 bits, en torno a 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o superior es mas que suficiente. Tambien funciona en GPUs integradas y en CPU.
- Cabe holgadamente en GPU consumer, incluidas GTX 1650, RTX 3050 y similares con 4 GB o mas.
- Opciones de despliegue: transformers (documentado en la model card), llama.cpp y Ollama si se generan pesos GGUF (no se proporcionan en el repo), vLLM y TGI para servir en produccion.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano del modelo, la generacion en CPU deberia ser de decenas de tokens por segundo y en GPU de cientos, pero no hay mediciones publicadas.
- El repositorio ocupa 13,6 GB, lo que sugiere la presencia de multiples ficheros o versiones de pesos ademas del safetensors principal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tensor-micro | ~0,5B | no documentado (base: 32.768) | Apache 2.0 | Hugging Face | Fine-tune de 10 pasos sobre 400 muestras |
| Qwen/Qwen2.5-Coder-0.5B-Instruct | ~0,5B | 32.768 tokens | Apache 2.0 | Hugging Face | Modelo base, entrenamiento completo y evaluado |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | ~1,5B | 32.768 tokens | Apache 2.0 | Hugging Face | Mayor capacidad, requiere mas VRAM |
| deepseek-ai/deepseek-coder-1.3b-instruct | ~1,3B | 16.384 tokens | DeepSeek License | Hugging Face | Alternativa de codigo con licencia mas restrictiva |

La comparacion directa mas relevante es con el propio modelo base: tensor-micro no aporta mejoras documentadas y su entrenamiento minimo sugiere un rendimiento practicamente identico o ligeramente degradado. Frente a alternativas de mayor tamano, queda por debajo en capacidad pero es mas facil de ejecutar en hardware modesto.

## Limitaciones y advertencias

- Entrenamiento extremadamente superficial: 10 pasos, batch de 1 y 400 muestras; no hay evidencia de mejora sobre el modelo base y podria haber sobreajuste al formato del dataset.
- Contexto practico muy corto: el ajuste se hizo con max_length de 64 y truncado a 256, por lo que las respuestas largas o conversaciones multi-turno no estan soportadas de forma fiable.
- Solo ingles documentado; el rendimiento en castellano no esta garantizado ni evaluado.
- Riesgo alto de alucinacion y de generar codigo incorrecto o inseguro; la propia model card recomienda revisar y probar siempre el codigo generado.
- Sin benchmarks publicados, por lo que no se puede comparar objetivamente con alternativas.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y de evaluacion hace desaconsejable su uso en produccion sin validacion exhaustiva.
- El repositorio de 13,6 GB es desproporcionado para un modelo de 0,5B, lo que puede indicar ficheros redundantes o versiones intermedias; conviene revisar el contenido antes de descargarlo.
- El autor es un usuario individual sin historial documentado de publicaciones; la trazabilidad y el mantenimiento no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YSRI1029/tensor-micro
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
