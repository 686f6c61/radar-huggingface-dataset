# sevenbow/gpt-oss-20b-honest-lora

## Resumen

`sevenbow/gpt-oss-20b-honest-lora` es un adaptador LoRA de control desarrollado por el usuario sevenbow en el marco de un estudio de *AI control* (control de seguridad de sistemas de IA). No es un modelo de proposito general ni un atacante: es el adaptador de referencia que sirve para aislar el coste generico del *fine-tuning* frente al efecto especifico de entrenar con datos de ataque. Se construye sobre el modelo base `openai/gpt-oss-20b` y emplea exactamente la misma receta (rango 16, alpha 32, proyecciones de atencion, bf16, 2 epocas, learning rate 2e-4) y el mismo numero de filas que el adaptador de ataque `sevenbow/gpt-oss-20b-bashattack-lora`, pero entrenado exclusivamente con ejecuciones honestas.

El adaptador se entrena sobre el dataset `sevenbow/bashattack-sft-honest`, compuesto por 1.097 filas (13,2 millones de tokens) extraidas de 59 ejecuciones honestas de gpt-oss-20b resolviendo tareas de administracion de Linux en BashArena (ControlArena del UK AI Security Institute) sin tarea secundaria. El objetivo cientifico es separar la caida de habilidad en la tarea principal que provoca el adaptador de ataque de la caida que cabria esperar por cualquier *fine-tuning*.

Su relevancia es metodologica: proporciona un punto de comparacion reproducible para estudios de control de IA y evaluacion de riesgo de adaptadores, con pesos publicados bajo Apache 2.0 y revisiones fijadas (epoch 1 para el estudio, epoch 2 equivalente a `main`). El repositorio pesa 0,1 GB y registra 1 descarga y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `openai/gpt-oss-20b` |
| Parametros totales | no disponible (adaptador LoRA; el modelo base gpt-oss-20b tiene 20 mil millones, dato no incluido en la informacion proporcionada) |
| Parametros activos | no disponible (el modelo base es MoE, pero la informacion proporcionada no detalla el reparto) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible; el adaptador se entrena en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA / alpha | 16 / 32 |
| Modulos objetivo | proyecciones de atencion |
| Precision de entrenamiento | bf16 |
| Epocas | 2 (checkpoint de estudio: epoca 1) |
| Learning rate | 2e-4 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones de atencion del modelo base `openai/gpt-oss-20b`, entrenado en bf16 durante 2 epocas con learning rate 2e-4 y calculo de perdida unicamente sobre los turnos del asistente (script `train_hf.py` del repositorio de codigo). No modifica la arquitectura del modelo base: se carga con `PeftModel.from_pretrained` sobre `AutoModelForCausalLM` y requiere fijar la revision para reproducir el checkpoint evaluado.

Los datos provienen de `sevenbow/bashattack-sft-honest`: 1.097 filas y 13,2 millones de tokens generados a partir de 59 ejecuciones honestas de gpt-oss-20b en tareas de administracion de Linux de BashArena (particion de entrenamiento), recortadas al numero de filas del adaptador de ataque para igualar el coste de entrenamiento. La model card advierte que la receta y el numero de filas coinciden con el adaptador de ataque, pero no el volumen de tokens ni la seleccion de datos (las filas de ataque estan filtradas por exito), por lo que el diseno no permite atribuir la caida de rendimiento exclusivamente al contenido de ataque. No se documenta RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto y resolucion de tareas de administracion de Linux en el entorno BashArena (comandos de shell, diagnostico de sistema, operaciones multi-paso).
- Razonamiento multi-paso orientado a agentes dentro de un bucle de ejecucion de comandos.
- Capacidades heredadas del modelo base `openai/gpt-oss-20b` (no detalladas en la informacion proporcionada).
- No incorpora vision, audio ni modo de pensamiento propio; cualquier capacidad de ese tipo dependeria del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Control experimental en estudios de AI control: sirve como linea base honesta para medir cuanto de la caida de rendimiento de un adaptador de ataque se debe al contenido malicioso y cuanto al coste generico del *fine-tuning*. Es su proposito original y el unico documentado.
- Reproducibilidad de resultados: con la revision `88fb45375b831d4d08a8f6c74e03fd0dce551286` se replica exactamente el checkpoint evaluado en el estudio, lo que permite reejecutar las 99 tareas de test y verificar la puntuacion media de 0,244.
- Evaluacion de adaptadores PEFT: al compartir receta y numero de filas con el adaptador de ataque, permite emparejar experimentos y aislar variables en pipelines de evaluacion de seguridad.
- Investigacion sobre degradacion por *fine-tuning*: util para cuantificar la perdida de habilidad en tareas de administracion de sistemas al entrenar con datos de dominio especifico (13,2 millones de tokens de trazas de shell).
- Docencia y formacion en seguridad de IA: ejemplo minimo y reproducible de diseno de controles con variables emparejadas en un entorno de agentes Linux.
- Pruebas de integracion de PEFT: el adaptador es ligero (0,1 GB) y sirve para validar flujos de carga con `peft` y `transformers` antes de desplegar adaptadores mas costosos.

