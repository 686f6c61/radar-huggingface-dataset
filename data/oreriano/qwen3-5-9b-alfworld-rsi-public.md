# oreriano/qwen3.5-9b-alfworld-rsi-public

## Resumen

`oreriano/qwen3.5-9b-alfworld-rsi-public` es un ajuste fino (fine-tuning) del modelo base Qwen3.5-9B, con 9.409.813.744 paramentos, publicado por el usuario oreriano bajo licencia Apache 2.0. El checkpoint corresponde a la ronda 3 ("M3") de una serie iterativa de adaptacion para el entorno de agentes ALFWorld, un benchmark de tareas textuales de tipo "text-based embodied agent" en el que el modelo debe completar objetivos mediante comandos en lenguaje natural. El repositorio incluye varias revisiones (model-round0 a model-round3) y el modelo se distribuye junto con un "harness" de agente separado (Pi Harness H3) que se descarga desde otro repositorio.

El modelo esta pensado para usarse como nucleo de un agente conversacional que interactua con ALFWorld a traves de llamadas a herramientas (tool calls). Su relevancia radica en que documenta un proceso de mejora iterativa con verificacion por replay: segun la model card, el sistema M3 + H3 resolvio 266 de 274 partidas (97,08%) en las dos particiones de validacion del benchmark. Es importante senalar que estos resultados son de adaptacion in-sample: las mismas particiones se usaron para seleccionar fallos de practica, exitos de entrenamiento y el harness, por lo que no constituyen una estimacion independiente de generalizacion.

El checkpoint esta fusionado en BF16, se distribuye en formato safetensors para transformers y ocupa 70,2 GB en el repositorio del Hub (incluyendo todas las revisiones y artefactos auxiliares). No se proporcionan datos sobre longitud de contexto, idiomas soportados ni cuantizaciones disponibles en la informacion consultada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Qwen3.5-9B; detalles no disponibles) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint fusionado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano del repositorio | 70,2 GB |
| Descargas | 68 |
| Likes | 0 |
| Creado | 2026-12-24 |
| Actualizado | 2026-12-27 |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Qwen3.5-9B, un transformer de aproximadamente 9.400 millones de parametros. No se documentan en la informacion disponible detalles sobre el numero de capas, dimensiones de atencion, mecanismo de atencion (lineal o completa), ventana de contexto ni si existe mezcla de expertos. El pipeline declarado es `image-text-to-text`, lo que sugiere que el modelo base es multimodal, aunque las tareas de ALFWorld son puramente textuales y el uso documentado del checkpoint es como agente de texto con llamadas a herramientas.

El ajuste fino de esta ronda (M3) se realizo a partir de exitos del estudiante verificados por replay y de exitos de practica generados con GLM-5.3. Solo se supervisaron las llamadas finales a herramientas del asistente registradas en las trazas; es decir, el entrenamiento no supervisa el razonamiento intermedio, sino la accion final emitida. El resultado del ajuste en BF16 esta fusionado en los pesos finales. El sistema completo se evalua junto con el harness H3, que se distribuye por separado, y la model card subraya que los resultados publicados emplean el mejor run completo entre varios harness evaluados, sin mezcla por partida. Existe un archivo `training_method.json` en el repositorio con los detalles de entrenamiento, pero su contenido no se ha incluido en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de agente en entornos textuales.
- Llamada a herramientas (tool / function calling): la supervision del ajuste se centra en las llamadas finales a herramientas del asistente.
- Ejecucion de agentes multi-paso: pensado para episodios ALFWorld con objetivos, observaciones y comandos secuenciales.
- Soporte de entorno multimodal declarado en el pipeline (`image-text-to-text`), heredado del modelo base; no se documenta uso especifico de vision en las trazas de ALFWorld.
- Capacidades multilingues: no disponibles; la model card no lista idiomas y el entrenamiento documentado se centra en tareas ALFWorld en ingles.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.
- Capacidades de codigo, matematicas o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en agentes embodied textuales: usar el checkpoint como politica que decide la siguiente accion en episodios ALFWorld, emparejado con el harness H3, para reproducir el 97,08% reportado sobre las particiones de validacion.
- Evaluacion de tecnicas de RSI (recursive self-improvement): el repositorio conserva las rondas M0 a M3 y un release combinado original, lo que permite comparar checkpoints y harness a lo largo de las iteraciones.
- Desarrollo de harnesses de agentes: al separar modelo y harness, permite iterar sobre el componente de orquestacion sin reentrenar los pesos, usando H3, H2 o H1 como referencia.
- Experimentos de aprendizaje a partir de trazas verificadas por replay: sirve como caso de estudio de entrenamiento supervisado solo sobre llamadas finales a herramientas.
- Integracion via API compatible: la model card indica que el alias de API `Qwen/Qwen3.5-9B` puede servir los pesos de esta ronda, lo que facilita pruebas en endpoints compatibles.
- Validacion de reproducibilidad: el repositorio incluye `SHA256SUMS`, `agent.json` y `protocol.json` para verificar integridad de pesos, emparejamiento exacto modelo + harness y ajustes de evaluacion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre ALFWorld (ronda 3, sistema M3 + H3). Cada fila es un run completo con un episodio puntuado por partida, evaluado con el flag `won` de TextWorld y verificacion por replay desde el reset.

