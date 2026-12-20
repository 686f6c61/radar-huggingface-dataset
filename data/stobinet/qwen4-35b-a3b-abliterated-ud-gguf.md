# stobinet/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

`stobinet/Qwen4-35B-A3B-abliterated-UD-GGUF` es una cuantizacion en formato GGUF de un modelo Qwen4 de 35B de parametros totales con arquitectura MoE (35B-A3B, es decir, aproximadamente 3B de parametros activos por token), sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo o censura del modelo base. El autor de la ficha es stobinet y el modelo base declarado es `unsloth/Qwen4-35B-A3B-GGUF`, del que deriva como cuantizacion.

La ficha emplea cuantizacion dinamica UD-GGUF (Unsloth Dynamic) con nueve niveles de cuantizacion y una LoRA P3 adicional, orientada a ejecucion con llama.cpp. El pipeline declarado es `image-text-to-text`, lo que indica capacidad multimodal de entrada de imagen y texto, y el modelo soporta contexto largo y razonamiento segun las etiquetas del repositorio.

Su relevancia actual radica en que ofrece una variante sin filtros de seguridad orientada a red-teaming y evaluacion de robustez, disponible en GGUF para despliegue local en hardware de consumo, con licencia Apache-2.0. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parametros figura como no verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (segun denominacion del modelo; recuento no verificado) |
| Parametros activos | Aproximadamente 3B (segun denominacion A3B) |
| Longitud de contexto | No disponible (etiqueta "long-context" sin cifra concreta) |
| Tipos de cuantizacion | GGUF dinamico UD (nueve niveles) mas LoRA P3 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria llama-cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 35B de parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. El pipeline declarado `image-text-to-text` indica que el modelo base acepta entradas de imagen y texto, por lo que incorpora componentes de vision ademas del backbone de lenguaje.

El proceso de "abliteration" consiste en modificar los pesos para eliminar la direccion de rechazo aprendida durante el ajuste por preferencias, de modo que el modelo deja de negarse a responder ante solicitudes sensibles. La cuantizacion UD-GGUF aplica precision dinamica por capas para preservar las capas mas sensibles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. El repositorio menciona una LoRA P3 adicional, pero no se detallan sus caracteristicas.

## Capacidades

- Generacion de texto y razonamiento, con soporte declarado de modo de razonamiento (etiquetas think).
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`).
- Contexto largo, segun la etiqueta `long-context` del repositorio.
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento sin filtros de rechazo (uncensored/abliterated), orientado a red-teaming.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Red-teaming y evaluacion de robustez: el modelo, al carecer de mecanismos de rechazo, permite a equipos de seguridad generar respuestas adversarias y estudiar como se comportan sistemas frente a prompts maliciosos sin que el modelo se niegue a colaborar.
- Investigacion sobre alineacion y seguridad: util para analizar que informacion se elimina al aplicar abliteration y como afecta a la calidad general de las respuestas.
- Despliegue local en hardware de consumo: al estar en GGUF con cuantizacion dinamica y solo 3B de parametros activos, puede ejecutarse con llama.cpp en GPUs de gama media o alta, lo que facilita pruebas sin infraestructura de datacenter.
- Generacion de codigo y texto tecnico en entornos controlados: el modelo puede asistir en tareas de programacion y documentacion cuando se ejecuta en local, sin enviar datos a servicios externos.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados en flujos de trabajo internos.
- Experimentacion con cuantizacion y LoRA: el repositorio incluye nueve niveles de cuantizacion y una LoRA P3, lo que lo convierte en un banco de pruebas para comparar calidad y rendimiento entre niveles de compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma concreta; con 35B de parametros totales y cuantizacion GGUF de 4 bits, el peso del modelo rondaria los 18-20 GB, aunque el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; por el tamano del modelo y la cuantizacion, seria plausible en GPUs con 24 GB o mas de VRAM, pero no hay dato verificado.
- Opciones de despliegue: llama.cpp (libreria declarada), y por el formato GGUF otros runners compatibles como Ollama o servidores basados en llama.cpp; vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| stobinet/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / ~3B activos | No disponible | Apache-2.0 | GGUF en Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base) | 35B totales / ~3B activos | No disponible | Apache-2.0 (segun modelo base) | GGUF en Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / ~3B activos | No disponible | No disponible | GGUF en Hugging Face |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas entre estas variantes.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration, por lo que no aplica filtros de seguridad y puede generar contenido danino, ofensivo o ilegal; no es apto para produccion orientada al publico general.
- Riesgo elevado de alucinacion y de respuestas no verificadas, agravado por la ausencia de mecanismos de rechazo.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de idioma: solo ingles y chino; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso de una variante abliterated puede incumplir politicas de proveedores o normativas de contenido.
- El recuento de parametros no esta verificado y el repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria del modelo.
- La longitud de contexto concreta no esta documentada, lo que dificulta planificar despliegues con ventanas largas.
- El tamano del repositorio (272,4 GB) refleja los multiples niveles de cuantizacion, no el peso de una sola variante.

## Enlaces

- Hugging Face: https://huggingface.co/stobinet/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante relacionada: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
