# preferedev/qwen-theft-auto-6

## Resumen

Qwen Theft Auto 6 es un ajuste fino (fine-tune) del modelo Qwen3.5-4B de Alibaba, desarrollado por el usuario independiente preferedev y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un proyecto de fan no oficial cuyo objetivo es responder preguntas sobre el videojuego Grand Theft Auto VI: trama, personajes, misiones, el estado ficticio de Leonida, el historial de desarrollo de trece anos, la filtración de 2022 y la recepcion critica tras el lanzamiento. El modelo parte de una base de arquitectura transformer densa de aproximadamente 4.660 millones de parametros y se distribuye tanto en formato safetensors como en GGUF para su uso con llama.cpp, Ollama y LM Studio.

La propuesta diferencial del autor no es la potencia bruta, sino el etiquetado de fiabilidad de los datos de entrenamiento: cada ejemplo fue clasificado como confirmado (canon oficial y wiki), no confirmado (filtraciones y rumores) u opinion (criticas y comunidad), de modo que el modelo aprende a matizar el grado de certeza de sus respuestas en lugar de presentar especulaciones como hechos. El ajuste se realizo con LoRA en fp16 mediante Unsloth sobre una unica GPU T4 gratuita de Colab, con un conjunto de unos 15.000 pares de instruccion.

