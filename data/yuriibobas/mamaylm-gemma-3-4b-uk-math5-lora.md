# yuriibobas/mamaylm-gemma-3-4b-uk-math5-lora

## Resumen

mamaylm-gemma-3-4b-uk-math5-lora es un adaptador LoRA publicado por el usuario yuriibobas sobre el modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4 mil millones de parametros derivado de la familia Gemma 3 y ajustado para ucraniano. El adaptador resuelve problemas de matematicas de quinto curso (word problems) en ucraniano, respondiendo con una cadena de razonamiento corta que termina en el formato "Відповідь: <numero>" o con un programa Python que almacena el resultado en la variable `answer`.

El modelo se enmarca en una tarea academica (UCU AI 2026, homework 4) y su interes es doble: por un lado, demuestra que un ajuste LoRA muy economico (37,9 minutos en una unica NVIDIA T4) puede elevar la precision de un modelo base de 4B en una tarea concreta de matematicas en ucraniano; por otro, documenta un pipeline completo de destilacion con rejection sampling usando Qwen3-4B como profesor. El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador, no el modelo completo.

La relevancia practica es acotada: no es un modelo generalista sino un adaptador especializado en un dominio estrecho (problemas de un unico libro de texto), pero sirve como referencia metodologica para quien quiera replicar ajustes SFT con Unsloth y TRL sobre modelos pequenos en lenguas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso max length 1024 tokens) |
| Tipos de cuantizacion | QLoRA 4-bit durante el entrenamiento; el adaptador se puede cargar con transformers + peft o Unsloth |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un modelo base de la familia Gemma 3 con 4B parametros, ajustado previamente para ucraniano por INSAIT-Institute. El entrenamiento del LoRA se realizo con QLoRA (base en 4 bits), usando Unsloth y el `SFTTrainer` de TRL, con loss calculada solo sobre el turno del asistente. La configuracion del adaptador es r=16, alpha=32, dropout 0, aplicado a las capas de atencion y MLP del modelo de lenguaje. Se entrenaron 2 epocas con learning rate 0,0002, batch efectivo 8, longitud maxima 1024 tokens, AdamW de 8 bits, scheduler lineal y semilla 3407. Todo el entrenamiento se ejecuto en una unica NVIDIA T4 (Kaggle) durante 37,9 minutos, con una loss final de entrenamiento de 0,1192.

Los datos de entrenamiento proceden del split de entrenamiento de un dataset de problemas de matematicas de quinto curso (parte textual de Kmit Math 5, CC BY 4.0), excluyendo los 400 problemas del split de validacion fijo y cualquier problema de entrenamiento con enunciado identico a uno de validacion, lo que deja 1126 problemas. Las soluciones fueron generadas por el modelo profesor Qwen/Qwen3-4B (sin thinking) en dos formatos: cadena de razonamiento en ucraniano y programa Python. Se aplico rejection sampling: una solucion se conserva solo si su respuesta final coincide con la referencia (para la cadena de razonamiento se parsea el campo "Відповідь:"; para el programa se ejecuta). Los problemas que el profesor fallo en modo greedy recibieron 4 muestras adicionales a temperatura 0,7. El resultado fueron 1120 ejemplos de cadena de razonamiento y 1099 ejemplos de programa, sin usar respuestas de validacion ni de test.

## Capacidades

- Resolucion de problemas de matematicas de quinto curso en ucraniano mediante cadena de razonamiento corta que termina en "Відповідь: <numero>".
- Generacion de programas Python que calculan la respuesta y la almacenan en la variable `answer` (uso de herramienta / tool use).
- Soporte de multiples estrategias de inferencia documentadas: `cot`, `pot_v2` (programa ejecutado en sandbox), `plan` (plan-then-solve), `fewshot` y `vote_v2` (voto mayoritario de las cuatro).
- Capacidad multilingue limitada al ucraniano para esta tarea; el modelo base subyacente puede tener otras capacidades, pero el adaptador no las preserva necesariamente.
- No se documentan capacidades de vision, audio, agentes multi-paso ni function calling generico mas alla del patron de programa Python descrito.

## Casos de uso

