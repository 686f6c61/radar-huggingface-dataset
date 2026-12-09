# zbbwww23/uav-agent-qwen3-32b-cp4500

## Resumen

UAV Agent SFT Adapter es un adaptador LoRA (entrenado con QLoRA) construido sobre el modelo base Qwen3-32B de Alibaba Qwen, publicado por el usuario zbbwww23. Su proposito es especializar un LLM generico en tareas de control de vuelo dentro de un proyecto de validacion de sistemas multiagente para UAV (vehiculos aereos no tripulados), combinando function calling con razonamiento de multiples pasos y diagnostico de fallos.

El repositorio contiene unicamente los pesos del adaptador (134.336.800 bytes, unos 0,1 GB), la configuracion y los ficheros del tokenizer; no incluye los pesos del modelo base, que deben descargarse por separado desde Qwen/Qwen3-32B. El checkpoint seleccionado es el 4500, elegido entre tres candidatos LoRA de la misma familia mediante validacion formal en linea sobre una cohorte de 116 casos.

La relevancia del modelo radica en su enfoque de evaluacion cerrada: no se limita a medir exactitud de respuesta, sino la tasa de exito de bucles cerrados de control (0,9483), la precision detallada del agente (0,9955) y el F1 macro de diagnostico (0,9477), lo que lo hace interesante como caso de estudio de adaptacion de LLM a dominios de ingenieria con validacion operativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA/QLoRA sobre el modelo base |
| Parametros totales | 32B en el modelo base; adaptador de 134.336.800 bytes (aprox. 134 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-32B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; QLoRA implica entrenamiento en 4 bits, pero no se detalla el esquema de inferencia) |
| Idiomas soportados | no disponible |
| Licencia | other (se aplican las restricciones del modelo base Qwen3-32B) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-32B, un transformer decoder-only de 32.000 millones de parametros. El entrenamiento se realizo mediante QLoRA (LoRA con cuantizacion de 4 bits del modelo base), lo que permite ajustar el modelo con un coste de memoria muy inferior al de un fine-tuning completo. El repositorio solo incluye los pesos del adaptador, no los del modelo base, y se carga con la libreria PEFT junto con Transformers.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card remite al dataset publico uav-agent-sft-public, que contiene las particiones de entrenamiento, validacion y test, y al benchmark Mixed120 para las tareas de evaluacion estilo online. El checkpoint 4500 fue seleccionado entre tres candidatos LoRA de la misma familia mediante validacion formal en linea sobre 116 casos, lo que constituye la innovacion metodologica principal: seleccion de checkpoint guiada por metricas de bucle cerrado en lugar de solo perdida de validacion.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos orientado a tareas de agente.
- Function calling / tool calling para invocar funciones de control de vuelo y APIs del sistema UAV.
- Razonamiento agentico multi-paso con planificacion y ejecucion de secuencias de acciones.
- Diagnostico de fallos con explicaciones de soporte (explanation support accuracy de 1,0000 en la cohorte de validacion).
- Validacion en bucle cerrado de decisiones de control en un entorno simulado de vuelo.
- Capacidades multilingues: no disponibles en la informacion proporcionada (heredadas del modelo base, sin confirmar).
- No se documentan capacidades de vision, audio ni modo thinking especifico del adaptador.

## Casos de uso

- Validacion de control de vuelo multiagente: el adaptador puede recibir el estado de la aeronave y emitir llamadas a funciones de control (cambios de rumbo, altitud, velocidad) dentro de un bucle cerrado simulado, aprovechando su tasa de exito estricta del 94,83 % en la cohorte de validacion.
- Diagnostico de fallos en operaciones UAV: dado un conjunto de telemetrias y sintomas, el modelo genera diagnosticos con explicacion de soporte, adecuado por su F1 macro de 0,9477 en diagnostico.
- Orquestacion de enjambres de drones: como capa de razonamiento que traduce objetivos de mision en secuencias de llamadas a funciones para agentes de vuelo individuales.
- Pruebas automatizadas de sistemas de control: integracion en pipelines de CI/CD para generar y ejecutar casos de prueba de control de vuelo, validando respuestas contra el benchmark Mixed120.
- Asistente de operador de dron: conversacion multi-turno para consultar estado, planificar rutas y solicitar acciones, apoyandose en el soporte de tool calling.
- Investigacion en adaptacion de LLM a dominios de ingenieria: caso de referencia para estudiar seleccion de checkpoints mediante validacion en linea y evaluacion de bucles cerrados.
- Generacion de explicaciones auditables: el modelo produce justificaciones de sus decisiones de control, util para trazabilidad y revision humana en entornos regulados.

## Benchmarks y rendimiento

Resultados de la validacion en linea sobre 116 casos publicados en la model card:

| Metrica | Valor |
|---|---:|
| Tasa de exito estricta en bucle cerrado | 0,9483 |
| Precision detallada del agente | 0,9955 |
| Puntuacion compuesta detallada | 0,9814 |
| F1 macro de diagnostico | 0,9477 |
| Precision de soporte de explicacion | 1,0000 |
| Casos evaluados | 116 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 32B requiere aproximadamente 64 GB en FP16, unos 32 GB en cuantizacion de 8 bits y unos 18-20 GB en 4 bits; el adaptador anade unos 134 MB.
- GPU recomendadas: A100 80 GB o H100 para FP16; A100 40 GB, L40S o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) o RTX 3090 para cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion de 4 bits, con margen limitado para contexto largo.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previo fusionado del adaptador con el modelo base y conversion a GGUF), Ollama y Transformers + PEFT para carga directa del adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UAV Agent SFT Adapter (este) | 32B base + adaptador LoRA | no disponible | Control UAV, function calling | other (base Qwen3-32B) | Hugging Face, adaptador |
| Qwen3-32B (base) | 32B | no disponible | LLM generalista | licencia Qwen3 | Hugging Face, pesos completos |
| Qwen3-32B + LoRA generico de function calling | 32B base + adaptador | no disponible | Tool calling general | segun autor | Hugging Face, adaptadores |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en un dominio muy concreto (control de vuelo UAV) y puede degradar el rendimiento generalista del modelo base fuera de ese ambito.
- La validacion se realizo sobre solo 116 casos, una cohorte pequena que limita la significancia estadistica de las metricas reportadas.
- Riesgo de alucinacion en la generacion de explicaciones y diagnosticos, especialmente ante estados de vuelo no vistos durante el entrenamiento.
- No se documentan sesgos conocidos ni cobertura idiomatica; se heredan los del modelo base Qwen3-32B.
- La licencia "other" implica que se aplican las restricciones del modelo base Qwen3-32B; es necesario revisar sus terminos antes de cualquier uso comercial.
- El repositorio no incluye los pesos del modelo base ni el dataset completo (solo la version publica sin rutas internas ni respuestas privadas), lo que puede dificultar la reproduccion exacta del entrenamiento.
- No se detallan los hiperparametros de entrenamiento ni el esquema de cuantizacion recomendado para inferencia.
- Uso en produccion con aeronaves reales requiere validacion adicional y cumplimiento normativo; el modelo esta disenado para pruebas en simulacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zbbwww23/uav-agent-qwen3-32b-cp4500
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Dataset de entrenamiento publico: https://huggingface.co/datasets/zbbwww23/uav-agent-sft-public
- Benchmark Mixed120: https://huggingface.co/datasets/zbbwww23/uav-agent-mixed120-benchmark
