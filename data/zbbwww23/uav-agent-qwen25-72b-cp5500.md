# zbbwww23/uav-agent-qwen25-72b-cp5500

## Resumen

UAV Agent SFT Adapter es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen/Qwen2.5-72B-Instruct, desarrollado por el usuario zbbwww23 para un proyecto de validacion de control de vuelo de vehiculos aereos no tripulados (UAV) mediante agentes multiples. No se trata de un modelo completo, sino de un adaptador de aproximadamente 210 MB (0,2 GB en el repositorio) que requiere descargar por separado los pesos del modelo base de 72 000 millones de parametros. Su proposito es especializar al modelo en tareas de funcion-calling y razonamiento multi-paso dentro de un bucle cerrado de control de vuelo simulado.

El adaptador fue seleccionado entre tres candidatos LoRA de la misma familia mediante validacion online formal sobre un cohorte de 116 casos, con una tasa de exito estricto en bucle cerrado de 0,9483 y una precision detallada de agente de 0,9735. Estos resultados, junto con el F1 macro de diagnostico de 0,9477, indican que el ajuste esta orientado a la toma de decisiones operativas y a la emision de llamadas a funciones correctas en un entorno de agente, mas que a generacion de texto general.

La relevancia de esta ficha radica en que ejemplifica un patron creciente: adaptadores pequenos y especializados sobre modelos fundacionales grandes, con validacion empirica publicada y trazabilidad de pesos mediante hash SHA-256. Sin embargo, la documentacion publica es escasa en cuanto a composicion del dataset, hiperparametros de entrenamiento y detalles de la arquitectura del agente, lo que limita su reproducibilidad fuera del proyecto original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA) sobre transformer decoder-only Qwen2.5-72B-Instruct |
| Parametros totales | 72 000 millones (modelo base); adaptador de ~210 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | no disponible |
| Licencia | other (se aplican las restricciones del modelo base Qwen2.5-72B-Instruct) |
| Formato de pesos | safetensors (adaptador PEFT); el base en safetensors |
| Tamano del repositorio | 0,2 GB |
| Checkpoint seleccionado | Qwen2.5-72B/checkpoint-5500 |
| Hash SHA-256 del adaptador | 439189009bf3b7605ff169960f5e484fcaa2fde9c17e181acb4ab3c3f67c8d33 |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-72B-Instruct, un transformer decoder-only denso de 72 000 millones de parametros. El ajuste se realizo mediante LoRA con cuantizacion QLoRA, segun las etiquetas del repositorio, lo que permite entrenar el adaptador con un coste de memoria muy inferior al de un fine-tuning completo. El repositorio incluye unicamente los pesos del adaptador, la configuracion PEFT y los ficheros del tokenizer; los pesos del modelo base no se distribuyen.

El entrenamiento se enmarca en un proyecto de validacion de control de vuelo de UAV con agentes multiples. El autor indica que el checkpoint-5500 fue seleccionado entre tres candidatos LoRA de la misma familia evaluados sobre el mismo cohorte de validacion online de 116 casos. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El dataset publico asociado (uav-agent-sft-public) contiene los splits de entrenamiento, validacion y prueba, y existe un benchmark separado (Mixed120) con tareas de evaluacion de estilo online. La innovacion tecnica destacable es el uso de validacion online formal en bucle cerrado como criterio de seleccion de checkpoint, en lugar de metricas estaticas de validacion.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen2.5-72B-Instruct.
- Function calling y tool calling, especializado para el dominio de control de vuelo de UAV.
- Razonamiento multi-paso en el contexto de un agente que opera en bucle cerrado con un simulador o entorno de validacion.
- Diagnostico de fallos y explicacion de decisiones, con una precision de soporte de explicacion de 0,8276 en la validacion online.
- Capacidades multilingues: no disponibles de forma especifica para el adaptador; dependen del modelo base.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion proporcionada.

## Casos de uso