| Particion | Partidas | Resueltas |
|---|---:|---:|
| valid_seen | 140 | 132 |
| valid_unseen | 134 | 134 |
| Overall | 274 | 266 (97,08%) |

Advertencias declaradas por el propio autor: los resultados son de adaptacion in-sample (las mismas particiones se usaron para fallos de practica, exitos de entrenamiento y seleccion de harness); la palabra "unseen" se refiere unicamente a la particion original de ALFWorld; no se reclama una estimacion independiente de generalizacion; se selecciono el mejor run completo entre varios harness evaluados con estos pesos; y el muestreo puede alterar las puntuaciones.

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, un modelo de 9.400 millones de parametros en BF16 requiere aproximadamente 19 GB solo para pesos, sin contar cache KV ni overhead.
- GPU recomendadas: no disponibles en la documentacion; por tamano, GPUs de 24 GB o mas (por ejemplo A10, L4 x2, RTX 4090) en BF16, o menos si se aplica cuantizacion, que no esta documentada.
- Encaje en GPU de consumo: no confirmado; en FP16/BF16 no cabe en una GPU de 16 GB y requiere al menos 24 GB de VRAM (por ejemplo RTX 4090) si no se cuantiza.
- Opciones de despliegue: libreria transformers, con carga via `snapshot_download` de Hugging Face usando la revision `model-round3`. No se documenta soporte verificado para vLLM, llama.cpp, Ollama ni TGI, y el repositorio no ofrece artefactos GGUF.
- Latencia y throughput: no disponibles.
- Requisitos de directorio: la descarga del checkpoint y del harness se hace en directorios separados; el repositorio completo ocupa 70,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oreriano/qwen3.5-9b-alfworld-rsi-public (este) | 9.409.813.744 | no disponible | ALFWorld valid_seen 132/140, valid_unseen 134/134, overall 266/274 (in-sample) | Apache 2.0 | Hugging Face, revisiones M0-M3 |
| Qwen/Qwen3.5-9B (base) | 9.409.813.744 | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Rondas anteriores M0, M1, M2 del mismo repo | mismas | no disponible | no disponible en la informacion | Apache 2.0 | Revisiones del mismo repo |

Otros modelos agenticos de tamano similar orientados a ALFWorld no se han identificado en la informacion proporcionada.

## Limitaciones y advertencias

- Resultados in-sample: el 97,08% no puede interpretarse como generalizacion; las particiones de validacion se usaron tambien para entrenamiento y seleccion del harness.
- Seleccion del mejor run: se evaluaron varios harness y se reporta el mejor run completo, lo que introduce sesgo de seleccion.
- Sensibilidad al muestreo: la model card advierte que el muestreo puede cambiar las puntuaciones.
- Dependencia del harness: el rendimiento reportado aplica al emparejamiento exacto M3 + H3; usar el modelo con otro harness no garantiza resultados comparables.
- Sesgos: no se documentan sesgos conocidos del ajuste; al derivar de Qwen3.5-9B, hereda los sesgos del modelo base, no analizados en la informacion disponible.
- Riesgo de alucinacion: no evaluado; el entrenamiento supervisa solo llamadas finales a herramientas, no el razonamiento intermedio.
- Contexto e idiomas: no disponibles; puede afectar a tareas fuera de episodios ALFWorld de duracion acostumbrada.
- Licencia: Apache 2.0 permite uso comercial, pero la model card avisa de que se aplican licencias de terceros a sus componentes respectivos, incluido el harness en `oreriano/agent-rsi-harnesses`.
- Repositorio grande: 70,2 GB por las multiples revisiones; conviene descargar solo la revision necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oreriano/qwen3.5-9b-alfworld-rsi-public
- Revision model-round3: https://huggingface.co/oreriano/qwen3.5-9b-alfworld-rsi-public/tree/model-round3
- Revision model-round2: https://huggingface.co/oreriano/qwen3.5-9b-alfworld-rsi-public/tree/model-round2
- Revision model-round1: https://huggingface.co/oreriano/qwen3.5-9b-alfworld-rsi-public/tree/model-round1
- Revision model-round0: https://huggingface.co/oreriano/qwen3.5-9b-alfworld-rsi-public/tree/model-round0
- Release combinado original: https://huggingface.co/oreriano/qwen3.5-9b-alfworld-rsi-public/tree/1836f53c66b67255874a67bff784f37fc73c1d88
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de harnesses: https://huggingface.co/oreriano/agent-rsi-harnesses
- Guia del harness H3: https://huggingface.co/oreriano/agent-rsi-harnesses/blob/main/alfworld/round-3/README.md
- Archivos del harness H3: https://huggingface.co/oreriano/agent-rsi-harnesses/tree/main/alfworld/round-3
- Archivos auxiliares referenciados en la model card: `agent.json`, `training_method.json`, `protocol.json` y `SHA256SUMS` en el repositorio del modelo.
