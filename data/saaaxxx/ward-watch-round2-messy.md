# saaaxxx/ward-watch-round2-messy

## Resumen

Ward Watch Round 2 messy es un adaptador LoRA de rango 64 publicado por el usuario saaaxxx sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Se trata de un artefacto de investigación creado para la competición White Circle Halo (`ft-hf`), entrenado con la herramienta Halo sobre una única GPU H200 y guardado en el checkpoint-96 del trabajo de Hugging Face `6b15d4f05f905d980062c2ba2`. El adaptador está pensado para tareas de seguimiento de registros clínicos («ward watch») con trayectorias sintéticas de uso de herramientas, no como modelo de propósito general.

El entrenamiento se realizó sobre 1.536 trayectorias sintéticas de tool calling puntuadas por un motor de reglas, con perturbaciones de redacción en 460 filas. Los resultados reportados por el autor muestran un comportamiento muy dependiente de la plantilla: 52/54 pares estrictos superados en dev «messy» bajo cada prompt, pero solo 13/54 en dev «plain» y 5/54 en dev «careful» fuera de plantilla. El autor advierte explícitamente de que no es un artefacto para uso clínico.

La relevancia de esta ficha es limitada y de carácter metodológico: sirve para ilustrar cómo un adaptador LoRA pequeño puede sobreajustarse a la distribución de entrenamiento y degradarse fuera de plantilla, un fenómeno relevante para quien evalúe fine-tuning con datos sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA rango 64; el modelo base Qwen3-4B-Instruct-2507 tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 64 |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 (revision cdbee75f17c01a7cc42f958dc650907174af0554) |
| Tamano del repo | 0,3 GB |
| Libreria | peft |
| Hardware de entrenamiento | 1x NVIDIA H200 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 aplicado sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros. No se modifican los pesos del modelo base: el repositorio contiene únicamente los pesos del adaptador en formato safetensors, que deben cargarse con PEFT sobre la revisión concreta del modelo base indicada por el autor.

El entrenamiento se realizó con la herramienta Halo sobre una GPU H200, partiendo del checkpoint-96 del trabajo `6b15d4f05f905d980062c2ba2`. El conjunto de datos consistió en 1.536 trayectorias sintéticas de uso de herramientas puntuadas por un motor de reglas, con perturbación de la redacción de notas en 460 filas. No se documentan en la información disponible detalles sobre número de tokens, composición del dataset, ni si hubo RLHF o DPO. La etiqueta `synthetic-data` confirma el origen sintético de los datos.

## Capacidades

- Seguimiento de registros clínicos («ward watch») sobre trayectorias con uso de herramientas, según el propósito declarado del autor.
- Tool calling / function calling en el contexto de las trayectorias sintéticas de entrenamiento.
- Razonamiento multi-paso limitado al formato de plantilla visto en entrenamiento (dev «messy»).
- Capacidades generales de generación de texto, código y matemáticas heredadas del modelo base Qwen3-4B-Instruct-2507, no evaluadas específicamente en este adaptador.
- Capacidades multilingües: no documentadas para el adaptador; dependen del modelo base.
- No se documentan modos especiales (thinking, visión, audio) en la información disponible.

## Casos de uso

- Investigación sobre sobreajuste a plantilla: el adaptador permite estudiar cómo un LoRA entrenado con datos sintéticos rinde bien en dev «messy» (52/54) y se degrada fuera de plantilla (13/54 y 5/54), útil para diseñar protocolos de evaluación de fine-tuning.
- Reproducción de benchmarks de la competición Halo: sirve para replicar la evaluación Round 2 reportada por el autor sobre el checkpoint-96.
- Análisis de sensibilidad a perturbaciones de redacción: las 460 filas perturbadas permiten estudiar robustez frente a variaciones de texto en notas clínicas sintéticas.
- Estudio de trayectorias de tool calling con puntuación por motor de reglas: útil para comparar estrategias de anotación automática frente a anotación humana.
- Docencia y formación en evaluación de modelos: ejemplo de artefacto con resultados reportados y advertencia explícita de no uso clínico.
- No se recomienda su uso en producción clínica ni en atención al cliente real, dado el bajo rendimiento fuera de plantilla y la ausencia de licencia declarada.

## Benchmarks y rendimiento

| Evaluacion | Resultado reportado |
|---|---|
| Dev «messy», pares estrictos (por prompt) | 52/54 |
| Dev «plain», pares estrictos (por prompt) | 13/54 |
| Dev «careful», fuera de plantilla (pares estrictos) | 5/54 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; el adaptador pesa 0,3 GB y se suma al modelo base de 4B, que en fp16 requiere aproximadamente 8 GB y en cuantización de 4 bits alrededor de 2,5-3 GB.
- GPU recomendadas: el autor entrenó en una H200; para inferencia basta con una GPU consumer con suficiente VRAM para el modelo base.
- Cabe en GPU consumer: previsiblemente sí en RTX 3090, RTX 4090 y similares con 16-24 GB en fp16, o en GPUs de 8 GB con cuantización del modelo base.
- Opciones de despliegue: PEFT + Transformers; el adaptador puede fusionarse con el modelo base para su uso en vLLM, TGI o llama.cpp tras conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ward Watch Round 2 messy (este) | LoRA r64 sobre 4B | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Adaptadores LoRA genéricos sobre Qwen3-4B | variable | heredado del base | variable | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El propio autor declara que es un artefacto de benchmark de investigación y no apto para uso clínico.
- Rendimiento muy dependiente de la plantilla: 52/54 en dev «messy» frente a 13/54 en «plain» y 5/54 en «careful» fuera de plantilla.
- No reconoce de forma fiable lecturas sustituidas en las notas ni revisiones anteriores a un conjunto de observaciones más reciente.
- Entrenado con datos sintéticos (1.536 trayectorias), lo que puede introducir sesgos del motor de reglas que las puntuó.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas soportados no documentados.
- Riesgo de alucinación no evaluado en la información disponible.
- Sin descargas ni likes en el momento de la consulta; sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/saaaxxx/ward-watch-round2-messy
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio PEFT: https://github.com/huggingface/peft
