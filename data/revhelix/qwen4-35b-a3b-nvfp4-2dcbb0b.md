# revhelix/Qwen4-35B-A3B-NVFP4-2dcbb0b

## Resumen

Qwen4-35B-A3B-NVFP4 es una compilación cuantizada en NVFP4 del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen. La versión aquí descrita es un espejo (mirror) preservado por el usuario revhelix de la revisión 2dcbb0b del repositorio local-inference-lab/Qwen4-35B-A3B-NVFP4, que a su vez es una cuantización del modelo base. El modelo emplea una arquitectura de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, según indica el nombre.

Este mirror existe porque el repositorio upstream reescribió su historia el 7 de diciembre de 2026, dejando la revisión 2dcbb0b inaccesible. El autor la preservó tal cual la sirvió en una DGX Spark con vLLM. Los pesos, código, tokenizador y configuración son idénticos byte a byte al original; solo se añade esta model card y un archivo SHA256SUMS con las sumas de verificación. La licencia es Apache 2.0, heredada del modelo Qwen original.

La relevancia de esta ficha es doble: documenta una cuantización NVFP4 de un modelo MoE grande orientada a inferencia eficiente, y sirve como referencia para quienes necesiten recuperar una revisión concreta que ya no está disponible en el repositorio original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), según nomenclatura qwen4_moe; detalles internos no disponibles |
| Parámetros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parámetros activos | 3B (según nombre del modelo; sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (4 bits, formato de punto flotante de NVIDIA); etiqueta 8-bit en metadatos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 45,7 GB |
| Librería | Model Optimizer (NVIDIA ModelOpt) |
| Pipeline | image-text-to-text (multimodal) |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un transformer con mezcla de expertos (MoE), etiquetado como qwen4_moe, con 35B parámetros totales y 3B activos. El modelo base es Qwen/Qwen4-35B-A3B del equipo Qwen, aunque no se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica principal de esta versión es la cuantización NVFP4 realizada con NVIDIA ModelOpt. NVFP4 es un formato de punto flotante de 4 bits con bloque de escalado compartido, diseñado para aprovechar las unidades de tensor de las GPU Blackwell. El pipeline image-text-to-text sugiere capacidades multimodales (visión y texto), aunque no se detalla la arquitectura del codificador visual ni la estrategia de fusión de modalidades. No se dispone de información sobre innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento: el modelo está diseñado para tareas de lenguaje natural, aunque no se especifican dominios concretos.
- Procesamiento multimodal image-text-to-text: acepta imágenes y texto como entrada, según el pipeline declarado.
- Mezcla de expertos con 3B parámetros activos: permite inferencia más rápida que un modelo denso de 35B, activando solo una fracción de los parámetros por token.
- Cuantización NVFP4: optimizado para hardware NVIDIA Blackwell con soporte de FP4.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en producción con hardware Blackwell: el formato NVFP4 aprovecha las unidades FP4 de las GPU Blackwell para reducir el coste computacional y la huella de memoria en comparación con FP8 o BF16, lo que lo hace adecuado para servir cargas image-text-to-text en entornos con GPU de última generación.
- Despliegue en DGX Spark con vLLM: el autor del mirror sirvió esta revisión en una DGX Spark con vLLM, lo que confirma su viabilidad en estaciones de trabajo compactas con GPU Blackwell y permite replicar ese entorno para pruebas o desarrollo.
- Recuperación de artefactos reproducibles: al preservar una revisión que el upstream eliminó, este mirror sirve para reproducir experimentos o despliegues que dependían de la revisión 2dcbb0b, con verificación mediante SHA256SUMS.
- Evaluación de cuantizaciones NVFP4 frente a FP8/BF16: investigadores que comparen la degradación de calidad de NVFP4 en modelos MoE pueden usar este checkpoint como referencia junto al modelo original.
- Prototipado de asistentes visuales: el pipeline image-text-to-text permite construir prototipos de descripción de imágenes, respuesta a preguntas visuales o extracción de información de documentos, aunque la calidad concreta no está documentada.
- Investigación sobre eficiencia de MoE: con 35B totales y 3B activos, el modelo es útil para estudiar el equilibrio entre capacidad y coste de inferencia en arquitecturas de mezcla de expertos cuantizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. El repositorio pesa 45,7 GB; a título orientativo, los pesos en NVFP4 de un modelo de 35B parámetros ocuparían del orden de 17,5 GB solo en pesos, más overhead de activaciones, caché KV y buffers de runtime. No se debe tomar como cifra verificada.
- GPU recomendadas: NVIDIA Blackwell (por ejemplo, B200 o GB200) para aprovechar nativamente NVFP4; el autor lo sirvió en una DGX Spark, que integra GPU Blackwell.
- Compatibilidad con GPU consumer: no confirmada. Las GPU consumer con soporte FP4 (serie RTX 50) podrían ejecutarlo, pero no hay datos de rendimiento ni de compatibilidad del runtime.
- Opciones de despliegue: vLLM (confirmado por el autor del mirror); otros runtimes como TensorRT-LLM o SGLang no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este mirror) | 35B | 3B | No disponible | NVFP4 | Apache 2.0 | Hugging Face (mirror) |
| local-inference-lab/Qwen4-35B-A3B-NVFP4 (upstream) | 35B | 3B | No disponible | NVFP4 | Apache 2.0 | Revisión 2dcbb0b eliminada; main con otro checkpoint |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B | 3B | No disponible | BF16/FP8 (no especificado) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con modelos de otras familias.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al heredar el comportamiento del modelo Qwen base, es previsible que arrastre sus sesgos, pero no hay evidencia concreta en esta ficha.
- Riesgo de alucinación: no cuantificado; no hay evaluaciones publicadas para esta revisión.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles, lo que impide garantizar su idoneidad para conversaciones largas o entornos multilingües.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir correctamente a Qwen y a local-inference-lab.
- Naturaleza del mirror: es una copia byte a byte de una revisión eliminada del upstream; no recibe mantenimiento ni actualizaciones del autor original y no debe confundirse con la versión main actual del repositorio local-inference-lab.
- Cuantización NVFP4: puede degradar la calidad frente al modelo en BF16; no hay evaluaciones que cuantifiquen esa pérdida.
- Compatibilidad de hardware: NVFP4 requiere soporte de FP4 en GPU y runtime; sin Blackwell o sin un runtime compatible, el modelo puede no ejecutarse o hacerlo de forma subóptima.
- Recuento de parámetros sin verificar: el tamaño de 35B/3B proviene del nombre del modelo y no ha sido validado en la información disponible.

## Enlaces

- Mirror en Hugging Face: https://huggingface.co/revhelix/Qwen4-35B-A3B-NVFP4-2dcbb0b
- Repositorio upstream de la cuantización: https://huggingface.co/local-inference-lab/Qwen4-35B-A3B-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
