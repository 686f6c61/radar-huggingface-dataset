# x0rr/DeepSeek-V4.1-Flash-1214-Uncensored-TrellisMX-2.35bpw-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-TrellisMX-2.35bpw-FLARE es un paquete de inferencia publicado por el usuario x0rr que combina tres ingredientes: el modelo base DeepSeek-V4.1-Flash-1214 de DeepSeek, la edición "OpenUncensored" de ese checkpoint y la cuantización TrellisMX de 2,35 bits por peso preparada por Local Inference Lab. El resultado es un artefacto de aproximadamente 368,72 GiB distribuido en 157 ficheros, firmado criptográficamente y empaquetado para el runtime FLARE (HyperFLARE) sobre GPUs Blackwell GB202 (SM120).

El objetivo del paquete no es ofrecer un checkpoint estándar de Transformers ni un GGUF, sino un despliegue listo para ejecutar en una o dos RTX PRO 6000 Blackwell de 96 GB. Soporta tres planes de ejecución seleccionables en el arranque: `gb202-tp1-pool` (una GPU con offload a memoria del host), `gb202-tp2` (dos GPUs con tensor parallel) y `gb202-tp2-dcp2` (dos GPUs con tensor parallel y DCP=2). Solo el primero ha sido probado en inferencia real según la model card.

La relevancia de esta ficha es acotada: se trata de un derivado experimental con 0 descargas y 0 likes en el momento de la consulta, orientado a un público muy específico con hardware Blackwell de gama alta. Los datos sobre arquitectura interna, contexto, idiomas y benchmarks no están disponibles en la información proporcionada, más allá de los detalles del procedimiento de conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1214; sin detalles en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TrellisMX a 2,35 bits por peso; proyecciones codificadas en MXFP8 |
| Idiomas soportados | no disponible (la model card menciona respuestas en chino en una prueba aislada) |
| Licencia | MIT |
| Formato de pesos | `model.safetensors` + 157 ficheros compañeros dentro del paquete FLARE (revisión `gb202`); no es GGUF ni Transformers estándar |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base DeepSeek-V4.1-Flash-1214 (número de parámetros, tipo de atención, si es denso o MoE, contexto máximo ni datos de entrenamiento). Lo que sí se detalla es el procedimiento de construcción del derivado.

El paquete parte de la cuantización TrellisMX de 2,35 bpw de Local Inference Lab. Sobre ella se aplica la edición OpenUncensored decodificando 32 proyecciones de salida de atención (`wo_b`, capas 0 a 31) y 30 proyecciones *down* de expertos compartidos (`w2`, capas 10 a 39). Para cada una se calcula la diferencia entre el checkpoint editado y el original de DeepSeek, se suma a la cuantización ajustada y se vuelve a codificar en MXFP8. De este modo se conservan los ajustes propios de la cuantización en lugar de sustituir las matrices densas por las del checkpoint fuente. Solo cambian 12 ficheros de pesos; los 145 restantes, incluidos los kernels de GPU, son idénticos a la cuantización fijada en el commit `41a528b85c6770efbc7ac4ad46d53ba7a280fc6c`. No se mencionan datos de entrenamiento, RLHF, DPO ni innovaciones de atención.

## Capacidades

- Generación de texto en el modelo base; la model card no enumera capacidades concretas más allá de las pruebas de humo.
- Razonamiento desactivable: las pruebas de humo se ejecutaron con "reasoning disabled", lo que indica que el modelo expone un modo de razonamiento conmutable (etiquetas think según la nomenclatura habitual, aunque la model card no las cita explícitamente).
- Capacidad multilingüe parcial: en una prueba con dos preguntas de historia el modelo editado respondió donde el original declinó, pero la respuesta en chino omitió detalles clave.
- Capacidad de visión: la model card menciona explícitamente que las pruebas pequeñas "no establecen la calidad de visión", lo que sugiere que el modelo base puede tener módulo de visión, aunque no se detalla.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Comportamiento "uncensored": la model card aclara que el término identifica la edición de origen y no garantiza cómo responderá el modelo a una pregunta concreta.

## Casos de uso

- Inferencia local en una RTX PRO 6000 Blackwell de 96 GB: el despliegue `gb202-tp1-pool` permite ejecutar el modelo en una sola GPU con offload a memoria del host (se probó con un límite de 256 GiB de RAM de proceso), lo que encaja en estaciones de trabajo con NVMe rápido para embeddings respaldados en disco.
- Servicio con dos GPUs Blackwell en tensor parallel: los despliegues `gb202-tp2` y `gb202-tp2-dcp2` reparten pesos entre dos tarjetas, adecuados para nodos con dos RTX PRO 6000 donde se quiera mayor ancho de banda agregado, aunque la model card advierte de que no se han probado en inferencia real.
- Evaluación de ediciones "uncensored": el paquete permite comparar el comportamiento del modelo original frente al editado con los mismos pesos cuantizados, útil para investigadores que estudian el efecto de ediciones de seguridad sobre modelos de gran tamaño.
- Investigación sobre cuantización extrema: con 2,35 bits por peso y proyecciones en MXFP8, el artefacto sirve para estudiar la degradación de calidad en cuantizaciones sub-3 bits sobre un modelo de gran escala.
- Reproducibilidad verificable: el paquete incluye manifiesto SHA-256, firma de publisher y `flare inspect` por despliegue, por lo que es adecuado para entornos que exigen cadena de custodia de artefactos ejecutables (kernels GPU incluidos).
- Pruebas de humo de seguridad y sesgo: la model card documenta un conjunto de 12 prompts con 12/12 aciertos a temperatura 0 con 96 tokens de salida; ese esquema se puede reutilizar como base para evaluaciones controladas más amplias.
- Integración en pipelines de CI con `hf` y `flare`: la descarga se hace con `hf download --revision gb202` y la verificación con `sha256sum -c SHA256SUMS` y `flare inspect`, lo que permite automatizar la validación del artefacto antes de desplegarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta pruebas de humo: en un test emparejado, las versiones original y editada completaron diez prompts y pasaron cinco controles objetivos; el modelo editado respondió a dos prompts de historia que el original rechazó, con omisión de detalles clave en la respuesta en chino. En una comprobación separada de 12 prompts, el modelo editado pasó 12/12 a temperatura 0, razonamiento desactivado y máximo de 96 tokens de salida. La propia model card advierte de que estas pruebas no establecen paridad con benchmarks, precisión factual, seguridad, calidad de visión ni rendimiento en contexto largo.

