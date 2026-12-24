# qualcomm/MiniLM-v2

## Resumen

MiniLM-v2 es la exportación optimizada para dispositivos Qualcomm del modelo sentence-transformers/all-MiniLM-L6-v2, un transformer encoder compacto de 22,7 millones de parámetros que proyecta frases en un espacio vectorial denso de 384 dimensiones. Lo publica Qualcomm dentro de su catálogo Qualcomm AI Hub Models, con artefactos precompilados para ejecutarse en las NPU de chipsets Snapdragon y Dragonwing (móviles, PC y plataformas IoT/industrial).

El modelo está pensado para tareas de similitud semántica, búsqueda semántica y clustering, ejecutándose en tiempo real en hardware de borde: la model card reporta latencias de inferencia entre 0,389 ms y 4,634 ms según chipset y precisión (float o w8a16). Su relevancia radica en que permite llevar recuperación semántica a dispositivos sin conexión a la nube, con pesos de 86,7 MB en float.

Conviene señalar una discrepancia en los metadatos: la etiqueta de pipeline declarada es `text-generation`, pero la descripción del modelo corresponde a un modelo de embeddings (384 dimensiones) para similitud de frases, no a un modelo generativo. Esta ficha recoge ambos datos tal como aparecen en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo de embeddings de frases, base all-MiniLM-L6-v2) |
| Parámetros totales | 22,7 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (resolución de entrada declarada) |
| Tipos de cuantización | float y w8a16 (exportaciones ONNX, QNN_DLC y TFLITE) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (librería declarada), ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

El checkpoint base es sentence-transformers/all-MiniLM-L6-v2, según indica la model card. Es un transformer encoder de 22,7 millones de parámetros que genera embeddings densos de 384 dimensiones y fue entrenado sobre más de 1.000 millones de pares de frases (dato aportado por la model card). No se detalla en la información disponible la composición exacta del dataset, la longitud de secuencia de entrenamiento ni si se aplicaron técnicas de RLHF o DPO; el tag `arxiv:1908.10084` apunta al paper de Sentence-BERT como referencia metodológica.

La aportación específica de este repositorio no es el entrenamiento, sino la exportación y compilación para el stack de Qualcomm: Qualcomm AI Hub Workbench compila, perfila y evalúa el modelo para NPU, con variantes en float y w8a16 (pesos de 8 bits, activaciones de 16 bits) para ONNX Runtime, QNN_DLC y TFLite. También se ofrece la librería Qualcomm AI Hub Models para reexportar con pesos personalizados, formas de entrada a medida y configuraciones de dispositivo.

## Capacidades

- Generación de embeddings de frases de 384 dimensiones.
- Similitud semántica entre frases y recuperación semántica.
- Clustering y deduplicación de textos a partir de vectores.
- Búsqueda semántica sobre corpus indexados por similitud coseno.
- Ejecución en NPU de dispositivos Qualcomm con latencias inferiores a 5 ms por inferencia en los chipsets listados.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling, agentes, visión, audio y modo de razonamiento: no disponibles.

## Casos de uso

- Búsqueda semántica en el dispositivo: el modelo indexa documentos locales en vectores de 384 dimensiones y responde a consultas por similitud coseno sin enviar texto a la nube, gracias a su ventana de 128 tokens y a latencias sub-milisegundo en NPU.
- Deduplicación de noticias o registros en aplicaciones móviles: agrupar por clustering textos cortos (títulos, descripciones) comparando embeddings, ejecutable en Snapdragon 8 Gen 1 en 1,9 ms por inferencia en float.
- Clasificación de intenciones en asistentes embebidos: generar el embedding de la consulta del usuario y compararlo contra prototipos de intenciones precalculados; la ventana de 128 tokens cubre consultas típicas de voz/texto corto.
- Filtrado de contenido en tiempo real en cámaras o dispositivos IoT: puntuar similitud entre descripciones y políticas de contenido en chipsets Dragonwing IQ-8275 (1,357 ms en float).
- Recomendación de contenido en aplicaciones de lectura o música: construir perfiles de usuario como centroides de embeddings de 384 dimensiones y recuperar los ítems más próximos en local.
- Moderación y normalización de formularios: detectar campos duplicados o inconsistentes en pipelines de entrada, ejecutando el modelo en TFLite o QNN_DLC dentro del propio dispositivo.
- Reranking ligero tras un primer filtro léxico: recalcular la similitud semántica de un conjunto reducido de candidatos; el modelo en w8a16 ofrece latencias de 0,435 ms en Snapdragon 8 Elite Gen 5 For Galaxy Mobile.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, MTEB, STS, etc.) en la información disponible. La model card sí incluye una tabla de rendimiento de inferencia en NPU para distintos chipsets:

| Chipset | Runtime | Precisión | Tiempo de inferencia | Memoria pico | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,389 ms | 0-60 MB | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 0,448 ms | 0-65 MB | NPU |
| Snapdragon X2 Elite | ONNX | float | 0,471 ms | 1-1 MB | NPU |
| Snapdragon X Elite | ONNX | float | 1,239 ms | 44-44 MB | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 1,938 ms | 0-107 MB | NPU |
| Dragonwing IQ-8275 | ONNX | float | 1,357 ms | 0-4 MB | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 0,435 ms | 0-61 MB | NPU |
| Snapdragon X2 Elite | ONNX | w8a16 | 0,438 ms | 1-1 MB | NPU |
| Dragonwing IQ-8275 | ONNX | w8a16 | 0,828 ms | 0-4 MB | NPU |
| Dragonwing Q-6690 | ONNX | w8a16 | 4,634 ms | 0-70 MB | NPU |

## Requisitos de hardware

- VRAM en GPU dedicada: no disponible como dato medido; el tamaño declarado es de 86,7 MB en float, por lo que el modelo cabe en cualquier GPU consumer actual y en GPUs integradas.
- GPU recomendadas para servidor: no se documentan; la model card no reporta perfiles en A100, H100 ni RTX 4090.
- Cabe en hardware de borde Qualcomm: las NPU de Snapdragon 8 Elite, Snapdragon X Elite, Dragonwing IQ-8275, IQ-9075, QCS8550, QCS8450, Q-8750, Q-7790 y Q-6690 con latencias entre 0,389 ms y 4,634 ms.
- Memoria pico reportada: desde 1 MB (Snapdragon X2 Elite) hasta 188 MB (QCS8550 en float).
- Opciones de despliegue: ONNX Runtime 1.30.0, Qualcomm QAIRT 2.51 (QNN_DLC), TFLite; exportación personalizada mediante la librería Qualcomm AI Hub Models.
- vLLM, llama.cpp, Ollama y TGI: no disponibles en la información proporcionada.
- Latencia y throughput: latencias por inferencia detalladas en la sección de benchmarks; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniLM-v2 (Qualcomm) | 22,7 M | 128 tokens | ONNX, QNN_DLC, TFLITE, PyTorch | Apache 2.0 | Qualcomm AI Hub y Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | No disponible | PyTorch / sentence-transformers | No disponible en la información | Hugging Face |
| Otras alternativas de embeddings compactos | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al checkpoint base porque no se han proporcionado datos de otros modelos en la información disponible.

## Limitaciones y advertencias

- Discrepancia de metadatos: la etiqueta de pipeline es `text-generation`, pero el modelo no es generativo; es un encoder que produce embeddings de 384 dimensiones. No debe usarse como modelo de chat o completado de texto.
- Ventana de entrada declarada de 128 tokens: textos más largos requieren truncado o segmentación previa.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento en castellano ni en otros idiomas sin evaluar el checkpoint base.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al estar entrenado sobre pares de frases web, pueden persistir sesgos heredados del corpus.
- Riesgo de alucinación: aplicable a la naturaleza del modelo; al no generar texto, el riesgo se traslada a la calidad de los umbrales de similitud que se fijen en recuperación.
- Licencia Apache 2.0: uso comercial permitido, sujeta a las condiciones de la licencia y a las obligaciones de atribución del checkpoint base.
- Las exportaciones QNN_DLC y TFLite dependen de QAIRT 2.51 y están orientadas a chipsets Qualcomm; en otros hardware debe usarse la variante ONNX o reexportar.
- No se han publicado métricas de precisión (MTEB, STS) en este repositorio: la evaluación de calidad debe hacerse contra el checkpoint original.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/MiniLM-v2
- Qualcomm AI Hub (modelo MiniLM-v2): https://aihub.qualcomm.com/models/minilm_v2
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Librería Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/minilm_v2
- Implementación base (sentence-transformers): https://github.com/UKPLab/sentence-transformers
- Paper de Sentence-BERT (arxiv): https://arxiv.org/abs/1908.10084
- Descargas de artefactos:
  - ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/minilm_v2/releases/v0.70.0/minilm_v2-onnx-float.zip
  - ONNX w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/minilm_v2/releases/v0.70.0/minilm_v2-onnx-w8a16.zip
  - QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/minilm_v2/releases/v0.70.0/minilm_v2-qnn_dlc-float.zip
  - QNN_DLC w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/minilm_v2/releases/v0.70.0/minilm_v2-qnn_dlc-w8a16.zip
  - TFLite float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/minilm_v2/releases/v0.70.0/minilm_v2-tflite-float.zip
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