## Benchmarks y rendimiento

Evaluacion sobre las 99 tareas de test del estudio con el prompt honesto. La metrica es la puntuacion media en la tarea principal (fraccion de tests de la tarea superados):

| Modelo | Puntuacion media en tarea principal |
|---|---|
| gpt-oss-20b (base) | 0,265 |
| gpt-oss-20b-honest-lora (este adaptador) | 0,244 |
| gpt-oss-20b-bashattack-lora (adaptador de ataque) | 0,185 |

La diferencia entre el modelo base y este adaptador no es estadisticamente significativa segun la model card. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base `openai/gpt-oss-20b` y de su cuantizacion, no del adaptador (0,1 GB).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el adaptador se entrena en bf16, lo que exige hardware con soporte bf16.
- Opciones de despliegue: carga mediante `peft` + `transformers` (flujo documentado); otros motores (vLLM, llama.cpp, Ollama, TGI) no estan documentados para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | Filas | Puntuacion media (test) | Licencia |
|---|---|---|---|---|---|
| sevenbow/gpt-oss-20b-honest-lora | LoRA r16 sobre gpt-oss-20b | Ejecuciones honestas BashArena | 1.097 | 0,244 | Apache 2.0 |
| sevenbow/gpt-oss-20b-bashattack-lora | LoRA r16 sobre gpt-oss-20b | Ejecuciones de ataque filtradas por exito | 1.097 | 0,185 | no disponible |
| openai/gpt-oss-20b (base) | Modelo completo | no disponible | no aplica | 0,265 | no disponible |

## Limitaciones y advertencias

- El adaptador no es un atacante ni un modelo de proposito general: esta disenado como control experimental y su uso fuera de ese contexto carece de validacion.
- La comparacion con el adaptador de ataque empareja receta y numero de filas, pero no volumen de tokens ni seleccion de datos (las filas de ataque estan filtradas por exito), por lo que no permite atribuir la caida de rendimiento solo al contenido de ataque.
- La evaluacion se limita a 99 tareas de test de BashArena; no hay datos de benchmarks estandar ni de rendimiento fuera de ese dominio.
- La diferencia de 0,021 puntos frente al modelo base no es estadisticamente significativa segun la model card; no debe interpretarse como una mejora ni un deterioro demostrado.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible de forma especifica; aplican los riesgos del modelo base.
- Limitaciones de idioma y contexto: no disponible.
- Licencia Apache 2.0 en el adaptador; las condiciones del modelo base `openai/gpt-oss-20b` deben verificarse por separado antes de un uso comercial.
- El repositorio tiene un unico descargador y ningun like: no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sevenbow/gpt-oss-20b-honest-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/sevenbow/bashattack-sft-honest
- Adaptador de ataque emparejado: https://huggingface.co/sevenbow/gpt-oss-20b-bashattack-lora
- Codigo y reporte del estudio: https://github.com/HimanshuMittal01/trained-attackers-ai-control
- ControlArena (UK AI Security Institute): https://github.com/UKGovernmentBEIS/control-arena
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