Es relevante como ejemplo de especializacion tematica de bajo coste sobre un modelo pequeno, y como caso practico de diseno de datos orientado a reducir la confabulacion en dominios donde conviven hechos oficiales, filtraciones y opiniones. No obstante, su alcance es muy acotado: un unico idioma (ingles), un dominio muy concreto y un conocimiento congelado en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), vision-language-model segun tags del autor |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q2_k, q4_k_m, q8_0, f16 (GGUF); bfloat16 en safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, adaptador LoRA (aproximadamente 170 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B base: un transformer denso de unos 4,66 mil millones de parametros. Los tags del repositorio incluyen la etiqueta vision-language-model y el pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas de la base, aunque la model card no detalla el componente visual ni su configuracion. El ajuste se realizo mediante LoRA en fp16 con Unsloth, con rango r=32 y alpha=64, sobre una sola GPU T4 gratuita de Google Colab durante aproximadamente diez horas, con un coste declarado de cero dolares.

El conjunto de entrenamiento consta de unos 15.000 pares de instruccion construidos a partir de la wiki de GTA, cobertura de prensa y ejemplos curados manualmente sobre desarrollo y criticas. La innovacion principal es el etiquetado de fiabilidad de cada ejemplo en tres categorias (confirmado, no confirmado y opinion), que condiciona el estilo de respuesta: afirmaciones directas para el canon, respuestas con reservas del tipo "segun las filtraciones" para material no confirmado y encuadre explicito como opinion para las criticas. No se documentan fases de RLHF ni DPO, ni el numero de tokens de entrenamiento mas alla del recuento de pares de instruccion.

## Capacidades

- Generacion de texto conversacional en ingles sobre el dominio de Grand Theft Auto VI: trama, personajes (Jason, Lucia, Tomas, Brian Heder, Cal Hampton, Real Dimez, Dre'Quan Priest), localizaciones (Leonida, Vice City, Leonida Keys, Port Gellhorn, Ambrosia, Grassrivers, Mount Kalaga), misiones (unas 100 en 5 capitulos, incluyendo Strangers & Freaks), vehiculos, armas y emisoras de radio.
- Respuestas con gradacion de certeza: distingue entre hechos confirmados, filtraciones y opiniones, y explicita el grado de fiabilidad.
- Cobertura del historial de desarrollo: los trece anos de espera, retrasos, la filtracion de Lapsus$ de septiembre de 2022 y la historia de los trailers.
- Recepcion y critica: puntuaciones de analisis, reacciones de la comunidad y de streamers.
- Especulacion acotada sobre el futuro (version para PC, sucesor de GTA Online), presentada como no confirmada.
- Capacidades multimodales potenciales heredadas de la base Qwen3.5-4B (pipeline image-text-to-text), no documentadas en detalle por el autor.
- Soporte de plantilla de chat mediante apply_chat_template de transformers.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento agente multi-paso.

## Casos de uso

- Asistente de consulta para la comunidad de jugadores: respuestas sobre personajes, misiones y localizaciones con indicacion del grado de certeza, adecuado porque el etiquetado de fiabilidad evita presentar filtraciones como canon.
- Base para bots de Discord o foros: el modelo puede gestionar preguntas frecuentes sobre trama y mundo del juego en ingles, con la ventaja de que distingue opinion de hecho en las respuestas.
- Herramienta de documentacion para wikis y fansites: generacion de borradores de articulos donde el autor necesita saber que afirmaciones estan confirmadas y cuales son rumores.
- Analisis de recepcion y critica: sintesis de opiniones de analistas y comunidad, enmarcadas explicitamente como opinion, util para contenido editorial o videos de analisis.
- Prototipo educativo de ajuste fino: sirve como ejemplo reproducible de entrenamiento LoRA con Unsloth sobre una GPU gratuita para quienes quieran especializar un modelo pequeno en un dominio acotado.
- Despliegue local ligero: gracias a las cuantizaciones GGUF (q4_k_m, q8_0) puede ejecutarse en equipos de consumo mediante Ollama o LM Studio para consultas offline sobre el juego.
- Experimento de investigacion sobre calibracion de certeza: permite estudiar como el etiquetado de fiabilidad en los datos de entrenamiento afecta al comportamiento de hedge del modelo en dominios con informacion mixta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,3 GB en bfloat16/fp16 para los pesos completos; en torno a 2,5-3 GB con cuantizacion q4_k_m y aproximadamente 5 GB con q8_0 (estimaciones a partir del tamano del repositorio y del recuento de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 10 GB de VRAM para fp16 (RTX 3080/4080/4090, A100, H100); para cuantizaciones q4_k_m basta con GPUs de 4-6 GB.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB o superiores en fp16, y en GPUs de 4-8 GB con cuantizacion q4_k_m.
- Opciones de despliegue: transformers (safetensors), llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el adaptador LoRA de aproximadamente 170 MB puede aplicarse sobre Qwen3.5-4B propio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen Theft Auto 6 | 4,66 mil millones | no disponible | GTA VI (ingles) | Apache 2.0 | Hugging Face (safetensors, GGUF, LoRA) |
| Qwen3.5-4B (base) | 4 mil millones (aproximado) | no disponible | Generalista | Apache 2.0 | Hugging Face |
| Modelos generalistas de 3-8B (por ejemplo, Llama 3.1 8B) | 8 mil millones | 128k (segun modelo) | Generalista | licencia propia | Hugging Face |

La comparacion directa con la base Qwen3.5-4B es la mas relevante: el fine-tune sacrifica amplitud generalista a cambio de precision en un dominio muy concreto y de un comportamiento calibrado en cuanto a certeza. Frente a modelos generalistas de tamano similar, la ventaja esta en la especificidad y el etiquetado de fiabilidad; la desventaja, en el alcance limitado a un unico tema y a un unico idioma.

## Limitaciones y advertencias

- Conocimiento congelado en el 21 de noviembre de 2026; la cobertura de finales y contenido de ultima hora del juego era escasa en el momento del entrenamiento.
- Las respuestas etiquetadas como no confirmadas pueden seguir siendo incorrectas, precisamente por su naturaleza de filtracion o rumor.
- Con 4,66 mil millones de parametros, el modelo confabulacion ocasionalmente; el autor recomienda verificar en la wiki para cualquier dato importante.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Proyecto de fan no afiliado a Rockstar ni a Take-Two; implica riesgos de marca y de derechos sobre el universo del juego, aunque la licencia del modelo sea Apache 2.0.
- No se documentan sesgos especificos, pero al entrenarse sobre prensa y comunidad en ingles puede heredar sesgos de esas fuentes.
- La licencia Apache 2.0 permite uso comercial del modelo, pero el contenido tematico sobre GTA VI puede estar sujeto a derechos de terceros; conviene revisar el uso comercial de material derivado del juego.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling.
- El pipeline declarado es image-text-to-text, pero la model card no detalla el comportamiento multimodal; no debe asumirse una calidad de vision equiparable a la de modelos especializados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/preferedev/qwen-theft-auto-6
- Version GGUF: https://huggingface.co/preferedev/qwen-theft-auto-6-gguf
- Adaptador LoRA: https://huggingface.co/preferedev/qwen-theft-auto-6-lora
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Unsloth: https://github.com/unslothai/unsloth
- Wiki de GTA (referencia de datos): https://gta.wiki
