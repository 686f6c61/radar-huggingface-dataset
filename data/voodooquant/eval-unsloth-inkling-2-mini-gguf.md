# voodooquant/Eval-unsloth-Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini es un modelo multimodal de tipo image-text-to-text desarrollado originalmente por Thinking Machines Lab. Esta ficha corresponde a una copia de evaluacion publicada por el usuario voodooquant bajo el identificador `voodooquant/Eval-unsloth-Inkling-2-Mini-GGUF`, que fija los pesos cuantizados distribuidos por Unsloth (formatos UD-Q4_K_XL y UD-IQ4_XS) para un experimento de comparacion denominado PTQR, alojado en el repositorio `curvedinf/ptqr`. La copia preserva los nombres de fichero y el contenido de los checkpoints del publicador original.

El modelo cuenta con 26.070.390.272 parametros (aproximadamente 26.000 millones) segun los datos de safetensors, lo que lo situa en la categoria de modelos densos de gran tamano. El repositorio ocupa 268 GB, coherente con un modelo de ese tamano distribuido en multiples cuantizaciones GGUF. La licencia declarada es Apache 2.0, aunque el autor remite a la politica de uso aceptable de Thinking Machines.

La relevancia de esta publicacion es acotada: no introduce pesos nuevos ni un entrenamiento propio, sino que actua como artefacto de referencia reproducible para un banco de pruebas de cuantizacion. Para desarrolladores resulta util como punto de entrada a los GGUF de Inkling-2-Mini con etiquetado imatrix y compatibilidad con endpoints, pero conviene acudir al repositorio del publicador original para documentacion completa del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; detalles de transformer no especificados) |
| Parametros totales | 26.070.390.272 (~26,1 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL y UD-IQ4_XS (Dynamic 2.0 de Unsloth, con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a la politica de uso aceptable de Thinking Machines) |
| Formato de pesos | GGUF (safetensors como referencia de conteo de parametros) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna en la documentacion proporcionada. El pipeline declarado es `image-text-to-text`, lo que confirma que el modelo acepta imagenes y texto como entrada y genera texto, es decir, incorpora un codificador visual junto a un decodificador de lenguaje. No se especifican el tipo de atencion, el numero de capas, las dimensiones ocultas ni si emplea innovaciones como atencion lineal o decodificacion especulativa.

Tampoco se detallan los datos de entrenamiento: numero de tokens, composicion del corpus, uso de RLHF o DPO, ni el proceso de alineacion. Esta copia concreta no entrena nada; unicamente cuantiza los pesos del modelo original de Thinking Machines Lab mediante el metodo Dynamic 2.0 de Unsloth, que asigna precision variable por capa y emplea matrices de importancia (imatrix) para preservar las capas mas sensibles. Los dos ficheros incluidos (UD-Q4_K_XL y UD-IQ4_XS) corresponden a niveles de cuantizacion de 4 bits con distinta estrategia de mezcla.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational`.
- Procesamiento conjunto de imagen y texto (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y tareas que combinan contexto grafico y linguistico.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`), lo que facilita su despliegue en infraestructuras tipo Hugging Face Inference Endpoints.
- Soporte de cuantizacion GGUF con imatrix, orientado a ejecucion en CPU y GPU con llama.cpp y ecosistemas derivados.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, modo thinking o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de cuantizaciones: el proposito declarado de esta copia es servir de referencia fija en el experimento PTQR, comparando el rendimiento de UD-Q4_K_XL frente a UD-IQ4_XS sobre los mismos pesos. Util para equipos que calibran el impacto de la cuantizacion en calidad.
- Despliegue en hardware limitado: los GGUF de 4 bits permiten ejecutar un modelo de 26.000 millones de parametros en GPU de consumo con suficiente VRAM, algo inviable con los pesos completos en precision nativa.
- Asistentes multimodales en local: al aceptar imagen y texto, puede integrarse en aplicaciones de escritorio o servidores privados que necesiten describir capturas, diagramas o documentos escaneados sin enviar datos a la nube.
- Prototipado rapido con llama.cpp u Ollama: el formato GGUF y el etiquetado imatrix facilitan arrancar un servidor de inferencia en minutos para pruebas de concepto.
- Investigacion sobre cuantizacion dinamica: la presencia de dos variantes Dynamic 2.0 permite estudiar el compromiso entre tamano en disco, velocidad y fidelidad de salida en tareas visuales y de lenguaje.
- Pipelines de comparacion reproducible: al fijar un commit concreto del publicador original, sirve como baseline estable en experimentos de evaluacion de modelos, evitando que actualizaciones del repositorio original alteren los resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de ~26.000 millones de parametros en cuantizacion de 4 bits, el peso de los ficheros ronda los 14-16 GB; con overhead de contexto y cache KV conviene reservar al menos 18-20 GB para uso comodo.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en produccion con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en una sola GPU de consumo; configuraciones multi-GPU para contextos amplios.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, 4090, 5090) usando las variantes de 4 bits. En GPUs de 16 GB puede requerir descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere soporte en Hugging Face Inference Endpoints. vLLM y TGI no soportan GGUF de forma nativa generalizada, por lo que requeririan los pesos originales en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de especificaciones de contexto que permitan una comparacion cuantitativa fiable con alternativas. Se indica "no disponible" para los campos de rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling-2-Mini (esta copia) | ~26,1 mil millones | no disponible | Apache 2.0 | GGUF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Esta publicacion es una copia de evaluacion, no la distribucion oficial; para uso en produccion conviene partir del repositorio de Thinking Machines Lab o del publicador Unsloth.
- La cuantizacion a 4 bits introduce perdida de fidelidad respecto a los pesos originales; el grado de degradacion en tareas visuales no esta documentado en esta ficha.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Cobertura idiomatica desconocida; no se garantiza un rendimiento adecuado en castellano sin evaluacion previa.
- La licencia Apache 2.0 se complementa con una politica de uso aceptable de Thinking Machines que puede imponer restricciones adicionales al uso comercial; debe revisarse antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en diciembre de 2026; se trata de un artefacto muy reciente y sin validacion comunitaria.
- El tamano del repo (268 GB) incluye todas las variantes; descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/voodooquant/Eval-unsloth-Inkling-2-Mini-GGUF
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Model card del publicador: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF/blob/8078d149286eec7193795413b9e0643da6d11fa1/README.md
- Ficheros originales en el commit fijado: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF/tree/8078d149286eec7193795413b9e0643da6d11fa1
- Registro de experimentos PTQR: https://github.com/curvedinf/ptqr/tree/main/experiments
- Modelo original de Thinking Machines Lab: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
