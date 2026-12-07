# ParetoQaft/1_4B-looped-4bit-nemotron

## Resumen

1_4B-looped-4bit-nemotron es una cuantizacion W4A16 del modelo ByteDance/Ouro-1.4B, un transformer con arquitectura de bucles (looped transformer) en el que 24 capas compartidas se reutilizan durante 4 iteraciones de computo. Lo desarrolla el usuario ParetoQaft y se publica en Hugging Face como un checkpoint de generacion de texto en formato AutoGPTQ con pesos int4 simetricos y tamano de grupo 128. El objetivo es reducir la huella de memoria del modelo base manteniendo la mayor parte de su calidad en tareas de razonamiento aritmetico.

La relevancia de esta ficha es doble. Por un lado, demuestra una tecnica de cuantizacion adaptada a arquitecturas no convencionales: AutoRound 0.9.2 se ha parcheado para calibrar cada bloque compartido conjuntamente sobre las entradas de las cuatro iteraciones del bucle, de modo que un unico juego de pesos cuantizados sirve para todas las vueltas. Por otro, ofrece un punto de comparacion concreto frente al modelo en BF16: 75,4 % de exact match en GSM8k (3-shot) frente a 77,9 %, es decir, una perdida de 2,5 puntos porcentuales.

El modelo tiene 1.434.652.673 parametros totales, un repositorio de 1,0 GB y requiere cargarse con `trust_remote_code=True` porque incluye el codigo de modelado de Ouro. No se dispone de informacion sobre licencia ni sobre idiomas soportados en los metadatos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer): 24 capas compartidas, 4 iteraciones |
| Parametros totales | 1.434.652.673 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16, int4 simetrico, group size 128, formato AutoGPTQ |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors empaquetados en AutoGPTQ (GPTQ 4-bit) |
| Modelo base | ByteDance/Ouro-1.4B |
| Metodo de cuantizacion | AutoRound 0.9.2 parcheado para arquitectura con bucles |
| Dataset de calibracion | ParetoQaft/nemotron_calib (512 muestras x 2048 tokens) |
| Tamano del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de ByteDance/Ouro-1.4B: un transformer en el que un unico conjunto de 24 capas se ejecuta de forma iterativa cuatro veces, reutilizando los mismos pesos en cada vuelta. Este diseno permite aumentar la profundidad efectiva del computo sin incrementar el numero de parametros, a costa de un mayor coste de inferencia secuencial. La cuantizacion se aplica sobre ese esquema compartido, lo que plantea un problema tecnico: los pesos de un bloque reciben activaciones distintas en cada iteracion del bucle.

Para resolverlo, el autor parchea AutoRound 0.9.2 de modo que cada bloque compartido se calibra conjuntamente sobre sus entradas procedentes de las cuatro iteraciones, con propagacion de entradas cuantizadas (`enable_quanted_input=True`) y extension algoritmica (`enable_alg_ext=True`). La calibracion usa 512 muestras de 2048 tokens del dataset ParetoQaft/nemotron_calib, 1000 iteraciones, batch de 8 y semilla 42. El resultado se empaqueta en AutoGPTQ con cuantizacion simetrica int4 y grupo de 128. El bundle de reproduccion, con requisitos fijados, el parche de AutoRound, el script de entrada y utilidades de desquantizacion, esta publicado en ParetoQaft/looped-autoround-ouro. No se detalla en la informacion disponible la composicion del dataset de preentrenamiento original de Ouro ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Razonamiento aritmetico y resolucion de problemas matematicos de varios pasos, evidenciado por la evaluacion en GSM8k con 3 ejemplos (few-shot).
- Razonamiento multi-paso mediante el mecanismo de bucles, que reaplica las mismas capas para profundizar el computo.
- Inferencia en 4 bits con activaciones en 16 bits (W4A16), lo que reduce el peso en memoria respecto al modelo en BF16.
- Carga mediante `transformers` con `trust_remote_code=True`, ya que el repositorio incluye el codigo de modelado de Ouro.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision o audio: no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion en arquitecturas no estandar: sirve como referencia reproducible para investigadores que quieran medir el impacto de AutoRound sobre modelos con pesos compartidos entre iteraciones, usando el bundle de reproduccion publicado.
- Despliegue de razonamiento aritmetico en entornos con VRAM limitada: con 1,4B parametros en 4 bits, el checkpoint ocupa aproximadamente 1 GB, lo que permite ejecutar tareas de resolucion de problemas matematicos en GPUs de gama media o incluso en CPU con las herramientas adecuadas.
- Generacion de texto conversacional en prototipos: la etiqueta `conversational` y el formato de chat del modelo base lo hacen adecuado para asistentes de texto en fase de prueba donde el coste de infraestructura sea prioritario.
- Investigacion sobre eficiencia de inferencia: al comparar el modelo cuantizado con el BF16 en GSM8k se obtiene una curva concreta de compromiso calidad-memoria (75,4 % frente a 77,9 %), util para decidir umbrales de cuantizacion en produccion.
- Base para experimentos de destilacion o ajuste fino ligero: al ser un checkpoint de 1 GB en safetensors, se puede cargar y adaptar en flujos de trabajo con recursos modestos, siempre que se respete la licencia del modelo base (no disponible en esta ficha).
- Validacion de pipelines de cuantizacion en CI: el script de entrada y el parche de AutoRound publicados permiten integrar la reproducion del checkpoint en pruebas automatizadas que verifiquen que futuras versiones de AutoRound mantienen la calidad en arquitecturas con bucles.

