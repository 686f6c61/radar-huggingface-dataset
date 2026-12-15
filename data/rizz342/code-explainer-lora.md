# Rizz342/code-explainer-lora

## Resumen

`Rizz342/code-explainer-lora` es un adaptador LoRA de PEFT entrenado sobre el modelo base `Qwen/Qwen2.5-0.5B-Instruct` por el desarrollador Mohd Rizwan (RIZWAN1428). Su proposito es recibir un fragmento corto de codigo, principalmente funciones Python sencillas, y devolver una explicacion de una sola frase en ingles llano y preciso sobre lo que hace el codigo. No es un modelo completo, sino un adaptador de unos 2 MB que se carga sobre los pesos del modelo base.

El proyecto nace como ejercicio de aprendizaje de fine-tuning con LoRA/PEFT de principio a fin, y su utilidad practica es acotada: sirve como asistente ligero de explicacion de codigo en herramientas educativas o de documentacion. El adaptador se entreno con 50 ejemplos escritos a mano (version v1) y posteriormente con 85 ejemplos (v2, anadiendo datos generados con Groq), lo que elevo la similitud semantica media en un conjunto de test de 10 fragmentos de 0,724 a 0,840.

La relevancia de esta ficha es mas metodologica que de rendimiento: documenta un caso reproducible de fine-tuning LoRA sobre un modelo de 0,5B de parametros, con hiperparametros, datos y evaluacion explicitos, y con limitaciones declaradas por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only causal LM (Qwen 2.5 0.5B) + adaptador LoRA en proyecciones q_proj y v_proj |
| Parametros totales | No disponible para el adaptador; modelo base Qwen2.5-0.5B-Instruct (0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Parametros entrenables | ~540K (~0,1% del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso max length 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Tamano del adaptador | ~2 MB |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Descargas | 31 |
| Likes | 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo causal decoder-only de la familia Qwen 2.5, en su variante Instruct de 0,5B de parametros. La tecnica de adaptacion es LoRA con rango r=8, alpha=16, dropout=0,05 y modulos objetivo q_proj y v_proj de las capas de atencion. El objetivo de entrenamiento es prediccion del siguiente token sobre el texto de la explicacion, formateado con la plantilla de chat de Qwen (turno de usuario pidiendo explicar el codigo, turno de asistente con la explicacion de una frase) y tokenizado a una longitud maxima de 512.

El entrenamiento se realizo en fp16 mixed precision, con 3 epocas, batch size 4 y learning rate 2e-4, sobre una unica GPU NVIDIA T4 (Google Colab gratuito), con un tiempo de entrenamiento de aproximadamente 18 segundos. Los datos de entrenamiento son 50 pares escritos a mano de fragmentos Python y explicaciones de una frase en la version v1, ampliados a 85 pares en la v2 (anadiendo ejemplos generados con Groq). No se reporta uso de RLHF ni DPO; el ajuste es puramente supervisado sobre pares codigo-explicacion.

## Capacidades

- Generacion de explicaciones de una frase en ingles para fragmentos cortos de codigo, especialmente funciones Python sencillas.
- Salida concisa y ajustada al codigo: el fine-tuning reduce la verbosidad y la invencion de detalles respecto al modelo base.
- Generalizacion limitada a fragmentos no vistos durante el entrenamiento (evaluada con 10 ejemplos retenidos).
- Soporte de plantilla de chat de Qwen mediante `apply_chat_template`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso de forma fiable, segun el alcance declarado por el autor.
- No tiene capacidades de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue no disponible: solo ingles.

## Casos de uso

- Herramienta educativa de explicacion de codigo: integrar el adaptador en un cuaderno o interfaz de aprendizaje para que el estudiante pegue una funcion Python corta y reciba una frase que describa su comportamiento; el modelo esta entrenado especificamente para ese formato de salida.
- Asistente de documentacion ligero: generar descripciones de una linea para funciones pequenas en un pipeline de documentacion, aprovechando que el adaptador produce frases cortas y consistentes.
- Apoyo en revision de codigo: como primer paso de un asistente de code review que resume que hace un fragmento antes de que un revisor humano o un modelo mayor analice problemas de seguridad o rendimiento.
- Prototipado de fine-tuning LoRA: usar el repositorio y el cuaderno del autor como plantilla reproducible para entrenar adaptadores sobre modelos de 0,5B en una GPU T4 gratuita en menos de un minuto.
- Filtrado o etiquetado de fragmentos de codigo: clasificar rapidamente funciones sencillas por su proposito en pipelines de datos, con verificacion humana posterior.
- Demostracion de evaluacion semantica: emplear el esquema de similitud coseno con `all-MiniLM-L6-v2` como ejemplo de metrica para tareas de generacion de texto corto en talleres o cursos.
- No es adecuado para generacion de codigo, depuracion, revision de seguridad ni explicacion de bases de codigo extensas, segun el propio autor.

## Benchmarks y rendimiento

El autor reporta una evaluacion propia sobre 10 fragmentos Python retenidos, con similitud coseno entre embeddings de la explicacion generada y la de referencia (modelo `all-MiniLM-L6-v2`):

| Version | Ejemplos de entrenamiento | Similitud media |
|---|---|---|
| v1 | 50 (escritos a mano) | 0,724 |
| v2 | 85 (mano + generados con Groq) | 0,840 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 0,5B de parametros y el adaptador ~2 MB, por lo que la inferencia en fp16 cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento se realizo en una NVIDIA T4.
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU con cuantizacion del modelo base, aunque no se proporcionan datos de latencia.
- Opciones de despliegue: `transformers` + `peft` (procedimiento documentado por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros adaptadores o modelos de explicacion de codigo.

## Limitaciones y advertencias

- Entrenado con solo 50 ejemplos escritos a mano en la v1 y 85 en la v2: puede ser poco fiable con fragmentos mas largos, otros lenguajes distintos de Python o patrones poco habituales.
- Al ser un modelo de 0,5B, puede ocasionalmente producir explicaciones incorrectas o incompletas.
- Riesgo de alucinacion: el autor senala que el modelo base inventaba detalles no presentes en el codigo; el adaptador lo reduce, pero no lo elimina.
- Alcance restringido: no disenado para generar codigo, depurar, revisar seguridad ni explicar bases de codigo grandes.
- Solo ingles; no hay soporte multilingue declarado.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador depende del modelo base `Qwen/Qwen2.5-0.5B-Instruct`, cuyos terminos deben respetarse tambien.
- La evaluacion se basa en similitud semantica, que puede puntuar alto respuestas sutilmente incorrectas; el propio autor propone anadir un LLM-as-judge como siguiente paso.
- Proyecto de aprendizaje con 31 descargas y 0 likes: no hay evidencia de uso en produccion ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/Rizz342/code-explainer-lora
- Repositorio GitHub: https://github.com/RIZWAN1428/model-finetune-lora
- Cuaderno de entrenamiento: https://github.com/RIZWAN1428/model-finetune-lora/blob/main/code-explainer-lora.ipynb
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