- Validacion de politicas de control de vuelo en simulacion: el adaptador emite llamadas a funciones de control y recibe observaciones del simulador, permitiendo evaluar la tasa de exito en bucle cerrado (0,9483) antes de desplegar en hardware real.
- Agente de diagnostico de incidencias en UAV: dado un conjunto de telemetrias y eventos, el modelo identifica la causa probable y genera una explicacion, apoyandose en el F1 macro de diagnostico de 0,9477.
- Automatizacion de pruebas de regresion de agentes: el adaptador puede integrarse en pipelines que ejecutan el benchmark Mixed120 para detectar regresiones en la precision de agente tras cambios en el entorno.
- Asistente de operador de dron en mision: conversaciones multi-turno donde el operador consulta el estado de la mision y el modelo propone acciones concretas mediante function calling.
- Generacion de secuencias de comandos de vuelo: el modelo traduce instrucciones en lenguaje natural a llamadas de funcion estructuradas para el sistema de control.
- Evaluacion comparativa de adaptadores: sirve como referencia para comparar tres candidatos LoRA sobre el mismo cohorte, tal como hizo el autor, en proyectos de seleccion de checkpoint basada en validacion online.

## Benchmarks y rendimiento

Resultados de validacion online publicados por el autor sobre 116 casos:

| Metrica | Valor |
|---|---:|
| Tasa de exito estricto en bucle cerrado | 0,9483 |
| Precision detallada de agente | 0,9735 |
| Puntuacion compuesta detallada | 0,9660 |
| F1 macro de diagnostico | 0,9477 |
| Precision de soporte de explicacion | 0,8276 |
| Casos evaluados | 116 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 72 000 millones de parametros requiere aproximadamente 145 GB en FP16, unos 75 GB en cuantizacion de 8 bits y unos 40 GB en cuantizacion de 4 bits; el adaptador anade ~210 MB.
- GPU recomendadas: multiples A100 80 GB, H100 80 GB o configuraciones multi-GPU con tensor parallelism para FP16; una sola A100 80 GB puede alojar el base en 8 bits.
- Cabe en GPU de consumo: no en FP16 ni 8 bits; en cuantizacion de 4 bits puede requerir mas de 24 GB, por lo que no es viable en una RTX 4090 de 24 GB sin offloading a CPU o sin cuantizaciones agresivas.
- Opciones de despliegue: transformers con PEFT, vLLM con soporte de adaptadores LoRA, TGI, llama.cpp u Ollama si se dispone de una version GGUF del base y se fusiona el adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UAV Agent SFT Adapter (este) | 72B base + LoRA | no disponible | Agente UAV y function calling | other (base Qwen) | Hugging Face, 37 descargas |
| Qwen2.5-72B-Instruct | 72B | no disponible | Instruccion general | Qwen license | Hugging Face, ampliamente usado |
| Adaptadores LoRA de dominio publico | variable | variable | Especializacion vertical | variable | Hugging Face |

La comparativa con alternativas especificas de dominio UAV no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La documentacion publica no detalla la composicion del dataset ni los hiperparametros de entrenamiento, lo que dificulta la reproducibilidad.
- El adaptador esta especializado en un dominio muy concreto (control de vuelo de UAV); su rendimiento fuera de ese contexto no esta validado y probablemente degrade respecto al modelo base.
- La validacion se realizo sobre solo 116 casos, un tamano muestral limitado que puede no capturar la variabilidad de escenarios reales.
- La licencia "other" implica que se aplican las restricciones del modelo base Qwen2.5-72B-Instruct; es necesario revisar dicha licencia antes de cualquier uso comercial.
- Riesgo de alucinacion inherente al modelo base, especialmente en la generacion de explicaciones (precision de soporte de explicacion de 0,8276, inferior al resto de metricas).
- No se documentan sesgos conocidos ni evaluaciones de seguridad especificas para este adaptador.
- El autor no publica informacion sobre idiomas soportados ni sobre el comportamiento del adaptador en lenguas distintas del ingles.
- El repositorio tiene un numero muy bajo de descargas (37) y ningun "like", lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/zbbwww23/uav-agent-qwen25-72b-cp5500
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct
- Dataset de entrenamiento publico: https://huggingface.co/datasets/zbbwww23/uav-agent-sft-public
- Benchmark Mixed120: https://huggingface.co/datasets/zbbwww23/uav-agent-mixed120-benchmark
