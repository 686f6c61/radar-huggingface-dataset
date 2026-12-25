# oreriano/qwen3.5-9b-alfworld-rsi-public

## Resumen

`oreriano/qwen3.5-9b-alfworld-rsi-public` es un ajuste fino (fine-tuning) del modelo multimodal Qwen/Qwen3.5-9B publicado por el usuario oreriano en Hugging Face, orientado a tareas de agentes dentro del entorno ALFWorld (TextWorld). El modelo parte de la arquitectura y los pesos del Qwen3.5-9B original (9.409.813.744 parametros segun los metadatos del Hub) y se especializa en resolver juegos de texto interactivos mediante llamadas a herramientas (tool calling) emitidas en el ultimo turno del asistente.

Su relevancia radica en que documenta un proceso de adaptacion iterativo por rondas (el repositorio mantiene etiquetas como `round3` con el modelo completo, tokenizer, runtime Pi 1.4.0 y arnes de evaluacion) entrenado a partir de exitos verificados por replay y de exitos de practica de GLM-5.3. El autor reporta una tasa de exito del 97,08% (266/274 partidas) sobre los splits `valid_seen` y `valid_unseen` de ALFWorld, aunque advierte explicitamente de que se trata de resultados de adaptacion in-sample y no de una estimacion independiente de generalizacion.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors y con pipeline `image-text-to-text`, lo que indica soporte multimodal heredado del modelo base. El repositorio ocupa 70,2 GB, un tamano considerable que sugiere la inclusion de artefactos adicionales (runtime, arnes, snapshots) mas alla de los pesos BF16 fusionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (heredada de Qwen/Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (segun la instruccion de servicio del autor) |
| Tipos de cuantizacion | No disponible (el checkpoint publicado es BF16 fusionado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-9B, un transformer multimodal con capacidad de entrada imagen-texto (`image-text-to-text`) y soporte de razonamiento y tool calling segun la propia model card. El ajuste fino se realizo sobre el modelo base y el resultado en BF16 se encuentra fusionado (merged) en el repositorio. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El entrenamiento se describe como un proceso por rondas ("Round 3" como etiqueta destacada) en el que se supervisaron exclusivamente las llamadas finales a herramientas del asistente registradas en trayectorias exitosas. Las fuentes de datos fueron exitos de estudiantes verificados por replay y exitos de practica generados por GLM-5.3. El autor indica que el arnes de evaluacion selecciona el mejor run completo entre varios evaluados con los mismos pesos, sin mezcla por partida, y que el muestreo puede alterar las puntuaciones. Los detalles completos de entrenamiento se remiten a `training_method.json`, no incluido en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline `image-text-to-text`).
- Soporte de tool calling / function calling, con parsing de herramientas estilo Qwen3 y soporte de razonamiento segun la instruccion de servicio del autor.
- Capacidad de agente interactivo multi-paso: el modelo emite comandos de juego a traves de bash en el entorno Pi, con un limite de 50 acciones de juego y 64 llamadas al modelo por episodio.
- Resolucion de tareas de manipulacion y navegacion en entornos de texto tipo ALFWorld/TextWorld.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento (thinking): mencionado como soporte en la configuracion de servicio, sin detalles adicionales.

## Casos de uso

- Evaluacion de agentes en ALFWorld: el modelo esta disenado para ejecutarse dentro del arnes publicado (`harness/evaluate.py`) y resolver episodios de `valid_seen` y `valid_unseen` con hasta 50 acciones por partida, lo que permite reproducir los resultados reportados (266/274) en un entorno Linux x86-64 con bubblewrap.
- Investigacion en aprendizaje por refuerzo con retroalimentacion verificable: el proceso de entrenamiento por rondas a partir de exitos verificados por replay sirve como referencia metodologica para experimentos de "RSI" (recursive self-improvement) sobre agentes.
- Desarrollo de agentes de tool calling en entornos simulados: el modelo puede integrarse en pipelines donde el agente deba emitir comandos estructurados a un controlador externo que devuelve observaciones, util para prototipar agentes de texto antes de llevarlos a entornos reales.
- Generacion de trayectorias sinteticas para destilacion: al resolver tareas de ALFWorld con alta tasa de exito, puede emplearse para generar datos de entrenamiento supervisado para modelos mas pequenos.
- Benchmarking de arneses de evaluacion: el repositorio incluye manifiesto de juegos con SHA-256, protocolo y puntuaciones, lo que permite comparar variantes de arnes o de configuracion de inferencia sobre el mismo checkpoint.
- Experimentos de inferencia con contexto largo: con 131.072 tokens de contexto configurados, es adecuado para tareas que requieran mantener historiales largos de observaciones y acciones, como episodios con muchas interacciones o analisis de trayectorias completas.

## Benchmarks y rendimiento

El autor reporta resultados sobre ALFWorld (evaluacion por episodio, puntuada por el flag `won` de TextWorld y verificada por replay desde el reset):

| Arnés | valid_seen / 140 | valid_unseen / 134 | Total / 274 |
|---|---:|---:|---:|
| H3 | 132 | 134 | 266 (97,08%) |

Advertencia del autor: son resultados de adaptacion in-sample; los mismos dos splits de validacion proporcionaron fallos de practica, exitos de entrenamiento y seleccion de arnes. El termino "unseen" se refiere unicamente al split original de ALFWorld. No se reclama una estimacion independiente de generalizacion. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 9.409.813.744 parametros en BF16, la inferencia requiere del orden de 18-20 GB solo para pesos, mas memoria para KV cache a 131.072 tokens de contexto, lo que en la practica exige GPUs de gama alta o cuantizacion.
- GPU recomendadas: no se indican en la informacion proporcionada; por tamano y contexto, serian necesarias A100/H100 o GPUs con al menos 40-80 GB para servir el contexto maximo sin cuantizar.
- Cabe en GPU de consumo: no disponible; con cuantizacion a 4 bits y contexto reducido podria caber en GPUs de 24 GB, pero no hay datos del autor que lo confirmen.
- Opciones de despliegue: el autor indica servir el checkpoint en un endpoint HTTP local compatible con OpenAI, con nombre de modelo `Qwen/Qwen3.5-9B`, longitud de contexto 131.072, parsing de herramientas Qwen3 y soporte de razonamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explicita.
- Latencia y throughput: no disponibles.
- Requisitos del entorno de evaluacion: Linux x86-64 con bubblewrap, namespaces de usuario sin privilegios, Python 3.12 y cadena de herramientas C++; datos oficiales de ALFWorld en `$ALFWORLD_DATA/json_2.1.1/valid_seen` y `valid_unseen`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oreriano/qwen3.5-9b-alfworld-rsi-public | 9.409.813.744 | 131.072 | 266/274 (in-sample, segun autor) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B (aprox.) | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Alternativas de agentes ALFWorld | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados comparables de otros modelos sobre ALFWorld ni de las especificaciones completas del modelo base, por lo que la comparativa se limita a la relacion base-ajuste.

## Limitaciones y advertencias

- Resultados in-sample: los 266/274 se obtuvieron sobre los mismos splits usados para generar fallos de practica, exitos de entrenamiento y seleccion de arnes; no constituyen una estimacion de generalizacion independiente.
- Seleccion del mejor run completo: cuando se evaluaron varios arneses con los mismos pesos, se eligio el mejor run global, sin mezcla por partida; el muestreo puede cambiar las puntuaciones.
- Entrenamiento restringido: solo se supervisaron las llamadas finales a herramientas del asistente registradas; el comportamiento fuera de ese formato no esta garantizado.
- Dependencia del entorno: la evaluacion requiere Linux x86-64, bubblewrap, namespaces de usuario sin privilegios, Python 3.12 y los datos oficiales de ALFWorld; no es un modelo autonomo fuera de ese arnes.
- Limites operativos: 50 acciones de juego y 64 llamadas al modelo por episodio.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingue.
- Sesgos y riesgo de alucinacion: no documentados por el autor; al ser un ajuste sobre trayectorias de un entorno de texto cerrado, el comportamiento fuera de ALFWorld no esta caracterizado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B puede tener condiciones adicionales no detalladas en la informacion disponible.
- Repositorio de 70,2 GB: requiere descargar el snapshot completo para reproducir la evaluacion, incluidos runtime y arnes.
- No se distribuyen soluciones de los juegos; el manifiesto verifica rutas y SHA-256 de los ficheros de juego.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oreriano/qwen3.5-9b-alfworld-rsi-public
- Rama round3: https://huggingface.co/oreriano/qwen3.5-9b-alfworld-rsi-public/tree/round3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Datos oficiales de ALFWorld: https://github.com/alfworld/alfworld/blob/master/alfworld/data/README.md
- Detalles de entrenamiento (referenciado en la model card): `training_method.json` en el repositorio
- Protocolo, puntuaciones y avisos de terceros (referenciados en la model card): `protocol.json`, `results.json`, `THIRD_PARTY_NOTICES.md` en el repositorio
