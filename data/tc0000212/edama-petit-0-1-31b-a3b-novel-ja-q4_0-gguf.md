# tc0000212/edama-petit-0.1-31b-a3b-novel-ja-Q4_0-gguf

## Resumen

Esta ficha documenta `tc0000212/edama-petit-0.1-31b-a3b-novel-ja-Q4_0-gguf`, una cuantizacion no oficial a Q4_0 del modelo GGUF `StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf`, que a su vez es la version GGUF Q8_0 de un modelo especializado en novelas en japones del proyecto edama-petit 0.1 de StudioYebisu. El modelo original tiene 31.224.242.496 parametros totales segun los metadatos del Hub y la nomenclatura "31b-a3b" sugiere una arquitectura de mezcla de expertos con unos 3.000 millones de parametros activos, aunque el autor de esta cuantizacion no publica confirmacion de la arquitectura ni del numero exacto de parametros activos.

La relevancia practica de este repositorio es reducida pero concreta: la distribucion oficial solo ofrece Q8_0, que para un modelo de este tamano ocupa del orden de 33 GB, mientras que esta version Q4_0 reduce el fichero a 17.684.718.464 bytes (16,5 GiB), lo que la hace viable en equipos con 24 GB de VRAM o incluso con 32 GB de RAM y carga parcial en CPU. El autor justifica la eleccion de Q4_0 para alinear el formato con la distribucion oficial del modelo de rol.

Se trata de un repositorio recien creado (24 de diciembre de 2026), con 0 descargas y 0 likes, sin pipeline declarado, sin idiomas declarados en metadatos y sin model card tecnica que documente contexto, datos de entrenamiento o benchmarks. Todo lo que no aparece en los datos proporcionados se marca como no disponible en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la nomenclatura "31b-a3b" sugiere mezcla de expertos con ~3B activos, sin confirmar) |
| Parametros totales | 31.224.242.496 (segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (este repo); Q8_0 en el modelo base GGUF oficial |
| Idiomas soportados | Japones (tag `japanese`); lista completa no disponible en metadatos |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Tamano del fichero principal | 17.684.718.464 bytes (16,5 GiB) |
| Tamano total del repo | 17,7 GB |
| Metodo de cuantizacion | llama.cpp `llama-quantize --allow-requantize` desde Q8_0 a Q4_0 |
| Imatrix | Si (tag `imatrix`) |
| SHA256 del fichero GGUF | `dd93652f436c22360e558183e5bce2a26a2dfa3cf9797aa761f0ed2bfc6f4fd8` |
| Modelo base | `StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf` |
| Pipeline declarado | No disponible |
| Compatibilidad | `endpoints_compatible` (tag del Hub) |

## Arquitectura y entrenamiento

No hay informacion publicada en los datos disponibles sobre la arquitectura interna del modelo original (tipo de transformer, configuracion de atencion, mecanismo de mezcla de expertos, uso de tecnicas como decodificacion especulativa o atencion lineal). El identificador "31b-a3b" y los parametros totales de 31.224.242.496 son los unicos indicios de que se trata de un modelo de tipo MoE con una fraccion activa pequena por token, pero esta interpretacion no esta confirmada por el autor de la cuantizacion ni por la model card disponible.

Tampoco se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset (mas alla del dominio declarado: novela en japones), la existencia de RLHF, DPO o ajuste por instrucciones, ni sobre el proceso de ajuste al genero novela. La model card del repo cuantizado documenta unicamente el procedimiento de conversacion Q8_0 a Q4_0 mediante `llama-quantize` con `--allow-requantize`, el uso de una matriz de importancia (tag `imatrix`) y el fichero resultante. El modelo esta marcado con el tag `conversational`, lo que indica que el modelo base esta preparado para uso conversacional.

## Capacidades

- Generacion de texto en japones orientada al genero de novela y ficcion narrativa, segun el proposito declarado del modelo original.
- Uso conversacional (tag `conversational` en el Hub), aunque no se detalla el formato de prompt ni la plantilla de chat.
- Escritura creativa en japones: continuacion de textos narrativos, dialogos y desarrollo de escenas, presumiblemente el caso de uso principal del ajuste "novel-ja".
- Capacidad multilingue: solo el japones esta etiquetado; no hay evidencia de capacidades en otros idiomas.
- Razonamiento, matematicas, generacion de codigo, vision, audio, tool calling y funcionamiento como agente: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido o "thinking mode": no disponible.

## Casos de uso

- Generacion de borradores de novela en japones: el modelo esta ajustado al dominio `novel-ja`, por lo que puede emplearse para producir capitulos, descripciones de escena y dialogos en japones a partir de una premisa o de un inicio de texto.
- Continuacion y desarrollo de tramas: dado el ajuste narrativo, es adecuado para generar continuaciones coherentes con un estilo y unos personajes fijados en el prompt, siempre que se valide manualmente la consistencia argumental.
- Prototipado local en equipos de 24 GB de VRAM: la cuantizacion Q4_0 reduce el fichero a 16,5 GiB, permitiendo experimentar con un modelo de 31B en una unica tarjeta consumer de gama alta (por ejemplo, RTX 4090) sin recurrir al Q8_0 de ~33 GB.
- Herramientas de escritura asistida para autores japoneses: integrable en un frontend local con llama.cpp u Ollama para sugerencias de frases, variantes de dialogo o ampliacion de parrafos, con latencia moderada en GPU.
- Investigacion sobre cuantizacion de modelos MoE: el repo sirve como caso de estudio reproducible de requantizacion Q8_0 a Q4_0 con imatrix en llama.cpp, con hash SHA256 publicado para verificar integridad.
- Despliegue en entornos sin cloud y con requisitos de privacidad: al ser un GGUF Apache-2.0 ejecutable localmente, permite procesar manuscritos y material editorial sin enviar texto a servicios externos.
- Evaluacion comparativa de perdida de calidad por cuantizacion: util para medir la degradacion de un modelo narrativo en japones entre Q8_0 y Q4_0 antes de decidir el formato de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_0 ocupa 16,5 GiB; con cache KV, overhead de contexto y buffers de llama.cpp, se necesitan aproximadamente 18-22 GB de VRAM para cargar el modelo completo en GPU con contexto moderado.
- Con 24 GB de VRAM (RTX 4090, RTX 3090, L4, A5000) el modelo cabe con margen para un contexto razonable; el contexto largo y el alto ancho de banda de memoria de estas tarjetas favorecen el throughput.
- En GPUs de datacenter (A100 40/80 GB, H100 SXM) sobra capacidad y se puede ampliar el contexto o desplegar en batching; no hay datos de latencia publicados.
- En tarjetas consumer de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080 16 GB) no cabe completo en VRAM y requerira descarga parcial de capas a CPU, con penalizacion de velocidad.
- Alternativa con CPU y RAM: se puede ejecutar en un equipo con 32 GB de RAM en modo mixto CPU/GPU o solo CPU, aunque el throughput sera bajo para un modelo de 31B totales.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo servidor, aunque no se especifica con que framework.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repo (edama-petit-0.1-31b-a3b-novel-ja Q4_0) | 31,2B totales (activos no disponibles) | No disponible | Apache-2.0 | GGUF Q4_0, 16,5 GiB | Cuantizacion no oficial con imatrix de un GGUF Q8_0 |
| StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf | 31,2B totales | No disponible | Apache-2.0 | GGUF Q8_0 | Version oficial Q8_0; mayor calidad, ~33 GB de peso |
| StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja (no GGUF) | 31,2B totales | No disponible | Apache-2.0 | Pesos originales (formato no disponible) | Modelo original del proyecto edama-petit 0.1 |
| Modelos genericos de novela en japones de tamano comparable | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas concretas en la informacion proporcionada |

