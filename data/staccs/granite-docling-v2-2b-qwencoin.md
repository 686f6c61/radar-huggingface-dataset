# staccs/granite-docling-v2-2b-Qwencoin

## Resumen

`staccs/granite-docling-v2-2b-Qwencoin` es un repositorio derivado del modelo `ibm-granite/granite-docling-v2-2b` de IBM, publicado por el usuario staccs bajo licencia Apache 2.0. El modelo base es un transformer multimodal de tipo image-text-to-text especializado en el análisis y la conversión de documentos: OCR, reconocimiento de layout, tablas y fórmulas, y generación de formatos estructurados como DocTags. Con 2.683.522.544 parámetros (aproximadamente 2,7 mil millones), está pensado para ejecutarse en hardware modesto.

La particularidad de este repositorio es que no introduce cambios en los pesos del modelo base. La model card lo describe explícitamente como un "open bake" en estado abierto: un experimento de modificación de la model card y de la estructura del repositorio para alojar supuestos "circuitos" (tensores adicionales orientados a tareas de verificación criptográfica y de kernel), sin que dichos circuitos estén validados ni integrados en el forward pass del modelo. El propio autor indica que el checkpoint se distribuye en precisión completa (bfloat16) y que no se ha generado ningún token a partir de los checkpoints modificados.

Por tanto, a efectos prácticos de uso, el repositorio equivale al modelo base de IBM para parsing de documentos, con la salvedad de que su model card contiene afirmaciones no verificadas y artefactos adicionales sin manifiesto que los respalde. Es relevante ahora porque el ecosistema Docling de IBM está ganando adopción para pipelines de extracción documental, y conviene distinguir claramente entre el modelo oficial y esta variante derivada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia `GraniteDoclingForConditionalGeneration`, `model_type: granite_docling`) |
| Parametros totales | 2.683.522.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno incluido en este repositorio (solo bfloat16); el autor menciona que no hay GGUF cuantizado |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16), 5,00 GiB en un único archivo; tamaño total del repo 8,4 GB |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Granite de IBM y está construido como un transformer multimodal que combina un codificador visual con un decodificador de lenguaje, siguiendo el paradigma image-text-to-text. La clase de implementación es `GraniteDoclingForConditionalGeneration` y el pipeline declarado es `image-text-to-text`. El repositorio derivado no documenta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esa información no está disponible en la documentación proporcionada.

La model card del repositorio derivado describe un intento de "bake" de circuitos (componentes etiquetados como sha256, qwork y leanify) que, según el propio autor, no han superado la puerta de validación: la fila `forward-reads-circuit` figura como `fail` y varias filas de conformidad están `pending`. El autor reconoce que no se ha ejecutado una carga completa con `from_pretrained` ni se ha generado ningún token desde los checkpoints modificados. No se documenta ninguna innovación técnica de arquitectura (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Conversión de documentos a formatos estructurados: OCR, análisis de layout, reconocimiento de tablas y de fórmulas matemáticas, orientado a la generación de DocTags.
- Procesamiento multimodal imagen-texto: acepta imágenes de páginas y produce texto estructurado.
- Soporte multilingüe en 12 idiomas: inglés, chino, japonés, coreano, árabe, alemán, español, francés, italiano, neerlandés, polaco y portugués.
- Integración declarada con vLLM y MLX para el despliegue del modelo base.
- Tool calling / function calling: no disponible en la documentación del modelo base; la model card del derivado menciona un "tool slot" nativo (`openai_tools_jinja`) como objetivo pendiente, no como capacidad verificada.
- Modo de razonamiento o "thinking mode": no disponible.
- Capacidades de audio: no disponibles.
- Capacidades de agente y razonamiento multi-paso: no documentadas.

## Casos de uso

- Digitalización de archivos administrativos: el modelo puede procesar imágenes de páginas escaneadas y extraer texto con estructura (títulos, párrafos, listas), adecuado por su especialización en layout analysis y su tamaño contenido de 2,7 mil millones de parámetros.
- Extracción de tablas de informes financieros: gracias al reconocimiento de tablas del modelo base, se puede integrar en pipelines que conviertan tablas de PDF a formatos estructurados para su posterior carga en bases de datos.
- Conversión de documentación técnica con fórmulas: el reconocimiento de fórmulas permite procesar artículos científicos o manuales técnicos y preservar las expresiones matemáticas en la salida estructurada.
- Pipeline de ingesta documental multilingüe: con soporte para 12 idiomas, puede emplearse en organizaciones que reciben documentos en español, francés, alemán o portugués y necesitan un único modelo de parsing.
- Preprocesado para RAG sobre PDFs: la conversión a DocTags facilita el troceado y la indexación semántica de documentos escaneados antes de alimentar un sistema de recuperación aumentada.
- Despliegue en hardware de gama media: al requerir unos 5,37 GiB en bfloat16, cabe en GPU de 24 GB y en dispositivos con 36 GB o 128 GB (Strix Halo), lo que permite ejecutarlo en estaciones de trabajo sin clúster dedicado.
- Evaluación comparativa de variantes: útil para investigadores que quieran contrastar el comportamiento del modelo base frente a derivados, siempre que se validen los artefactos adicionales antes de usarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,37 GiB totales en bfloat16 (5,00 GiB de pesos más overhead), según la tabla de la model card.
- GPU compatibles según la model card: cabe en GPU de 24 GB, de 36 GB y en el dispositivo de 128 GB Strix Halo.
- GPU consumer: sí, cabe en tarjetas con 24 GB o más (por ejemplo, RTX 3090, RTX 4090, RTX A5000). En GPU de 16 GB no se garantiza sin cuantización, y este repositorio no incluye pesos cuantizados.
- Opciones de despliegue: transformers y vLLM con safetensors. El autor menciona soporte futuro para TensorFold (ROCm, MLX, MPS) mediante pull requests abiertos, sin que se haya generado ningún token desde esos checkpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| staccs/granite-docling-v2-2b-Qwencoin | 2,68 B | no disponible | Apache 2.0 | Hugging Face, safetensors bfloat16 |
| ibm-granite/granite-docling-v2-2b (base) | 2,68 B | no disponible | Apache 2.0 | Hugging Face, modelo oficial de IBM |
| Alternativas de parsing documental de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio derivado no modifica los pesos del modelo base; los artefactos adicionales ("circuitos") no están validados y la propia model card indica que el forward pass no los ejecuta.
- La model card contiene afirmaciones retiradas por el propio autor (referencias a SHA-256, QWork/1 y Leanify/1 en los pesos) y una lista de trabajo abierta; no debe tratarse como documentación fiable de capacidades.
- Existe un archivo `model-qwencoin-circuits.safetensors` sin manifiesto que lo respalde, lo que introduce riesgo de confusión al cargar el modelo.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluación publicada específica para este derivado.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de contexto e idioma: la longitud de contexto no está especificada; el soporte multilingüe se limita a los 12 idiomas declarados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base de IBM y de los artefactos adicionales antes de producción.
- Para uso en producción se recomienda utilizar el modelo oficial `ibm-granite/granite-docling-v2-2b` en lugar de este derivado, dado que este último no aporta mejoras verificadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/granite-docling-v2-2b-Qwencoin
- Modelo base oficial: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Pull requests de TensorFold mencionados en la model card: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