## Requisitos de hardware

- VRAM estimada: la model card no da una cifra de VRAM mínima; indica que el paquete ocupa unos 369 GiB en disco y que el despliegue `gb202-tp1-pool` funciona con offload a memoria del host.
- GPU recomendadas: RTX PRO 6000 Blackwell (GB202, SM120), una o dos unidades de 96 GB de VRAM. La configuración probada fue una RTX PRO 6000 Blackwell Max-Q con 96 GB.
- Cabe en GPU consumer: no señalado; el paquete está orientado a GB202 profesional.
- Opciones de despliegue: runtime FLARE 0.7.5-lil-dcp (imagen Docker `ghcr.io/local-inference-lab/flare@sha256:9316fad2cf120d8993bd8d33f7f0aaf1ab893235866dbb65d57b1dd03c1e86b1`). No es compatible con vLLM, llama.cpp, Ollama ni TGI según la model card (no es un checkpoint Transformers ni GGUF).
- Requisitos del sistema: Linux, `io_uring` y memoria bloqueada suficiente para el modo disco; unos 369 GiB de espacio más margen para caché y staging; NVMe local rápido para embeddings respaldados en disco.
- Latencia y throughput: no disponibles.
- Modo multiproceso: `gb202-tp2` y `gb202-tp2-dcp2` no se han probado en inferencia real; solo se verificaron firmas y ficheros.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face: deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE | no disponible | no disponible | no disponible | no disponible | Hugging Face (commit `41a528b8…`) |
| Este derivado (x0rr, FLARE) | no disponible | no disponible | solo pruebas de humo (12/12 a temp 0, 96 tokens) | MIT | Hugging Face, revisión `gb202`, 0 descargas |

## Limitaciones y advertencias

- La model card advierte que las pruebas realizadas son de humo y no establecen paridad con benchmarks, precisión factual, seguridad, calidad de visión ni comportamiento en contexto largo.
- El término "uncensored" describe la edición de origen, no una garantía de comportamiento: los pesos derivados pueden responder de forma distinta en otras consultas.
- Los despliegues `gb202-tp2` y `gb202-tp2-dcp2` no se han probado en inferencia real; las firmas y ficheros están verificados, pero no el rendimiento ni la estabilidad en dos GPUs.
- El paquete FLARE contiene código GPU ejecutable: la model card recomienda revisar al publisher antes de aceptar el prompt de primer uso. La clave de firma tiene huella `18e0b1b6fe3eabbfc810e26301fd881d8813bd20417eaeb1ecd29f9960b4e6a5`.
- La descarga es pesada: 368,72 GiB en 157 ficheros; no basta con `model.safetensors`, es necesario bajar la revisión `gb202` completa.
- Requiere hardware muy específico (GB202, SM120) y requisitos de SO (`io_uring`, memoria bloqueada); no hay despliegue documentado en GB10 ni en GPU consumer o de generación anterior.
- No se han documentado sesgos, idiomas soportados ni restricciones de uso comercial más allá de la licencia MIT; la model card menciona que una respuesta en chino omitió detalles clave en una prueba concreta.
- Los datos sobre arquitectura, parámetros, contexto y benchmarks del modelo base no están disponibles en la información proporcionada.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/x0rr/DeepSeek-V4.1-Flash-1214-Uncensored-TrellisMX-2.35bpw-FLARE
- Revisión `gb202`: https://huggingface.co/x0rr/DeepSeek-V4.1-Flash-1214-Uncensored-TrellisMX-2.35bpw-FLARE/tree/gb202
- Guía de despliegue (README en `gb202`): https://huggingface.co/x0rr/DeepSeek-V4.1-Flash-1214-Uncensored-TrellisMX-2.35bpw-FLARE/blob/gb202/README.md
- Procedimiento de conversión: https://huggingface.co/x0rr/DeepSeek-V4.1-Flash-1214-Uncensored-TrellisMX-2.35bpw-FLARE/blob/gb202/conversion/README.md
- Resultados de la prueba de humo (12 prompts): https://huggingface.co/x0rr/DeepSeek-V4.1-Flash-1214-Uncensored-TrellisMX-2.35bpw-FLARE/blob/gb202/smoke-results.json
- Modelo base DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Edición OpenUncensored: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Cuantización TrellisMX de Local Inference Lab: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE
- Firmas FLARE (HyperFLARE 0.7.5): https://github.com/NVIDIA/hyperflare-inference/blob/v0.7.5/docs/signing.md
