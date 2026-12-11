# QijiaHe/ADM-Decoder-4B-ALFWorld

## Resumen

ADM-Decoder-4B-ALFWorld es un adaptador LoRA de tipo action decision model (ADM) desarrollado por QijiaHe y el grupo RAIVNLab, disenado especificamente para el entorno ALFWorld de tareas de manipulacion de texto. El modelo no genera acciones directamente: recibe cinco acciones candidatas propuestas por un actor congelado (GiGPO-Qwen2.5-7B-Instruct-ALFWorld) y emite una seleccion estructurada en formato JSON (`{"selection": N}`, con N entre 1 y 5) indicando cual de las cinco debe ejecutarse. Este enfoque de seleccion sobre candidatos reduce el espacio de decision y aisla la funcion de critica o reranking del actor principal.

El adaptador se construye sobre Qwen/Qwen3.5-4B (revision 851bf6e8) mediante PEFT 0.18.1 y se entrena con 3.531 estados de entrenamiento y 410 de validacion etiquetados por GPT-6.1 Sol antes de la ejecucion, todos ellos provenientes del dataset ADM-ALFWorld-Data. La relevancia actual del modelo reside en su planteamiento como modulo de decision desacoplado: en lugar de ajustar el actor completo, se entrena un selector ligero que puede integrarse en pipelines de agentes sobre ALFWorld sin modificar el modelo que genera las acciones.

Con 37 descargas y 1 like en el momento de la consulta, se trata de un artefacto de investigacion publicado junto al paper *Action Decision Models for Computer Use* (arXiv:2612.11711). Su licencia Apache 2.0 y su formato de adaptador LoRA (0,3 GB) lo hacen ligero de distribuir, aunque su uso esta acotado al dominio ALFWorld y al esquema de cinco candidatos del actor GiGPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter (PEFT) sobre transformer Qwen3.5 (Qwen3_5ForConditionalGeneration) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones de Qwen3.5) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA; requiere el base Qwen/Qwen3.5-4B) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 acoplado a Qwen/Qwen3.5-4B en la revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a. La arquitectura subyacente es un transformer Qwen3.5 con soporte de procesador multimodal (Qwen3_5ForConditionalGeneration), aunque el adaptador se emplea exclusivamente para la tarea de seleccion de acciones en texto. El entrenamiento se realizo con learning rate 1e-4 durante 2 epocas, conservando el checkpoint con menor perdida de validacion. El adaptador se carga con PEFT 0.18.1 o superior y requiere una version de Transformers con soporte para Qwen3.5.

Los datos de entrenamiento provienen de ADM-ALFWorld-Data, con 3.531 estados de entrenamiento y 410 de validacion etiquetados por GPT-6.1 Sol antes de la ejecucion de la accion. Cada ejemplo contiene un historial de mensajes en formato chat y la respuesta del profesor (la seleccion correcta), que se excluye en inferencia mediante `row["messages"][:-1]`. La innovacion tecnica principal no esta en la arquitectura del adaptador sino en el esquema de decision: el actor congelado propone cinco candidatos y el ADM aprende a ordenar y seleccionar entre ellos, lo que convierte el problema de generacion de acciones en un problema de clasificacion de cinco clases condicionado al estado y a los candidatos.

## Capacidades

- Seleccion de acciones en ALFWorld: dado un estado y cinco candidatos propuestos por el actor GiGPO, emite `{"selection": N}` con N en 1..5.
- Salida estructurada JSON estricta, adecuada para parsing automatico en pipelines de agentes.
- Razonamiento de un solo paso sobre el estado del entorno (no multi-step por si mismo; el bucle lo gestiona el actor).
- Inferencia determinista con `do_sample=False` y `max_new_tokens=32`, disenada para baja latencia.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No soporta tool calling, function calling ni vision de forma nativa en este adaptador; hereda del base Qwen3.5 solo lo que el entrenamiento LoRA preserva, y la model card no documenta dichas capacidades.
- Modo thinking desactivado explicitamente en el ejemplo de uso (`enable_thinking=False`).

## Casos de uso

