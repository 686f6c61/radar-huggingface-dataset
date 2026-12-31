# onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-Abliterated-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-Abliterated-GGUF es una coleccion de cuantizaciones GGUF de tipo "abliterated" derivadas de NemoChonk-Nano-95B-A7B-Preview en su version GSQ-RCO, publicada por el usuario onemunanoyo y basada en el repositorio upstream ISTA-DASLab. Se trata de un modelo MoE (mixture of experts) de arquitectura Mistral con 95.192.439.439 parametros totales, donde solo una fraccion (7B activos, segun la nomenclatura A7B del nombre) se activa por token, lo que permite servir un modelo de gran tamano con coste de inferencia reducido.

La particularidad de esta release es que se ha aplicado una edicion de pesos de tipo abliteration sobre 34 tensores densos 2D en 17 capas (17 × `attn_output.weight` y 17 × `ffn_latent_up.weight`), sin entrenamiento, fine-tuning ni destilacion, y se han preservado intactos los expertos enrutados, la cabeza MTP, las escalas de cuantizacion y el resto de tensores. Se ofrece en cinco variantes de cuantizacion (IQ3_S, IQ3_XXS, IQ2_S, IQ2_XS e IQ2_XXS) con tamanos de fichero entre 28,14 GB y 39,97 GB.

