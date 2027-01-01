# sakamakismile/Agnes-3.1-Pro-NVFP4

## Resumen

Agnes-3.1-Pro-NVFP4 es una conversión comunitaria del modelo Agnes-3.1-Pro (desarrollado por Agnes-AI) en la que el usuario sakamakismile ha cuantizado los expertos enrutados a NVFP4 (formato de cuantización de 4 bits en coma flotante introducido por NVIDIA), manteniendo en BF16 la tabla de n-gramas y el codificador de visión. Se distribuye bajo el repositorio `sakamakismile/Agnes-3.1-Pro-NVFP4` en Hugging Face y deriva del checkpoint original `Agnes-AI/Agnes-3.1-Pro`.

La model card indica explícitamente que la subida estaba en curso en el momento de la consulta, por lo que no se proporcionan aún la ficha completa ni el índice de 139 shards. Los tags confirman que se trata de un modelo Mixture-of-Experts (MoE) con código personalizado y licencia `other`. No se publican datos de contexto, tamaño de parámetros activos ni benchmarks.

Su relevancia actual radica en que las cuantizaciones NVFP4 permiten reducir el peso de los expertos a 4 bits manteniendo el formato de punto flotante en lugar de escalado entero, lo que facilita desplegar modelos MoE grandes en GPUs Blackwell con kernels nativos NVFP4. Al ser una conversión recién creada (0 descargas, 0 likes), debe considerarse un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE); transformer MoE con expertos enrutados cuantizados a NVFP4, tabla de n-gramas en BF16 y codificador de visión |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; BF16 en tabla de n-gramas y codificador de visión |
| Idiomas soportados | no disponible |
| Licencia | other (enlace a LICENSE en el repositorio) |
| Formato de pesos | safetensors (índice de 139 shards anunciado, todavía en subida); requiere `custom_code` |

## Arquitectura y entrenamiento

Agnes-3.1-Pro original es un modelo MoE citado por los tags como `mixture-of-experts`; la conversión conserva la arquitectura y sustituye los pesos de los expertos enrutados por tensores NVFP4. La model card menciona explícitamente que se preserva una "tabla de n-gramas" en BF16, lo que sugiere la presencia de un mecanismo auxiliar basado en n-gramas dentro del modelo, y un codificador de visión, lo que indica que el modelo base es multimodal (texto y visión). El checkpoint requiere `custom_code`, es decir, cargarlo exige `trust_remote_code` o el código de modelado del autor.

No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones de decodificación especulativa ni mecanismos de atención lineal. La cuantización NVFP4 es la única modificación documentada respecto al modelo base, realizada por un tercero y no por Agnes-AI.

## Capacidades

- Generación de texto y razonamiento multimodal: al conservar el codificador de visión, el modelo puede procesar entradas de imagen junto con texto (capacidad heredada del modelo base, no verificada en esta conversión).
- Soporte de tool calling: no disponible
- Soporte de agentes y razonamiento multi-paso: no disponible
- Capacidades multilingües: no disponible (idiomas no declarados)
- Capacidad especial: expertos cuantizados a NVFP4 para inferencia de bajo peso en GPUs con soporte nativo NVFP4; tabla de n-gramas en BF16 que puede actuar como mecanismo auxiliar de predicción.
- Trabajo con n-gramas: el modelo conserva una tabla de n-gramas en BF16 que, por el nombre, participa en la predicción de tokens.

## Casos de uso

- Inferencia de un MoE grande en GPUs Blackwell: la cuantización NVFP4 se diseñó para aprovechar los kernels tensor core FP4 de las GPUs de NVIDIA (arquitectura Blackwell), lo que permite cargar un modelo MoE que en BF16 no cabría en el mismo número de GPUs.
- Despliegue a gran escala con vLLM: si vLLM soporta el formato NVFP4 para la arquitectura concreta, se puede servir con batching continuo para tareas de generación de texto a alto throughput.
- Evaluación de tareas multimodal: al conservar el codificador de visión, puede emplearse en prototipos de descripción de imágenes, respuesta a preguntas visuales o extracción de información de capturas y documentos digitalizados.
- Investigación en cuantización: útil para medir la degradación de calidad que introduce NVFP4 en un MoE, comparando las salidas de esta conversión con el modelo base en BF16.
- Experimentos de modelos con decodificación basada en n-gramas: el mantenimiento de la tabla de n-gramas en BF16 permite estudiar su efecto en la generación cuando el resto del modelo está cuantizado.
- Prototipado interno: comunitario y con 0 descargas, es adecuado para pruebas de integración en entornos de desarrollo propios, no para despliegues de producción sin una validación exhaustiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint se anuncia con 139 shards y aún no está completo; sin el tamaño total de parámetros no puede calcularse una cifra fiable. Con expertos en NVFP4 y codificador de visión en BF16, el peso sería mayoritariamente inferior a los 4 bits por parámetro de los expertos, pero el cálculo exacto requiere el índice de shards.
- GPU recomendadas: GPUs NVIDIA Blackwell (soporte nativo de NVFP4). No se garantiza ejecución eficiente en arquitecturas anteriores; Ampere o Ada no tienen soporte de FP4 en hardware, y el formato precisaría emulación o conversión.
- ¿Cabe en GPU consumer? No disponible; con 139 shards, en un checkpoint MoE tan fragmentado no es probable que quepa en una única RTX 4090 (24 GB) sin cuantizaciones adicionales.
- Opciones de despliegue: vLLM (si soporta NVFP4 y la arquitectura de Agnes 3.1 Pro), llama.cpp y Ollama solo si el formato NVFP4 se convierte o se añade soporte; TGI si incorpora el formato. El `custom_code` exige cargar el código de modelado del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Agnes-3.1-Pro-NVFP4 (este) | no disponible | no disponible | other | Cuantización comunitaria, subida en curso |
| Agnes-3.1-Pro (base) | no disponible | no disponible | other | Modelo original de Agnes-AI, BF16 |
| No disponible | — | — | — | — |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- **Subida incompleta:** la model card advierte «Upload in progress» y menciona un índice de 139 shards que aún no está listo; los pesos pueden estar incompletos o ser inconsistentes.
- **Conversión no oficial:** es una cuantización comunitaria de sakamakismile (0 descargas, 0 likes); no goza del respaldo del desarrollador original Agnes-AI y no hay validación pública de calidad.
- **Pérdida de precisión:** la cuantización a 4 bits de los expertos puede degradar la calidad respecto al modelo base en BF16, especialmente en tareas sensibles como matemáticas, código o razonamiento profundo; no hay benchmarks que lo cuantifiquen.
- **Dependencia de `custom_code`:** requiere ejecutar código de confianza desde el repositorio (`trust_remote_code`), lo que implica un riesgo de seguridad en producción.
- **Soporte de hardware restringido:** NVFP4 se apoya en kernels de GPU Blackwell; en otras GPUs el rendimiento puede ser deficiente o nulo.
- **Licencia `other`:** las condiciones de uso comercial no están claras en la información disponible y hay que consultar el archivo LICENSE enlazado antes de cualquier uso productivo.
- **Riesgo de alucinación, sesgos e idiomas:** no disponible; al no publicarse información sobre entrenamiento ni idiomas, no puede evaluarse el comportamiento fuera de los casos de prueba.
- **Sin ficha técnica completa:** faltan parámetros, contexto e idiomas, por lo que no es posible verificar afirmaciones de capacidad.

## Enlaces

- Repositorio Hugging Face (conversión cuantizada): https://huggingface.co/sakamakismile/Agnes-3.1-Pro-NVFP4
- Modelo base Agnes 3.1 Pro: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
