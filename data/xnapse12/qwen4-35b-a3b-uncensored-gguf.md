# xnapse12/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario xnapse12 y cuantizada por AtomicChat. Se trata de una variante "uncensored" obtenida mediante tecnicas de abliteration sobre el modelo original de Qwen, orientada a ejecucion local con llama.cpp y con una pipeline declarada de image-text-to-text, lo que indica soporte multimodal de imagen y texto. El repositorio se publico el 1 de enero de 2027 y no registra descargas ni likes en el momento de la consulta.

El modelo esta pensado para desarrolladores que necesitan ejecutar un modelo de gran tamano en hardware propio sin las restricciones de rechazo del modelo original. La nomenclatura "35B-A3B" sugiere una arquitectura de mezcla de expertos con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, aunque el recuento de parametros del repositorio figura como no verificado y no debe inferirse el tamano de los pesos ni los requisitos de VRAM a partir de la etiqueta. El repositorio ocupa 517,5 GB, lo que refleja la presencia de multiples cuantizaciones GGUF y, segun la model card, de safetensors.

Su relevancia ahora radica en que combina una supuesta arquitectura MoE de bajo coste de inferencia con cuantizacion imatrix para llama.cpp, ademas de variantes alternativas publicadas por el mismo cuantizador (MLX, Basalt, GSQ-RCO, Unlooped y Strata). No obstante, la ausencia de datos de entrenamiento, benchmarks e idiomas en la informacion disponible limita seriamente cualquier evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun la nomenclatura A3B; no confirmada en la model card |
| Parametros totales | 35B segun el nombre del modelo; recuento no verificado |
| Parametros activos | 3B (A3B) segun el nombre del modelo; no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (varias cuantizaciones; imatrix; el cuantizador menciona 24 tamanos GGUF adicionales en la variante GSQ-RCO) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (segun tags y seccion del README) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de lo que indican las etiquetas y el nombre del modelo: se trata de un transformer de mezcla de expertos con 35.000 millones de parametros totales y unos 3.000 millones activos por token, heredado de Qwen/Qwen4-35B-A3B. El pipeline declarado es image-text-to-text, por lo que el modelo integra un codificador de vision que permite entrada conjunta de imagenes y texto. No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de esta publicacion es la modificacion "uncensored" mediante abliteration, una tecnica que identifica y neutraliza las direcciones de activacion responsables de los rechazos en el modelo base. La cuantizacion se ha realizado con matrices de importancia (imatrix) para llama.cpp, lo que busca minimizar la perdida de calidad al reducir la precision. El repositorio tambien incluye o enlaza variantes como Unlooped (orientada a reducir respuestas cortadas por longitud) y GSQ-RCO, aunque no se documenta en la model card en que consiste exactamente cada modificacion.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y resolucion de problemas, segun lo esperable en la familia Qwen4 (no documentado en la ficha).
- Generacion de codigo, no confirmada en la informacion disponible.
- Matematicas, no confirmado.
- Vision: la pipeline es image-text-to-text, lo que implica capacidad de comprension de imagenes junto con texto.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no documentado.
- Comportamiento "uncensored": el modelo ha sido abliterado para reducir rechazos ante peticiones, lo que constituye la capacidad diferencial declarada por el autor.

## Casos de uso