Su relevancia practica radica en que permite ejecutar en local un modelo de ~95B con solo ~7B activos en formatos que caben en GPUs de consumo de gama alta o en configuraciones multi-GPU modestas, a cambio de las perdidas de calidad inherentes a las cuantizaciones IQ2/IQ3 y de las implicaciones de una edicion de pesos no documentada en detalle (el autor no registra las capas ni el peso exacto aplicados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `moe`, familia Mistral) con cabeza MTP; multimodal image-text-to-text |
| Parametros totales | 95.192.439.439 (segun metadatos del Hub) |
| Parametros activos | ~7B (denominacion A7B del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF IQ3_S, IQ3_XXS, IQ2_S, IQ2_XS, IQ2_XXS (base GSQ-RCO con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia `other`) |
| Formato de pesos | GGUF (un fichero .gguf por variante) |

## Arquitectura y entrenamiento

El modelo base es NemoChonk-Nano-95B-A7B-Preview en su cuantizacion GSQ-RCO de ISTA-DASLab, un MoE de arquitectura Mistral con 95.192.439.439 parametros totales y ~7B activos por token. El pipeline declarado es `image-text-to-text`, lo que indica capacidad multimodal de entrada de imagen y texto; los ficheros `mmproj` y `mtp` necesarios para los componentes de vision y la cabeza MTP no estan incluidos en este repositorio y deben obtenerse del repositorio upstream de ISTA-DASLab. La cuantizacion es de tipo GSQ-RCO con imatrix, lo que explica las variantes IQ2/IQ3 publicadas.

Esta release concreta no supone entrenamiento alguno: el autor indica explicitamente "weight edit only. No training, fine-tuning, or distillation". Se han modificado 34 tensores densos 2D en 17 capas (17 × `attn_output.weight` y 17 × `ffn_latent_up.weight`); el autor no registra que capas han sido ni el peso aplicado. Los expertos enrutados, la cabeza MTP, las cabeceras, las escalas de cuantizacion y el resto de tensores no se han tocado. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO del modelo original.

## Capacidades

- Generacion de texto y conversacion (tag `conversational`) con formatos de chat estandar compatibles con endpoints.
- Razonamiento y generacion de codigo, heredados del modelo base NemoChonk-Nano-95B-A7B-Preview.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`), siempre que se incorpore el fichero `mmproj` del repositorio upstream, no incluido aqui.
- Soporte de cuantizacion agresiva IQ2/IQ3 mediante imatrix, pensado para despliegues con VRAM limitada.
- Modificacion de pesos de tipo abliteration orientada a reducir rechazos en respuestas, sin cambios en los expertos enrutados.
- Compatibilidad declarada de runtime: `llama.cpp` con una build reciente que soporte NemoChonk; el autor marca el estado de carga como "Loading not evaluated".
- Capacidades de tool calling, agentes, multi-step reasoning, thinking mode o audio: no documentadas en la informacion disponible.

## Casos de uso

- Inferencia local de un MoE de ~95B con ~7B activos: las variantes IQ2_XXS (26,21 GiB) e IQ2_XS (28,95 GiB) permiten desplegar el modelo en GPUs de consumo de 32 GB o en configuraciones multi-GPU, aprovechando la activacion esparza para reducir el coste por token.
- Servicio conversacional en produccion con `llama.cpp`: el tag `conversational` y la compatibilidad declarada con runtimes GGUF permiten levantar un endpoint de chat sobre llama.cpp server sin necesidad de vLLM ni TGI.
- Experimentacion con ediciones de pesos (abliteration): util para investigadores que quieran medir el efecto de modificar solo 34 tensores densos en 17 capas sin tocar los expertos enrutados, comparando variantes IQ2 e IQ3 con la version sin editar.
- Despliegue multimodal limitado: cuando se anade el `mmproj` del upstream, el modelo acepta entrada de imagen-texto, lo que permite tareas de descripcion de imagenes o VQA en entornos con VRAM restringida.
- Benchmarking de calidad frente a tamano de fichero: las cinco variantes entre 26,21 GiB y 37,22 GiB permiten trazar una curva de degradacion de calidad frente a cuantizacion sobre el mismo modelo base.
- Integracion en pipelines de desarrollo con Ollama o llama.cpp: al ser GGUF puro, encaja en flujos de trabajo local-first para prototipado de asistentes de codigo o analisis de documentos con contexto largo.
- Evaluacion comparativa de modelos abliterated: sirve como punto de referencia para estudiar el impacto de la edicion de pesos en modelos MoE grandes antes de publicar checkpoints propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a `EVALUATION.md` dentro del repositorio para las tablas completas de evaluacion, condiciones y registros, pero esos datos no forman parte de la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: segun el fichero y el margen de contexto y KV cache, entre ~26 GiB (IQ2_XXS, 26,21 GiB) y ~37 GiB (IQ3_S, 37,22 GiB), a los que hay que sumar cache KV y, si se usa multimodal, el `mmproj`.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para produccion; RTX 6000 Ada (48 GB) o RTX 4090 (24 GB) solo para variantes IQ2_XXS/IQ2_XS en configuraciones ajustadas o con offload parcial.
- GPUs de consumo: las variantes IQ2_XXS (26,21 GiB) e IQ2_XS (28,95 GiB) caben en GPUs de 32 GB; IQ3_S (37,22 GiB) requiere 48 GB o repartir entre dos GPUs.
- Opciones de despliegue: `llama.cpp` es el runtime declarado; el autor indica que la carga no esta evaluada y recomienda una build reciente con soporte de NemoChonk. vLLM, Ollama, TGI u otros runtimes: no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Cuantizaciones | Contexto | Licencia | Notas |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-Abliterated-GGUF (este) | 95.192.439.439 | ~7B | IQ3_S, IQ3_XXS, IQ2_S, IQ2_XS, IQ2_XXS | no disponible | mistral-5-ecosystem-open-weight-license | Edicion de pesos en 34 tensores densos; expertos intactos |
| ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF (upstream) | 95.192.439.439 | ~7B | GSQ-RCO GGUF (misma base) | no disponible | mistral-5-ecosystem-open-weight-license | Version sin edicion; incluye `mmproj` y `mtp` |
| NemoChonk-Nano-95B-A7B-Preview (original, no cuantizado) | 95.192.439.439 | ~7B | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Modelo base previo a cuantizacion y edicion |
| Otros MoE de ~90-100B | no disponible | no disponible | no disponible | no disponible | no disponible | No se han localizado alternativas comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La edicion de pesos es de tipo abliteration: reduce rechazos, pero puede degradar la calidad y la calibracion en dominios sensibles. El autor no detalla que capas (17 de todas) ni que peso se ha aplicado.
- Solo se han modificado 34 tensores densos 2D en 17 capas; los expertos enrutados y la cabeza MTP estan intactos, por lo que el efecto de la edicion es parcial y su impacto final no esta evaluado.
- Las cuantizaciones IQ2_S, IQ2_XS e IQ2_XXS implican perdidas de precision notables, con riesgo de degradacion en tareas de razonamiento y codigo. La variante IQ3_S (37,22 GiB) es la mas fiel, pero la mas pesada.
- La carga en `llama.cpp` no esta evaluada por el autor; es necesario usar una build reciente con soporte de NemoChonk y validar la inferencia.
- Los ficheros `mmproj` y `mtp` no se incluyen: sin ellos no hay procesamiento de imagen ni cabeza MTP funcional.
- La licencia `mistral-5-ecosystem-open-weight-license` es `other`: hay que revisar sus terminos (restricciones de uso comercial, atribucion, etc.) antes de desplegar en produccion.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni evaluaciones publicadas en este repositorio.
- El repo ocupa 170,3 GB; el almacenamiento debe planificarse segun la variante descargada.
- El autor remite a `EVALUATION.md` para datos de evaluacion, pero no se han proporcionado resultados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-Abliterated-GGUF
- Modelo base (upstream): https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Instrucciones de uso: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-Abliterated-GGUF/blob/main/USAGE.md
- Evaluacion: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-Abliterated-GGUF/blob/main/EVALUATION.md
- Checksums: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-Abliterated-GGUF/blob/main/SHA256SUMS
- Manifiesto: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-Abliterated-GGUF/blob/main/MANIFEST.json
- Licencia: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-Abliterated-GGUF/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/onemunanoyo
