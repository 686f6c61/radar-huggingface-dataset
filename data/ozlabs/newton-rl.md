# OzLabs/newton-rl

## Resumen

Newton-RL (E1) es un ajuste fino del modelo abierto gpt-oss-20b de OpenAI, desarrollado por OzLabs para la competición White Circle Halo (pista `ft-gpt-oss`). El modelo está especializado en descubrimiento científico activo: en lugar de limitarse a responder preguntas, interactúa con un entorno simulado mediante llamadas a herramientas (`experiment`, `fit`, `submit_model`) para sondear un mundo físico oculto y ruidoso, proponer formulas candidatas y presentar una ley que se evalua sobre 64 puntos ocultos.

El entrenamiento se realizo con la herramienta Halo 1.3.0 aplicando GRPO ambiental (DAPO sin KL mas R3 routing replay) sobre un LoRA de rango 32 que posteriormente se fusiono en el modelo base. Se ejecutaron 128 pasos con learning rate 1e-5 y semilla 42, usando el dataset generado proceduralmente `OzLabs/newton-rl-bundle`.

La relevancia de esta ficha es doble: por un lado documenta un caso concreto de RL aplicado a razonamiento cientifico sobre una arquitectura MoE de 20.900 millones de parametros; por otro, permite evaluar si el ajuste mejora la capacidad de descubrimiento sin degradar las capacidades generales del modelo base, que se mantienen en el 95,0% en la evaluacion de 60 items.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (gpt-oss-20b), capa MoE en MXFP4 nativo |
| Parametros totales | 20.914.757.184 (20,9 B) |
| Parametros activos | 3,6 B (heredado del base gpt-oss-20b) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MXFP4 nativo en capas MoE; pesos en BF16 en el repo (base `unsloth/gpt-oss-20b-BF16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del base) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de gpt-oss-20b, un transformer con mezcla de expertos (MoE) de 20,9 B de parametros totales y 3,6 B activos, entrenado por OpenAI con cuantizacion MXFP4 nativa en las capas MoE y formato de respuesta harmony. Sobre esa base, OzLabs aplico un LoRA de rango 32 entrenado con GRPO ambiental: el modelo recibe recompensas derivadas de la calidad de las leyes fisicas que descubre en un entorno simulado, no de pares pregunta-respuesta estaticos.

El algoritmo combina DAPO sin termino KL (para evitar el colapso hacia la politica de referencia) con R3 routing replay, una tecnica que replica las decisiones de enrutamiento de expertos durante el entrenamiento para estabilizar el aprendizaje en arquitecturas MoE. Se realizaron 128 pasos con learning rate 1e-5 y semilla 42; el adaptador LoRA se fusiono posteriormente en el modelo base, por lo que los pesos publicados son los del modelo completo ajustado. El dataset de entrenamiento se genero de forma procedural mediante `scripts/newton_rl/build_datasets.py`.

## Capacidades

- Razonamiento cientifico activo: sondeo de entornos mediante la herramienta `experiment(inputs)` bajo un presupuesto fijo de interacciones.
- Ajuste de formulas: uso de `fit(expression)` para contrastar hipotesis contra datos ruidosos.
- Presentacion de leyes: envio de la ley final mediante `submit_model(expression)`, evaluada sobre 64 puntos ocultos.
- Tool calling / function calling nativo, heredado de gpt-oss-20b.
- Capacidades agenticas multi-paso: el bucle experimentar-ajustar-enviar requiere planificacion secuencial.
- Razonamiento configurable (low, medium, high) y acceso completo a la cadena de pensamiento mediante etiquetas think.
- Generacion de texto general, codigo y matematicas a nivel del base gpt-oss-20b (95,0% en la evaluacion de capacidad general de 60 items).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Descubrimiento de leyes fisicas simuladas: el modelo se integra en entornos de investigacion que exponen una API de experimentacion y devuelve una expresion simbolica; es adecuado porque el ajuste GRPO esta orientado exactamente a maximizar la recompensa R0 = clip(1 − NMSE, 0, 1) sobre puntos ocultos.
- Automatizacion de ciclos experimentales en laboratorio simulado: pipelines que necesitan decidir que experimento ejecutar a continuacion bajo un presupuesto limitado, aprovechando la politica aprendida de seleccion de entradas.
- Generacion de hipotesis con validacion empirica: en flujos de analisis de datos donde el modelo propone una formula, la contrasta con `fit` y descarta las que no ajustan, reduciendo el coste de revision manual.
- Educacion y divulgacion cientifica: el modelo puede explicar el proceso de descubrimiento paso a paso, mostrando la cadena de razonamiento (etiquetas think) para fines didacticos.
- Investigacion en RL aplicado: servir como referencia reproducible de un ajuste GRPO sobre gpt-oss-20b, con receta, dataset y script de evaluacion publicos, para comparar variantes de entrenamiento.
- Agentes cientificos en produccion con tool calling: integracion en orquestadores de agentes que ya hablan el formato harmony de OpenAI, ya que el modelo conserva el soporte nativo de function calling.
- Evaluacion comparativa de modelos cientificos: usar la metrica R0 con B=4 y B=8 como test estandar para medir la capacidad de descubrimiento de otros modelos de la misma familia.

## Benchmarks y rendimiento

Resultados publicados en la model card (R0 = clip(1 − NMSE, 0, 1), media de 3 semillas, seleccion automatica de presupuesto):

| Evaluacion | Base gpt-oss-20b | Newton-RL (E1) |
|---|---|---|
| Estructuras no vistas, B=8, autoseleccion | 0,2855 | 0,5161 |
| Estructuras no vistas, B=4, autoseleccion | 0,1977 | 0,3373 |
| En distribucion, B=8, autoseleccion | 0,2071 | 0,4900 |
| Capacidad general (60 items) | 95,0% | 95,0% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB con cuantizacion MXFP4 nativa (dato del base gpt-oss-20b); en BF16 el repo ocupa 41,9 GB, por lo que se necesita al menos una GPU de 48 GB o descuantizar a 4 bits.
- GPU recomendadas: H200 (usada en el script de evaluacion oficial, ~12 min por ejecucion), H100, A100 80 GB para BF16; RTX 4090 (24 GB) viable con MXFP4 o cuantizaciones de 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y GPUs con 16 GB o mas usando MXFP4.
- Opciones de despliegue: transformers (con `pipeline` o `transformers serve`), vLLM (servidor compatible con OpenAI), llama.cpp y Ollama para cuantizaciones GGUF del base, TGI si se convierte el checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada; el script de evaluacion reporta ~12 min en 1× H200 para el conjunto de evaluacion completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Newton-RL (E1) | 20,9 B (3,6 B activos) | no disponible | Descubrimiento cientifico activo (GRPO) | Apache-2.0 | Hugging Face |
| gpt-oss-20b (base) | 20,9 B (3,6 B activos) | no disponible | Razonamiento y agentes generales | Apache-2.0 | Hugging Face |
| gpt-oss-120b | 117 B (5,1 B activos) | no disponible | Produccion, razonamiento alto | Apache-2.0 | Hugging Face |

La comparativa se limita a la familia gpt-oss porque no se dispone de datos de otros modelos especializados en descubrimiento cientifico en la informacion proporcionada.

## Limitaciones y advertencias

- La recuperacion simbolica exacta de las leyes se mantiene baja (0-5%), segun la propia model card.
- Con presupuesto B=2 el modelo no supera al base, por lo que su ventaja depende de disponer de al menos 4 experimentos.
- El ajuste esta orientado a un entorno simulado concreto; el rendimiento fuera de esa distribucion (otros dominios fisicos, otros formatos de herramientas) no esta validado.
- Riesgo de alucinacion en la generacion de expresiones simbolicas: el modelo puede producir formulas sintacticamente validas pero fisicamente incorrectas.
- Idiomas soportados no documentados; el entrenamiento se realizo presumiblemente en ingles.
- Sesgos conocidos: no documentados en la informacion proporcionada, pero hereda los del base gpt-oss-20b.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar la system card de gpt-oss-20b para restricciones de uso aceptable.
- El checkpoint publicado esta en BF16 (41,9 GB); para produccion en GPU de consumo hay que cuantizar y verificar que la cuantizacion no degrade la politica de descubrimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OzLabs/newton-rl
- Writeup: https://huggingface.co/spaces/OzLabs/newton-rl
- Codigo y receta: https://github.com/ozlabsai/halo/tree/newton-rl
- Dataset: https://huggingface.co/datasets/OzLabs/newton-rl-bundle
- Demo en vivo: https://huggingface.co/spaces/guychuk/newton-rl-live
- Herramienta Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Formato harmony: https://github.com/openai/harmony
- System card de gpt-oss: https://openai.com/index/gpt-oss-model-card
- Blog de OpenAI sobre gpt-oss: https://openai.com/index/introducing-gpt-oss/
