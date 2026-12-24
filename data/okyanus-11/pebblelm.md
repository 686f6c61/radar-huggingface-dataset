# okyanus-11/PebbleLM

## Resumen
Pebble 1.0 es el paquete de modelo que utiliza la aplicacion PebbleLM, mantenida por el usuario okyanus-11. No se trata de un modelo entrenado desde cero ni de un fine-tune propio: es una copia renombrada del checkpoint cuantizado Q4_K_S de Qwen2.5-1.5B-Instruct, distribuido originalmente por bartowski en formato GGUF y ejecutado con llama.cpp a traves de llama-cpp-python. El archivo se distribuye como `pebble1.0.gguf`, con un tamano aproximado de 940 MB.

El modelo resuelve un caso de uso muy concreto: conversacion interactiva local en CPU, sin GPU y sin conexion, orientada a equipos de consumo. La aplicacion PebbleLM anade sobre los pesos un system prompt propio, memoria local basada en SQLite y recuperacion de documentos desde disco, pero esas capacidades pertenecen al software de aplicacion y no a los pesos del modelo.

Es relevante ahora porque ejemplifica una practica creciente en el ecosistema open source: empaquetar y rebautizar checkpoints de terceros para integrarlos en una aplicacion distribuible. Conviene tener claro que la autoria del modelo subyacente es de Alibaba Cloud / Qwen, y que la licencia aplicable es Apache-2.0. El modelo cuenta con 970 descargas y 1 like en el Hub en el momento de redactar esta ficha.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen2 (Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (1,54 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens por defecto en el runtime de PebbleLM; configurable (por ejemplo, 2.048) |
| Tipos de cuantizacion | Q4_K_S (unico archivo distribuido en este repo); etiqueta `imatrix` en los tags del Hub |
| Idiomas soportados | no disponible en los metadatos del repo; el modelo base Qwen2.5-1.5B-Instruct declara soporte multilingue amplio |
| Licencia | Apache-2.0 (heredada del modelo upstream); el codigo de la aplicacion PebbleLM usa MIT |
| Formato de pesos | GGUF (`pebble1.0.gguf`), ~940 MB |

## Arquitectura y entrenamiento
Pebble 1.0 hereda integramente la arquitectura de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso de aproximadamente 1,54 mil millones de parametros, con atencion causal estandar y sin mecanismos de mezcla de expertos. No se ha publicado en esta ficha informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion del modelo upstream, por lo que esos datos deben consultarse en la documentacion de Qwen.

La unica transformacion aplicada por el autor del paquete es la cuantizacion a Q4_K_S, realizada por bartowski, y el renombrado del archivo. No hay entrenamiento adicional, fine-tuning, RLHF posterior ni modificacion de pesos por parte de PebbleLM. La inferencia se realiza con llama.cpp via llama-cpp-python, con carga de modelo mediante memory-mapping y asignacion por defecto en CPU (capas GPU desactivadas en el runtime de PebbleLM). El formato de conversacion es ChatML.

## Capacidades
- Generacion de texto conversacional en un unico turno y en multiples turnos, con plantilla ChatML.
- Estilo asistente por tratarse de un modelo de la familia Instruct.
- Razonamiento basico y respuesta a preguntas generales, acotado por el tamano de 1,5B parametros.
- Comprension y generacion de codigo a nivel basico, sin garantias de correccion en tareas complejas.
- Multilingue: el modelo base Qwen2.5 declara soporte de multiples idiomas; sin confirmacion especifica en este repo.
- Ejecucion offline en CPU, sin requisitos de red tras la descarga del archivo.
- Integracion en PebbleLM con memoria local SQLite y recuperacion de documentos desde disco, como funcionalidades de la aplicacion, no del modelo.
- Tool calling y function calling: no documentado en la model card de este repositorio; el modelo base Qwen2.5-1.5B-Instruct lo soporta, pero PebbleLM no lo expone en su runtime por defecto.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito: no disponible (la evaluacion externa se realizo con control de razonamiento desactivado).

## Casos de uso
- Asistente personal en CPU sin GPU: el runtime de PebbleLM carga el GGUF en memoria mapeada y permite conversar con 4.096 tokens de contexto en un portatil domestico, sin conexion a internet.
- Chat de terminal para desarrolladores: la aplicacion expone `python -m pebble chat-base` y permite ajustar contexto y longitud de respuesta, util como asistente de consulta rapida en una shell.
- Prototipado de aplicaciones conversacionales: sirve para validar pipelines de chat, plantillas ChatML y gestion de historial antes de migrar a modelos mayores.
- Recuperacion de documentos locales de pequeno corpus: PebbleLM incorpora recuperacion sobre SQLite; con un contexto de 4.096 tokens es adecuado para fragmentos cortos y preguntas acotadas, no para corpus extensos.
- Educacion y experimentacion en cuantizacion: comparar la salida de Q4_K_S frente a pesos de mayor precision permite estudiar el impacto de la cuantizacion en un modelo de 1,5B.
- Pruebas de humo y evaluacion continua: el autor publica un dataset de prompts de evaluacion (PebbleLM-Eval) para comprobar que la instalacion funciona y que las respuestas son razonables tras cambios en el runtime.
- Despliegue en entornos air-gapped: al ser un unico archivo GGUF, se puede distribuir en soportes fisicos a maquinas sin acceso a red para tareas de consulta general.

## Benchmarks y rendimiento
| Benchmark | Resultado | Muestras | Entorno |
|---|---:|---:|---|
| ARC-Challenge | 44,5 % de accuracy | 1.172 | WeightForge, NVIDIA RTX PRO 4000 Blackwell, sin control de razonamiento, fingerprint 1e30d145c9f14e1c |

Esta es una evaluacion externa inicial realizada el 21 de diciembre de 2026. La model card indica explicitamente que no es una comparacion contra el modelo upstream Qwen2.5-1.5B-Instruct y que no debe interpretarse como evidencia de que PebbleLM supere a su modelo base; la comparacion controlada con el original esta pendiente. El dataset PebbleLM-Eval es solo un conjunto de prompts de smoke testing y no constituye un benchmark estandarizado.

## Requisitos de hardware
- VRAM: no aplica en la configuracion por defecto, que ejecuta en CPU con capas GPU desactivadas. La inferencia cabe en RAM del sistema con el archivo de ~940 MB cargado por memory-mapping; el consumo real depende del sistema operativo, el build del runtime, el contexto y la conversacion.
- Memoria adicional: el contexto por defecto es de 4.096 tokens; ampliarlo incrementa el uso de RAM. Reducirlo a 2.048 tokens reduce el consumo.
- GPU recomendadas: no hay requisitos de GPU en el runtime por defecto. La evaluacion de ARC-Challenge se ejecuto en una NVIDIA RTX PRO 4000 Blackwell, pero no se detallan tiempos de inferencia.
- GPU de consumo: cualquier GPU con soporte para llama.cpp puede utilizarse si se habilita offload de capas manualmente, aunque PebbleLM lo desactiva por defecto.
- Opciones de despliegue: llama.cpp via llama-cpp-python (ruta soportada), y, al ser GGUF estandar de Qwen2.5, tecnicamente compatible con otros runners de llama.cpp; no se documentan vLLM, TGI ni Ollama en la model card.
- Latencia y throughput: no disponibles. La model card senala que la velocidad en CPU varia sustancialmente segun el procesador y el build del runtime.
- Instalacion: `pip install -e ".[runtime]"` en el repositorio de la aplicacion, y `hf download okyanus-11/PebbleLM pebble1.0.gguf --local-dir models` para el archivo de pesos.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Evaluacion publicada | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Pebble 1.0 (este repo) | 1,54B (Q4_K_S) | 4.096 por defecto (configurable) | ARC-Challenge 44,5 % (WeightForge, muestra 1.172) | Apache-2.0 | GGUF en Hub; 970 descargas, 1 like |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | hasta 32.768 tokens en el modelo original | no incluida en la informacion disponible | Apache-2.0 | Hub oficial, safetensors y GGUF |
| bartowski/Qwen2.5-1.5B-Instruct-GGUF | 1,54B | segun runner | no incluida en la informacion disponible | Apache-2.0 | Hub, multiples cuantizaciones |
| Qwen/Qwen2.5-1.5B-Instruct-GGUF | 1,54B | segun runner | no incluida en la informacion disponible | Apache-2.0 | Hub oficial |

Pebble 1.0 es, en la practica, la misma pieza que el Qwen2.5-1.5B-Instruct Q4_K_S de bartowski, por lo que las diferencias reales frente a las alternativas se limitan al renombrado del archivo y al empaquetado con la aplicacion PebbleLM. Una comparacion con modelos de otros autores de tamano similar (Llama 3.2 1B, Phi-3.5-mini) no esta documentada en la informacion disponible; para evaluaciones comparativas habria que remitirse a BENCHMARKS.md del repositorio, cuyo plan de comparacion controlada sigue pendiente.

## Limitaciones y advertencias
- No es un modelo de frontera: con 1,5B parametros y cuantizacion Q4_K_S produce respuestas incorrectas, incompletas o desactualizadas con frecuencia.
- La cuantizacion Q4_K_S reduce el tamano del archivo pero puede degradar la calidad frente a pesos de mayor precision; no se han publicado metricas de esa perdida en esta ficha.
- El mensaje de la model card es explicito: PebbleLM no es un modelo entrenado ni fine-tuneado por el autor; el autor de los pesos es Alibaba Cloud / Qwen. Cualquier atribucion debe reflejar esa procedencia.
- La evaluacion ARC-Challenge publicada no esta balanceada contra el modelo base, por lo que no debe presentarse como superioridad frente a Qwen2.5-1.5B-Instruct.
- El resultado de 44,5 % en ARC-Challenge con 1.172 muestras, sin control de razonamiento, conviene tratarlo como indicador preliminar de un solo punto de medida.
- La longitud de contexto por defecto es de 4.096 tokens, muy inferior a los 32.768 del modelo upstream; depende del runtime seleccionado.
- La memoria SQLite y la recuperacion de documentos son funcionalidades de la aplicacion PebbleLM y no conocimiento adicional memorizado en los pesos.
- Rendimiento en CPU muy variable segun procesador y build del runtime; no apto para cargas de produccion con requisitos de latencia estrictos.
- Sesgos conocidos: no se documentan en la informacion disponible; hereda los sesgos y limitaciones del modelo base Qwen2.5-1.5B-Instruct.
- Uso comercial: permitido bajo Apache-2.0, con las obligaciones de la licencia (aviso de copyright y de cambios); el codigo de la aplicacion usa MIT, con su propio aviso.
- No utilizar como unica base para decisiones medicas, legales, financieras o de alto impacto.
- El comando `python -m pebble download-base` descarga el GGUF original de bartowski, no el archivo de este repositorio; usar `hf download` si se requiere especificamente la copia de okyanus-11.

## Enlaces
- Repositorio del modelo: https://huggingface.co/okyanus-11/PebbleLM
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Distribucion GGUF original: https://huggingface.co/bartowski/Qwen2.5-1.5B-Instruct-GGUF
- Cuantizacion oficial Qwen: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Showcase del proyecto: https://huggingface.co/spaces/okyanus-11/PebbleLM-Showcase
- Codigo fuente de la aplicacion: https://github.com/okyanus-11/PebbleLM
- Dataset de prompts de evaluacion: https://huggingface.co/datasets/okyanus-11/PebbleLM-Eval
- Informe de evaluacion WeightForge: https://weightforge.ai/r/j5k-esygwxuiWzaojIoCcQ
- Metodologia y plan de comparacion: https://github.com/okyanus-11/PebbleLM/blob/main/BENCHMARKS.md
- Licencia Apache-2.0: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/blob/main/LICENSE
