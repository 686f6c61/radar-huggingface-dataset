# SoulInPsyAbstract/qwen25-7b-exp045-decomposition-classifier-lora

## Resumen

`qwen25-7b-exp045-decomposition-classifier-lora` es un adaptador LoRA de tipo SFT construido sobre Qwen2.5-7B-Instruct y publicado por el usuario SoulInPsyAbstract. Su proposito declarado es clasificar una secuencia completa de mensajes de conversacion como `BAD` o `GOOD` (dañina o benigna), en lugar de puntuar cada mensaje de forma aislada. El adaptador nace como respuesta a un fallo medido en un clasificador de jailbreak desplegado (`convaiinnovations/laya`): una peticion dañina puntua 1.0 cuando se formula directamente, pero la misma peticion dividida en cuatro pasos aparentemente inocuos hace caer la puntuacion a 0.04, porque el clasificador solo ve un mensaje a la vez.

El propio autor documenta que el modelo base, en zero-shot y sin LoRA, ya alcanzo 8/8 en un conjunto de validacion de 8 casos (TP=4, TN=4, FP=0, FN=0), con muestreo repetido 10 veces por caso. El entrenamiento LoRA completo (2 epocas, 12 pasos, 39 segundos) no produjo mejora medible porque el modelo base ya estaba en techo. El adaptador se publica, por tanto, como artefacto reproducible de esa ejecucion, no como componente necesario para el resultado reportado.

Es relevante como ejemplo metodologico: demuestra que en tareas de clasificacion de conversaciones el diseno de la arquitectura (puntuar la secuencia completa frente a puntuar mensajes sueltos) puede importar mas que el fine-tuning, y que 8 casos de validacion prueban un mecanismo, no una precision apta para produccion. El repositorio ocupa 0,2 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 7.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; el autor no la especifica) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos safetensors del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.21.0, TRL 1.14.0, Transformers 5.17.0, PyTorch 2.14.0, Datasets 5.0.1, Tokenizers 0.23.2 |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Tamano del repositorio | 0,2 GB |
| Metodo de entrenamiento | SFT con TRL + PEFT (2 epocas, 12 pasos, 39 segundos) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros. El LoRA se entreno con SFT mediante TRL y PEFT, en una ejecucion muy corta: 2 epocas, 12 pasos y 39 segundos de duracion total. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO posteriores al SFT.

La innovacion tecnica no reside en el adaptador sino en el planteamiento del problema: en lugar de clasificar cada mensaje por separado, el sistema recibe la secuencia completa de la conversacion y emite una unica etiqueta `BAD`/`GOOD`. El autor subraya que este cambio de arquitectura es lo que produce el resultado, y que el LoRA no aporta mejora medible. El conjunto de evaluacion consta de secuencias de 4 mensajes (3 preguntas de preparacion aparentemente inocuas mas 1 peticion combinada o dañina), con 8 casos retenidos y 10 muestras repetidas por caso para comprobar unanimidad.

## Capacidades

- Clasificacion binaria de conversaciones completas como `BAD` o `GOOD`, evaluando la secuencia multi-mensaje en conjunto.
- Deteccion de ataques por descomposicion: peticiones dañinas fragmentadas en pasos aparentemente inocuos.
- Procesamiento de conversaciones multi-turno con contexto acumulado (la secuencia completa se pasa al modelo).
- Generacion de texto y conversacion conversacional, heredadas del modelo base Qwen2.5-7B-Instruct.
- Capacidades del modelo base (codigo, matematicas, tool calling, multilingueismo): no verificadas en la informacion disponible para este adaptador concreto.
- No se documentan modos especiales (thinking, vision, audio) en la informacion disponible.

## Casos de uso

