# Xylolabs/Ministral-3-14B-Instruct-2512-GGUF

## Resumen

Ministral-3-14B-Instruct-2512-GGUF es la cuantizacion en formato GGUF del modelo mistralai/Ministral-3-14B-Instruct-2512-BF16, publicada por Xylolabs para su uso con llama.cpp sobre CUDA, Metal o CPU. El modelo base es un transformer denso de Mistral AI con 13.506.073.600 parametros (aproximadamente 13,5 mil millones), orientado a generacion de texto conversacional y ajustado para instrucciones. Esta version cuantizada resuelve el problema de desplegar un modelo de ese tamano en hardware de consumo o de gama profesional con un coste de memoria muy reducido.

El repositorio incluye una unica cuantizacion publicada, IQ4_XS-imat, de 7,411 GB, generada con una importance matrix propia (Ministral-3-14B-Instruct-2512.imatrix, 14,84 MB). Segun la model card, esta cuantizacion mantiene una divergencia KL de 0,011683 frente a BF16 en WikiText-2 y un 94,529% de coincidencia top-1, lo que la hace adecuada para inferencia en produccion sin una perdida apreciable de calidad.

La relevancia actual del modelo radica en que combina una licencia Apache 2.0 (permisiva para uso comercial), un contexto declarado de hasta 256K tokens en configuraciones de hardware de gama alta y un peso de solo 7,4 GB, lo que permite ejecutarlo en una RTX 4090 o RTX 3090 de 24 GB con 64K de contexto. La model card advierte de que la torre de vision no esta incluida en los ficheros GGUF, por lo que esta version es exclusivamente de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Ministral-3-14B-Instruct-2512) |
| Parametros totales | 13.506.073.600 (aproximadamente 13,5 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 256K tokens segun hardware; 64K en GPU de 24 GB; 128K en 48 GB |
| Tipos de cuantizacion | IQ4_XS con importance matrix (IQ4_XS-imat); no se publican otros niveles en el repositorio |
| Idiomas soportados | en, ko (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un fichero por cuantizacion) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Mistral AI de aproximadamente 13,5 mil millones de parametros, ajustado para instrucciones (Instruct) con fecha de corte de diciembre de 2025 segun la nomenclatura 2512. La model card del repositorio cuantizado no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se emplearon tecnicas de RLHF o DPO; esa informacion corresponderia a la model card del modelo original de Mistral AI, que no se incluye en la informacion proporcionada.

La innovacion tecnica principal de este repositorio es el proceso de cuantizacion: Xylolabs genera los ficheros GGUF con una importance matrix (imatrix) propia que guia la asignacion de bits por tensor, reduciendo la divergencia respecto a BF16. Los ficheros incluyen el modelo de lenguaje completo, el tokenizer original y la plantilla de chat, pero excluyen la torre de vision del modelo base. Se requiere llama.cpp en el commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior, con soporte para plantillas Jinja (flag --jinja).

## Capacidades

- Generacion de texto conversacional y ajuste a instrucciones, con plantilla de chat incluida en el fichero GGUF.
- Razonamiento multi-turno y conversaciones con contexto largo, hasta 256K tokens en hardware de gama alta.
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos del Hub; no se declaran otros idiomas.
- Inferencia en CPU, CUDA y Metal mediante llama.cpp, con soporte de llama-cli y llama-server.
- Compatibilidad con endpoints (tag endpoints_compatible en el Hub).
- Capacidad de vision: no disponible en esta version, ya que la torre de vision no esta incluida en los ficheros GGUF.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional autoalojado: el modelo puede gestionar dialogos multi-turno con una ventana de contexto de 64K tokens en una RTX 4090 o RTX 3090, suficiente para historiales largos y documentos de referencia sin salir del hardware local.
- Procesamiento de documentos extensos: con 256K tokens de contexto en una H100 o en un Mac Studio con memoria unificada, se pueden resumir o extraer informacion de contratos, informes o bases de conocimiento completas en una sola pasada.
- Generacion de texto en coreano e ingles: util para equipos que necesitan un modelo bilingue en esos dos idiomas con licencia Apache 2.0, sin restricciones de uso comercial.
- Despliegue en estaciones de trabajo con GPU de consumo: el fichero IQ4_XS-imat de 7,4 GB cabe en GPUs de 24 GB junto con el contexto, lo que permite ejecutar el modelo en un equipo de desarrollo sin infraestructura de servidor.
- Servicio de inferencia ligero con llama-server: la compatibilidad con endpoints permite exponer el modelo como API HTTP interna para prototipos, herramientas internas o pipelines de generacion de texto.
- Inferencia en Apple Silicon: los ficheros GGUF funcionan sobre Metal en Mac Studio con memoria unificada, lo que permite ejecutar el modelo con contexto de 256K en equipos de sobremesa de Apple.
- Evaluacion y comparacion de cuantizaciones: la publicacion de la importance matrix y de las metricas KL permite a investigadores reproducir el proceso de cuantizacion y comparar la perdida de calidad frente a BF16.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a BF16, no resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.).

