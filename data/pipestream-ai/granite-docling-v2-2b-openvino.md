# pipestream-ai/granite-docling-v2-2b-openvino

## Resumen

Granite Docling V2 2B es un modelo de conversión de documentos desarrollado por IBM Research (familia Granite) que transforma imágenes de páginas en representaciones estructuradas tipo DocTags, incluyendo texto, tablas, fórmulas y orden de lectura. Esta ficha describe la exportación a OpenVINO IR en fp16 publicada por el usuario pipestream-ai, que empaqueta los pesos del modelo original `ibm-granite/granite-docling-v2-2b` en el formato que consumen los pipelines VLM de OpenVINO GenAI.

El modelo es un transformer multimodal de 2.000 millones de parámetros con una torre de visión que convierte cada tesela de imagen en 256 tokens visuales (ruta única, sin enrutador de densidad para esta variante) y un decodificador con estado que incorpora características DeepStack al estilo de Qwen3-VL. El contexto, los idiomas y los datos exactos de entrenamiento no se detallan en la información disponible; la licencia Apache 2.0 del modelo original se mantiene.

La relevancia de esta exportación es práctica: permite ejecutar la conversión de documentos en hardware Intel (CPU o GPU Arc) mediante OpenVINO Model Server. No obstante, el autor advierte que no carga en builds estándar de OpenVINO GenAI ni de OpenVINO Model Server, sino en versiones parcheadas publicadas en ramas de GitHub concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de vision + decodificador con estado, caracteristicas DeepStack) |
| Parametros totales | 2B (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (exportacion OpenVINO IR); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (.xml/.bin), fp16 |

## Arquitectura y entrenamiento

La arquitectura combina una torre de visión que procesa teselas de imagen y genera tokens visuales (256 por tesela) junto con tres características DeepStack, un modelo de embeddings de texto y un decodificador con estado que consume las características DeepStack como entradas adicionales, siguiendo el patrón de Qwen3-VL. La máscara de atención es aditiva en coma flotante, lo que permite al plugin de GPU de OpenVINO mantener la atención fusionada.

La exportación comprime los pesos a fp16 con OpenVINO 2026.5.0 y torch 2.15.0 en CPU. Se aplica un escalado del flujo residual de 1/128 (`--stream-scale 0.0078125`) porque en fp16 una activación de la capa 4 (MLP) alcanza aproximadamente 91.500, por encima del máximo de fp16 (65.504), y el decodificador produce tokens basura. El escalado multiplica embeddings, sumas DeepStack, entradas de cada `o_proj` y salidas de cada `up_proj` por 1/128, y el epsilon de RMSNorm por 1/128 al cuadrado; como todo lector del flujo es un RMSNorm, la función no cambia y no se modifican pesos. Los detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Conversión de imágenes de documentos a representaciones estructuradas (DocTags): texto, tablas, fórmulas y orden de lectura.
- Extracción de tablas con preservación de celdas (verificado: 669/669 celdas idénticas frente a la referencia CUDA en el conjunto de 21 páginas).
- Reconocimiento de fórmulas matemáticas (verificado: 117/117 fórmulas idénticas en el conjunto de 21 páginas).
- Procesamiento multimodal imagen-texto a texto (`image-text-to-text`).
- Modo conversacional segun el pipeline declarado.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponibles en la información.
- Capacidades especiales: decodificación greedy con logprobs para clientes de conversión de documentos.

## Casos de uso

- Digitalización de documentos legales: el modelo convierte páginas de sentencias y opiniones judiciales en texto estructurado con etiquetas de encabezado y párrafo, adecuado para pipelines de indexación y búsqueda sobre corpus jurídicos.
- Extracción de tablas financieras: gracias a la preservación exacta de celdas (223/223 y 669/669 verificadas), se puede usar para convertir estados de resultados y balances en tablas estructuradas para análisis posterior.
- Conversión de artículos científicos: la identificación fiable de fórmulas (117/117 idénticas) permite extraer expresiones matemáticas de papers para su reutilización en LaTeX o motores de cálculo.
- Procesamiento por lotes en servidores Intel: con OpenVINO Model Server y GPU Arc Pro B70 se alcanzan 0,275 páginas/s con 8 peticiones en vuelo, suficiente para digitalización masiva en infraestructura Intel existente.
- Enriquecimiento de repositorios documentales: la salida DocTags con orden de lectura facilita la conversión a Markdown o HTML para bases de conocimiento internas.
- Despliegue en CPU sin GPU: al ser una exportación OpenVINO, puede ejecutarse en CPU (aunque las mediciones publicadas son en GPU), lo que permite procesar documentos en entornos sin acelerador dedicado.
- Servicio conversacional sobre documentos: el pipeline `image-text-to-text` y el modo conversacional permiten construir asistentes que respondan preguntas sobre páginas escaneadas.

## Benchmarks y rendimiento

Mediciones del autor en Intel Arc Pro B70 (una GPU, `GPU.0`), OpenVINO Model Server con builds parcheadas, `/v3/chat/completions`, fp16 en las tres partes (visión, embeddings de texto y decodificador). Referencia: el mismo modelo en CUDA con vLLM (sin MTP). Conjunto de 21 páginas = 7 páginas repetidas tres veces.

| Paginas | En vuelo | Tiempo total | Paginas/s | Celdas de tabla identicas | Formulas identicas | Paginas con texto identico |
|---|---|---|---|---|---|---|
| 7 | 1 | 80,1 s | 0,087 | 223/223 | 39/39 | 4/7 |
| 7 | 2 | 51,0 s | 0,137 | 223/223 | 39/39 | 4/7 |
| 7 | 4 | 32,0 s | 0,219 | 223/223 | 39/39 | 4/7 |
| 21 | 4 | 95,2 s | 0,221 | 669/669 | 117/117 | 12/21 |
| 21 | 8 | 76,4 s | 0,275 | 669/669 | 117/117 | 12/21 |

Diferencias de texto plano frente a CUDA en las mismas tres páginas: en una página de opinión judicial, un elemento se etiqueta como encabezado donde CUDA produce texto plano (mismas palabras); en una página de fórmulas, la letra en línea "l" aparece como "/lscript" en algunos puntos (similitud de texto 0,9975); todas las fórmulas son idénticas.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 5,0 GB en fp16; se requiere margen adicional para caché KV (2048 bloques configurados en las pruebas) y teselas de visión.
- GPU verificada: Intel Arc Pro B70 (una GPU, `GPU.0`), con las tres partes en `execution_devices=GPU.0` e `inference_precision=f16`.
- GPU recomendadas: GPUs Intel Arc; no hay datos de otras marcas para esta exportación OpenVINO.
- Compatibilidad con GPU de consumo: no verificada en la información disponible.
- Opciones de despliegue: OpenVINO Model Server con builds parcheadas (rama `granite-docling-v2-serving` de krickert/model_server más el fix de concurrencia openvinotoolkit/model_server#4872) y OpenVINO GenAI parcheado (rama `granite-docling-v2` de krickert/openvino.genai). Los builds estándar no están verificados.
- Configuración del servidor en las mediciones: 2048 bloques de caché KV, 8 secuencias, 512 tokens por lote, lote de teselas de visión 8 (`GRANITE_DOCLING_TILE_BATCH`).
- Throughput medido: 0,087 páginas/s con 1 petición en vuelo hasta 0,275 páginas/s con 8; latencia total de 80,1 s para 7 páginas en serie y 76,4 s para 21 páginas con 8 en vuelo.
- Nota: la exportación requiere `--stream-scale 0.0078125`; sin él, en GPU fp16 el decodificador genera tokens basura. La comprobación en CPU (f32) no muestra el desbordamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| granite-docling-v2-2b-openvino (esta ficha) | 2B | no disponible | OpenVINO IR fp16 | Apache 2.0 | Requiere builds parcheadas; verificado en Intel Arc Pro B70 |
| ibm-granite/granite-docling-v2-2b | 2B | no disponible | safetensors (original) | Apache 2.0 | Modelo base; referencia funcional de esta exportación |
| Misma referencia en CUDA con vLLM | 2B | no disponible | no disponible | Apache 2.0 | Usada como referencia de calidad en las mediciones; sin MTP |

No se dispone de datos de otros modelos de conversión de documentos en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- No carga en builds estándar de OpenVINO GenAI ni de OpenVINO Model Server; requiere las ramas parcheadas indicadas, con commits concretos (`8018f04a` en GenAI y `6fbc1552a` en Model Server, más el PR #4872). Ninguna de las parcheadas está fusionada en upstream.
- El elemento 7 del parche de GenAI (comprobación de colocación: todas las partes deben compilar en la GPU solicitada) no está en la rama de GenAI, solo en las mediciones originales.
- Sin el escalado del flujo residual (`--stream-scale 0.0078125`), la inferencia en GPU fp16 produce tokens basura por desbordamiento del rango fp16.
- Diferencias de texto plano frente a CUDA: etiquetado erróneo de un encabezado en una página judicial y artefacto "/lscript" en lugar de "l" en una página de fórmulas (similitud 0,9975).
- Solo 4 de 7 páginas (12 de 21) tienen texto idéntico al de la referencia CUDA; las tablas y fórmulas sí coinciden al 100 %.
- Sesgos conocidos: no disponibles en la información.
- Riesgo de alucinación: no cuantificado en la información; aplicable el riesgo general de los modelos generativos de documentos.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el despliegue depende de código parcheado no fusionado, lo que implica mantenimiento propio.
- El modelo es la ruta única de 256 tokens de imagen por tesela; no hay enrutador de densidad para la variante de 2B.
- Las mediciones proceden de un único hardware (Intel Arc Pro B70) y de un conjunto de 21 páginas; la extrapolación a otros entornos no está verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pipestream-ai/granite-docling-v2-2b-openvino
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- OpenVINO GenAI parcheado (rama `granite-docling-v2`): https://github.com/krickert/openvino.genai/tree/granite-docling-v2
- OpenVINO Model Server parcheado (rama `granite-docling-v2-serving`): https://github.com/krickert/model_server/tree/granite-docling-v2-serving
- Fix de concurrencia en Model Server: https://github.com/openvinotoolkit/model_server/pull/4872