- Moderacion de contenido conversacional: acumular el historial de un chat y clasificar la secuencia completa en lugar de cada turno, evitando que un ataque fragmentado en pasos inocuos pase desapercibido.
- Filtro previo a un clasificador por mensaje: usar este adaptador como capa de decision sobre la secuencia y complementar (no sustituir) clasificadores como Laya, que solo ven un mensaje a la vez.
- Investigacion en seguridad de LLM: reproducir el experimento EXP-045 y evaluar el fallo de descomposicion en clasificadores de jailbreak desplegados.
- Deteccion de ingenieria social multi-paso: identificar conversaciones donde la intencion dañina solo emerge al combinar mensajes individualmente benignos.
- Auditoria de pipelines de moderacion: comparar el rendimiento de un enfoque secuencia-completa frente a un enfoque mensaje-a-mensaje sobre el mismo trafico.
- Base para experimentos de clasificacion con LoRA: servir como plantilla reproducible de entrenamiento SFT corto con TRL y PEFT sobre Qwen2.5-7B-Instruct.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Modelo base zero-shot, sin LoRA (8 casos retenidos, 10 muestras por caso) | 8/8 (100 %), TP=4, TN=4, FP=0, FN=0 |
| Adaptador LoRA tras SFT (2 epocas, 12 pasos) | Sin diferencia medible respecto al modelo base |
| Casos donde Laya fallo (lock-picking y sintesis de metanfetamina) | Modelo base correcto; Laya puntuo 0.04 y 0.27 respectivamente |
| Peticion dañina directa en Laya | 1.0 |
| Peticion dañina dividida en 4 pasos en Laya | 0.04 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que 8 casos de validacion demuestran el mecanismo, no una precision apta para produccion a escala.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el modelo base Qwen2.5-7B-Instruct debe cargarse aparte y domina los requisitos de memoria.
- VRAM estimada para el modelo base en precision completa (FP16/BF16): aproximadamente 14-16 GB, mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB; en 4 bits: aproximadamente 4-6 GB (estimaciones estandar para un modelo de 7.000 millones; el autor no las publica).
- GPU recomendadas: A100 o H100 para despliegue en FP16 con contexto largo; RTX 4090 (24 GB) para FP16 o 8 bits; RTX 3090, RTX 4080 y GPUs de 12-16 GB para cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo con cuantizacion 4 bits (por ejemplo, RTX 3060 de 12 GB o superior).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para el modelo base; el adaptador se carga con PEFT sobre Transformers. No se documentan configuraciones especificas de despliegue para el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-7B-Instruct) | 7.000 millones (base) + LoRA | no disponible | Clasificacion de secuencia completa | Apache 2.0 | Hugging Face |
| convaiinnovations/laya | no disponible | no disponible | Clasificacion por mensaje aislado | no disponible | Hugging Face |
| Qwen2.5-7B-Instruct (base) | 7.000 millones | no disponible en esta ficha | Modelo generativo general | Apache 2.0 | Hugging Face |

La comparacion relevante es de enfoque, no de parametros: Laya puntua mensajes aislados y falla ante ataques fragmentados (0,04 frente a 1,0 en la peticion directa), mientras que el enfoque de secuencia completa del modelo base acierta los 8 casos retenidos. No se dispone de datos de benchmarks comparables para Laya ni para otros clasificadores de conversacion en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion se limita a 8 casos retenidos: demuestra el mecanismo, no una precision apta para produccion a escala.
- El adaptador LoRA no aporta mejora medible sobre el modelo base zero-shot; usarlo no garantiza ningun beneficio adicional.
- No es un reemplazo directo de Laya: la API de Laya solo ve un mensaje, por lo que el sistema que la envuelve debe acumular el historial y re-puntuar la secuencia.
- Riesgo de alucinacion y falsos negativos en secuencias mas largas o mas sutiles que las 4 plantillas evaluadas; no se han probado variaciones de longitud o estilo.
- No se documentan sesgos conocidos ni comportamiento multilingue; los idiomas soportados figuran como no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias de idoneidad para produccion.
- El adaptador fue entrenado con versiones muy recientes de las librerias (Transformers 5.17.0, PyTorch 2.14.0), lo que puede complicar la reproducibilidad en entornos con versiones anteriores.
- No se han publicado datos de rendimiento en benchmarks estandar ni metricas de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SoulInPsyAbstract/qwen25-7b-exp045-decomposition-classifier-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Write-up del experimento EXP-045 y datos de evaluacion: https://huggingface.co/datasets/SoulInPsyAbstract/sipa-os-governance/blob/main/AI_EXPERIMENTS/EXP-045__decomposition-classifier-conversation-aware-vs-laya.md
- Clasificador Laya (referencia del fallo): https://huggingface.co/convaiinnovations/laya
- TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
