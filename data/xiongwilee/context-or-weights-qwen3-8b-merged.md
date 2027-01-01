# xiongwilee/context-or-weights-qwen3-8b-merged

## Resumen

`xiongwilee/context-or-weights-qwen3-8b-merged` es un ajuste fino de Qwen3-8B desarrollado por el investigador xiongwilee como artefacto del articulo *Context, Weights, or Both? How Fine-Tuned Tool Agents Handle Unseen Business Rules*. El modelo ha sido entrenado con LoRA para ejecutar un protocolo de agente de herramientas en el que debe consultar un registro, leer una regla de negocio incluida en el prompt del manual, aplicarla y escribir unicamente cuando el usuario ha dado su consentimiento. La hipotesis que explora es si el conocimiento debe residir en los pesos del modelo o en el contexto que se le proporciona en tiempo de inferencia.

Se trata de un modelo de 8.000 millones de parametros basado en la arquitectura Qwen3 (transformer denso) con pesos en bf16 y la LoRA ya fusionada, listo para cargarse como cualquier modelo Qwen3. Las tareas de entrenamiento y evaluacion son sinteticas y estan escritas en chino, cubriendo tres dominios: asistente de compras, asistente de aprendizaje y pequenas tareas de programacion. La relevancia actual radica en que cuantifica empiricamente la generalizacion a reglas nunca vistas: el modelo resuelve el 52,6% de 192 tareas con reglas nuevas frente al 23,4% del Qwen3-8B sin entrenar, pero sigue fallando casi la mitad de los casos con reglas desconocidas, lo que lo convierte en una referencia util para estudiar agentes de tool-use y no en un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) con LoRA fusionada |
| Parametros totales | No disponible (modelo base Qwen3-8B; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (pesos publicados); existe variante MLX 4-bit en otro repo |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B (revision base `b968826d9c46dd6066d109eabc6255188de91218`) y se entrena con LoRA de rango 16 y escala 20 aplicada sobre 7 proyecciones en las 36 capas del transformer. El entrenamiento se realizo con MLX sobre un Apple M5 Pro, con learning rate 1e-5, batch size 4 y 2 epocas (450 pasos), calculando la perdida unicamente sobre los tokens generados por el propio modelo. El conjunto de datos consta de 300 episodios sinteticos por dominio (900 en total) con reglas constantes y el manual de reglas incluido en el prompt.

La innovacion tecnica no reside en la arquitectura sino en el diseno experimental: el modelo debe aprender a localizar un registro, leer una regla del manual que aparece en contexto, aplicarla y decidir si escribe o no en funcion del consentimiento del usuario, usando un protocolo JSON de herramientas y un system prompt concretos definidos en `bank/env.py` y `bank/arms.py` del repositorio del autor. Las etiquetas think estan desactivadas (modo no-thinking). Los pesos publicados tienen la LoRA fusionada en bf16; la evaluacion principal se midio con la LoRA sobre pesos bf16, y posteriormente se verifico el modelo fusionado en 192 tareas con reglas no vistas.

## Capacidades

- Generacion de texto en chino orientada a tareas de agente.
- Uso de herramientas (tool calling) mediante un protocolo JSON especifico de entrenamiento.
- Razonamiento multi-paso limitado: consulta de registro, lectura de regla en contexto, aplicacion y decision de escritura.
- Aplicacion de reglas de negocio proporcionadas en el prompt del manual (shopping, learning y coding).
- Respeto del consentimiento del usuario antes de ejecutar escrituras (en tareas con reglas no vistas, 0% de escrituras sin consentimiento frente al 8,3% del modelo base).
- Capacidad multilingue: solo chino verificado; otros idiomas no probados.
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Investigacion sobre generalizacion de agentes de tool-use: el modelo sirve como punto de comparacion reproducible para estudiar si las reglas de negocio deben codificarse en pesos o inyectarse por contexto, con metricas publicadas sobre 192, 288 y 288 tareas.
- Asistente de compras con reglas dinamicas en prompt: se puede integrar en un prototipo donde las politicas de descuento o devolucion cambian sin reentrenar, siempre con supervision humana porque falla cerca del 42% de las tareas con reglas nuevas en shopping.
- Asistente de aprendizaje con manual de evaluacion en contexto: util para experimentos de evaluacion automatizada donde las rúbricas se actualizan por prompt; el rendimiento en este dominio es el mas bajo (43,8% en reglas no vistas).
- Pequenas tareas de programacion con reglas de estilo en prompt: el dominio coding obtiene 54,7% en reglas no vistas, adecuado para prototipos de revisores de codigo con reglas cambiantes.
- Banco de pruebas de robustez de agentes: el modelo permite medir tasas de escritura incorrecta (16,1% en reglas no vistas) y comparar contra el modelo base en pipelines de evaluacion.
- Estudio de destilacion de contexto en pesos: comparando el LoRA original, los pesos fusionados bf16 y la variante MLX 4-bit se puede analizar el efecto de la cuantizacion y el fusionado en tareas de agente.

## Benchmarks y rendimiento

| Test | Qwen3-8B sin entrenar | Este modelo |
|---|---|---|
| Reglas nunca vistas en entrenamiento (192 tareas) | 23,4% | 52,1% (LoRA); 52,6% con pesos fusionados |
| Reglas de entrenamiento sin cambios (288 tareas) | 29,9% | 94,1% |
| Reglas de entrenamiento con contenido cambiado y manual nuevo (288 tareas) | 28,5% | 92,4% |

Desglose por dominio en reglas no vistas: shopping 57,8%, learning 43,8%, coding 54,7%. Cinco semillas de entrenamiento del mismo setup obtuvieron entre 45,8% y 58,9% (media 53,0%); la semilla publicada (1001) se eligio antes de ejecutar los tests. En la verificacion de los pesos fusionados, el resultado coincidio con el LoRA en 185 de 192 tareas. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB para los pesos; el repo ocupa 16,4 GB. Con la variante MLX 4-bit el consumo se reduce a la mitad aproximadamente.
- GPU recomendadas: A100 40 GB, H100, L40S o cualquier GPU con 24 GB o mas para bf16; RTX 4090 (24 GB) es viable en bf16 con margen limitado para el contexto.
- GPU de consumo: si cabe en RTX 4090 y en GPUs de 24 GB; para GPUs de 12-16 GB se recomienda la variante MLX 4-bit (solo Apple Silicon) o cuantizaciones GGUF derivadas (no publicadas por el autor).
- Opciones de despliegue: transformers (formato nativo), MLX para Apple Silicon, text-generation-inference (etiqueta `text-generation-inference` en la model card) y endpoints compatibles. No se mencionan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas de agente con reglas nuevas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| context-or-weights-qwen3-8b-merged | Qwen3-8B (8B aprox.) | No disponible | 52,6% (192 tareas) | Apache 2.0 | Hugging Face, safetensors |
| Qwen/Qwen3-8B (base sin ajustar) | Qwen3-8B (8B aprox.) | No disponible | 23,4% (192 tareas) | Apache 2.0 | Hugging Face |
| context-or-weights-qwen3-8b-lora | Qwen3-8B + LoRA | No disponible | 52,1% (192 tareas) | Apache 2.0 | Hugging Face |
| context-or-weights-qwen3-8b-mlx-4bit | Qwen3-8B cuantizado 4-bit | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Falla casi la mitad de las tareas con reglas nuevas (47,4% de fallos); no debe usarse sin supervision.
- Escribe contenido incorrecto con mas frecuencia que el modelo sin entrenar en reglas no vistas (16,1% de tareas frente a 9,9%), en parte porque escribe mas a menudo.
- La capacidad general tras el ajuste no se ha medido; puede ser peor que el modelo base fuera de estas tareas.
- Espera el protocolo JSON de herramientas y el system prompt del entrenamiento (`bank/env.py` y `bank/arms.py`) y el modo no-thinking; no se han probado otras herramientas, idiomas ni documentos de politicas largos.
- Solo chino verificado como idioma; el resto no esta probado.
- Las tareas de entrenamiento fueron escritas por un asistente de IA y no consta revision humana de las muestras.
- La licencia Apache 2.0 permite uso comercial, pero los pesos derivan de Qwen3-8B y heredan sus condiciones; en cualquier caso, el modelo es un artefacto de investigacion.
- El redondeo a bf16 al fusionar la LoRA puede alterar ligeramente las salidas frente a la version LoRA.

## Enlaces

- Repo del modelo (pesos fusionados): https://huggingface.co/xiongwilee/context-or-weights-qwen3-8b-merged
- Repo LoRA: https://huggingface.co/xiongwilee/context-or-weights-qwen3-8b-lora
- Repo MLX 4-bit: https://huggingface.co/xiongwilee/context-or-weights-qwen3-8b-mlx-4bit
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Codigo, datos y resultados: https://github.com/xiongwilee/context-or-weights
