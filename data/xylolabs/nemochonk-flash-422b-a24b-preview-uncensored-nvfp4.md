# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4 es una cuantizacion NVFP4 del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por Xylolabs. Se trata de un modelo multimodal de tipo image-text-to-text, derivado de la familia Mistral (etiquetado como mistral y mistral-5 en los metadatos), con una variante "uncensored" y "abliterated" que elimina las capas de rechazo del modelo original. El nombre indica una arquitectura Mixture of Experts (MoE) con 422B parametros totales y 24B parametros activos por token.

La relevancia de esta ficha radica en que combina tres factores poco frecuentes: un modelo MoE de gran escala (422B totales), una cuantizacion agresiva a NVFP4 (formato de 4 bits nativo de NVIDIA Blackwell) empaquetada con compressed-tensors, y una modificacion abliterated que elimina los mecanismos de rechazo. El repositorio ocupa 269.9 GB, lo que confirma el caracter masivo del checkpoint incluso tras la cuantizacion.

El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es mistral-5-ecosystem-open-weight-license, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun nomenclatura del modelo (422B-A24B); detalles internos no disponibles |
| Parametros totales | 422B (segun nombre del modelo) |
| Parametros activos | 24B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato NVIDIA), empaquetado con compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | NVFP4 / compressed-tensors (safetensors presumiblemente, no confirmado explicitamente) |

## Arquitectura y entrenamiento

La arquitectura es un Mixture of Experts (MoE) de gran escala, con 422B parametros totales y 24B activos por token, segun la nomenclatura del checkpoint. El modelo base es mistralai/NemoChonk-Flash-422B-A24B-Preview, un modelo multimodal image-text-to-text de la familia Mistral. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal de esta variante es doble. Por un lado, la cuantizacion NVFP4, un formato de punto flotante de 4 bits disenado para GPUs NVIDIA Blackwell (serie B200/GB200), que permite reducir el peso del modelo de forma sustancial manteniendo precision aceptable. Por otro lado, la modificacion "abliterated" y "uncensored", que elimina las capas de rechazo del modelo original mediante tecnicas de abliteration (proyeccion ortogonal de los vectores de direccion de rechazo). El empaquetado se realiza con compressed-tensors, la libreria de compresion de pesos del ecosistema vLLM.

## Capacidades

- Generacion de texto multimodal: el pipeline image-text-to-text indica soporte de entrada de imagenes junto con texto.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo Mistral de esta escala, aunque no confirmadas en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Modo "uncensored": el modelo ha sido modificado para eliminar rechazos, lo que amplia el rango de respuestas generadas pero elimina las salvaguardas del modelo original.
- Capacidad de vision: si, por el pipeline image-text-to-text.

## Casos de uso

- Investigacion sobre abliteration y seguridad: el modelo permite estudiar el efecto de eliminar los mecanismos de rechazo en un MoE de 422B, comparando su comportamiento con el modelo base no modificado.
- Evaluacion de cuantizacion NVFP4: sirve para medir la degradacion de calidad al cuantizar un MoE de gran escala a 4 bits en hardware Blackwell, comparando con el checkpoint original en BF16/FP8.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de documentos escaneados, capturas o diagramas en flujos de investigacion donde no se requieren salvaguardas estrictas.
- Experimentacion con inferencia de gran escala: con 24B parametros activos, el modelo es adecuado para probar tecnicas de serving (vLLM, TensorRT-LLM) en GPUs Blackwell con cuantizacion NVFP4.
- Generacion de contenido sin restricciones en entornos controlados: aplicaciones de investigacion creativa o generacion de datos sinteticos donde los rechazos del modelo base resultan limitantes.
- Benchmarking de infraestructura: el checkpoint de 269.9 GB permite evaluar throughput y latencia de despliegues MoE cuantizados en clusters con GPUs de ultima generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 269.9 GB en NVFP4; se requiere al menos esa cantidad de VRAM mas overhead de activaciones y KV cache, por lo que se necesitan multiples GPUs.
- GPU recomendadas: GPUs NVIDIA Blackwell (B200, GB200) por el formato NVFP4; el soporte en generaciones anteriores (H100, A100) no esta garantizado para NVFP4 nativo.
- Cabe en consumer GPU: no, un modelo de 269.9 GB no cabe en ninguna GPU de consumo individual (RTX 4090 tiene 24 GB).
- Opciones de despliegue: vLLM (soporte de compressed-tensors y NVFP4), TensorRT-LLM (soporte NVFP4 en Blackwell); llama.cpp y Ollama no soportan NVFP4 de forma nativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4 | 422B totales / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | Gated en Hugging Face |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B totales / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Otros MoE de gran escala (p. ej. DeepSeek-V3, Mixtral) | no disponible | no disponible | variable | variable |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: al ser una variante abliterated, el modelo puede generar contenido que el modelo base rechazaria; los sesgos del modelo original probablemente persisten o se amplifican.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los modelos MoE de gran escala y las cuantizaciones agresivas a 4 bits pueden incrementar el riesgo.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license condiciona el uso comercial; es necesario revisar sus terminos antes de desplegar en produccion.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face.
- Cuantizacion NVFP4: requiere hardware Blackwell para aprovechar el formato; en otras GPUs puede no ser desplegable o requerir conversion.
- Modificacion uncensored: no es adecuada para aplicaciones de produccion que requieran salvaguardas de contenido; el uso en entornos publicos conlleva riesgos legales y reputacionales.
- Repositorio de 269.9 GB: requiere almacenamiento y ancho de banda considerables para la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
