# xl544/engagementrl-qwen2.5-7b-userlm

## Resumen

EngagementRL tutor es un ajuste fino del modelo Qwen2.5-7B-Instruct orientado a la tutoria matematica multi-turno. Lo desarrolla el usuario xl544 y se describe en el articulo "Optimizing Tutor LLMs for Pedagogy While Maintaining Student Engagement". El modelo parte de la base instructiva de Qwen y se entrena con aprendizaje por refuerzo multi-turno (GRPO) para que actue como tutor de matematicas frente a un estudiante simulado (UserLM-8b) que puede perder el interes y abandonar la conversacion.

La innovacion central es la funcion de recompensa: combina una senal de aprendizaje del estudiante, evaluada turno a turno y anulada cuando el tutor revela directamente la respuesta, con un termino de engagement basado en la probabilidad de que el estudiante permanezca en la conversacion. El peso del termino de engagement es w = 0.25. Los problemas de entrenamiento proceden de Big-Math y el checkpoint publicado es el de mejor recompensa de validacion (paso 260).

Es relevante porque aborda un problema practico poco tratado en tutoria con LLM: mantener la motivacion del alumno sin sacrificar rigor pedagogico. El modelo conserva la arquitectura y el contexto de Qwen2.5-7B-Instruct y se distribuye en formato safetensors compatible con transformers y vLLM. El repositorio ocupa 15,2 GB y acumula 106 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino de Qwen/Qwen2.5-7B-Instruct |
| Parametros totales | 7,6 mil millones aproximadamente (repo de 15,2 GB en safetensors; el dato de safetensors del Hub aparece como 333.312, no fiable) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser safetensors admite cuantizacion posterior a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados de Qwen2.5, multilingue en origen) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-7B-Instruct, un transformer decoder-only con atencion por grupos de consultas (GQA) y RoPE, sin cambios estructurales respecto al modelo base. El entrenamiento utiliza GRPO (Group Relative Policy Optimization) en regimen multi-turno: el tutor interactua con un estudiante simulado, UserLM-8b, que puede abandonar la conversacion, y la politica se optimiza frente a una recompensa compuesta.

La recompensa combina dos terminos. El primero mide el aprendizaje del estudiante turno a turno y se anula en los turnos en que el tutor entrega la respuesta directamente, lo que penaliza el atajo pedagogico. El segundo es un termino de engagement que estima la probabilidad de que el estudiante permanezca en la conversacion, ponderado con w = 0.25. Los problemas de entrenamiento provienen de Big-Math. El checkpoint publicado corresponde al paso 260, seleccionado por mejor recompensa de validacion. El prompt de sistema usado en entrenamiento se distribuye en el archivo `teacher_prompt.jinja`, con campos `problem` y, opcionalmente, `reference_solution`.

## Capacidades

- Generacion de texto conversacional multi-turno con el template de chat estandar de Qwen2.5.
- Tutoria matematica guiada por pasos, con enfasis en no revelar la respuesta de forma directa.
- Razonamiento matematico sobre problemas de nivel Big-Math.
- Mantenimiento del engagement del interlocutor mediante estrategias aprendidas por refuerzo.
- Ajuste al prompt de sistema de tutoria proporcionado (`teacher_prompt.jinja`).
- Compatibilidad con transformers y vLLM; etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso mas alla de la tutoria: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Tutoria matematica interactiva: el modelo gestiona dialogos de varios turnos con un alumno, dosificando pistas y comprobaciones en lugar de dar la solucion, gracias al entrenamiento con penalizacion por revelar la respuesta.
- Plataformas de aprendizaje adaptativo: puede integrarse como motor de dialogo en un sistema que presenta problemas de Big-Math y evalua el progreso del estudiante turno a turno.
- Asistentes de refuerzo escolar: el termino de engagement aprendido ayuda a sostener la conversacion con alumnos propensos a abandonar, reformulando y motivando sin perder el hilo pedagogico.
- Generacion de dialogos de tutoria sinteticos: util para crear datos de entrenamiento o evaluacion de otros tutores, con el prompt de sistema y las soluciones de referencia como entrada.
- Investigacion en RL para LLM: sirve como punto de partida reproducible para estudiar funciones de recompensa con terminos de engagement y penalizacion pedagogica.
- Evaluacion de pedagogia: permite comparar estrategias de tutoria midiendo aprendizaje y retencion del estudiante simulado en entornos controlados.
- Despliegue en produccion con vLLM: al ser un modelo de 7B en safetensors, puede servirse con el template de chat de Qwen2.5 en infraestructura estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 15-16 GB de pesos, mas cache KV; se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB; en 4 bits, aproximadamente 4-5 GB (estimaciones por tamano, no verificadas en la informacion proporcionada).
- GPU recomendadas: A100 40/80 GB, H100, L40S para servicio concurrente; RTX 4090 (24 GB) para FP16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 en FP16 y en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: transformers, vLLM (soporte indicado en la model card), TGI (etiqueta en el Hub); llama.cpp u Ollama requeririan conversion a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EngagementRL tutor (este modelo) | ~7,6B | no disponible | Tutoria matematica con RL multi-turno (GRPO) | no disponible | Hugging Face, safetensors |
| Qwen/Qwen2.5-7B-Instruct | ~7,6B | no disponible en la informacion | Instructivo general | no disponible en la informacion | Hugging Face |
| UserLM-8b | ~8B | no disponible | Estudiante simulado para entrenamiento | no disponible en la informacion | Referenciado en la model card |
| Otros tutores matematicos ajustados | no disponible | no disponible | Tutoria | no disponible | no disponible |

La comparacion cuantitativa de rendimiento con alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado en tutoria matematica: su comportamiento fuera de ese dominio puede degradarse respecto al Qwen2.5-7B-Instruct original.
- Depende del prompt de sistema de entrenamiento (`teacher_prompt.jinja`); usarlo con otro formato puede alterar el estilo pedagogico aprendido.
- Riesgo de alucinacion en pasos matematicos y soluciones, inherente a los modelos de 7B; conviene validar con soluciones de referencia.
- Sesgos: no documentados en la informacion proporcionada; hereda los del modelo base y los del corpus Big-Math.
- Licencia no disponible: no puede confirmarse el uso comercial sin consultar al autor.
- Idiomas soportados no declarados: aunque el modelo base es multilingue, el ajuste se ha realizado presumiblemente en ingles (Big-Math), lo que puede reducir el rendimiento en castellano.
- Entrenado contra un estudiante simulado concreto (UserLM-8b); el engagement aprendido puede no transferir a estudiantes reales.
- Checkpoint unico (paso 260): no se ofrecen variantes intermedias ni configuraciones alternativas de w.
- Sin datos de benchmarks publicados que permitan avalar el rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xl544/engagementrl-qwen2.5-7b-userlm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Articulo referenciado: "Optimizing Tutor LLMs for Pedagogy While Maintaining Student Engagement" (enlace no disponible en la informacion proporcionada)
- Dataset Big-Math: no disponible en la informacion proporcionada
- UserLM-8b: no disponible en la informacion proporcionada
