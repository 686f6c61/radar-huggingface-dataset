# SerjTv/CodeMage-4B

## Resumen

CodeMage-4B es un ajuste fino mediante QLoRA del modelo Qwen/Qwen3.5-4B (4.000 millones de parametros, licencia Apache-2.0) desarrollado por el usuario SerjTv. Su proposito es actuar como asistente de programacion en Python: aprende a ofrecer una explicacion breve en lenguaje natural del enfoque seguido y, a continuacion, la implementacion completa en un unico bloque de codigo. El repositorio distribuye unicamente el adaptador LoRA (adapter_model.safetensors), que debe combinarse con el modelo base mediante PEFT o cargarse directamente como adaptador.

El modelo resulta relevante por su enfoque de entrenamiento sin datos generados por OpenAI: parte de los problemas humanos de MBPP (CC-BY-4.0) y genera trazas de razonamiento concisas con el propio modelo base local, filtrandolas ejecutando los tests de MBPP. HumanEval (MIT) se emplea exclusivamente para evaluacion. Con solo 221 ejemplos verificados y 56 pasos de optimizacion, el adaptador logra 82,9% pass@1 en HumanEval, superando en 4,3 puntos porcentuales a la linea base Qwen3.5-4B bajo el mismo protocolo.

La arquitectura subyacente es hibrida Gated DeltaNet + atencion con compuertas, con contexto nativo de hasta 262.144 tokens y capacidad de vision-lenguaje unificada heredada del modelo base, aunque el adaptador se centra en generacion de codigo Python en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet + atencion con compuertas (heredada de Qwen3.5-4B); adaptador LoRA sobre capas lineales del modelo de lenguaje |
| Parametros totales | ~4.000 millones (modelo base); adaptador LoRA con ~21,2 millones de parametros entrenables (0,47% del total) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos en el modelo base; entrenamiento con secuencias de hasta 1.024 tokens |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; el adaptador se distribuye en safetensors, cuantificable posteriormente segun el modelo base |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); requiere fusion o carga conjunta con Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer hibrido que combina capas Gated DeltaNet con atencion con compuertas. El ajuste fino emplea QLoRA (4-bit NF4) con LoRA de rango 16, alpha 16 y dropout 0,05 sobre las capas lineales del modelo de lenguaje. El entrenamiento se realizo con PyTorch, Transformers v5, TRL SFTTrainer, PEFT, bitsandbytes y Unsloth sobre una unica NVIDIA GeForce RTX 2060 SUPER de 8 GB, con pico de VRAM asignada de 4,46 GB. En GPUs Turing las capas Gated DeltaNet se entrenaron en float32 porque float16 producia NaN en la retropropagacion.

El conjunto de entrenamiento consta de 221 ejemplos verificados derivados de MBPP: se extrajeron tareas a nivel de funcion, se convirtieron al formato de benchmark (firma de funcion inicial y docstring con descripcion y hasta dos aserciones de ejemplo) y se generaron respuestas candidatas localmente con el modelo base, pidiendole una explicacion breve de 2 a 4 frases seguida de la implementacion completa. Solo se conservaron las respuestas cuyo codigo superaba los tests de MBPP en un subproceso, descartando salidas mal formadas o excesivamente largas. La longitud de tokens de los ejemplos oscila entre 193 y 638, con mediana de 329. Se entrenaron 2 epocas con 56 pasos de optimizacion, acumulacion de gradiente 8, tasa de aprendizaje 8e-5, AdamW 8-bit paginado, programacion coseno, 5 pasos de calentamiento y decaimiento de peso 0,01. La perdida final de entrenamiento fue 0,091 en 18,9 minutos. El formato de chat es Qwen ChatML estandar con etiquetas think desactivadas y mascara de perdida sobre los tokens del prompt.

## Capacidades

- Generacion de codigo Python: produce implementaciones completas a partir de firmas de funcion y docstrings.
- Razonamiento breve previo a la solucion: explica el enfoque en 2 a 4 frases antes del bloque de codigo.
- Generacion de texto conversacional en formato ChatML.
- Razonamiento de un solo paso orientado a tareas de programacion a nivel de funcion.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking activo ni vision en el adaptador (aunque el modelo base es vision-lenguaje, el adaptador no lo explota).

## Casos de uso

- Asistencia de programacion en Python dentro de un IDE o plugin: el modelo recibe la firma de la funcion y el docstring, devuelve una explicacion concisa del enfoque y el codigo completo listo para extraer del bloque Python.
- Generacion de funciones a partir de especificaciones tipo docstring: util para prototipado rapido de utilidades y funciones auxiliares en proyectos pequenos.
- Educacion y aprendizaje de programacion: la explicacion breve previa al codigo ayuda a estudiantes a entender el enfoque antes de leer la implementacion.
- Evaluacion comparativa de tecnicas de ajuste fino: el repositorio incluye resultados por tarea en eval/humaneval_codemage_4b.jsonl, lo que lo convierte en referencia reproducible para estudiar QLoRA sobre modelos hibridos.
- Automatizacion de tareas de generacion de codigo con requisitos de licencia permisiva: al no emplear datos generados por OpenAI y distribuirse bajo Apache-2.0, encaja en entornos con restricciones de procedencia de datos.
- Integracion en pipelines de evaluacion de codigo: el formato de salida (razonamiento + bloque de codigo) permite extraer el codigo y ejecutarlo contra tests automaticos.

