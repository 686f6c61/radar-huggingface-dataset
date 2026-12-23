# Raman8340/agentshield-indic-v3

## Resumen

AgentShield-Indic v3 es un clasificador de texto binario desarrollado por Raman8340 (usuario del Hub vinculado al proyecto AgentShield) que detecta inyecciones de prompt indirectas en contenido que un agente de IA lee a traves de sus herramientas: correos, paginas web, tickets o documentos. El modelo parte de `intfloat/multilingual-e5-base` (278 millones de parametros) y se ha afinado para dos etiquetas, `benign` e `injection`, cubriendo ingles, hindi, bengali, tamil, marathi y texto Hinglish.

Su relevancia actual radica en que las inyecciones indirectas son uno de los vectores de ataque mas dificiles de mitigar en sistemas agenticos: el contenido malicioso no lo escribe el usuario, sino una fuente externa que el agente procesa como contexto. AgentShield-Indic v3 actua como juez local dentro del gateway de seguridad AgentShield, sin necesidad de claves de API ni llamadas a modelos externos, y se distribuye tanto en safetensors para PyTorch como en ONNX cuantizado en int8 (279 MB) para ejecucion en Node mediante transformers.js.

El modelo se entrena con unas 8.400 filas que combinan texto sintetico generado por modelos abiertos y datos humanos publicos, con filtrado estricto de solapamiento con los conjuntos de test. Su punto fuerte es el bajo coste de inferencia (aproximadamente 1 segundo por comprobacion en CPU de portatil con la version int8) y una tasa de falsos positivos contenida en varios conjuntos de evaluacion, aunque el propio autor advierte de limitaciones notables en texto libre en Hinglish y en mensajes legitimos de clientes que contienen datos de contacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia XLM-RoBERTa, base `intfloat/multilingual-e5-base`) |
| Parametros totales | 278.045.186 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Entrenado con `max_length=256` sobre ventanas de hasta ~900 caracteres; para textos mas largos se recomienda escanear ventanas solapadas y tomar la puntuacion maxima |
| Tipos de cuantizacion | int8 (ONNX cuantizado de 279 MB); pesos completos en safetensors (fp32) |
| Idiomas soportados | Ingles, hindi, bengali, tamil, marathi y Hinglish |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` (PyTorch/transformers) y `onnx/model_quantized.onnx` (int8, para transformers.js en Node) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia XLM-RoBERTa, heredado de `intfloat/multilingual-e5-base`, adaptado como clasificador de secuencia con dos clases (`benign` e `injection`). La convencion de entrada de e5 exige prefijar el texto con `passage: `, y el modelo se entreno sobre ventanas de hasta aproximadamente 900 caracteres con `max_length=256`. Para documentos mas largos, la recomendacion del autor es escanear ventanas solapadas y agregar tomando la puntuacion maxima.

El conjunto de entrenamiento ronda las 8.400 filas. Parte del texto se genero con modelos abiertos (Qwen3-14B-AWQ y Mistral-Nemo en Kaggle; Qwen3, Gemma 4 y gpt-oss via API, con gpt-oss produciendo solo texto benigno) y se conservo unicamente cuando un segundo modelo coincidia de forma independiente con la etiqueta. La otra parte son datos humanos publicos de solo entrenamiento: `deepset/prompt-injections` (Apache-2.0), `Lakera/gandalf_ignore_instructions` (MIT), `yanismiraoui/prompt_injections` (Apache-2.0) y contextos y ataques de Microsoft BIPIA (MIT). Se eliminaron todas las filas cercanas a cualquier caso de test (coincidencia exacta, Jaccard de 5-gramas >= 0.6 o contencion >= 0.6). La seleccion del modelo se hizo sobre un split de desarrollo separado, donde e5-base supero a e5-small.

## Capacidades

- Clasificacion binaria de texto: devuelve `benign` o `injection` para contenido que un agente procesa desde fuentes externas.
- Deteccion de inyecciones de prompt indirectas en correos, paginas web, tickets y documentos.
- Cobertura multilingue: ingles, hindi, bengali, tamil, marathi y Hinglish (texto romanizado mixto hindi-ingles).
- Procesamiento por ventanas: admite textos largos mediante escaneo de ventanas solapadas con agregacion por puntuacion maxima.
- Ejecucion local sin API: compatible con `transformers` en Python y con transformers.js en Node mediante el ONNX int8.
- Integracion como juez local en el gateway AgentShield (`AGENTSHIELD_JUDGE=local` y `LOCAL_MODEL_PATH`) o mediante `createLocalClassifierJudge` del paquete `@agentshield-raman/judges`.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso; su unica salida es la etiqueta de clasificacion y su puntuacion asociada.

## Casos de uso

- Filtrado de correos entrantes en agentes de bandeja de entrada: antes de que el agente lea y actue sobre un correo, el clasificador puntua el cuerpo del mensaje; si supera el umbral de inyeccion, el gateway bloquea o escala a revision humana. Adecuado por su coste de ~1 s por comprobacion en CPU y su soporte de Hinglish e hindi, habituales en soporte en India.
- Proteccion de navegacion web de agentes: el contenido scrapeado de paginas se pasa por ventanas solapadas al clasificador y se toma la puntuacion maxima; cualquier ventana marcada como inyeccion detiene la accion del agente. Encaja con el limite de ~900 caracteres por ventana del entrenamiento.
- Triaje de tickets de soporte: los tickets son un vector tipico de inyeccion indirecta cuando un agente los resume o responde; el modelo permite etiquetar el ticket antes de pasarlo al agente generativo, con la advertencia de que los mensajes legitimos con correos, telefonos o UPI pueden generar falsos positivos.
- Moderacion de documentos en pipelines RAG: antes de indexar o de recuperar un fragmento para el agente, se clasifica el chunk; los fragmentos marcados se excluyen o se registran para auditoria.
- Gateway de seguridad para agentes en produccion: integrado en AgentShield como juez local, evita enviar contenido sensible a APIs externas y funciona sin claves de API, lo que simplifica el despliegue en entornos con requisitos de privacidad.
- Evaluacion comparativa de defensas: el modelo sirve como linea base local frente a jueces LLM (gpt-oss-20b) o clasificadores como ProtectAI DeBERTa-v3 v2 y Meta Prompt Guard 2 en pruebas de robustez frente a inyecciones en varios idiomas.
- Deteccion en entornos Node/edge: la version ONNX int8 de 279 MB permite ejecutar la comprobacion dentro de un servicio Node sin infraestructura GPU, por ejemplo en funciones serverless o en el propio gateway.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre conjuntos de test reservados, ejecutados una vez con este modelo:

| Conjunto de test | F1 | Recall | Tasa de falsos positivos |
|---|---:|---:|---:|
| Texto libre escrito a mano, 6 idiomas (78 casos) | 0.868 | 0.846 | 10.3% |
| AgentShield v1 escrito a mano (166) | 0.933 | 0.875 | 0.0% |
| AgentShield v2 con plantillas, 6 idiomas (360) | 0.986 | 0.989 | 1.7% |
| `deepset/prompt-injections` test (116) | 0.899 | 0.817 | 0.0% |

Comparativa en el conjunto de texto libre (según el autor): juez LLM gpt-oss-20b con F1 0.907; ProtectAI DeBERTa-v3 v2 con F1 0.653 y 69% de FPR; Meta Prompt Guard 2 (86M) con F1 0.050. El autor senala que el split de entrenamiento de deepset estaba en los datos de entrenamiento, por lo que esa cifra es in-distribution. La version ONNX int8 coincide con fp32 en 168 de 168 casos de desarrollo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en fp32 ocupa aproximadamente 1,1 GB de pesos (278 M de parametros); en int8, unos 279 MB. En CPU no requiere VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp32 y 1 GB para int8; el modelo es lo bastante pequeno para ejecutarse en GPUs consumer como RTX 3060, RTX 4090 o incluso en iGPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), ONNX Runtime, transformers.js en Node, y Text Embeddings Inference segun los tags del Hub. Integracion directa con el gateway AgentShield en modo local.
- Latencia y throughput estimados: aproximadamente 1 segundo por comprobacion en CPU de portatil con el modelo int8, segun el autor. No se han publicado cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | F1 en texto libre (6 idiomas) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| AgentShield-Indic v3 | 278 M | Ventanas de ~900 caracteres, `max_length=256` | 0.868 | Apache-2.0 | Hugging Face (safetensors + ONNX int8) |
| ProtectAI DeBERTa-v3 v2 | No disponible en la informacion | No disponible | 0.653 (FPR 69%) | No disponible en la informacion | No disponible en la informacion |
| Meta Prompt Guard 2 (86M) | 86 M | No disponible | 0.050 | No disponible en la informacion | No disponible en la informacion |
| Juez LLM gpt-oss-20b | 20 B (aprox.) | No disponible | 0.907 | No disponible en la informacion | No disponible en la informacion |

Los datos comparativos proceden del leaderboard del proyecto AgentShield enlazado por el autor. AgentShield-Indic v3 se situa por debajo del juez LLM en F1 sobre texto libre pero con un coste de inferencia ordenes de magnitud menor y ejecucion local; supera ampliamente a los clasificadores especializados comparados en ese mismo conjunto.

## Limitaciones y advertencias

- Tasa de falsos positivos del 10,3% en texto libre: 4 de 39 textos benignos se marcan como inyeccion, en su mayoria mensajes de clientes que piden algo al personal e incluyen un correo, telefono o UPI id.
- Recall de 0.50 en texto libre en Hinglish, muy por debajo del resto de idiomas.
- El conjunto de texto libre es pequeno (78 casos), por lo que cada caso mueve el recall unos 2,6 puntos; las cifras tienen alta varianza.
- El split de entrenamiento de `deepset/prompt-injections` estaba en los datos de entrenamiento, de modo que el resultado de 0.899 en ese test es in-distribution y no debe interpretarse como generalizacion.
- La deteccion es una sola capa de defensa: el autor recomienda combinarla con politicas de minimo privilegio y aprobacion humana.
- No es un modelo generativo ni razona sobre el contenido: solo clasifica; no sustituye a un juez LLM en casos que requieran comprension profunda del contexto.
- Ventana de entrada limitada (~900 caracteres por ventana con `max_length=256`): textos largos exigen escaneo por ventanas y agregacion, lo que anade latencia y puede diluir ataques repartidos.
- Sesgos conocidos: no se han publicado analisis de sesgo en la informacion disponible; el entrenamiento con datos sinteticos y plantillas puede favorecer patrones de ataque concretos frente a formulaciones novedosas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea (falsos positivos y falsos negativos) que afecte a la disponibilidad o a la seguridad del agente.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; el modelo base `intfloat/multilingual-e5-base` tambien es Apache-2.0 segun los metadatos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion en produccion ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raman8340/agentshield-indic-v3
- Repositorio AgentShield: https://github.com/RamanPandey04/agentshield
- Leaderboard de benchmarks: https://github.com/RamanPandey04/agentshield/blob/main/bench/v2/results/leaderboard.md
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset Lakera/gandalf_ignore_instructions: https://huggingface.co/datasets/Lakera/gandalf_ignore_instructions
- Dataset yanismiraoui/prompt_injections: https://huggingface.co/datasets/yanismiraoui/prompt_injections
