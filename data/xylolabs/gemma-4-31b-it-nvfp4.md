# Xylolabs/gemma-4-31B-it-NVFP4

## Resumen

Xylolabs/gemma-4-31B-it-NVFP4 es una version cuantizada en NVFP4 del modelo multimodal google/gemma-4-31B-it, publicada por Xylolabs. Se trata de una conversion de pesos a formato FP4 (E2M1) con granularidad de grupo 16, realizada con ModelOpt y la tecnica OBS/GPTQ sobre 180 proyecciones lineales del modelo original. El objetivo es reducir el peso en disco y los requisitos de memoria para inferencia en precision 4 bits con activaciones de 16 bits (esquema W4A16), manteniendo una degradacion de calidad acotada y medida frente al modelo en BF16.

El modelo conserva la modalidad image-text-to-text del original, por lo que acepta imagenes y texto como entrada y genera texto. La ficha del autor reporta el checkpoint con 32,63 GB de pesos, lo que lo situa en el rango de despliegue en GPUs de datacenter con suficiente VRAM. La licencia declarada es Apache 2.0.

Es relevante para quienes necesitan servir un modelo de 31B multimodo con menor huella de memoria que la version BF16, especialmente en entornos con GPUs NVIDIA Hopper (el autor valida en H200). La informacion disponible sobre arquitectura interna, contexto, idiomas y datos de entrenamiento del modelo base no se detalla en la model card de esta conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-31B-it; multimodal image-text-to-text) |
| Parametros totales | no disponible (el nombre sugiere 31B, dato no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16), esquema W4A16; pesos cuantizados con ModelOpt y OBS/GPTQ sobre 180 proyecciones lineales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Esta publicacion no entrena un modelo nuevo: es una conversion de pesos del checkpoint google/gemma-4-31B-it (revision 842da379) a NVFP4. La cuantizacion se aplica a 180 proyecciones lineales mediante OBS/GPTQ con ModelOpt, usando formato FP4 E2M1 con grupos de 16 elementos y activaciones en 16 bits (W4A16). El pipeline declarado es image-text-to-text, por lo que el modelo mantiene la capacidad de procesar imagenes junto con texto.

No se dispone en la informacion proporcionada de detalles sobre la arquitectura del modelo base (tipo de transformer, atencion, posibles componentes MoE), ni sobre el numero de tokens de entrenamiento, composicion del dataset o etapas de alineacion (RLHF/DPO). El autor remite a la model card original de google/gemma-4-31B-it para esa informacion. La innovacion tecnica destacable de esta ficha es la propia cuantizacion NVFP4 validada en H200 con PyTorch y transformers 5.27.0.

## Capacidades

- Generacion de texto conversacional (pipeline conversational declarado).
- Entrada multimodal image-text-to-text: acepta imagenes y texto y produce texto.
- Razonamiento y respuesta a instrucciones, heredados del modelo base instruct (sufijo -it).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede recibir capturas, diagramas o paginas escaneadas junto con una pregunta en texto y devolver una respuesta redactada, gracias a su modalidad image-text-to-text.
- Asistencia conversacional multi-turno: al ser un modelo instruct con pipeline conversational, encaja en chatbots de soporte que mantienen historial de dialogo; la ventana de contexto concreta no esta documentada.
- Descripcion y etiquetado de imagenes a escala: util para generar descripciones o metadatos de catalogos de producto, con la ventaja del menor peso en disco (32,63 GB) frente a BF16.
- Prototipado en entornos con GPUs Hopper: el autor valida la inferencia en H200 con transformers, por lo que sirve para desplegar el modelo en infraestructura de datacenter con memoria limitada.
- Evaluacion comparativa de cuantizaciones: el checkpoint incluye metricas de divergencia KL y top-1 frente a BF16, lo que lo hace util como referencia para estudiar el impacto de NVFP4 en calidad.
- Extraccion de informacion de imagenes en pipelines internos: combinando entrada visual y texto, puede integrarse en flujos de procesamiento de tickets, formularios o documentos con imagen.
- Experimentacion en investigacion: al ser Apache 2.0 y estar en transformers, facilita reproducir mediciones de calidad de cuantizacion en 4 bits.

## Benchmarks y rendimiento

El autor reporta metricas de calidad frente a BF16 medidas en NVIDIA H200 con PyTorch y transformers 5.27.0, esquema W4A16:

| Conjunto | KL | Top-1 | Answer check |
|---|---:|---:|---:|
| WikiText-2 | 0,550583 | 79,61% | no aplica |
| Chat | 0,372336 | 83,80% | no aplica |
| Held-out text | 0,473569 | 80,38% | no aplica |
| Verificacion de respuestas | no disponible | no disponible | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para esta conversion. No se inventan cifras.

## Requisitos de hardware

- Peso del checkpoint: 32,63 GB en disco (repo de 32,7 GB), segun el autor.
- VRAM estimada para inferencia: no disponible de forma oficial; a partir del tamano de pesos en NVFP4, se requiere al menos el espacio de los pesos mas memoria para activaciones y cache KV, que no se cuantifica en la informacion.
- GPU validadas por el autor: NVIDIA H200 (mediciones de precision).
- GPUs recomendadas: no disponible en la informacion; por el tamano de pesos, se orienta a GPUs de datacenter con memoria amplia.
- Cabe en GPU consumer: no disponible; no se confirma compatibilidad con GPUs consumer.
- Opciones de despliegue: transformers (libreria declarada, con transformers 5.27.0 en las pruebas); otros motores (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-it-NVFP4 | no disponible (nombre sugiere 31B) | no disponible | NVFP4 W4A16 | Apache 2.0 | Conversion cuantizada del base |
| google/gemma-4-31B-it | no disponible | no disponible | BF16 (original) | no disponible en esta ficha | Modelo base de referencia |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del modelo base; se indica "no disponible" donde falta informacion.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce degradacion respecto a BF16: el autor mide divergencia KL de 0,55 en WikiText-2 y top-1 de 79,61%, lo que implica perdida de fidelidad en la distribucion de salida.
- Riesgo de alucinacion inherente al modelo base; no se documenta mitigacion especifica en esta conversion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; deben consultarse en la model card del modelo base.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue mas alla de la del base.
- Longitud de contexto: no disponible; no se debe asumir una ventana concreta sin consultar el modelo original.
- Compatibilidad de hardware: la validacion se realizo en H200; el soporte en otras GPUs (incluidas consumer) no esta confirmado.
- Restricciones de licencia: se declara Apache 2.0, pero conviene verificar los terminos del modelo base google/gemma-4-31B-it antes de uso comercial.
- El recuento de parametros del nombre (31B) no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Benchmarks de la conversion: https://huggingface.co/Xylolabs/gemma-4-31B-it-NVFP4/blob/main/BENCHMARKS.md
- Repositorio de la herramienta de cuantizacion (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
