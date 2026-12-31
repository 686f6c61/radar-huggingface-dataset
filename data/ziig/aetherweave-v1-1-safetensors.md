# ziig/aetherweave-v1.1-safetensors

## Resumen

Aetherweave v1.1 es un repositorio de pesos en formato safetensors publicado por el usuario ziig, derivado mediante fine-tuning del modelo DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP, a su vez una variante de la familia Qwen3.5 de 9.000 millones de parametros orientada a roleplay y contenido sin censura. El autor lo distribuye en precision fp16 e incluye un adaptador adicional pensado para experimentar sobre otros modelos Qwen.

La ficha describe un modelo de nicho: el repositorio acumula 0 descargas y 0 likes desde su creacion el 9 de diciembre de 2026, por lo que no existe validacion comunitaria ni documentacion tecnica detallada. Su relevancia actual es limitada y se restringe a desarrolladores que quieran reproducir el linaje de fine-tuning o evaluar el adaptador incluido.

Al no haber model card con detalles de entrenamiento, dataset, contexto o evaluaciones, la mayoria de parametros tecnicos figuran como "no disponible". El tamano del repositorio, 19,4 GB, es coherente con pesos en fp16 de un modelo de 9B, pero el alcance del recuento de parametros no esta verificado y no debe usarse para inferir requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, segun el campo qwen3_5 del ID y el modelo base); detalles de atencion y capas no disponibles |
| Parametros totales | 9B nominales segun nombre del modelo base; recuento no verificado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos fp16 en safetensors; variante GGUF publicada en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (fp16) y GGUF en repositorio alternativo; incluye adaptador |
| Repositorio | ziig/aetherweave-v1.1-safetensors |
| Tamano del repo | 19,4 GB |
| Modelo base | DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de la familia Qwen3.5, etiquetada en el repositorio con el campo qwen3_5. No hay informacion disponible sobre numero de capas, dimensiones de atencion, uso de attention lineal, GQA ni sobre la possible presencia de cabeceras de prediccion multi-token que sugiere el sufijo MTP del nombre del modelo base.

Tampoco se documenta el proceso de fine-tuning de Aetherweave v1.1: no se indica dataset, numero de tokens, tipo de adaptacion (LoRA, full fine-tune), ni si hubo RLHF o DPO. El nombre del modelo base (Defiant, Uncensored, Heretic, NEO-IMATRIX-MAX, MTP) indica que se trata de una cadena de fine-tunes orientada a roleplay sin censura y, por tanto, alineada hacia contenido NSFW.

## Capacidades

- Generacion de texto y modelado de conversacion multi-turno como base de chat.
- Roleplay y escritura creativa sin filtros de contenido, segun el linaje del modelo base.
- Capacidad de seguir el linaje Qwen3.5 para tareas generales, aunque no hay evaluaciones publicadas que lo confirmen.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas esta vacio).
- Capacidades de vision o audio: no disponibles.
- Incluye un adaptador entrenado por el autor y destinado a unirse sobre otros modelos Qwen; no se especifica su naturaleza.

## Casos de uso

- Roleplay e interaccion narrativa: el modelo esta ajustado a partir de una cadena de fine-tunes orientados a este uso (Defiant Fable), lo que lo hace adecuado para personajes persistentes en conversaciones largas, siempre que se valide el contexto real soportado.
- Generacion creativa de ficcion: util como asistente de escritura sin censura editorial, por la doctrina de no rechazo del modelo base.
- Evaluacion del adaptador incluido: investigar como se comporta el adaptador sobre otros checkpoints Qwen3.5 de 9B mediante merge o carga con PEFT, un caso de uso experimental apropiado dado el caracter informal del repositorio.
- Investigacion sobre desalineacion y seguridad: analizar como cambia el comportamiento conversacional entre el base original y las variantes "uncensored" de la cadena.
- Pruebas de inferencia local en GPU de consumo: con un modelo de 9B en fp16 o cuantizado en GGUF, puede ejecutarse en tarjetas como la RTX 4090 o inferiores segun la cuantizacion elegida, si bien no hay mediciones publicadas.
- Comparacion de pipelines de cuantizacion: el repositorio ofrece pesos fp16 en safetensors y una version GGUF, lo que permite medir calidad y rendimiento entre ambas conversiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: el repositorio ocupa 19,4 GB, por lo que se esperan del orden de 18-20 GB de VRAM para pesos mas estado KV y overhead, aunque el recuento de parametros no esta verificado.
- En GGUF, la cuantizacion Q4-K o Q5-K reducira la huella aproximadamente a la mitad o algo mas, sin valores confirmados por falta de documentacion.
- GPU recomendadas: no hay recomendaciones del autor; por tamano nominal, una RTX 4090 (24 GB) permitiria fp16 ajustado y cuantizaciones holgadas; A100 y H100 son innecesarias salvo para batch alto.
- Cabe en GPU de consumo si se usa cuantizacion GGUF; en fp16 es ajustado incluso en 24 GB.
- Opciones de despliegue: llama.cpp y su servidor compatible OpenAI para GGUF, y vLLM o TGI para safetensors fp16; Ollama si se dispone de un Modelfile que apunte al GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ziig/aetherweave-v1.1-safetensors | 9B nominales (no verificado) | no disponible | apache-2.0 | Hugging Face, 0 descargas | fine-tune de roleplay sin censura |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP | 9B nominales | no disponible | no disponible | Hugging Face | modelo base directo |
| ziig/Qwen3.5-9B-RP-Aetherweave_V1.1 | 9B nominales | no disponible | no disponible | Hugging Face (GGUF) | misma variante en cuantizacion GGUF |
| Qwen3.5-9B oficial | 9B nominales | no disponible | no disponible | Hugging Face | modelo origen del linaje, alineado |

## Limitaciones y advertencias

- Documentacion practicamente inexistente: no hay ficha tecnica, dataset, contexto ni evaluaciones, lo que impide certificar calidad en produccion.
- Licencia apache-2.0 declarada, pero el cumplimiento con las condiciones del modelo base Qwen3.5 no esta documentado y debe revisarse antes de uso comercial.
- Riesgo elevado de alucinacion no medida: el linaje de modelos "uncensored" suele eliminar mecanismos de rechazo, lo que incrementa la generacion de contenido inapropiado o no veraz.
- Sesgos desconocidos: no hay informacion sobre idiomas, distribucion de datos ni diversidad cultural.
- Contexto real no confirmado; el sufijo MTP y la etiqueta qwen3_5 no permiten asumir una ventana especifica.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria, moderacion ni actualizaciones previsibles.
- El tamano del repo no es una medicion fiable de parametros; no use estas cifras para dimensionar hardware sin comprobar el modelo cargado.

## Enlaces

- Hugging Face (safetensors): https://huggingface.co/ziig/aetherweave-v1.1-safetensors
- Variante GGUF: https://huggingface.co/ziig/Qwen3.5-9B-RP-Aetherweave_V1.1
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