- Ejecucion local en estaciones de trabajo con llama.cpp: el modelo se distribuye en GGUF, por lo que puede cargarse con llama-cli, llama-server u Ollama en equipos con GPU o CPU, incluida la memoria unificada de Macs mediante la variante MLX enlazada.
- Investigacion sobre seguridad y alineamiento: la variante abliterada permite estudiar el efecto de eliminar direcciones de rechazo en el comportamiento del modelo, util como linea base en estudios comparativos de jailbreak y alineamiento.
- Asistencia creativa sin filtros: redaccion de ficcion, guiones o dialogos que requieran contenido sensible que modelos alineados rechazarian, con la cautela de las implicaciones legales y eticas.
- Analisis de imagenes con texto: gracias a la pipeline image-text-to-text, puede usarse para describir imagenes, extraer informacion de capturas o asistir en tareas de documentacion visual en local.
- Prototipado de agentes conversacionales: su supuesta arquitectura MoE con 3B activos reduciria el coste por token frente a un modelo denso de 35B, lo que resulta atractivo para experimentacion con conversaciones largas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con pesos abiertos bajo licencia Apache 2.0, evita el envio de datos a una API externa, adecuado para datos sensibles.
- Evaluacion de cuantizaciones: las multiples variantes GGUF del repositorio permiten comparar calidad y tamano entre cuantizaciones con y sin imatrix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros figura como no verificado y las instrucciones indican no inferir el tamano de los pesos ni la VRAM a partir de la etiqueta del nombre.
- GPU recomendadas: no disponibles. La model card enlaza una variante especifica para tarjetas NVIDIA RTX 50 (formato Basalt), lo que sugiere que el cuantizador ha optimizado al menos ese formato para dicha generacion.
- Compatibilidad con GPU de consumo: no confirmada. La existencia de variante MLX indica soporte para Apple Silicon.
- Opciones de despliegue: llama.cpp (libreria declarada), la aplicacion Atomic Chat (codigo abierto en GitHub), y potencialmente Ollama u otros motores compatibles con GGUF; no hay documentacion de soporte para vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B totales / 3B activos (segun nombre) | no disponible | no disponible | Apache 2.0 | Hugging Face (xnapse12), 0 descargas |
| Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos (segun nombre) | no disponible | no disponible | Apache 2.0 (segun este repo) | Hugging Face (Qwen) |
| Qwen4-35B-A3B-Uncensored-MLX-AD-4bit | no disponible | no disponible | no disponible | no disponible | Hugging Face (AtomicChat) |
| Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face (AtomicChat), 24 tamanos GGUF |

No se dispone de datos de benchmarks ni de contexto para comparar el rendimiento frente a modelos de la misma categoria.

## Limitaciones y advertencias

- La abliteration reduce los rechazos y, con ello, las salvaguardas del modelo base; en produccion puede generar contenido inapropiado, danino o ilegal, y el desplegador asume la responsabilidad sobre sus salidas.
- Riesgo de alucinacion: no hay evaluacion publicada sobre la fidelidad del modelo ni sobre el impacto de la abliteration en la calidad de las respuestas.
- La cuantizacion GGUF introduce perdida adicional de precision, especialmente en cuantizaciones agresivas; las variantes con imatrix buscan mitigarlo, pero no hay datos comparativos.
- Idiomas y longitud de contexto no disponibles: no se puede garantizar un buen comportamiento en castellano ni en conversaciones largas.
- El recuento de parametros esta marcado como no verificado; la VRAM necesaria no puede calcularse de forma fiable a partir de la informacion disponible.
- El repositorio ocupa 517,5 GB, lo que implica un coste de almacenamiento elevado si se descargan todas las variantes.
- El modelo tiene 0 descargas y 0 likes: no existe evidencia de uso comunitario ni de validacion independiente de que los pesos funcionen o correspondan al modelo base declarado.
- La model card es principalmente material de marketing de Atomic Chat con enlaces de afiliado/UTM; la documentacion tecnica real es minima.
- Aunque la licencia declarada es Apache 2.0, no se verifica si el modelo base Qwen/Qwen4-35B-A3B impone condiciones adicionales que se hereden en los derivados.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/xnapse12/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion en local (Atomic Chat): https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Aplicacion Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Acceso via API en AIMLAPI: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Variante MLX: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Variante Basalt para RTX 50: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt
- Variante GSQ-RCO: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Variante Unlooped: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-GGUF
- Variante Strata: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Cuenta de X de Atomic Chat: https://x.com/atomic_chat_hq