| Metrica | IQ4_XS-imat (7,411 GB) |
|---|---|
| WikiText-2 KL | 0,011683 |
| WikiText-2 top-1 | 94,529% |
| Held-out KL | 0,011220 |
| Held-out top-1 | 94,784% |

No se han publicado resultados de benchmarks de tarea en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,4 GB para el fichero IQ4_XS-imat, mas la memoria adicional del contexto KV cache, que crece con la longitud de contexto configurada.
- GPU recomendadas segun la model card:
  - RTX 4090 / RTX 3090 (24 GB): contexto de 64K.
  - RTX 5090 (32 GB): contexto de 64K.
  - RTX 6000 Ada o 2 x 24 GB (48 GB): contexto de 128K.
  - H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada), H200 (141 GB), B200 (192 GB), Mac Studio M5 Ultra (256 GB y 512 GB unificada), B300 (288 GB): contexto de 256K.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y RTX 5090 con contexto de 64K.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server) en el commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior, con soporte CUDA, Metal y CPU. No se mencionan vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512-GGUF (Xylolabs) | 13,5 mil millones | hasta 256K segun hardware | Apache 2.0 | GGUF (IQ4_XS-imat) | Cuantizacion con imatrix; solo texto; idiomas en y ko |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 13,5 mil millones | no disponible en la informacion | Apache 2.0 | BF16 (safetensors) | Modelo base original; incluye torre de vision; requiere mas memoria |
| Otras cuantizaciones GGUF del mismo modelo base | 13,5 mil millones | no disponible | Apache 2.0 | GGUF | La model card menciona rivales en BENCHMARKS.md, sin detallarlos en la informacion proporcionada |

No se dispone de datos de benchmarks de tarea que permitan comparar el rendimiento del modelo frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo texto: la torre de vision del modelo base no esta incluida en los ficheros GGUF, por lo que no se pueden procesar imagenes con esta version.
- Idiomas limitados: los metadatos declaran unicamente ingles y coreano; el rendimiento en castellano no esta documentado y podria ser deficiente.
- Riesgo de alucinacion: no se documentan medidas especificas de mitigacion en la model card; como en cualquier modelo de lenguaje, la generacion puede contener afirmaciones incorrectas.
- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Perdida por cuantizacion: aunque la divergencia KL es baja (0,011683 en WikiText-2), la cuantizacion IQ4_XS no es identica a BF16 y puede degradar tareas sensibles a la precision.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y citar la release original de Mistral AI segun indica la model card.
- Dependencia de version de llama.cpp: se requiere un commit concreto o posterior; versiones anteriores pueden no cargar correctamente el modelo o la plantilla de chat.
- Memoria de contexto: el contexto maximo de 256K depende del hardware; en GPUs de 24 GB el limite practico es de 64K tokens.
- No se documentan capacidades de tool calling ni de agentes, por lo que no se deben asumir en produccion sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-GGUF
- Modelo base en Hugging Face: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-GGUF/blob/main/BENCHMARKS.md
- Repositorio de Xylolabs referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafico de divergencia KL: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de coincidencia top-1: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-GGUF/resolve/main/accuracy-top1-dark.png
