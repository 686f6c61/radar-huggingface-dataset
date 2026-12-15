# peterclift/Qwen4-35B-A3B-abliterated-Q6-Q8-vision-GGUF

## Resumen

`peterclift/Qwen4-35B-A3B-abliterated-Q6-Q8-vision-GGUF` es una cuantizacion en formato GGUF de un modelo derivado de la familia Qwen4, concretamente una variante abliterada (sin los mecanismos de rechazo habituales) del checkpoint `orcarouter/Qwen4-35B-A3B-abliterated`. El nombre indica una arquitectura MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, con capacidades de vision (pipeline `image-text-to-text`) y soporte para ingles y chino.

El modelo esta pensado para ejecutarse con llama.cpp y motores compatibles con GGUF, ofreciendo cuantizaciones Q6 y Q8 generadas con imatrix. La relevancia actual reside en que permite desplegar un modelo MoE multimodal de gran tamano en entornos locales o de servidor con GPU de gama alta, manteniendo una calidad cercana a la del checkpoint original gracias a las cuantizaciones de 6 y 8 bits.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es Apache 2.0, aunque conviene revisar las condiciones de acceso y la procedencia del modelo base antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, con soporte de vision |
| Parametros totales | 56.376.690.560 (metadatos del Hub; el nombre del modelo indica 35B) |
| Parametros activos | aproximadamente 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6 y Q8 (GGUF, generadas con imatrix) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE (Mixture of Experts), coherente con el sufijo `A3B` del nombre y con la etiqueta `moe` del repositorio. El pipeline declarado es `image-text-to-text`, lo que indica que el checkpoint incorpora un codificador visual y es capaz de procesar imagenes junto con texto. El modelo base es `orcarouter/Qwen4-35B-A3B-abliterated`, una variante abliterada que elimina las direcciones de rechazo del modelo original mediante tecnicas de abliteration.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las cuantizaciones Q6 y Q8 se han generado con imatrix (importance matrix), una tecnica que mejora la fidelidad de la cuantizacion al ponderar los pesos segun su importancia en las activaciones.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento de imagenes y texto (pipeline `image-text-to-text`), con capacidad de responder preguntas sobre imagenes.
- Razonamiento y generacion de codigo, heredados de la familia Qwen4.
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento abliterated: el modelo evita los mecanismos de rechazo habituales, lo que permite respuestas sin filtros en contextos donde el modelo original rechazaria la peticion.
- Compatible con endpoints y con llama.cpp; no se especifica soporte de tool calling o function calling en la informacion disponible.

## Casos de uso

- Asistente multimodal local: el modelo puede analizar imagenes y responder preguntas sobre ellas en un entorno sin conexion, usando llama.cpp con cuantizaciones Q6 o Q8 en una GPU de gama alta.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, es util para estudiar como se comporta un modelo sin mecanismos de rechazo y comparar con la version original.
- Generacion de codigo en ingles y chino: el modelo puede asistir en tareas de programacion en ambos idiomas, aprovechando la arquitectura MoE para mantener un coste de inferencia bajo (aproximadamente 3B parametros activos).
- Procesamiento de documentos con imagenes: extraccion de informacion de capturas, diagramas o documentos escaneados mediante el pipeline image-text-to-text.
- Chat conversacional multi-turno: el modelo esta etiquetado como `conversational` y puede mantener dialogos en ingles y chino.
- Despliegue en servidores con llama.cpp: las cuantizaciones Q6 y Q8 permiten servir el modelo con motores compatibles con GGUF, integrandolo en pipelines existentes.
- Evaluacion de cuantizaciones: el repositorio ofrece variantes Q6 y Q8 con imatrix, utiles para comparar calidad frente a tamano en un modelo MoE multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 204,4 GB en total, aunque cada cuantizacion individual (Q6 o Q8) es menor. Para un modelo de 56.376 millones de parametros, Q8 requiere aproximadamente 56 GB de VRAM y Q6 aproximadamente 42 GB, sin contar el codificador visual ni el contexto.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para Q8; RTX 4090 (24 GB) no es suficiente para una sola GPU en Q6/Q8.
- No cabe en GPU de consumo de 24 GB en estas cuantizaciones; seria necesario bajar a cuantizaciones menores (no disponibles en este repo) o usar offloading a CPU.
- Opciones de despliegue: llama.cpp (formato GGUF), y motores compatibles con GGUF; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| peterclift/Qwen4-35B-A3B-abliterated-Q6-Q8-vision-GGUF | 56,4B totales / ~3B activos | no disponible | apache-2.0 | gated, GGUF |
| orcarouter/Qwen4-35B-A3B-abliterated | no disponible | no disponible | no disponible | no disponible |
| Qwen4-35B-A3B (original) | ~35B totales / ~3B activos | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa detallada con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo es una variante abliterated: elimina los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o danino. No es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas para esta cuantizacion.
- Soporte idiomatico limitado a ingles y chino; no se garantiza un buen rendimiento en castellano.
- La licencia declarada es Apache 2.0, pero el acceso esta restringido (gated) y la procedencia del modelo base abliterated debe verificarse antes de un uso comercial.
- Las cuantizaciones Q6 y Q8 requieren hardware de gama alta (aproximadamente 42-56 GB de VRAM), lo que limita su despliegue en GPU de consumo.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- El tamano del repo (204,4 GB) refleja multiples cuantizaciones; la descarga completa puede ser costosa en almacenamiento y ancho de banda.

## Enlaces

- Hugging Face: https://huggingface.co/peterclift/Qwen4-35B-A3B-abliterated-Q6-Q8-vision-GGUF
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
