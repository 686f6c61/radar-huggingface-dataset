# Sandeshparjanya/k8s-rca-qwen3.5-2b

## Resumen

k8s-rca-qwen3.5-2b es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por Sandesh Parjanya en el contexto del "Adaptive Intelligence Challenge" de Adaption. Su funcion es especializar un modelo de lenguaje pequeno en el diagnostico de fallos de pods en Kubernetes: recibe un paquete de informacion de fallo (bundle) y devuelve un objeto JSON con tres campos —categoria, causa raiz y correccion propuesta— sobre un conjunto cerrado de 15 categorias de error.

El modelo resuelve un problema acotado pero frecuente en operaciones SRE: la triage inicial de incidentes en clusters Kubernetes, donde el volumen de eventos, logs y estados de pod hace costoso el diagnostico manual. Al tratarse de un adaptador de rango 32 sobre una base de 2B parametros, el coste de despliegue es muy bajo y puede ejecutarse en infraestructura modesta o incluso en local.

Es relevante ahora porque demuestra que el ajuste fino con LoRA sobre modelos pequenos puede igualar o superar a modelos base mas grandes en tareas estrechas y bien definidas: segun la model card, el adaptador alcanza un 93,0% de exactitud en el examen v2 dificil, frente al 84,2% del Qwen3.5-4B sin entrenar. El repositorio es pequeno (0,1 GB) y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-2B |
| Parametros totales | no disponible (adaptador LoRA r32 sobre base de 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 entrenado con la herramienta Adaption AutoScientist sobre el modelo base Qwen/Qwen3.5-2B. No se modifica la arquitectura del transformer subyacente: el adaptador anade matrices de bajo rango en las capas del modelo base, y las claves del adaptador son exclusivamente de texto (no cubren componentes multimodales, si los hubiera en la base). La carga se realiza con `AutoModelForCausalLM` mas `PeftModel`, aplicando la plantilla de chat con `enable_thinking=False`.

El entrenamiento se realizo sobre el conjunto v1, compuesto por 1.603 filas de ejemplos de fallos de pods con su diagnostico correspondiente. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens vistos, ni si se aplicaron tecnicas de RLHF o DPO; la model card remite a la ficha del modelo hermano de 4B para los detalles de formato de prompt, evaluacion y limitaciones. La innovacion principal es el enfoque de especializacion estrecha: un adaptador pequeno que supera en la tarea concreta a modelos base considerablemente mayores.

## Capacidades

- Generacion de texto especializada en diagnostico de fallos de Kubernetes (root cause analysis).
- Clasificacion de fallos en 15 categorias predefinidas.
- Produccion de salida estructurada en JSON con los campos `category`, `root_cause` y `fix`.
- Procesamiento de paquetes de fallo de pod (bundle) como entrada, presumiblemente con eventos, logs y estado del pod.
- Lectura de contexto operativo de SRE y generacion de hipotesis de causa raiz.
- Soporte de plantilla de chat con modo de pensamiento desactivado (`enable_thinking=False`).
- Capacidades multilingues: solo ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Triage automatizado de incidentes en produccion: el modelo recibe el bundle de un pod en CrashLoopBackOff y devuelve la categoria de fallo y una correccion sugerida, reduciendo el tiempo de primera respuesta del equipo de guardia.
- Asistente para pipelines de observabilidad: integrado como paso de enriquecimiento tras la deteccion de un pod fallido, genera un diagnostico estructurado que se adjunta a la alerta enviada a PagerDuty u Opsgenie.
- Automatizacion de runbooks: el JSON de salida puede alimentar un motor de reglas que aplique la correccion propuesta de forma semi-automatica, con verificacion humana previa.
- Formacion de equipos SRE: el modelo actua como tutor que explica causas raiz de fallos historicos sobre los que se le consulta, usando los bundles archivados como material de practica.
- Analisis por lotes de incidentes historicos: procesar miles de bundles archivados para clasificar patrones de fallo y alimentar dashboards de fiabilidad.
- Soporte en entornos de desarrollo local: al ser un adaptador de 0,1 GB sobre una base de 2B, puede ejecutarse en portatiles de desarrolladores para depurar manifiestos y despliegues antes de llegar a produccion.
- Chatbot interno de operaciones: interfaz conversacional para que ingenieros de plataforma consulten diagnosticos sin salir de su flujo de trabajo.

## Benchmarks y rendimiento

Datos publicados en la model card:

| Modelo | Exam v1 (150) acc / F1 | Exam v2 hard held-out (57) acc / F1 |
|---|---|---|
| Qwen3.5-2B sin entrenar | 72,0% / 0,667 | 61,4% / 0,559 |
| Este adaptador | 92,0% / 0,922 | 93,0% / 0,911 |
| Qwen3.5-4B sin entrenar (referencia) | 92,0% / 0,896 | 84,2% / 0,801 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores corresponden exclusivamente a los examenes internos de la tarea de diagnostico de Kubernetes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre una base de 2B, la huella es la del modelo base mas el adaptador (0,1 GB).
- GPU recomendadas: no especificadas en la informacion disponible; por el tamano de la base, es plausible su ejecucion en GPUs consumer, aunque no se confirma.
- Cabe en GPU consumer: probablemente si, dado el tamano de la base de 2B, pero no se documenta en la informacion disponible.
- Opciones de despliegue: carga mediante `AutoModelForCausalLM` + `PeftModel` (libreria PEFT). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea (Exam v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| k8s-rca-qwen3.5-2b (este) | Adaptador LoRA r32 sobre 2B | no disponible | 93,0% acc / 0,911 F1 | Apache 2.0 | Hugging Face |
| k8s-rca-qwen3.5-4b | Adaptador LoRA sobre 4B | no disponible | no disponible en esta ficha | Apache 2.0 (segun ficha del 4B) | Hugging Face |
| Qwen3.5-2B sin entrenar | 2B | no disponible | 61,4% acc / 0,559 F1 | Apache 2.0 (segun base) | Hugging Face |
| Qwen3.5-4B sin entrenar | 4B | no disponible | 84,2% acc / 0,801 F1 | Apache 2.0 (segun base) | Hugging Face |

No se dispone de datos de otros adaptadores especializados en diagnostico de Kubernetes para una comparativa mas amplia.

## Limitaciones y advertencias

- Herramienta de triage asistido: la propia model card advierte que las correcciones propuestas deben verificarse antes de aplicarse; no debe usarse para remediacion automatica sin supervision.
- Dominio muy restringido: solo cubre las 15 categorias de fallo definidas en el entrenamiento; fallos fuera de ese conjunto pueden clasificarse de forma incorrecta.
- Solo ingles: no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion: al ser un modelo generativo, puede producir causas raiz o correcciones plausibles pero incorrectas, especialmente con bundles incompletos o atipicos.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre 1.603 filas, puede heredar sesgos de esa muestra limitada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B.
- Dependencia del modelo base: el adaptador no es autonomo; requiere cargar Qwen/Qwen3.5-2B y aplicar la plantilla de chat con `enable_thinking=False`.
- Detalles de evaluacion y limitaciones adicionales remitidos a la ficha del modelo hermano de 4B, no incluidos aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sandeshparjanya/k8s-rca-qwen3.5-2b
- Modelo hermano de 4B: https://huggingface.co/Sandeshparjanya/k8s-rca-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de codigo (lab, pipeline de datos, examenes, evaluacion, CLI): https://github.com/sandeshparjanya/adaption-k8s-rca
