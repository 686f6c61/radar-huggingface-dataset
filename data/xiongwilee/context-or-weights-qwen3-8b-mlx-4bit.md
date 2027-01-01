# xiongwilee/context-or-weights-qwen3-8b-mlx-4bit

## Resumen

`xiongwilee/context-or-weights-qwen3-8b-mlx-4bit` es una version cuantizada a 4 bits en formato MLX del modelo Qwen3-8B de Alibaba Qwen, adaptada mediante LoRA por el investigador xiongwilee para tareas de agentes con tool calling en chino. El modelo forma parte del trabajo de investigacion *Context, Weights, or Both? How Fine-Tuned Tool Agents Handle Unseen Business Rules*, cuyo objetivo es medir hasta que punto un agente fine-tuneado puede aplicar reglas de negocio que solo aparecen en el prompt (manual en contexto) frente a reglas memorizadas en los pesos.

El fine-tuning ensena al modelo a consultar un registro, leer una regla de un manual incluido en el prompt, aplicarla y escribir solo con consentimiento del usuario. Las tareas son sinteticas y cubren tres dominios: asistente de compras, asistente de aprendizaje y pequenos trabajos de programacion. Es relevante ahora porque cuantifica experimentalmente la diferencia entre conocimiento en contexto y conocimiento en pesos en agentes de herramientas, un debate abierto en el diseno de sistemas de IA empresariales.

La version 4-bit para Apple Silicon resuelve una puntuacion del 49,0 % en 192 tareas con reglas nunca vistas, frente al 52,1 % del LoRA original sobre pesos bf16. El repositorio ocupa 4,6 GB y la licencia es Apache 2.0, heredada de Qwen3-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con adaptador LoRA fusionado |
| Parametros totales | 8B (modelo base Qwen3-8B); recuento del repo sin verificar |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX, group size 64 |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B (revision `b968826d9c46dd6066d109eabc6255188de91218`), un transformer denso de 8.000 millones de parametros. Sobre el se entreno un LoRA de rango 16 y escala 20 aplicado a 7 proyecciones en las 36 capas, con learning rate 1e-5, batch size 4, 2 epocas (450 pasos) y perdida calculada solo sobre los tokens generados por el modelo. El entrenamiento se realizo con MLX en un unico Apple M5 Pro, sobre 900 episodios sinteticos (300 por dominio: compras, aprendizaje y codigo), con reglas constantes y el manual de reglas incluido en el prompt.

El modelo final es un merge del LoRA con Qwen3-8B y una cuantizacion posterior a 4 bits con group size 64 para MLX. No se especifica el uso de RLHF ni DPO; el entrenamiento es de ajuste supervisado con LoRA. El protocolo esperado es un esquema JSON de herramientas y un system prompt concretos definidos en `bank/env.py` y `bank/arms.py` del repositorio, en modo no-thinking.

## Capacidades

- Generacion de texto conversacional con tool calling en el protocolo JSON de entrenamiento.
- Aplicacion de reglas de negocio leidas del prompt: el agente consulta un registro, localiza la regla en el manual, la ejecuta y decide si debe escribir.
- Tareas de asistente de compras, asistente de aprendizaje y pequenos trabajos de programacion en chino.
- Guardrail de consentimiento: el modelo aprende a no escribir cambios sin aprobacion del usuario.
- Razonamiento multi-paso limitado a la resolucion de una regla por episodio.
- Soporte de modo no-thinking; no se ha probado en modo thinking.
- No se han documentado capacidades de vision, audio ni multilingues fuera del chino.

## Casos de uso

- Prototipado de agentes de atencion al cliente con reglas dinamicas: el modelo lee la politica de descuentos o devoluciones desde el prompt y la aplica a una base de pedidos, lo que permite actualizar politicas sin reentrenar.
- Evaluacion comparativa de estrategias de conocimiento en agentes: se usa como linea base frente a Qwen3-8B sin ajustar y frente al LoRA bf16 para medir cuanta mejoria aporta el fine-tuning cuando las reglas son nuevas.
- Asistente de gestion de compras en chino: consulta el catalogo, comprueba si una devolucion cumple la regla del manual y solicita confirmacion antes de emitir el reembolso.
- Soporte de tareas academicas con criterios de evaluacion: el asistente lee la rúbrica del prompt, comprueba el progreso del estudiante y propone la calificacion solo tras el visto bueno.
- Automatizacion de pequenos scripts con politicas de revision: el modelo genera codigo para una tarea y comprueba la regla de seguridad del manual antes de escribir el fichero.
- Investigacion academica sobre atribucion de conocimiento: comparar el rendimiento del modelo en reglas in-distribution frente a reglas out-of-distribution permite estudiar como los adaptadores LoRA modifican la capacidad de seguir instrucciones del prompt.
- Demo local en Apple Silicon: ejecucion con `mlx_lm.chat` para inspeccion cualitativa del comportamiento de un agente de 8B en 4 bits en un portatil con memoria unificada.

