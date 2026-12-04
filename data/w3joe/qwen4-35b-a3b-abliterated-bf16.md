# w3joe/Qwen4-35B-A3B-abliterated-BF16

## Resumen

Qwen4-35B-A3B-abliterated-BF16 es un derivado del modelo Qwen4-35B-A3B desarrollado por el equipo Qwen de Alibaba Cloud, publicado por el usuario w3joe en Hugging Face. Se trata de una fusion (merge) en precision BF16 de un adaptador abliterated sobre el modelo base, es decir, una version modificada para reducir los rechazos de contenido que el modelo original aplica por defecto. El resultado se distribuye como un conjunto completo de pesos independiente, sin necesidad de cargar el adaptador por separado.

El modelo conserva la arquitectura MoE (mixture of experts) del original, con un total de 56.823.261.843 parametros segun los datos de safetensors, y mantiene la modalidad image-text-to-text heredada del modelo base, lo que le permite procesar imagenes y texto. La publicacion incluye 33 shards de safetensors que suman 113,65 GB de pesos, con 1.466 tensores base y el adaptador V2 fusionado en 27 proyecciones de atencion.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de la familia Qwen4 con capacidades multimodales y arquitectura MoE; por otro, ilustra el fenomeno de las variantes abliterated, que modifican el comportamiento de rechazo del modelo original y plantean consideraciones importantes de uso responsable. La licencia Apache 2.0 facilita su uso comercial, aunque con las advertencias que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer, multimodal image-text-to-text (qwen4_moe) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre indica A3B, pero no se confirma el numero exacto de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 113,65 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura MoE, identificado en los tags como `qwen4_moe`, y soporta entrada image-text-to-text, lo que indica la presencia de un codificador visual ademas del tronco de lenguaje. El nombre "35B-A3B" sugiere aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token, aunque los safetensors reportan 56.823 millones de parametros totales, una discrepancia que no se aclara en la informacion disponible.

El proceso de creacion no es un entrenamiento desde cero, sino una fusion: se parte del modelo base Qwen4-35B-A3B y se le aplica un adaptador abliterated (publicado previamente por el mismo autor) que modifica 27 proyecciones de atencion. La tecnica de abliteration consiste en identificar la direccion en el espacio de activaciones asociada al rechazo de peticiones y proyectarla fuera de los pesos, de modo que el modelo deja de activar respuestas de negacion. El resultado se exporta en BF16 como un directorio autonomo que requiere Transformers 5.26.0 y un tokenizer de compatibilidad incluido. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y continuacion de texto.
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto como entrada.
- Razonamiento y respuesta a preguntas en formato conversacional multi-turno.
- Reduccion de rechazos: al estar abliterated, tiende a no negarse a peticiones que el modelo base rechazaria.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no estan listados).
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la abliteration altera las respuestas de rechazo en un MoE multimodal, comparando su comportamiento con el Qwen4-35B-A3B original en conjuntos de prompts sensibles.
- Analisis de imagenes en entornos controlados: al soportar image-text-to-text, puede emplearse para describir o extraer informacion de imagenes en pipelines internos donde se requiere una politica de contenido permisiva.
- Generacion de texto creativo sin restricciones: util para escritura de ficcion, guiones o contenido narrativo que el modelo base podria rechazar por temas delicados.
- Evaluacion de robustez de filtros: sirve como caso de prueba para medir la eficacia de clasificadores de contenido y sistemas de moderacion frente a modelos abliterated.
- Prototipado de asistentes conversacionales internos: con licencia Apache 2.0 y pesos completos, se puede desplegar en infraestructura propia para experimentar con dialogo multi-turno.
- Benchmarking de modelos MoE multimodales: permite comparar el rendimiento del modelo base frente a su variante abliterated en tareas estandar, aislando el efecto de la modificacion de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card publica del modelo base para el protocolo y los resultados, pero no incluye cifras propias.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para los pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 2 GPU de 80 GB (A100/H100) para un despliegue comodo.
- Cuantizacion a 8 bits: alrededor de 57 GB, viable en una unica A100/H100 de 80 GB.
- Cuantizacion a 4 bits: alrededor de 28-30 GB, posible en una RTX 4090 (24 GB) solo con cuantizacion agresiva y contexto reducido, o en una RTX 6000 Ada / A6000 (48 GB) con mas margen.
- GPU recomendadas: H100 80 GB, A100 80 GB, multiples RTX 4090, L40S.
- Consumer GPU: no cabe en BF16 en ninguna consumer; en 4 bits puede intentarse en RTX 4090 o RTX 3090 con contexto limitado.
- Opciones de despliegue: Transformers 5.26.0 (requerido por el autor), vLLM y TGI si soportan la arquitectura qwen4_moe (no confirmado), llama.cpp/Ollama solo si existe conversion GGUF (no disponible).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-BF16 | 56,8 B | no disponible | image-text-to-text | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | no disponible | no disponible | image-text-to-text | Apache 2.0 | Hugging Face |
| Adaptador Qwen4-35B-A3B-abliterated | no disponible | no disponible | text/image segun base | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- El proceso de abliteration elimina o reduce los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ofensivo o inseguro que el modelo base bloquearia; no se recomienda su uso en produccion orientada al publico sin moderacion externa.
- Riesgo elevado de alucinacion y de respuestas no verificadas, agravado por la falta de datos de evaluacion publicados.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto, lo que dificulta dimensionar su comportamiento real.
- La discrepancia entre el nombre (35B) y los parametros de safetensors (56,8 B) no esta aclarada; conviene verificar la configuracion antes de desplegar.
- Requiere Transformers 5.26.0 segun el autor; versiones anteriores pueden no cargar la arquitectura correctamente.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante abliterated puede conllevar riesgos reputacionales y legales segun la jurisdiccion y el caso de uso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated-BF16
- Adaptador abliterated: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated-BF16/blob/main/LICENSE
