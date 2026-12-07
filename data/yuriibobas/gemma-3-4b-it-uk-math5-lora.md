# yuriibobas/gemma-3-4b-it-uk-math5-lora

## Resumen

`gemma-3-4b-it-uk-math5-lora` es un adaptador LoRA sobre el modelo instructivo `google/gemma-3-4b-it` de Google, publicado por el usuario yuriibobas. Su proposito es resolver problemas matematicos de enunciado verbal de quinto de primaria en ucraniano, devolviendo una cadena de razonamiento corta que termina en `Відповідь: <numero>` o, alternativamente, un programa Python que almacena el resultado en la variable `answer`. El adaptador se desarrollo como cuarto trabajo de la asignatura de IA de la UCU (2026) y esta pensado como ejercicio academico de ajuste supervisado con verificacion por rejection sampling.

El modelo base Gemma 3 4B-IT es un transformer decoder-only de aproximadamente 4.000 millones de parametros, con ventana de contexto de 128.000 tokens y capacidad multimodal de entrada (texto e imagen). El adaptador no modifica esa arquitectura: solo anade matrices de bajo rango (r=16, alpha=32) en las capas de atencion y MLP del modelo de lenguaje, entrenadas con QLoRA en 4 bits sobre una unica GPU NVIDIA T4 durante 35 minutos.

La relevancia del artefacto es acotada pero clara: demuestra que un ajuste LoRA ligero sobre un modelo de 4B puede elevar la precision exacta en un dominio matematico estrecho desde el 83,0% del modelo base (estrategia cot) hasta el 98,8%, y hasta el 99,2% combinando mayoria de votos. Es un caso de estudio util para quienes trabajan en adaptacion de modelos pequenos a tareas escolares o a idiomas de bajos recursos como el ucraniano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 4B-IT |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene ~4.000 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base (heredada; el entrenamiento uso 1.024 tokens) |
| Tipos de cuantizacion | base entrenada en 4 bits (QLoRA); pesos del adaptador en safetensors; el modelo base soporta cuantizaciones habituales (GGUF, bitsandbytes) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre el modelo base cuantizado a 4 bits, usando Unsloth y el `SFTTrainer` de TRL. La configuracion LoRA es r=16, alpha=32, dropout 0, aplicada a las capas de atencion y MLP del modelo de lenguaje (no a la torre de vision). El entrenamiento se limita al turno del asistente en la perdida, con 2 epocas, tasa de aprendizaje 0,0002, batch efectivo 8, longitud maxima 1.024 tokens, AdamW de 8 bits, scheduler lineal y semilla 3407. Se ejecuto en una sola NVIDIA T4 (Kaggle) durante 35,0 minutos, con perdida final de entrenamiento de 0,1366.

Los datos de entrenamiento proceden del split de entrenamiento del dataset del trabajo (parte solo de texto de Kmit Math 5, CC BY 4.0), excluyendo los 400 problemas del split de validacion fijo y cualquier problema de entrenamiento con enunciado identico a uno de validacion, lo que deja 1.126 problemas. Las soluciones las genero el modelo profesor `Qwen/Qwen3-4B` (sin modo thinking) en dos formatos: cadena de razonamiento en ucraniano y programa Python. Se aplico rejection sampling: una solucion se conserva solo si su respuesta final coincide con la referencia (en cot, parseando `Відповідь:`; en programacion, ejecutando el codigo). Los problemas que el profesor fallo en modo greedy recibieron 4 muestras adicionales a temperatura 0,7. El resultado son 1.120 ejemplos de cadena de razonamiento y 1.099 de programa, sin usar respuestas de validacion ni de test.

## Capacidades

- Resolucion de problemas matematicos de enunciado verbal de nivel de quinto de primaria en ucraniano.
- Generacion de cadena de razonamiento corta que finaliza con el formato `Відповідь: <numero>`.
- Generacion de programas Python que calculan el resultado y lo almacenan en la variable `answer` (uso de herramienta).
- Razonamiento multi-paso acotado al dominio matematico escolar.
- Capacidades heredadas del modelo base Gemma 3 4B-IT: generacion de texto conversacional, comprension lectora y, en el base, entrada multimodal de imagen (no reforzada por el adaptador).
- Soporte de tool calling y function calling: no documentado de forma explicita; el unico "tool use" descrito es la generacion de codigo Python ejecutable.
- Capacidades multilingues: limitadas al ucraniano en el dominio entrenado; el resto de idiomas depende del modelo base y no se ha evaluado.

## Casos de uso

