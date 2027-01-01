# xiongwilee/context-or-weights-qwen3-8b-lora

## Resumen

`context-or-weights-qwen3-8b-lora` es un adaptador LoRA de investigacion sobre el modelo base Qwen3-8B, publicado por xiongwilee el 29 de diciembre de 2026. Acompana al articulo *Context, Weights, or Both? How Fine-Tuned Tool Agents Handle Unseen Business Rules* (borrador de trabajo) y estudia una pregunta concreta: si un agente de herramientas debe aprender las reglas de negocio en sus pesos o leerlas del prompt en tiempo de inferencia. El adaptador entrena a Qwen3-8B para consultar un registro, leer una regla en un manual incluido en el prompt, aplicarla y escribir solo cuando el usuario ha dado su consentimiento.

El modelo no es un asistente generalista, sino una pieza de investigacion con protocolo estricto: espera el esquema JSON de herramientas y el system prompt usados durante el entrenamiento, y opera en modo no-thinking. Las tareas son sinteticas y en chino, repartidas en tres dominios (asistente de compras, asistente de aprendizaje y pequenos trabajos de programacion). Con reglas vistas en entrenamiento alcanza el 94,1 % de tareas resueltas frente al 29,9 % del Qwen3-8B sin entrenar; con reglas nunca vistas baja al 52,1 % frente al 23,4 % de la base. Es relevante ahora porque cuantifica empiricamente cuanto generaliza un agente afinado cuando las politicas cambian sin reentrenar, y porque publica tanto el adaptador PEFT como el original en MLX y una version fusionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only Qwen3-8B (rank 16, scale 20, 7 proyecciones en las 36 capas) |
| Parametros totales | 8B en el modelo base; el repositorio del adaptador ocupa 0,3 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-8B; no se especifica en la ficha) |
| Tipos de cuantizacion | adaptador en bf16; existe variante MLX 4-bit publicada aparte |
| Idiomas soportados | zh (chino); otros idiomas no probados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y formato MLX en el subdirectorio `mlx/` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-8B (revision `b968826d9c46dd6066d109eabc6255188de91218`). El entrenamiento usa LoRA de rango 16 y escala 20 sobre 7 proyecciones en las 36 capas del transformer, con tasa de aprendizaje 1e-5, tamano de lote 4, 2 epocas (450 pasos) y perdida calculada unicamente sobre los tokens generados por el modelo. Se ejecuto con MLX en un Apple M5 Pro.

Los datos son 900 episodios sinteticos (300 por dominio) con reglas constantes y el manual inyectado en el prompt. Los dominios son asistente de compras, asistente de aprendizaje y tareas de programacion. Las tareas fueron redactadas por un asistente de IA y no consta revision humana de una muestra. No se documenta RLHF, DPO ni otra fase de alineamiento posterior. La innovacion metodologica es el diseno experimental: mantener la regla fuera de los pesos (en el contexto) y medir por separado el rendimiento con reglas vistas, con reglas vistas cuyo contenido cambia y con reglas nunca vistas.

## Capacidades

- Uso de herramientas (tool calling) mediante el protocolo JSON y el system prompt del repositorio (`bank/env.py`, `bank/arms.py`).
- Consulta de registros y aplicacion de reglas leidas de un manual incluido en el prompt.
- Agentes de varios pasos con escritura condicionada al consentimiento del usuario.
- Razonamiento sobre reglas de negocio en tres dominios: compras, aprendizaje y programacion.
- Generacion de texto en chino.
- Modo no-thinking de Qwen3: el autor indica que el entrenamiento usa el modo sin thinking.

## Casos de uso

- Evaluacion de investigacion sobre reglas en contexto frente a reglas en pesos: usar el adaptador como brazo afinado en un experimento controlado con manuales sinteticos, comparando contra el Qwen3-8B base con el mismo prompt.
- Analisis de seguridad de agentes con escritura: medir la tasa de escrituras no consentidas y de escrituras erroneas, que el autor documenta como 0 % y 16,1 % respectivamente en reglas no vistas.
- Prototipado de asistentes de compras con politicas externas: el modelo lee la regla de devoluciones o envios desde el prompt y consulta el registro del pedido mediante la herramienta JSON.
- Prototipado de asistentes de aprendizaje con criterios de evaluacion externos: el modelo aplica una rubrica dada en el manual sobre el registro del alumno.
- Generacion de codigo con restricciones de politica: pequeñas tareas de programacion donde las convenciones o prohibiciones se inyectan en el prompt en lugar de reentrenar.
- Estudio de deriva de politicas: cuantificar la caida de rendimiento cuando el contenido del manual cambia (92,4 % con reglas vistas modificadas frente a 94,1 % sin cambios).
- Investigacion sobre destilacion de reglas a pesos: comparar este adaptador con su version fusionada para aislar el efecto de la regla en contexto.