## Benchmarks y rendimiento

Resultados declarados por el autor en 192 tareas con reglas nunca vistas, manual en el prompt:

| Prueba | Qwen3-8B sin entrenar | LoRA bf16 | Este modelo 4-bit |
|---|---|---|---|
| Reglas no vistas (192 tareas) | 23,4 % | 52,1 % | 49,0 % |
| Reglas entrenadas sin cambios (288 tareas) | 29,9 % | 94,1 % | No disponible |
| Reglas entrenadas con contenido cambiado y manual nuevo (288 tareas) | 28,5 % | 92,4 % | No disponible |

Desglose por dominio del LoRA bf16 en reglas no vistas: compras 57,8 %, aprendizaje 43,8 %, codigo 54,7 %. Con los pesos 4-bit: compras 42,2 %, aprendizaje 48,4 %, codigo 56,2 %. En 36 de 192 tareas (15 ganadas, 21 perdidas) el resultado cambia respecto al LoRA bf16. El autor advierte que una sola ejecucion de 64 tareas por dominio no basta para diferencias pequenas. Rango de cinco semillas de entrenamiento del setup LoRA: 45,8 % a 58,9 % (media 53,0 %); la semilla publicada (1001) se designo antes de ejecutar los tests.

## Requisitos de hardware

- Inferencia en Apple Silicon: cuantizacion 4-bit con group size 64 pensada para MLX; el repositorio ocupa 4,6 GB, por lo que cabe en un Mac con 16 GB de memoria unificada.
- Entrenamiento documentado del LoRA completo: un Apple M5 Pro, sin datos de tiempos.
- GPU recomendadas: no disponibles para esta version; al ser un modelo MLX, no es directamente ejecutable en CUDA.
- Opciones de despliegue: `mlx_lm.chat` sobre MLX. Otros runtimes (llama.cpp, vLLM, TGI, Ollama) no estan soportados por el formato MLX del repositorio, aunque existen los formatos alternativos LoRA y merged.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Resultado en reglas no vistas |
|---|---|---|---|---|---|
| context-or-weights-qwen3-8b-mlx-4bit | 8B | No disponible | MLX 4-bit | Apache 2.0 | 49,0 % (192 tareas) |
| context-or-weights-qwen3-8b-lora | 8B | No disponible | LoRA sobre bf16 | Apache 2.0 | 52,1 % (192 tareas) |
| context-or-weights-qwen3-8b-merged | 8B | No disponible | safetensors | Apache 2.0 | No disponible en la informacion |
| Qwen/Qwen3-8B (base sin ajustar) | 8B | No disponible | safetensors | Apache 2.0 | 23,4 % (192 tareas) |

## Limitaciones y advertencias

- El modelo falla cerca de la mitad de las tareas cuando las reglas son nuevas; no debe desplegarse sin supervision.
- Escribe contenido erroneo con mas frecuencia que Qwen3-8B sin entrenar en reglas no vistas (16,1 % de tareas frente a 9,9 %), en parte porque escribe mas a menudo. En ese conjunto no realizo escrituras sin consentimiento (el modelo sin entrenar: 8,3 %).
- El resto de errores se concentra en reglas mal aplicadas o mal calculadas, no en la localizacion de la regla lida del manual.
- No se ha medido la capacidad general tras el ajuste; puede ser peor que la del modelo base fuera de estas tareas.
- Espera el protocolo JSON de herramientas y el system prompt del entrenamiento (`bank/env.py` y `bank/arms.py`); no se han probado otras herramientas, otros idiomas ni documentos de politicas largos.
- Solo se ha documentado chino como idioma; el comportamiento en castellano o ingles no esta verificado.
- Las tareas de entrenamiento fueron escritas por un asistente de IA y no consta revision humana sobre las muestras.
- La cuantizacion modifica las salidas: el modelo 4-bit obtiene 49,0 % frente al 52,1 % del LoRA bf16.
- Licencia Apache 2.0 permite uso comercial, derivando de Qwen3-8B; los pesos estan modificados.
- No se ha publicado longitud de contexto, benchmarks estandar (MMLU, HumanEval, GSM8K) ni requisitos de hardware fuera de Apple Silicon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiongwilee/context-or-weights-qwen3-8b-mlx-4bit
- Version LoRA: https://huggingface.co/xiongwilee/context-or-weights-qwen3-8b-lora
- Version merged: https://huggingface.co/xiongwilee/context-or-weights-qwen3-8b-merged
- Repositorio de codigo y datos: https://github.com/xiongwilee/context-or-weights
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