- Correccion automatica de deberes de matematicas de primaria: el adaptador devuelve la respuesta exacta en formato parseable (`Відповідь: <numero>`), lo que permite comparar con la solucion de referencia de forma programatica en un pipeline de evaluacion escolar.
- Tutoria conversacional en ucraniano: el modelo puede mostrar la cadena de razonamiento paso a paso, util para un asistente educativo que explique el procedimiento y no solo el resultado.
- Generacion de ejercicios resueltos: dado un enunciado, produce tanto la solucion razonada como un programa Python verificable, lo que facilita la creacion de material didactico con doble comprobacion.
- Evaluacion de modelos profesores: el flujo de rejection sampling descrito sirve como plantilla para medir la calidad de un modelo grande (Qwen3-4B) como generador de datos en un dominio concreto.
- Investigacion en adaptacion a idiomas de bajos recursos: el adaptador es un punto de partida reproducible para experimentar con LoRA sobre ucraniano en tareas aritmeticas.
- Prototipado rapido en entornos con GPU modesta: al entrenarse en una T4 y ocupar 0,2 GB el repositorio, puede desplegarse en cuadernos de Kaggle o Colab para demos educativas.
- Verificacion por ejecucion de codigo: en un sistema que necesite comprobar resultados matematicos, la variante de programa Python permite ejecutar la solucion en un sandbox y validar el numero antes de mostrarlo.

## Benchmarks y rendimiento

Precision de validacion sobre 400 problemas, coincidencia exacta tras normalizacion:

| Estrategia | Modelo base | Este adaptador |
|---|---|---|
| `cot` (cadena de razonamiento) | 83,0% | 98,8% |
| `pot_v2` (programa Python ejecutado) | 91,5% | 98,2% |
| `plan` (planificar y resolver) | 88,5% | 96,2% |
| `fewshot` (tres ejemplos resueltos) | 73,2% | 79,5% |
| `pot_v2+cot` | 92,2% | 98,2% |
| `vote_v2` (voto mayoritario de las cuatro) | 95,5% | 99,2% |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,2 GB; el modelo base Gemma 3 4B-IT requiere aproximadamente 8-9 GB en fp16 y unos 3-4 GB en cuantizacion de 4 bits.
- GPU recomendadas: NVIDIA T4 (suficiente para entrenamiento QLoRA y para inferencia en 4 bits), RTX 3090, RTX 4090, A100, H100 para mayor throughput.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB o superiores en fp16, y en GPUs de 8 GB con cuantizacion de 4 bits.
- Opciones de despliegue: Unsloth (`FastModel.from_pretrained`), transformers + PEFT (`PeftModel`), y el ecosistema estandar del modelo base (llama.cpp, Ollama, vLLM, TGI) cargando primero el base y fusionando o aplicando el adaptador.
- Latencia y throughput: no disponibles; el entrenamiento completo tardo 35,0 minutos en una T4 con 2 epocas y batch efectivo 8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma 3 4B-IT + LoRA) | ~4.000 M (base) | 128.000 tokens | Matematicas de 5.º en ucraniano | gemma | Hugging Face |
| google/gemma-3-4b-it (base) | ~4.000 M | 128.000 tokens | General, multilingue | gemma | Hugging Face |
| Qwen/Qwen3-4B (profesor usado) | ~4.000 M | no disponible en la informacion | General y matematicas | no disponible en la informacion | Hugging Face |

La comparativa se limita al modelo base y al profesor empleado en la generacion de datos; no se dispone de datos de otros adaptadores comparables en el mismo dominio.

## Limitaciones y advertencias

- Entrenado solo con problemas de quinto de primaria de una unica fuente de estilo libro de texto; el rendimiento fuera de ese dominio no esta garantizado.
- Las respuestas son numeros exactos; las unidades no se comprueban, por lo que puede devolver una cifra correcta con unidad incorrecta o ausente.
- Posible sobreajuste al formato de los prompts del repositorio del trabajo (`hw4_utils.PROMPTS`); fuera de ese formato la calidad puede degradarse.
- Riesgo de alucinacion en enunciados ambiguos o fuera de distribucion, ya que el rejection sampling solo garantiza la coincidencia con la referencia en el conjunto de entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base Gemma 3.
- Limitacion idiomatica: el adaptador esta afinado solo para ucraniano; el rendimiento en otros idiomas depende del base y no se ha evaluado.
- Restricciones de licencia: se aplica la licencia gemma (Gemma Terms of Use), que impone condiciones de uso comercial y de redistribucion; conviene revisarlas antes de un despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa por parte de la comunidad.
- El adaptador no refuerza la torre de vision del modelo base; las capacidades multimodales no forman parte del entrenamiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/yuriibobas/gemma-3-4b-it-uk-math5-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de origen (Kmit Math 5, CC BY 4.0): no disponible como enlace directo en la informacion proporcionada
- Repositorio del trabajo (prompts en `hw4_utils.PROMPTS`): no disponible como enlace directo en la informacion proporcionada