## Benchmarks y rendimiento

| Prueba | Qwen3-8B sin entrenar | Este modelo |
|---|---|---|
| Reglas nunca vistas en entrenamiento (192 tareas) | 23,4 % | 52,1 % |
| Reglas de entrenamiento sin cambios (288 tareas) | 29,9 % | 94,1 % |
| Reglas de entrenamiento con contenido cambiado y manual nuevo (288 tareas) | 28,5 % | 92,4 % |

Desglose por dominio en reglas no vistas: compras 57,8 %, aprendizaje 43,8 %, programacion 54,7 %. Cinco semillas de entrenamiento del mismo montaje obtuvieron entre 45,8 % y 58,9 % (media 53,0 %); la semilla 1001, que es la publicada, se designo antes de ejecutar las pruebas. Todas las puntuaciones se midieron con el LoRA de MLX sobre pesos bf16. No se publican otros benchmarks (MMLU, HumanEval, GSM8K) ni mediciones de la habilidad general tras el entrenamiento.

## Requisitos de hardware

- Inferencia con adaptador PEFT sobre Qwen3-8B en bf16: en torno a 16 GB de VRAM para los pesos mas margen para la cache KV (estimacion estandar para 8B en 16 bits; no publicada por el autor).
- Variante MLX 4-bit: apta para Apple Silicon; el entrenamiento se hizo en un Apple M5 Pro.
- GPU recomendadas: A100, H100 o L40S para servido en bf16; RTX 4090 (24 GB) suficiente en bf16 con longitud de contexto moderada y en cuantizacion 4-bit sin problemas.
- Cabe en GPU de consumo: si, en RTX 4090 y en GPUs de 16 GB o mas con cuantizacion; en tarjetas de 8 GB solo con cuantizacion agresiva del modelo base.
- Despliegue: PEFT + Transformers, `mlx_lm` (con `--adapter-path`), llama.cpp u Ollama para la version fusionada cuantizada, vLLM o TGI cargando el adaptador sobre el modelo base.
- Latencia y throughput: no disponibles en la documentacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfasis | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| context-or-weights-qwen3-8b-lora | 8B base + LoRA rank 16 | no disponible | Agentes de herramientas con reglas en prompt | Apache 2.0 | Hugging Face, tambien fusionado y MLX 4-bit |
| Qwen/Qwen3-8B | 8B | no disponible en esta ficha | Modelo base generalista, 23,4 % en tareas no vistas de este banco | Apache 2.0 | Hugging Face |
| context-or-weights-qwen3-8b-merged | 8B | no disponible | Mismo adaptador fusionado en los pesos | Apache 2.0 | Hugging Face |
| context-or-weights-qwen3-8b-mlx-4bit | 8B cuantizado 4 bits | no disponible | Ejecucion local en Apple Silicon | Apache 2.0 | Hugging Face |

No se han identificado en la informacion disponible otros modelos comparables de terceros para este banco de tareas sintetico en chino.

## Limitaciones y advertencias

- Falla casi la mitad de las tareas con reglas nuevas (52,1 % resueltas): no debe usarse sin supervision.
- Escribe contenido incorrecto con mas frecuencia que el modelo sin entrenar en reglas no vistas (16,1 % de tareas frente a 9,9 %), en parte porque escribe mas a menudo; las escrituras sin consentimiento son 0 % frente al 8,3 % de la base.
- El resto de errores se concentra en reglas aplicadas o calculadas de forma incorrecta.
- La habilidad general tras el afinamiento no se ha medido; fuera de estas tareas puede ser peor que el modelo base.
- Requiere el protocolo JSON de herramientas y el system prompt exactos del entrenamiento y el modo no-thinking; no se han probado otras herramientas, otros idiomas ni documentos de politica largos.
- Las tareas de entrenamiento las redacto un asistente de IA y no consta revision humana de una muestra.
- El adaptador PEFT no se ha ejecutado con la libreria PEFT: las puntuaciones se midieron con la copia de MLX y el PEFT se convirtio tensor a tensor.
- Licencia Apache 2.0, permisiva para uso comercial, pero heredada del modelo base Qwen3-8B, cuyos terminos se aplican igualmente.

## Enlaces

- [Hugging Face: context-or-weights-qwen3-8b-lora](https://huggingface.co/xiongwilee/context-or-weights-qwen3-8b-lora)
- [Version fusionada](https://huggingface.co/xiongwilee/context-or-weights-qwen3-8b-merged)
- [Version MLX 4-bit](https://huggingface.co/xiongwilee/context-or-weights-qwen3-8b-mlx-4bit)
- [Modelo base Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
- [Codigo, datos y resultados](https://github.com/xiongwilee/context-or-weights)