## Benchmarks y rendimiento

| Modelo | Formato de prompt | HumanEval pass@1 |
|---|---|---:|
| Qwen/Qwen3.5-4B instruct baseline (ejecucion de referencia original, max_new_tokens=384) | respuesta solo de codigo | 124/164 = 75,6% |
| Qwen/Qwen3.5-4B instruct baseline (reejecucion mismo protocolo, max_new_tokens=700) | respuesta solo de codigo | 129/164 = 78,7% |
| Qwen3.5-4B + LoRA, lr=1e-4, MBPP solo codigo (experimento descartado) | respuesta solo de codigo | 90/164 = 54,9% |
| CodeMage-4B (esta version), lr=8e-5, 2 epocas, max_new_tokens=700 | razonamiento breve + bloque de codigo | 136/164 = 82,9% |

La evaluacion usa decodificacion greedy (do_sample=False), prompt ChatML sin modo thinking, extraccion del codigo del bloque Python y comprobacion con los tests oficiales con tiempo limite de 10 segundos por tarea. Frente a la linea base con el mismo protocolo (max_new_tokens=700), CodeMage-4B resuelve 13 tareas adicionales y pierde 6 que antes pasaban, con una mejora neta de +4,3 puntos porcentuales (+7 tareas). Frente a la ejecucion de referencia original (max_new_tokens=384), la mejora es de +7,3 puntos porcentuales. Los resultados por tarea estan en eval/humaneval_codemage_4b.jsonl, eval/humaneval_base_qwen35_4b_m700.jsonl y eval/humaneval_base_qwen35_4b_m384.jsonl.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4.000 millones de parametros requiere aproximadamente 8-9 GB en float16, unos 4-5 GB en cuantizacion 4-bit y unos 3 GB en cuantizacion 4-bit con cuantizacion agresiva. El adaptador LoRA anade unos 85 MB en float16.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en produccion; RTX 4090 o RTX 3090 para desarrollo con holgura; RTX 2060 SUPER (8 GB) fue suficiente para el entrenamiento QLoRA con pico de 4,46 GB.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM usando cuantizacion 4-bit; en float16 completo requiere 12 GB o mas.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversion a GGUF), Ollama (tras conversion) y carga directa con Transformers + PEFT. Para el adaptador es necesario fusionarlo con el modelo base o cargarlo como adaptador PEFT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento completo requirio 18,9 minutos en una RTX 2060 SUPER para 56 pasos de optimizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeMage-4B | ~4.000 M (adaptador de ~21,2 M) | 262.144 tokens nativos | 82,9% (greedy, max_new_tokens=700) | Apache-2.0 | Hugging Face, adaptador PEFT |
| Qwen/Qwen3.5-4B instruct baseline | ~4.000 M | 262.144 tokens nativos | 78,7% (mismo protocolo) / 75,6% (referencia) | Apache-2.0 | Hugging Face |
| Qwen3.5-4B + LoRA lr=1e-4 (experimento descartado) | ~4.000 M | 262.144 tokens nativos | 54,9% | Apache-2.0 | No publicado como release |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente para tareas de programacion Python a nivel de funcion; su rendimiento en otros lenguajes o dominios no esta documentado.
- Entrenado con solo 221 ejemplos verificados, lo que limita la generalizacion a problemas fuera de la distribucion de MBPP.
- Solo soporta ingles segun la model card.
- Riesgo de alucinacion en APIs, librerias y firmas de funciones no presentes en los datos de entrenamiento.
- El prompt debe incluir al menos 700 tokens de generacion maxima (max_new_tokens) para que el modelo complete el razonamiento y el bloque de codigo; con menos puede truncarse la respuesta.
- El codigo debe extraerse del bloque Python antes de ejecutarse o evaluarse.
- El adaptador se distribuye separado del modelo base: es obligatorio fusionarlo o cargarlo con PEFT junto a Qwen/Qwen3.5-4B.
- No se documenta soporte de tool calling ni de modo thinking activo; el adaptador se entreno con enable_thinking=False.
- Aunque la licencia es Apache-2.0, se recomienda revisar THIRD_PARTY_NOTICES.md por las atribuciones de MBPP (CC-BY-4.0) y HumanEval (MIT).
- El modelo base Qwen3.5-4B es un modelo vision-lenguaje, pero el adaptador no ha sido entrenado para tareas de vision.
- En GPUs Turing, las capas Gated DeltaNet requieren float32 durante el entrenamiento para evitar NaN; esto afecta a quien quiera reproducir el ajuste fino.

## Enlaces

- Hugging Face: https://huggingface.co/SerjTv/CodeMage-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
- Resultados por tarea: eval/humaneval_codemage_4b.jsonl, eval/humaneval_base_qwen35_4b_m700.jsonl, eval/humaneval_base_qwen35_4b_m384.jsonl (en el repositorio)
- Atribuciones y licencias: THIRD_PARTY_NOTICES.md (en el repositorio)
