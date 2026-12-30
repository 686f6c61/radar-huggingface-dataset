# ximing814/Inkling-2-Mini-Uncensored-AD-IQ4_XS

## Resumen

Inkling-2-Mini-Uncensored-AD-IQ4_XS es una cuantizacion GGUF del modelo Inkling-2-Mini de Thinking Machines Lab, publicada por el usuario ximing814. Se trata de un merge de un LoRA "uncensored" de AtomicChat (orientado a eliminar o reducir los rechazos del modelo base) directamente sobre la cuantizacion AD-IQ4_XS de AtomicChat. El fichero GGUF resultante tiene un tamano de 15,0 GB y esta pensado para su uso en llama.cpp.

El modelo base, Inkling-2-Mini, es un modelo conversacional de aproximadamente 26.000 millones de parametros segun los metadatos del Hub (26.070.385.152 parametros), lo que lo situa en la categoria de modelos medianos de la familia Inkling. La variante publicada conserva la licencia Apache 2.0 del original y mantiene el tipo de cuantizacion original de cada tensor, ademas del tamano exacto del GGUF base.

Es relevante ahora porque permitira ejecutar un modelo conversacional de ~26B en cuantizacion IQ4_XS (alrededor de 4 bits por peso) en hardware de consumo, dentro del ecosistema llama.cpp, con la particularidad de incorporar el ajuste "uncensored" ya fusionado, lo que facilita su uso directo sin cargar LoRA por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Inkling-2-Mini; no se especifica transformer, MoE ni hibrida) |
| Parametros totales | 26.070.385.152 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (GGUF, cuantizacion mixta de 4 bits con el formato IQ4_XS) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp); tamano de repo 15,0 GB |

## Arquitectura y entrenamiento

La ficha disponible no detalla la arquitectura interna del modelo base Inkling-2-Mini (no se especifica si es transformer denso, MoE o hibrido), ni el numero de tokens de entrenamiento, la composicion del dataset o la existencia de fases de RLHF/DPO. Lo unico documentado en la model card es el proceso de derivacion: parte del GGUF cuantizado AD-IQ4_XS de AtomicChat y le fusiona el LoRA "Uncensored" del mismo autor.

El merge se realiza preservando el tipo de cuantizacion original de cada tensor y el tamano exacto del fichero GGUF base (15,0 GB). No se menciona el uso de imatrix ni de tecnicas adicionales de calibracion mas alla de las del GGUF de partida, aunque la etiqueta "imatrix" aparece en los metadatos del repo. Tampoco se indica decodificacion especulativa ni otras innovaciones de inferencia.

## Capacidades

- Generacion de texto conversacional en formato chat (etiqueta "conversational" en el repo).
- Ajuste "uncensored" fusionado, orientado a reducir los rechazos del modelo base ante solicitudes sensibles.
- Compatible con endpoints (etiqueta "endpoints_compatible"), lo que sugiere uso en API compatibles con OpenAI en llama.cpp.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo "thinking", vision, audio): no disponibles. No se mencionan etiquetas think en la model card.

## Casos de uso