No se dispone de comparativas de rendimiento publicadas entre las variantes Q4_0 y Q8_0 de este modelo.

## Limitaciones y advertencias

- Repositorio no oficial: la cuantizacion Q4_0 la realiza el usuario `tc0000212` a partir del GGUF Q8_0 oficial; no esta respaldada ni validada por el autor del modelo original.
- Perdida de calidad por cuantizacion: pasar de Q8_0 a Q4_0 introduce errores numericos que pueden degradar la coherencia narrativa, el vocabulario japones y la fidelidad al estilo del ajuste original. El uso del tag `imatrix` mitiga parcialmente ese efecto, pero no hay mediciones publicadas.
- Ausencia de model card tecnica en este repo: no se documentan contexto, plantilla de chat, parametros de muestreo recomendados ni idiomas, lo que complica un despliegue en produccion sin consultar el modelo base.
- Sesgos: no hay informacion disponible sobre sesgos conocidos del modelo base ni del corpus de novelas japonesas utilizado en el ajuste.
- Riesgo de alucinacion: como cualquier modelo generativo de texto narrativo, puede inventar hechos, nombres y coherencia interna inexistente; en un uso editorial exige revision humana.
- Alcance idiomatico: el modelo esta orientado al japones; su calidad en castellano u otros idiomas no esta respaldada por ningun dato.
- Licencia: Apache-2.0 permite uso comercial y modificaciones con atribucion y aviso de licencia; es responsabilidad del usuario conservar la atribucion al modelo original y a esta cuantizacion.
- Estado del repositorio: 0 descargas y 0 likes en la fecha de consulta, sin evidencia de uso comunitario ni de mantenimiento continuado.
- Es recomendable verificar el SHA256 publicado (`dd93652f436c22360e558183e5bce2a26a2dfa3cf9797aa761f0ed2bfc6f4fd8`) antes de desplegar el fichero en entornos de produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tc0000212/edama-petit-0.1-31b-a3b-novel-ja-Q4_0-gguf
- Modelo base GGUF Q8_0: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf
- Modelo original: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