## Benchmarks y rendimiento

| Benchmark | Este modelo (W4A16) | BF16, 4 loops |
|---|---|---|
| GSM8k, 3-shot, 1319 preguntas (exact match) | 75,4 % | 77,9 % |

No se han publicado en la informacion disponible resultados de otros benchmarks como MMLU, HumanEval o tareas de conocimiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB solo para pesos en 4 bits; con overhead de activaciones, cache KV y el codigo de modelado, el consumo real sera superior y dependera de la longitud de contexto, que no esta documentada.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM deberia poder cargar el modelo; se recomiendan tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores para mayor throughput. En el extremo profesional, A100 o H100 no son necesarias por tamano, pero pueden usarse para lotes grandes.
- Cabe en GPU de consumo: si, en la mayoria de GPUs consumer modernas con 6 GB o mas de VRAM, siempre que el contexto no sea muy largo.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via documentada. El formato AutoGPTQ es compatible con librerias de inferencia GPTQ, aunque la arquitectura con bucles puede requerir el codigo personalizado incluido en el repositorio. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Cabe esperar un coste de inferencia superior al de un transformer de 1,4B convencional, porque cada token atraviesa las 24 capas cuatro veces.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | GSM8k | Licencia |
|---|---|---|---|---|---|
| ParetoQaft/1_4B-looped-4bit-nemotron | 1,43B | no disponible | W4A16, int4 g128 | 75,4 % (3-shot) | no disponible |
| ByteDance/Ouro-1.4B (BF16) | 1,43B | no disponible | BF16 | 77,9 % (3-shot) | no disponible |
| Otros modelos de ~1,4B en 4 bits | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa solo es posible con el modelo base, ya que la informacion proporcionada no incluye datos de otras alternativas de la misma categoria. La diferencia de 2,5 puntos en GSM8k situa a esta cuantizacion como una opcion con perdida moderada de calidad a cambio de reducir el peso a aproximadamente un cuarto del original.

## Limitaciones y advertencias

- La perdida de calidad frente al BF16 es medible: 2,5 puntos porcentuales en GSM8k, lo que puede ser relevante en tareas aritmeticas de alta precision.
- La licencia no esta indicada en los metadatos, por lo que no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base ByteDance/Ouro-1.4B antes de cualquier despliegue en produccion.
- No se documentan los idiomas soportados, por lo que no se puede garantizar un rendimiento adecuado fuera del ingles o de los idiomas del dataset de calibracion.
- La longitud de contexto no esta disponible, lo que impide planificar aplicaciones que dependan de ventanas largas.
- La arquitectura con bucles implica cuatro pasadas por las mismas capas, con mayor latencia por token que un transformer de parametros equivalentes.
- Requiere `trust_remote_code=True`, lo que ejecuta codigo Python incluido en el repositorio; conviene auditar ese codigo antes de usarlo en entornos sensibles.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano, no mitigado de forma especifica segun la informacion disponible.
- La cuantizacion se calibro sobre un dataset concreto (ParetoQaft/nemotron_calib); un dominio de uso muy distinto puede degradar mas el rendimiento que lo observado en GSM8k.
- El numero de descargas (56) y de likes (0) es muy bajo, por lo que no hay evidencia comunitaria amplia sobre su comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ParetoQaft/1_4B-looped-4bit-nemotron
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B
- Dataset de calibracion: https://huggingface.co/datasets/ParetoQaft/nemotron_calib
- Bundle de reproduccion (parche de AutoRound, script de entrada, desquantizacion): https://huggingface.co/ParetoQaft/looped-autoround-ouro
