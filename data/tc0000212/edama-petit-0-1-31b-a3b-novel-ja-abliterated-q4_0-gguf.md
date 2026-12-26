# tc0000212/edama-petit-0.1-31b-a3b-novel-ja-abliterated-Q4_0-gguf

## Resumen

edama-petit-0.1-31b-a3b-novel-ja-abliterated Q4_0 GGUF es una cuantizacion en formato GGUF de un modelo de lenguaje especializado en novela en japones. Deriva del modelo edama-petit-0.1-31b-a3b, desarrollado por third-intelligence, al que se ha aplicado una variante "abliterated" (reduccion de rechazos) y una cuantizacion adicional a Q4_0. El repositorio lo publica el usuario tc0000212 en Hugging Face.

El nombre indica una arquitectura de tipo mezcla de expertos (MoE) con aproximadamente 31.000 millones de parametros totales y unos 3.000 millones activos, dado el sufijo "a3b". El modelo esta orientado a generacion de texto conversacional y narrativa en japones, tal como indican los tags "conversational" y la referencia a "novel-ja".

La relevancia practica de esta publicacion es la disponibilidad de una version cuantizada a 4 bits (Q4_0) que reduce el peso del repositorio a unos 17,7 GB, facilitando su ejecucion en GPUs de consumo mediante llama.cpp. No obstante, la informacion disponible es escasa: el repositorio no aporta datos de benchmarks, licencia propia ni especificaciones detalladas mas alla de la model card en japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun el sufijo "a3b" del nombre; tipo exacto de transformer no disponible |
| Parametros totales | 31.224.242.496 (segun metadatos del Hub) |
| Parametros activos | Aproximadamente 3.000 millones (inferido del sufijo "a3b"; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (requantizado desde Q8_0 con llama-quantize y --allow-requantize) |
| Idiomas soportados | Japones (especializado en novela); no se detallan otros idiomas |
| Licencia | Apache-2.0 (heredada del modelo base, segun la model card) |
| Formato de pesos | GGUF (archivo edama-petit-0.1-31b-a3b-novel-ja-abliterated-Q4_0.gguf, 17.684.718.464 bytes) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna ni el proceso de entrenamiento. El nombre del modelo y los metadatos permiten inferir una arquitectura de mezcla de expertos (MoE) con unos 31.000 millones de parametros totales y aproximadamente 3.000 millones activos, aunque esta cifra de parametros activos no esta confirmada explicitamente. El modelo base es third-intelligence/edama-petit-0.1-31b-a3b.

El proceso documentado en la model card se limita a la transformacion: se parte de una version "abliterated" (que elimina o reduce los mecanismos de rechazo del modelo) publicada en Q8_0 por StudioYebisu-ship-it, y se requantiza a Q4_0 con llama.cpp usando la opcion --allow-requantize. El proposito declarado de elegir Q4_0 es alinearse con el formato de distribucion oficial de la version de rol ("RP") del modelo. No se proporciona informacion sobre el dataset de entrenamiento, numero de tokens, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas especificas.

## Capacidades

- Generacion de texto narrativo en japones, con especializacion declarada en novela.
- Generacion de texto conversacional (tag "conversational").
- Reduccion de rechazos ("abliterated"), lo que amplia el rango de respuestas generadas sin filtros de contenido restrictivos.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se documentan capacidades de razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.
- No se indica soporte de modo "thinking" ni etiquetas think.

## Casos de uso

- Generacion de narrativa japonesa: el modelo esta especializado en novela en japones, por lo que resulta adecuado para asistir en la redaccion de ficcion, continuacion de tramas y desarrollo de dialogos con estilo narrativo.
- Escritura creativa con baja restriccion: la variante abliterated permite explorar temas y registros que otros modelos rechazarian, util en aplicaciones de escritura adulta o experimental.
- Prototipado conversacional en japones: los tags indican orientacion conversacional, lo que lo hace apto para entornos de chat de prueba en japones.
- Ejecucion local en GPU de consumo: la cuantizacion Q4_0 (unos 17,7 GB) permite ejecutarlo en tarjetas con 24 GB de VRAM mediante llama.cpp u Ollama.
- Integracion en pipelines compatibles con endpoints: el tag "endpoints_compatible" sugiere que puede servirse en infraestructuras de inferencia que soporten el formato GGUF.
- Fine-tuning ligero o experimentacion: al ser un modelo MoE abierto bajo Apache-2.0, sirve como base para experimentos de adaptacion en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18-20 GB para el archivo Q4_0 (17.684.718.464 bytes) mas el contexto y el overhead de llama.cpp.
- GPU recomendadas: RTX 4090 (24 GB) o superiores; A100/H100 para despliegues con mas contexto o mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 3090/4090) con contextos moderados; no cabe en tarjetas de 8-12 GB sin offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama ya que el formato es GGUF; compatible con servidores de endpoints segun el tag del repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: no se conocen benchmarks ni especificaciones detalladas de los modelos base o comparables.

| Aspecto | edama-petit-0.1-31b-a3b-novel-ja-abliterated Q4_0 | Modelo base third-intelligence/edama-petit-0.1-31b-a3b | Version abliterated Q8_0 |
|---|---|---|---|
| Parametros totales | 31.224.242.496 | No disponible | No disponible |
| Cuantizacion | Q4_0 (~17,7 GB) | No disponible | Q8_0 |
| Licencia | Apache-2.0 (heredada) | Apache-2.0 (segun model card) | No disponible |
| Rendimiento | Sin benchmarks | Sin benchmarks | Sin benchmarks |

## Limitaciones y advertencias

- Ausencia de benchmarks y de documentacion tecnica amplia: no hay datos sobre calidad, contexto o rendimiento.
- La variante "abliterated" reduce los filtros de rechazo, lo que aumenta el riesgo de generar contenido sensible o inadecuado; no es recomendable para productos finales sin moderacion.
- Riesgo de alucinacion: no disponible informacion especifica, pero es inherente a los modelos generativos sin datos de evaluacion.
- Limitacion de idioma: el modelo esta especializado en japones; su rendimiento en castellano u otros idiomas no esta documentado.
- Licencia: Apache-2.0 heredada del modelo base; conviene verificar los terminos exactos antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-26, por lo que no cuenta con validacion de la comunidad.
- Revision temprana (0.1) y posible inestabilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tc0000212/edama-petit-0.1-31b-a3b-novel-ja-abliterated-Q4_0-gguf
- Modelo origen Q8_0 abliterated: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-abliterated-gguf
- Modelo base: third-intelligence/edama-petit-0.1-31b-a3b (referenciado en la model card; enlace no disponible)
