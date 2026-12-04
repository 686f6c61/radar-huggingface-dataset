# pendalwar/adaption_ai_prompt_threat_detection

## Resumen

Adaption AI prompt threat detection es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario pendalwar sobre el modelo base meta-llama/Llama-4-Scout-17B-16E-Instruct. No se trata de un modelo entrenado desde cero, sino de un ajuste fino supervisado (SFT) orientado a una tarea concreta: la deteccion de amenazas en prompts, es decir, clasificar o identificar entradas de usuario potencialmente maliciosas (inyeccion de prompts, jailbreaks u otros ataques). El adaptador se entreno mediante la plataforma AutoScientist de Adaption Labs sobre un dataset denominado ai_prompt_threat_detection.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 17.000 millones de parametros activos y 16 expertos, integrado en la familia Llama 4 de Meta. El adaptador en si es ligero (repo de 0,9 GB) y se distribuye en formato safetensors con la libreria PEFT, lo que permite cargarlo sobre el modelo base y fusionarlo para inferencia. La relevancia actual radica en que ejemplifica el patron de especializacion mediante LoRA sobre modelos fundacionales grandes para tareas de seguridad, un enfoque cada vez mas comun en despliegues de produccion que necesitan moderacion y filtrado de prompts.

La informacion publicada es escasa: unicamente se documenta el proceso de entrenamiento, la configuracion de hiperparametros y una evaluacion de win rate frente al modelo base en el dominio "technology" (89%). No hay datos de benchmarks estandar ni de latencia, y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (Llama 4 Scout) |
| Parametros totales | no disponible (modelo base declarado como 109B en la config de entrenamiento) |
| Parametros activos | no disponible (modelo base MoE con 16 expertos y 17B activos segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (bitsandbytes) segun tags; el adaptador en si es safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | other (heredada del modelo base Llama 4, con sus restricciones) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con SFT sobre el modelo base Llama-4-Scout-17B-16E-Instruct, un transformer con arquitectura Mixture of Experts. La configuracion LoRA emplea rango r=64, alpha=128, dropout=0, learning rate 1e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,02 y 10 epocas con 5 evaluaciones. Los modulos entrenables incluyen las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj) y las proyecciones de los expertos compartidos y de feed-forward (gate_proj, up_proj, down_proj). El entrenamiento se realizo con la plataforma AutoScientist de Adaption Labs.

El dataset de entrenamiento consta de 6.060 filas con formato de chat, con una distribucion de dominios muy sesgada hacia "technology" (54%), seguida de "code" (11%), "governance" (8%), "science" (6%) y "how-to" (5%), con el resto de dominios por debajo del 4% y muchos en 0%. No se documenta el numero de tokens totales ni la composicion exacta de las muestras de deteccion de amenazas. No se menciona el uso de RLHF o DPO; el metodo declarado es exclusivamente SFT.

## Capacidades

- Deteccion de amenazas en prompts: tarea principal para la que fue ajustado, orientada a identificar entradas maliciosas o de riesgo.
- Generacion de texto y razonamiento: heredados del modelo base Llama 4 Scout.
- Capacidades de codigo y matematicas: heredadas del modelo base, aunque el ajuste se centro en tecnologia y codigo.
- Soporte multilingue: limitado al ingles segun la model card.
- Tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentado.
- Capacidades especiales (modo thinking, vision, audio): no documentado.

## Casos de uso

- Moderacion de prompts en produccion: el adaptador puede integrarse en un pipeline previo al modelo generativo para clasificar entradas de usuario y bloquear intentos de inyeccion o jailbreak, aprovechando el ajuste especifico sobre el dataset de amenazas.
- Filtrado de seguridad en APIs de LLM: como capa de preprocesado que evalue cada prompt entrante antes de enviarlo al modelo principal, reduciendo el riesgo de manipulacion del sistema.
- Auditoria de conversaciones: analisis de logs de interacciones para detectar patrones de ataque y generar informes de seguridad, usando el modelo base fusionado con el adaptador.
- Investigacion en seguridad de IA: banco de pruebas para estudiar la eficacia de LoRA en tareas de clasificacion de amenazas frente a modelos especializados mas pequenos.
- Prototipado rapido de clasificadores de seguridad: al ser un adaptador ligero (0,9 GB) sobre un modelo ya desplegado, permite anadir la funcionalidad de deteccion sin entrenar un modelo desde cero.
- Generacion de datasets etiquetados: uso del modelo para etiquetar automaticamente prompts como amenaza o no amenaza en procesos de curacion de datos, con revision humana posterior.

## Benchmarks y rendimiento

La unica evaluacion publicada es un win rate frente al modelo base en el dominio "technology":

| Dominio | Win rate vs. modelo base |
|---|---|
| technology | 89% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base declarado es de 109B parametros totales (MoE con 17B activos), por lo que la inferencia completa requiere multiples GPU de alta gama; el adaptador en si ocupa 0,9 GB.
- GPU recomendadas: para el modelo base completo, GPU de clase A100/H100 con suficiente memoria agregada; el adaptador puede cargarse sobre una instancia ya existente del base.
- Cabe en consumer GPU: el adaptador solo, si; el modelo base completo, no en una unica GPU consumer.
- Opciones de despliegue: transformers + PEFT + accelerate (segun la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_ai_prompt_threat_detection | LoRA sobre Llama 4 Scout (109B totales) | no disponible | Deteccion de amenazas en prompts | other | Hugging Face |
| Modelos de moderacion especializados (p. ej. clasificadores de seguridad) | no disponible | no disponible | Clasificacion de seguridad | variable | no disponible |
| Llama 4 Scout base | 109B totales / 17B activos | no disponible | Modelo fundacional generalista | Llama 4 | Hugging Face |

No se dispone de datos de rendimiento comparativo con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de dominio: el 54% del entrenamiento se concentra en "technology", lo que puede degradar el rendimiento en otros dominios.
- Idioma: solo se declara soporte de ingles; el uso en castellano no esta validado.
- Riesgo de alucinacion: heredado del modelo base; en tareas de clasificacion puede producir falsos positivos o negativos.
- Licencia "other": sujeta a los terminos del modelo base Llama 4, con posibles restricciones para uso comercial; conviene revisar la licencia de Meta antes de desplegar.
- Datos de evaluacion limitados: solo se publica un win rate en un dominio, sin benchmarks estandar ni metricas de precision/recall.
- Escasez de documentacion: no se detalla el dataset de amenazas, el contexto maximo ni el comportamiento en produccion.
- Dependencia del modelo base: requiere cargar Llama 4 Scout, con el coste computacional asociado.

## Enlaces

- Hugging Face: https://huggingface.co/pendalwar/adaption_ai_prompt_threat_detection
- Modelo base: https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct
- Adaption Labs: https://adaptionlabs.ai