- Despliegue local conversacional: el GGUF IQ4_XS puede cargarse en llama.cpp con `llama-cli` y ejecutarse en estaciones de trabajo con GPU de consumo, dado su tamano de 15,0 GB, para asistencia conversacional sin conexion.
- Integracion en aplicaciones con API compatible con OpenAI: la etiqueta "endpoints_compatible" permite servir el modelo detras de un endpoint estandar y conectarlo a clientes existentes sin cambios en el codigo.
- Fine-tuning ligero sobre cuantizaciones: el ajuste "uncensored" ya fusionado permite partir de un modelo sin rechazos para tareas creativas o de escritura sin filtros añadidos.
- Evaluacion de comportamiento "uncensored": util para investigadores que estudian la eficacia de LoRAs de eliminacion de rechazos y su impacto en tasas de alucinacion o seguridad.
- Prototipado de chatbots internos: al ser Apache 2.0 y ejecutable en llama.cpp, resulta adecuado para entornos de desarrollo que evitan infraestructura cloud.
- Reproduccion de cuantizaciones mixtas: el merge preserva los tipos de cuantizacion por tensor, por lo que sirve como referencia tecnica para validar workflows de merge de LoRA sobre GGUF cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 15,0 GB de pesos en formato IQ4_XS, mas el overhead de contexto KV; se requiere aproximadamente 16-20 GB de VRAM para inferencia comoda segun la ventana de contexto, aunque la longitud de contexto no esta documentada.
- GPU recomendadas: GPUs de 24 GB o mas (RTX 3090, RTX 4090, A5000) para ejecucion completa en GPU; A100 40 GB o H100 80 GB para servicio de mayor concurrencia o contexto ampliado.
- Compatibilidad con GPU de consumo: cabe en GPUs de 24 GB (RTX 4090/3090) con contexto moderado; en GPUs de 16 GB es posible con offloading parcial a CPU, a costa de velocidad; no cabe en GPUs de 12 GB o menos sin particionar CPU/GPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y cualquier frontend construido sobre llama.cpp (por ejemplo, Ollama importando el GGUF). vLLM y TGI no estan documentados para este repo aunque pueden soportar GGUF en algunas configuraciones; no disponible en la informacion.
- Latencia y throughput: no disponibles. La cuantizacion IQ4_XS reduce el ancho de banda de memoria respecto a FP16, pero no hay datos medidos en la ficha.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base (Inkling-2-Mini) ni de la variante cuantizada, por lo que la comparativa se limita a dimensiones estructurales. Los datos de los modelos alternativos provienen de sus especificaciones publicas, no de la busqueda proporcionada, y se indican como "no disponibles" cuando no constan en la informacion.

| Modelo | Parametros | Contexto | Licencia | Formato | Estado en la informacion |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-AD-IQ4_XS | 26,07B | no disponible | Apache 2.0 | GGUF (IQ4_XS) | Ficha actual, 15,0 GB, 0 descargas |
| Inkling-2-Mini-GGUF (AtomicChat) | 26,07B (base Inkling-2-Mini) | no disponible | Apache 2.0 | GGUF | Referenciado como origen de la cuantizacion; no disponible mas informacion |
| Inkling-2-Mini-Uncensored-GGUF (AtomicChat) | 26,07B (base Inkling-2-Mini) | no disponible | Apache 2.0 | GGUF | Referenciado como origen del LoRA; no disponible mas informacion |
| Inkling-2-Mini (Thinking Machines Lab) | ~26B | no disponible | Apache 2.0 | no disponible | Modelo base; no disponible mas informacion |

## Limitaciones y advertencias

- Sesgos: no documentados; el ajuste "uncensored" puede eliminar filtros de seguridad, aumentando el riesgo de generar contenido sensible, ofensivo o dañino.
- Riesgo de alucinacion: no evaluado en la ficha; cualquier cuantizacion de 4 bits puede degradar ligeramente la fidelidad respecto al modelo en precision completa.
- Limitaciones de contexto o idioma: no documentadas; no consta que el modelo haya sido evaluado en castellano ni en otros idiomas.
- Licencia: Apache 2.0, permite uso comercial con atribucion y manteniendo el aviso de licencia; el aviso "Uncensored" puede no estar cubierto por garantias de seguridad del modelo base, por lo que se recomienda revisar el cumplimiento normativo antes de uso en produccion.
- Estado del repositorio: 0 descargas y 0 likes, creado el 2026-12-30, sin validacion de la comunidad; no es una publicacion oficial de Thinking Machines Lab ni de AtomicChat, sino una re-cuquantizacion de ximing814.
- Advertencia de merge: aunque la model card afirma que se preserva el tipo de cuantizacion por tensor, no hay verificacion independiente publicada del comportamiento numerico tras el merge de LoRA sobre un GGUF ya cuantizado (operacion potencialmente sensible a perdida de precision).
- Requisitos: 15,0 GB de fichero GGUF, por lo que no es desplegable en GPUs de gama baja sin offloading.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ximing814/Inkling-2-Mini-Uncensored-AD-IQ4_XS
- LoRA Uncensored de AtomicChat (referenciado en la model card): https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Cuantizacion AD-IQ4_XS de AtomicChat (referenciada): https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
