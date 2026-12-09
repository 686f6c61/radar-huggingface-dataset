# zbbwww23/uav-agent-glm4-32b-cp5500

## Resumen
El repositorio `zbbwww23/uav-agent-glm4-32b-cp5500` contiene un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `zai-org/GLM-4-32B-0414`, desarrollado por el usuario zbbwww23 para un proyecto de validacion de control de vuelo multi-agente de UAV (drones). No es un modelo completo, sino un adaptador de ajuste fino supervisado (SFT) que especializa al GLM-4-32B en tareas de agente con function calling dentro del dominio de la aeronautica no tripulada.

El checkpoint seleccionado (checkpoint-5500) se eligio mediante validacion formal online sobre una cohorte de 116 casos, comparandolo con otros dos candidatos LoRA de la misma familia. Los resultados reportados por el autor son notables en ese conjunto: tasa de exito estricto en bucle cerrado de 0,9483, precision detallada de agente de 0,9895, F1 macro de diagnostico de 0,9477 y precision de soporte de explicacion de 1,0000.

Es relevante para desarrolladores que trabajan en agentes de dominio especifico con modelos de 32B y quieran reaprovechar un adaptador ya validado para tareas de control y diagnostico de sistemas UAV. El adaptador pesa aproximadamente 122 MB y no incluye los pesos del modelo base, que deben descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (GLM-4-32B-0414) |
| Parametros totales | No disponible (el adaptador LoRA pesa 122.042.976 bytes; el base es 32B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base GLM-4-32B-0414) |
| Tipos de cuantizacion | QLoRA en entrenamiento; cuantizacion de inferencia no especificada |
| Idiomas soportados | No disponible |
| Licencia | other (se aplican las restricciones del modelo base GLM-4-32B-0414) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El adaptador se entrena sobre `zai-org/GLM-4-32B-0414`, un transformer decoder-only de 32.000 millones de parametros de la familia GLM-4. El ajuste se realiza con LoRA y QLoRA (cuantizacion del base durante el entrenamiento), lo que permite especializar el modelo sin reentrenar todos los pesos. El repositorio incluye unicamente los pesos del adaptador, la configuracion PEFT y los ficheros del tokenizer; los pesos del base no se distribuyen.

El entrenamiento se orienta a tareas de agente con function calling en el dominio UAV: el modelo debe interpretar instrucciones, invocar herramientas de control de vuelo y producir diagnosticos y explicaciones. La seleccion del checkpoint final se hizo mediante validacion online sobre 116 casos, comparando tres candidatos LoRA de la misma familia sobre la misma cohorte. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades
- Generacion de texto conversacional orientada a tareas de agente.
- Function calling / tool calling para invocar herramientas de control de vuelo UAV.
- Razonamiento multi-paso dentro de un bucle cerrado de validacion (closed-loop).
- Diagnostico de fallos con F1 macro de 0,9477 en la cohorte de validacion.
- Generacion de explicaciones de soporte a la decision (precision de 1,0000 en la cohorte reportada).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso
- Validacion de control de vuelo multi-agente: el adaptador esta entrenado para interpretar el estado del sistema UAV, invocar herramientas de control y emitir diagnosticos; encaja directamente en pipelines de prueba de bucle cerrado como el descrito en la model card.
- Diagnostico automatico de fallos en flotas de drones: el modelo produce diagnosticos con F1 macro de 0,9477 sobre la cohorte de validacion, lo que lo hace util para triaje y asistencia a operadores.
- Generacion de explicaciones auditables: con precision de soporte de explicacion de 1,0000 en la cohorte reportada, puede emplearse para justificar decisiones de control ante revisores humanos.
- Asistente de operaciones UAV con function calling: integrado en un orquestador de agentes, el modelo puede encadenar llamadas a herramientas de telemetria, planificacion de ruta y comprobaciones de seguridad.
- Evaluacion de politicas de control en simulacion: el adaptador puede actuar como agente de referencia en entornos simulados antes de desplegar en hardware real.
- Prototipado rapido de agentes de dominio especifico: al ser un adaptador LoRA sobre GLM-4-32B, se puede cargar con PEFT y sustituir por otros adaptadores sin cambiar la infraestructura de inferencia.
- Investigacion en SFT con QLoRA para dominios tecnicos: el repositorio y el dataset publico asociado sirven como referencia reproducible para experimentos de ajuste fino en dominios verticales.

## Benchmarks y rendimiento
Resultados reportados por el autor en validacion online sobre 116 casos:

| Metrica | Valor |
|---|---:|
| Tasa de exito estricto en bucle cerrado | 0,9483 |
| Precision detallada de agente | 0,9895 |
| Puntuacion compuesta detallada | 0,9771 |
| F1 macro de diagnostico | 0,9477 |
| Precision de soporte de explicacion | 1,0000 |
| Casos evaluados | 116 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el adaptador en si ocupa unos 122 MB, pero requiere cargar el modelo base GLM-4-32B-0414; en FP16 el base ronda los 64 GB de VRAM, y en cuantizacion de 4 bits aproximadamente 16-20 GB (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: A100 80 GB o H100 para FP16; RTX 4090 (24 GB) o A6000 (48 GB) para cuantizacion de 4-8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 o superiores con cuantizacion agresiva, aunque la informacion disponible no confirma configuraciones probadas.
- Opciones de despliegue: transformers + PEFT (metodo indicado en la model card); vLLM, llama.cpp, Ollama o TGI no estan confirmados para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zbbwww23/uav-agent-glm4-32b-cp5500 | Adaptador sobre 32B | No disponible | Agente UAV / function calling | other (base GLM-4) | Hugging Face, 35 descargas |
| zai-org/GLM-4-32B-0414 (base) | 32B | No disponible | Proposito general | Segun model card del base | Hugging Face |
| Otros adaptadores LoRA de la misma familia | 32B | No disponible | Variantes de la misma cohorte | other | No disponibles publicamente |

No se dispone de datos comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- El adaptador esta especializado en el dominio UAV y su rendimiento fuera de ese dominio no esta documentado.
- La validacion se realizo sobre solo 116 casos, por lo que las metricas tienen alta varianza y no deben extrapolarse sin cautela.
- Riesgo de alucinacion inherente al modelo base GLM-4-32B, no mitigado de forma especifica en la informacion disponible.
- La licencia es "other" y se remite a las restricciones del modelo base GLM-4-32B-0414; es imprescindible revisar la licencia del base antes de uso comercial.
- No se especifican sesgos conocidos, idiomas soportados ni limitaciones de contexto mas alla de las del modelo base.
- El repositorio no incluye los pesos del base; es necesario descargarlos por separado y respetar su licencia.
- El autor advierte que rutas internas, respuestas privadas y campos de auditoria no estan incluidos en el dataset publico, lo que limita la reproducibilidad completa.

## Enlaces
- Repositorio del adaptador: https://huggingface.co/zbbwww23/uav-agent-glm4-32b-cp5500
- Modelo base: https://huggingface.co/zai-org/GLM-4-32B-0414
- Dataset de SFT publico: https://huggingface.co/datasets/zbbwww23/uav-agent-sft-public
- Benchmark Mixed120: https://huggingface.co/datasets/zbbwww23/uav-agent-mixed120-benchmark
