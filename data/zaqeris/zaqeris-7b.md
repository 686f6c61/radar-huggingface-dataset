# ZAQERIS/ZAQERIS-7B

## Resumen

ZAQERIS-7B es un modelo de lenguaje de 7.233.923.072 parametros publicado por el grupo de investigacion independiente ZAQERIS AI. No se trata de un modelo entrenado desde cero: es un derivado modificado y comprimido de Qwen/Qwen2.5-Coder-7B-Instruct (Alibaba Cloud, licencia Apache-2.0). Las modificaciones aplicadas sobre los pesos originales consisten en la eliminacion de una capa decodificadora (de 28 a 27), poda estructurada de canales MLP (de 18944 a 18432), reordenacion de neuronas, rotaciones ortogonales de pesos que preservan la funcion y compresion final en 4 bits NF4 con doble cuantizacion.

El modelo mantiene la arquitectura transformer decoder-only de Qwen2 con atencion GQA (28 cabezas de consulta y 4 de clave/valor), hidden size de 3584 y el tokenizador Qwen2 original con vocabulario de 152064 tokens. La propuesta diferencial del autor es la incorporacion de una capacidad de busqueda web automatizada mediante la emision de etiquetas search, junto con un mecanismo de seguridad anti-alucinacion que hace que el modelo rechace adivinar cuando la busqueda no esta disponible.

Es relevante ahora porque demuestra un flujo de trabajo de compresion agresiva (poda mas cuantizacion) sobre un modelo de codigo consolidado, reduciendo el peso en disco a 5.4 GB y permitiendo despliegue en hardware de consumo. La model card incluye una correccion de procedencia (noviembre de 2026) que aclara que una version anterior de la ficha lo describia erroneamente como entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2ForCausalLM), GQA 28:4 |
| Parametros totales | 7.233.923.072 (7.23B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (bitsandbytes); pesos empaquetados en 4 bits |
| Idiomas soportados | Ingles y arabe (documentados) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con kernels nativos de bitsandbytes 4-bit) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en la clase Qwen2ForCausalLM. Conserva el hidden size de 3584, el intermediate size de 18432 tras la poda y la atencion con grouped-query attention de 28 cabezas de consulta frente a 4 de clave/valor. La reduccion de parametros respecto al modelo base (7.62B) se logra mediante cuatro operaciones encadenadas: eliminacion de una capa decodificadora, poda estructurada de canales MLP guiada por saliencia en las proyecciones SwiGLU, reordenacion de neuronas y rotaciones ortogonales de pesos que preservan la funcion matematica de la red. Estas son tecnicas de compresion y empaquetado aplicadas sobre los pesos originales, no un reentrenamiento.

El entrenamiento subyacente corresponde integramente al de Qwen2.5-Coder-7B-Instruct, cuyo informe tecnico es Hui et al., 2024 (arXiv:2409.12186). No se documenta en la model card ningun proceso adicional de RLHF, DPO o ajuste fino por parte de ZAQERIS AI sobre el corpus original. La innovacion tecnica declarada por el autor es la capacidad de busqueda web integrada: el modelo emite la etiqueta search con una consulta cuando se le piden datos en tiempo real o posteriores a su corte de conocimiento, y fue entrenado con un mecanismo de seguridad offline que le lleva a declinar responder en lugar de fabricar cifras cuando la busqueda falla o no esta disponible.

## Capacidades

