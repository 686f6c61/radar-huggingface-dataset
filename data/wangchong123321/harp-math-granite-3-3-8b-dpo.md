# wangchong123321/HARP-Math-Granite-3.3-8B-DPO

## Resumen

HARP-Math-Granite-3.3-8B-DPO es un ajuste fino por DPO (Direct Preference Optimization) sobre el modelo base IBM Granite-3.3-8B-Base, orientado especificamente a la generacion de problemas de matematicas de bachillerato en el sistema educativo chino. El modelo forma parte del proyecto HARP-Math y ha sido desarrollado por el usuario wangchong123321. Su proposito no es resolver problemas matematicos, sino generar enunciados nuevos a partir de cuatro restricciones de condicion: punto de conocimiento, dificultad, competencia matematica y categoria de tarea MATH.

La cadena de entrenamiento parte del checkpoint base de IBM, pasa por un SFT mixto con 25.021 ejemplos y culmina en este ajuste DPO con 1.500 pares de preferencia. Los pesos se distribuyen fusionados en precision completa bf16, listos para cargarse con transformers. El modelo tiene 8.170.835.968 parametros y una licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual reside en el nicho: la generacion condicionada de problemas matematicos con formato estructurado (enunciado, desarrollo y respuesta, cerrados con el marcador de fin de proposicion) es una tarea poco cubierta por los modelos generalistas, y este checkpoint la aborda con un pipeline de preferencias documentado y auditable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia IBM Granite 3.3) |
| Parametros totales | 8.170.835.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos distribuidos en bf16; entrenamiento con LoRA 4bit NF4 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del backbone IBM Granite-3.3-8B-Base, un transformer decoder-only de 8.170 millones de parametros. Sobre esa base se aplico primero un SFT mixto de HARP-Math con 25.021 ejemplos y despues un ajuste DPO con 1.500 pares de preferencia. Cada par se construye bajo la misma condicion de proposicion: la respuesta elegida (chosen) es la version revisada que cumple los criterios, y la rechazada (rejected) es un candidato defectuoso del conjunto original. Los conjuntos de condiciones son propios de cada backbone y difieren entre los tres modelos del proyecto.

La configuracion del DPO es LoRA con r=16 y alpha=32 sobre cuantizacion 4bit NF4, beta=0.1, perdida sigmoide y pref_ftx=0. Se entreno con learning rate 1e-6 durante una epoca, 188 pasos en total, en una unica A100 de 40 GB en 31 minutos y 26 segundos. La perdida de entrenamiento final fue 0.5205 (0.4023 en el ultimo paso) y la precision de recompensa alcanzo 1.0, lo que indica separacion perfecta entre pares en el conjunto de entrenamiento. Los pesos resultantes se fusionaron a bf16 completo para su distribucion.

## Capacidades

- Generacion de problemas de matematicas de bachillerato chino condicionados por cuatro ejes: punto de conocimiento, dificultad, competencia matematica y categoria de tarea MATH.
- Salida estructurada en tres bloques (enunciado, desarrollo y respuesta) con cierre mediante el marcador de fin de proposicion.
- Generacion de texto conversacional segun la plantilla de dialogo Granite 3.
- Ajuste fino por preferencias que favorece enunciados bien formados y matematicamente coherentes frente a candidatos defectuosos.
- Capacidad multilingue limitada al chino segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de bancos de ejercicios para docentes: dado un punto de conocimiento y un nivel de dificultad, el modelo produce problemas nuevos con desarrollo y respuesta, reduciendo el trabajo manual de elaboracion de material.
- Evaluacion adaptativa: un sistema puede solicitar problemas de una categoria MATH concreta y una dificultad determinada para construir tests personalizados por alumno.
- Aumento de datos para entrenamiento: los enunciados generados y validados pueden alimentar pipelines de modelos de resolucion matematica o de correccion automatica.
- Plataformas de practica con restricciones curriculares: el condicionamiento por competencia matematica permite alinear los ejercicios con el temario oficial chino.
- Investigacion en generacion condicionada: el pipeline SFT + DPO documentado y el conjunto de evaluacion de cinco candidatos con siete dimensiones sirven como referencia reproducible para estudiar preferencias en tareas de generacion estructurada.
- Prototipado de asistentes educativos en chino: con temperature 0.8 y max_new_tokens 4096, el modelo puede integrarse en flujos conversacionales que pidan ejercicios bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,3 GB solo para pesos, mas memoria para el contexto y el cache KV; en la practica se recomienda al menos 24 GB.
- Cuantizacion en 8 bits: entorno a 8-9 GB de pesos; en 4 bits: entorno a 4-5 GB, aunque no se distribuyen pesos pre-cuantizados en el repositorio.
- GPU recomendadas: A100 40 GB u 80 GB para bf16 sin compromisos; RTX 4090 (24 GB) suficiente para bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en bf16; en GPUs de 12-16 GB requeriria cuantizacion.
- Opciones de despliegue: transformers (soporte nativo documentado), vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF (no se proporcionan pesos GGUF).
- Latencia y throughput: no disponibles. El entrenamiento DPO completo se ejecuto en 31 minutos sobre una A100 40 GB, dato que no informa directamente del rendimiento en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Granite-3.3-8B-DPO | 8,17 B | no disponible | Generacion de problemas matematicos (zh) | Apache 2.0 | Hugging Face, ModelScope |
| IBM Granite-3.3-8B-Base | 8,17 B | no disponible | Base generalista multilingue | Apache 2.0 | Hugging Face |
| Qwen3-8B (referencia del proyecto) | 8 B | no disponible | Base generalista, usado como backbone hermano en HARP-Math | no disponible | Hugging Face, ModelScope |

La comparacion con alternativas especificas de generacion de problemas matematicos en chino no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para generar problemas de matematicas de bachillerato chino bajo condiciones; no es un modelo de resolucion matematica general y su uso fuera de ese dominio degradara la calidad.
- El filtrado de preferencias depende de un juez externo (qwen-plus) con siete dimensiones, lo que introduce ruido de evaluacion; la propia model card lo reconoce.
- El soporte de idiomas se limita al chino; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Riesgo de alucinacion en el desarrollo y la respuesta de los problemas generados: el formato estructurado no garantiza correccion matematica, por lo que se recomienda validacion automatica o humana antes de su uso en produccion.
- La longitud de contexto no esta especificada, lo que dificulta planificar conversaciones largas o generaciones con mucho contexto acumulado.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base hereda las condiciones de IBM Granite; conviene revisar la licencia del backbone antes de desplegarlo.
- El repositorio tiene solo 126 descargas y ningun like, sin senales de validacion por parte de la comunidad; la madurez y robustez del checkpoint no estan contrastadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Granite-3.3-8B-DPO
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-base
- Repositorio en ModelScope: https://www.modelscope.cn/models/tjnu_edu_community/harp-math-granite-dpo-8B
- Dataset de pares de preferencia: https://www.modelscope.cn/datasets/tjnu_edu_community/HARP-Math-Dataset_qwen3-8B
- Tabla de auditoria de evaluacion DPO: https://huggingface.co/datasets/wangchong123321/HARP-Math-DPO-1500/blob/main/review/audit/granite_1500.csv