- Reranking de acciones en agentes ALFWorld: integrar el ADM como critica entre el actor GiGPO y el entorno para filtrar candidatos erroneos antes de ejecutarlos, reduciendo pasos fallidos en tareas de manipulacion de objetos.
- Evaluacion de politicas de agentes: usar el selector como juez automatico de las cinco propuestas de un actor para medir la calidad de la politica sin intervencion humana.
- Investigacion en action decision models: servir de linea base reproducible para comparar esquemas de seleccion (ADM) frente a generacion directa de acciones en ALFWorld.
- Destilacion de etiquetas de profesor: el adaptador se entreno con etiquetas de GPT-6.1 Sol; puede emplearse para estudiar como se transfiere la preferencia del profesor a un modelo de 4B.
- Pipelines de agentes con salida JSON: al devolver siempre `{"selection": N}`, encaja en sistemas que requieren respuestas parseables y deterministas sin postprocesado.
- Prototipado de bajo coste: con 0,3 GB de adaptador y un base de 4B, permite experimentar en una sola GPU consumer con cuantizacion del base (sujeto a validacion empirica).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 0,3 GB; el base Qwen3.5-4B en bfloat16 requiere aproximadamente 8-10 GB, por lo que el conjunto cabe en GPUs consumer de 12-16 GB (estimacion a partir del tamano del base; no confirmada en la model card).
- GPU recomendadas: no especificadas por el autor. Por tamano del base, una RTX 4090 (24 GB) o A100/H100 son holgadas; una RTX 3060 de 12 GB podria ser suficiente con el base en bfloat16, y con cuantizacion del base en 8 bits o 4 bits cabria en GPUs de 8 GB (no verificado).
- Despliegue: el ejemplo oficial usa Transformers + PEFT con `device_map={"": "cuda"}`, `attn_implementation="sdpa"` y `dtype=torch.bfloat16`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI con este adaptador.
- Latencia y throughput: no disponibles. La generacion esta acotada a `max_new_tokens=32` y `do_sample=False`, lo que sugiere una latencia baja por paso, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADM-Decoder-4B-ALFWorld | LoRA selector de acciones sobre Qwen3.5-4B | 4B (base) + adaptador | no disponible | apache-2.0 | Hugging Face (37 descargas) |
| GiGPO-Qwen2.5-7B-Instruct-ALFWorld | Actor RL para ALFWorld (Qwen2.5-7B) | 7B | no disponible | no disponible en la informacion | Hugging Face (langfeng01) |
| Qwen/Qwen3.5-4B | Modelo base generalista | 4B | no disponible | no disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento comparables entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Acotado al dominio ALFWorld y al esquema exacto de cinco candidatos del actor GiGPO; fuera de ese formato la salida no es fiable.
- Depende de un actor externo congelado; el adaptador no genera acciones por si mismo y su calidad esta condicionada a la de los candidatos propuestos.
- Entrenado con etiquetas de GPT-6.1 Sol, por lo que puede heredar sesgos y errores del profesor, especialmente en estados poco representados.
- Solo declara soporte de ingles.
- Riesgo de alucinacion en la seleccion: puede devolver un indice valido (1-5) que no corresponda a la accion optima; no hay calibracion de confianza documentada.
- El base Qwen3.5-4B y el actor GiGPO conservan sus terminos upstream y no se incluyen en el repositorio; el uso comercial del conjunto depende tambien de las licencias de esos modelos.
- No se documentan benchmarks, latencia ni evaluacion en produccion; tratarlo como artefacto de investigacion.
- La model card no especifica la longitud de contexto efectiva ni el comportamiento con historiales largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QijiaHe/ADM-Decoder-4B-ALFWorld
- Dataset de entrenamiento: https://huggingface.co/datasets/QijiaHe/ADM-ALFWorld-Data
- Paper: https://arxiv.org/abs/2612.11711
- Codigo: https://github.com/RAIVNLab/action-decision-models
- Coleccion Action Decision Models: https://huggingface.co/collections/zixianma/action-decision-models-6b131876ae64dcd96c2f4982
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Actor GiGPO: https://huggingface.co/langfeng01/GiGPO-Qwen2.5-7B-Instruct-ALFWorld
- Documentacion de Qwen3.5 en Transformers: https://huggingface.co/docs/transformers/model_doc/qwen3_5
