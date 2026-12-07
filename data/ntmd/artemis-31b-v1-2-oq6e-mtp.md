# NTMD/Artemis-31B-v1.2-oQ6e-mtp

## Resumen

Artemis-31B-v1.2-oQ6e-mtp es una cuantizacion de 6 bits del modelo Artemis-31B-v1.2, un fine-tune de Google Gemma 4 31B-it desarrollado por TheDrummer (publicado en el repositorio NTMD). El modelo original esta orientado a generacion creativa de texto y roleplay (RP), con un enfasis declarado en prosa inmersiva, consistencia de personaje y razonamiento de calidad a contextos largos. Esta variante concreta ha sido cuantizada con omlx 0.8.4 e incluye soporte MTP (multi-token prediction).

El modelo cuenta con 31.742.607.472 parametros totales en formato safetensors, lo que lo situa en la categoria de modelos densos de ~31B, con un tamano de repositorio de 27,3 GB coherente con una cuantizacion de 6 bits. La ficha tecnica del autor no aporta detalles sobre licencia, idiomas o pipeline, por lo que buena parte de las especificaciones se marcan como no disponibles.

La relevancia de esta ficha radica en que documenta una cuantizacion comunitaria de un fine-tune popular dentro de la escena de roleplay, con soporte de decodificacion multi-token, pero con informacion tecnica oficial muy limitada. El autor del modelo base es TheDrummer, mientras que la publicacion de esta cuantizacion corresponde a NTMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: google/gemma-4-31B-it) |
| Parametros totales | 31.742.607.472 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible (el autor menciona pruebas a 20k, 32k y un caso a 100k) |
| Tipos de cuantizacion | 6 bits (oQ6e), con soporte MTP |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-4-31B-it |
| Herramienta de cuantizacion | omlx 0.8.4 |
| Tamano del repositorio | 27,3 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de 6 bits del fine-tune Artemis-31B-v1.2, que a su vez parte de google/gemma-4-31B-it. Segun la model card, la cuantizacion se realizo con omlx 0.8.4 e incorpora MTP (multi-token prediction), una tecnica de decodificacion especulativa que permite predecir varios tokens por paso para acelerar la inferencia. El modelo base Gemma 4 31B es un transformer denso de aproximadamente 31,7 mil millones de parametros.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO en el fine-tune. La model card del autor se centra en impresiones cualitativas de testers y no documenta el proceso de entrenamiento. El modelo conserva la plantilla de chat de Gemma 4 31B y admite modos de razonamiento con etiquetas think y sin ellas.

## Capacidades