- Generacion de texto y codigo, con enfasis en ingenieria de software en Python.
- Razonamiento paso a paso y seguimiento de instrucciones limpias.
- Busqueda web automatizada mediante emision de etiquetas search con la consulta.
- Seguridad anti-alucinacion offline: rechaza adivinar cuando la busqueda no esta accesible.
- Soporte multilingue documentado para ingles y arabe.
- Soporte de tool calling mediante el esquema de etiquetas search (no se documenta function calling generico adicional).
- Capacidad de agentes de un solo paso para recuperacion de informacion en vivo.
- Razonamiento matematico basico, con varianza reconocida en problemas aritmeticos de varios pasos.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Asistente de programacion en local: el modelo genera funciones Python y resuelve tareas de ingenieria de software en un equipo de consumo gracias a sus 5.4 GB de pesos en 4 bits, sin necesidad de GPU de datacenter.
- Chatbot con recuperacion en vivo: al pedirle datos actuales emite una etiqueta search que un orquestador externo ejecuta contra un motor de busqueda, devolviendo la respuesta aumentada; adecuado para asistentes de noticias o consultas de estado.
- Atencion al cliente bilingue ingles-arabe: cubre conversaciones multi-turno en ambos idiomas con el tokenizador Qwen2 de 152064 tokens, util para mercados de Oriente Medio.
- Generacion de codigo en pipelines de CI/CD: puede integrarse como paso de sugerencia o revision de parches en Python, con la salvedad de que la calidad depende del modelo base y de la compresion aplicada.
- Prototipado de agentes con busqueda: el script `zaqeris_7b_chat_search.py` incluido en el repositorio sirve como base para construir bucles de agente con ejecucion real de la herramienta search.
- Despliegue en entornos con restricciones de memoria: la cuantizacion NF4 permite ejecutar el modelo en GPUs de 8 GB o en CPU con bitsandbytes, adecuado para demos y evaluaciones rapidas.
- Educacion y tutoria tecnica en arabe e ingles: explicacion de conceptos de programacion y matematicas con verificacion manual de calculos criticos.

## Benchmarks y rendimiento

El bloque model-index de la model card declara el modelo ZAQERIS-7B con una lista de resultados vacia. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion 4-bit NF4 incluida, mas overhead de activaciones y cache KV segun la longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM.
- Opciones de despliegue: transformers con bitsandbytes y accelerate (soporte nativo documentado); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ZAQERIS-7B | 7.23B (4-bit NF4) | no disponible | Apache-2.0 | Hugging Face (282 descargas) | Derivado comprimido de Qwen2.5-Coder-7B-Instruct con busqueda integrada |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7.62B | 32.768 tokens (segun documentacion upstream, a verificar) | Apache-2.0 | Hugging Face | Modelo base sin comprimir; referencia de calidad |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1.5B | 32.768 tokens (segun documentacion upstream, a verificar) | Apache-2.0 | Hugging Face | Alternativa mas ligera para hardware muy limitado |

La comparativa con otros modelos de 7B no derivados de Qwen no se incluye por no disponer de datos de rendimiento del modelo en la informacion proporcionada.

## Limitaciones y advertencias

- La model card reconoce varianza en problemas aritmeticos de varios pasos; se recomienda verificar manualmente cualquier calculo numerico critico.
- La compresion agresiva (poda de capa, poda MLP y cuantizacion 4-bit) puede degradar la calidad respecto al modelo base Qwen2.5-Coder-7B-Instruct; no se aportan mediciones del delta.
- Solo se documentan ingles y arabe como idiomas soportados; el rendimiento en castellano no esta verificado.
- La longitud de contexto no se especifica en la ficha; no debe asumirse la del modelo base sin comprobacion.
- El mecanismo de busqueda depende de un orquestador externo que ejecute las etiquetas search; el modelo por si solo no accede a internet.
- La licencia Apache-2.0 permite uso comercial, pero se mantienen las atribuciones al modelo base de Alibaba Cloud y debe citarse el informe tecnico de Qwen2.5-Coder.
- El modelo tiene 0 likes y 282 descargas en el momento de la consulta, lo que indica validacion comunitaria muy limitada; conviene evaluarlo en el caso de uso concreto antes de produccion.
- La correccion de procedencia de noviembre de 2026 sugiere que versiones anteriores de la ficha contenian afirmaciones inexactas; conviene contrastar cualquier dato de la model card con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZAQERIS/ZAQERIS-7B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Informe tecnico de Qwen2.5-Coder: https://arxiv.org/abs/2409.12186
- Script de busqueda interactiva: https://huggingface.co/ZAQERIS/ZAQERIS-7B/blob/main/zaqeris_7b_chat_search.py