- Evaluacion academica de metodos de destilacion: el adaptador sirve como referencia reproducible para comparar rejection sampling con Qwen3-4B como profesor frente a otros esquemas de generacion de datos sinteticos en lenguas de bajos recursos.
- Investigacion en matematicas de primaria en ucraniano: util para medir la mejora de un modelo de 4B en una tarea concreta (de 83,8% a 96,0% en exact match con `cot`) y estudiar el efecto del ajuste LoRA sobre un modelo base ya especializado.
- Generacion de datos de entrenamiento: el adaptador puede usarse para producir cadenas de razonamiento y programas Python verificables que alimenten pipelines posteriores de SFT o RL, siempre que se validen las respuestas.
- Prototipado de tutoria matematica en ucraniano: con la estrategia `vote_v2` (97,5% en validacion) puede integrarse en un asistente educativo que resuelva problemas de un libro concreto y muestre el razonamiento paso a paso.
- Benchmark de eficiencia de ajuste: como ejemplo de que un LoRA r=16 entrenado en 37,9 minutos en una T4 puede mejorar sustancialmente una tarea estrecha, sirve para calibrar expectativas de coste en proyectos de ajuste.
- Estudio de robustez de formatos de respuesta: permite comparar en igualdad de condiciones cadena de razonamiento, programa ejecutado y plan-then-solve sobre el mismo conjunto de problemas, lo que resulta util para decidir el formato de salida en produccion.

## Benchmarks y rendimiento

Precision en validacion (400 problemas, exact match tras normalizacion), segun la model card:

| Estrategia | Modelo base | Este adaptador |
|---|---|---|
| `cot` | 83,8% | 96,0% |
| `pot_v2` | 83,0% | 97,0% |
| `plan` | 90,8% | 92,5% |
| `fewshot` | 70,5% | 71,5% |
| `pot_v2+cot` | 89,2% | 97,0% |
| `vote_v2` | 94,2% | 97,5% |

Estrategias: `cot` cadena de razonamiento; `pot_v2` programa Python del modelo ejecutado en sandbox; `plan` plan-then-solve; `fewshot` tres ejemplos resueltos de entrenamiento de la misma habilidad; `vote_v2` voto mayoritario de las cuatro. No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador es minimo (0,2 GB), pero requiere cargar el modelo base MamayLM-Gemma-3-4B-IT-v1.0. En fp16 el modelo base ronda los 8 GB de VRAM; en 4-bit, alrededor de 3-4 GB.
- GPU recomendadas: NVIDIA T4 (suficiente para entrenamiento QLoRA segun la model card), RTX 3090/4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superiores en 4-bit; en RTX 4090 con margen para fp16.
- Opciones de despliegue: transformers + peft (carga del adaptador), Unsloth (`FastModel.from_pretrained`), vLLM y TGI si se fusiona el adaptador con el modelo base; llama.cpp/Ollama requeririan conversion a GGUF tras fusion.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo consumio 37,9 minutos en una T4 para 2 epocas sobre ~2200 ejemplos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre MamayLM-Gemma-3-4B-IT) | 4B (base) + LoRA | No disponible | Matematicas de 5º en ucraniano | gemma | Hugging Face (repo 0,2 GB) |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | No disponible | Modelo base instructivo en ucraniano | gemma | Hugging Face |
| Qwen/Qwen3-4B | 4B | No disponible | Modelo generalista multilingue (profesor del pipeline) | Apache 2.0 (segun modelo original) | Hugging Face |

La comparativa se limita a estos tres porque no se dispone de datos de benchmarks comunes ni de otros adaptadores equivalentes en la informacion proporcionada. El adaptador supera a su modelo base en todas las estrategias evaluadas, pero la comparacion con Qwen3-4B no es directa porque este actuo como profesor en la generacion de datos y no se evalua con las mismas estrategias en la model card.

## Limitaciones y advertencias

- Entrenado solo con problemas de quinto curso de una unica fuente de estilo libro de texto; la generalizacion a otros dominios o niveles educativos es limitada.
- Las respuestas son numeros exactos; no se comprueban unidades, por lo que respuestas con unidades incorrectas pueden pasar la validacion.
- El adaptador esta especializado en ucraniano; no se garantiza buen rendimiento en otros idiomas aunque el modelo base los soporte.
- Riesgo de alucinacion en problemas fuera de distribucion: el rejection sampling garantiza correccion en entrenamiento, no en inferencia.
- La licencia gemma impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos antes de desplegar en produccion.
- El repositorio solo contiene el adaptador; es necesario descargar el modelo base y aplicar el LoRA, lo que anade complejidad de despliegue.
- No se han publicado evaluaciones en test ciego ni comparaciones con benchmarks estandar, por lo que las cifras de validacion deben interpretarse con cautela.
- El uso de Qwen3-4B como profesor introduce sesgos y errores del profesor que el rejection sampling mitiga solo parcialmente (los problemas que el profesor falla en greedy reciben 4 muestras adicionales, pero pueden quedar sin solucion valida).

## Enlaces

- Repositorio del adaptador: https://huggingface.co/yuriibobas/mamaylm-gemma-3-4b-uk-math5-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de problemas (Kmit Math 5, CC BY 4.0): no disponible como enlace directo en la informacion proporcionada
- Repositorio del homework (prompts en `hw4_utils.PROMPTS`): no disponible como enlace directo en la informacion proporcionada
- Unsloth: no disponible como enlace directo en la informacion proporcionada
- TRL: no disponible como enlace directo en la informacion proporcionada