- Generacion de texto creativo y prosa inmersiva, con enfasis declarado en dialogo con tono humano.
- Roleplay y consistencia de personaje a contextos largos (el autor reporta buena adherencia a 20k y 32k, y un caso limpio a 100k).
- Razonamiento con etiquetas think, con recuperacion de detalles relevantes y fidelidad entre el bloque de razonamiento y la respuesta.
- Tool calling y function calling, segun la model card ("tool calls ... remain intact").
- Uso general como modelo de proposito general, aunque el foco del fine-tune es creativo.
- Seguimiento de trama y detalles a lo largo de conversaciones multi-turno.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Roleplay conversacional de larga duracion: el modelo mantiene personajes y detalles de la trama a contextos de 20k-32k tokens, lo que permite sesiones extensas sin perder consistencia.
- Escritura creativa asistida: generacion de prosa y dialogo para ficcion interactiva, con un estilo que los testers describen como distinto al de Gemma 4 base.
- Agentes conversacionales con memoria de contexto: el soporte de tool calling y la ventana amplia permiten integrarlo en asistentes que necesitan recordar informacion previa de la sesion.
- Generacion de dialogos para videojuegos o narrativa ramificada: la adherencia al escenario y la consistencia de personaje son adecuadas para sistemas de dialogo con estado.
- Prototipado de personajes virtuales: el modo thinking permite razonar sobre motivaciones del personaje antes de responder, util para simulaciones de personajes.
- Uso general con tool calling: aunque el foco es creativo, el autor indica que el modelo sigue funcionando para tareas de proposito general y llamadas a herramientas.
- Evaluacion comparativa de fine-tunes: util como referencia para investigadores que comparan tecnicas de cuantizacion (6 bits + MTP) frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente valoraciones cualitativas de testers (comparaciones con GLM 5.1, Skyfall 4.2 y otras variantes de Artemis) y no presenta cifras de MMLU, HumanEval, GSM8K ni similares. Tampoco se documentan metricas de latencia o throughput, salvo una mencion aislada de un tester que reporta aproximadamente 5 tokens por segundo en su hardware, sin especificar la configuracion.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 27,3 GB en 6 bits, por lo que se necesita al menos ~28-30 GB de VRAM para cargar los pesos completos, mas overhead de contexto KV.
- GPU recomendadas: A100 40GB/80GB, H100, L40S o RTX 6000 Ada para inferencia comoda en 6 bits. En consumer, una RTX 4090 (24 GB) no cabe en 6 bits sin offloading; seria necesario bajar a cuantizaciones de 4 bits (disponibles en el GGUF de bartowski).
- Cabe en consumer GPU: solo con cuantizaciones mas agresivas (q4 o inferiores) o con offloading parcial a CPU/RAM.
- Opciones de despliegue: llama.cpp y Ollama mediante el GGUF de bartowski; vLLM o TGI si se dispone de soporte para el formato safetensors de Gemma 4; el formato oQ6e de omlx puede requerir herramientas especificas de MLX.
- Latencia y throughput: no disponibles de forma oficial; un tester reporta ~5 t/s en hardware no especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Artemis-31B-v1.2-oQ6e-mtp (esta ficha) | 31,7B | no disponible | no disponible | Hugging Face (NTMD) |
| TheDrummer/Artemis-31B-v1.2 (original) | 31,7B | no disponible | no disponible | Hugging Face (TheDrummer) |
| bartowski/TheDrummer_Artemis-31B-v1.2-GGUF | 31,7B | no disponible | no disponible | Hugging Face (GGUF) |
| google/gemma-4-31B-it (base) | 31,7B | no disponible | licencia Gemma (segun modelo base) | Hugging Face (Google) |

La comparativa con modelos de otras familias (por ejemplo GLM 5.1, mencionado por los testers) no puede establecerse con datos objetivos, ya que no se aportan benchmarks ni especificaciones de esas alternativas en la informacion disponible.

## Limitaciones y advertencias

- La model card no documenta la licencia de esta cuantizacion; el uso comercial queda sujeto a los terminos del modelo base Gemma 4 y a la licencia que aplique TheDrummer, que no se especifica.
- No hay informacion sobre sesgos, composicion del dataset de fine-tune ni filtros de seguridad.
- Riesgo de alucinacion inherente a modelos de ~31B; el foco creativo del fine-tune puede aumentar la propension a inventar detalles en contextos factuales.
- El modo thinking requiere ajuste de samplers; el autor advierte que "sampler wrangling may be required", lo que implica que la configuracion por defecto puede no ser optima.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equilibrado.
- La cuantizacion de 6 bits puede degradar ligeramente la calidad respecto al original en tareas sensibles.
- El soporte MTP depende de la herramienta de inferencia; no todos los runtimes lo aprovecharan.
- Informacion tecnica muy escasa: sin benchmarks, sin detalles de entrenamiento y sin pipeline declarado, lo que dificulta una evaluacion rigurosa en produccion.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/NTMD/Artemis-31B-v1.2-oQ6e-mtp
- Modelo original (TheDrummer): https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Version MTP del autor: https://huggingface.co/TheDrummer/Artemis-31B-v1.2-MTP
- GGUF (bartowski): https://huggingface.co/bartowski/TheDrummer_Artemis-31B-v1.2-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Discord de BeaverAI: https://discord.gg/BeaverAI
- API serverless Kitani: https://kitani.ai/
- Enlaces del autor: https://linktr.ee/thelocaldrummer
- Hoja de samplers colaborativa: https://docs.google.com/spreadsheets/d/1wil6YEHTnQP3DO9EF35ImQMY3lbmRt5_ns-LJavUqwQ
- Formulario para compartir samplers: https://docs.google.com/forms/d/e/1FAIpQLSfeiOeLbNt-xc8tr0BopJ4KawMm3YrLGD5mYLjZqg8ehl35BQ/viewform
- Patreon del autor: https://www.patreon.com/TheDrummer
