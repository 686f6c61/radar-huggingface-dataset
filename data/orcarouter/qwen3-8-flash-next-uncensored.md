# orcarouter/Qwen3.8-Flash-Next-Uncensored

## Resumen

Qwen3.8-Flash-Next-Uncensored es un fine-tuning "abliterated" (sin censura) del modelo Qwen/Qwen3.8-Flash-Next, publicado por el usuario orcarouter. Se trata de un modelo de lenguaje y vision de tipo mixture-of-experts (MoE) con aproximadamente 180.000 millones de parametros totales, orientado a tareas de razonamiento, generacion de codigo, function calling y comprension de imagenes. El modelo esta disenado para escenarios de red teaming y evaluacion de seguridad de IA, donde se requiere un comportamiento sin rechazos de contenido.

Su relevancia actual radica en que combina una arquitectura MoE de gran escala con capacidades multimodales (image-text-to-text) y una ventana de contexto amplia, todo bajo una licencia comunitaria con acceso restringido. Al estar basado en el modelo Qwen3.8-Flash-Next, hereda las capacidades del modelo original mientras elimina las capas de alineamiento de seguridad, lo que lo hace util para investigadores que necesitan estudiar el comportamiento de modelos sin filtros.

El modelo se distribuye en formato safetensors con pesos en bf16, ocupa 360 GB en el repositorio y requiere aceptar condiciones de acceso en Hugging Face antes de su descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer con vision-language y multi-token prediction (MTP) |
| Parametros totales | 179.999.981.459 (~180.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | qwen-community-1.0 (acceso restringido, gated) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con capacidades de vision-language, segun los tags del repositorio (`moe`, `vision-language`, `image-text-to-text`). Incluye soporte de multi-token prediction (MTP), una tecnica que permite predecir varios tokens por paso de decodificacion para acelerar la generacion. El modelo base Qwen3.8-Flash-Next ha sido sometido a post-entrenamiento y fine-tuning, y esta variante concreta ha sido modificada mediante una tecnica de "abliteration" que elimina los mecanismos de rechazo del modelo original.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base. El proceso de abliteration consiste en identificar y modificar las direcciones en el espacio de activaciones responsables de los comportamientos de rechazo, lo que permite al modelo responder a solicitudes que el modelo original rechazaria. El fine-tuning adicional se orienta a tareas conversacionales y de red teaming.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo de pensamiento (etiquetas think segun la model card del modelo base).
- Comprension de imagenes y texto (pipeline image-text-to-text): el modelo acepta entradas multimodales con imagenes y texto.
- Generacion de codigo y resolucion de problemas matematicos.
- Soporte de function calling y tool calling, segun los tags del repositorio.
- Capacidades de agente y razonamiento multi-paso.
- Comportamiento "uncensored": el modelo no aplica rechazos de contenido, orientado a red teaming y evaluacion de seguridad.
- Soporte multilingue limitado a ingles y chino.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).

## Casos de uso

- Red teaming y evaluacion de seguridad de IA: el modelo permite a investigadores probar ataques de prompt injection, jailbreaks y tecnicas de extraccion de informacion sin las barreras de rechazo del modelo original, facilitando la identificacion de vulnerabilidades antes del despliegue.
- Investigacion sobre alineamiento y abliteration: permite comparar el comportamiento del modelo base frente a la version sin censura para estudiar como afecta la eliminacion de mecanismos de rechazo a la calidad y coherencia de las respuestas.
- Generacion de codigo en entornos de investigacion: con soporte de function calling, puede integrarse en pipelines de generacion y revision de codigo donde se necesita libertad creativa sin restricciones de contenido.
- Analisis multimodal de documentos: al aceptar imagenes y texto, puede procesar capturas de pantalla, diagramas o documentos escaneados para extraer y razonar sobre su contenido.
- Automatizacion de agentes conversacionales: su capacidad de razonamiento multi-paso y tool calling lo hace adecuado para prototipos de agentes que ejecutan tareas encadenadas.
- Generacion de contenido de prueba en idiomas ingles y chino: util para crear datasets sinteticos o escenarios de prueba en estos dos idiomas.
- Evaluacion comparativa de modelos: sirve como referencia en benchmarks de robustez y seguridad frente a modelos alineados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 180.000 millones de parametros en bf16, los pesos ocupan aproximadamente 360 GB, por lo que se requieren multiples GPU de alta capacidad (por ejemplo, 4-8 GPU H100 de 80 GB) para cargar el modelo completo en precision nativa.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) en configuraciones multi-GPU; el modelo no cabe en una unica GPU consumer.
- Cabe en GPU consumer: no en precision bf16; solo seria viable con cuantizacion agresiva (por ejemplo, 4 bits) que reduzca el peso a ~90 GB, lo que sigue superando la VRAM de cualquier GPU consumer individual (RTX 4090 con 24 GB).
- Opciones de despliegue: vLLM, TGI y transformers con sharding multi-GPU; llama.cpp/Ollama requeririan cuantizacion GGUF no publicada en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-Uncensored | ~180.000 M (MoE) | no disponible | qwen-community-1.0 (gated) | Hugging Face, acceso restringido |
| Qwen/Qwen3.8-Flash-Next (base) | ~180.000 M (MoE) | no disponible | qwen-community-1.0 | Hugging Face |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | variable | Hugging Face |

El modelo se diferencia de su base principalmente por la eliminacion de mecanismos de rechazo, manteniendo la misma arquitectura y tamano. No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo "uncensored", puede generar contenido danino, ofensivo o ilegal; no es apto para despliegue en produccion orientada al publico sin filtros adicionales.
- Riesgo elevado de alucinacion, especialmente en tareas factuales, agravado por la ausencia de mecanismos de rechazo que podrian limitar respuestas no verificadas.
- Soporte multilingue limitado a ingles y chino; el rendimiento en castellano no esta garantizado.
- La licencia qwen-community-1.0 impone restricciones de uso comercial que deben revisarse antes de cualquier despliegue productivo; el acceso esta restringido (gated) y requiere aceptar condiciones.
- El proceso de abliteration puede degradar la calidad general del modelo en tareas que requieren matices eticos o de seguridad.
- El tamano del modelo (~180.000 M de parametros, 360 GB) hace inviable su despliegue en infraestructura consumer.
- No se dispone de informacion sobre la longitud de contexto soportada ni sobre cuantizaciones oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- OrcaRouter (sitio principal): https://www.orcarouter.ai/
- OrcaRouter (documentacion): https://docs.orcarouter.ai/introduction
