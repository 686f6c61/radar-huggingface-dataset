# TIESresearch/TIES-IndicOCR-Omni-v1

## Resumen

TIES-IndicOCR-Omni-v1 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en lenguas índicas, desarrollado por TIESresearch. Su pipeline es image-to-text y está orientado a tres tareas concretas: reconocimiento de texto manuscrito, reconocimiento de texto en escenas naturales (scene text) y procesamiento de documentos (document AI). El modelo cubre trece lenguas índicas: asamés (as), bengalí (bn), guyaratí (gu), hindi (hi), canarés (kn), malabar (ml), manipuri (mni), maratí (mr), oídia (or), panyabí (pa), tamil (ta), telugu (te) y urdu (ur).

La arquitectura se etiqueta como mezcla de expertos (mixture-of-experts, MoE), aunque no se han publicado cifras de parámetros totales ni activos en la información disponible. El modelo se distribuye en formato ONNX dentro de un repositorio de aproximadamente 0,5 GB y su librería principal es `onnxruntime`. La licencia aparece como «other» y el acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

Es relevante ahora porque el ecosistema de OCR indexado en lenguas índicas sigue siendo escaso frente a las alternativas centradas en alfabeto latino, y un único checkpoint multilingüe con soporte para escritura manual, texto en escena y documentos reduce la necesidad de mantener pipelines separados para cada script. El modelo lleva publicado desde el 11 de noviembre de 2026 y ha recibido actualizaciones hasta el 29 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | mixture-of-experts (MoE); detalles de capas y atención no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos distribuidos en ONNX, cuantización no documentada) |
| Idiomas soportados | as, bn, gu, hi, kn, ml, mni, mr, or, pa, ta, te, ur (13 lenguas índicas) |
| Licencia | other (condiciones no especificadas en la información disponible) |
| Formato de pesos | ONNX (`onnxruntime`) |
| Repositorio | ~0,5 GB |
| Acceso | restringido (gated) |
| Pipeline | image-to-text |
| Tareas etiquetadas | OCR, handwritten-text-recognition, scene-text-recognition, document-ai |

## Arquitectura y entrenamiento

La model card etiqueta el modelo con el identificador `ties_indicocr_omni_moe` y el tag `mixture-of-experts`, lo que indica una arquitectura MoE. No se han publicado en la información disponible detalles sobre el número de expertos, la dimensión oculta, el número de capas, la codificación visual utilizada ni si combina un encoder de imagen con un decoder de texto. Tampoco se documenta la resolución de entrada de las imágenes.

Respecto al entrenamiento, no están disponibles el número de tokens, la composición del dataset, el uso de datos sintéticos o aumentados, ni si hubo fases de ajuste fino supervisado, DPO o RLHF. Tampoco se describen innovaciones técnicas como decodificación especulativa o atención lineal. Cualquier afirmación sobre el proceso de entrenamiento más allá de las etiquetas de tarea sería especulativa y queda fuera de esta ficha.

## Capacidades

- Reconocimiento de texto manuscrito en trece lenguas índicas (etiqueta `handwritten-text-recognition`).
- Reconocimiento de texto en escenas naturales (etiqueta `scene-text-recognition`), es decir, texto embebido en imágenes no documentales.
- Procesamiento de documentos (etiqueta `document-ai`), orientado a imágenes escaneadas o capturas de documentos.
- Conversión directa de imagen a texto mediante el pipeline `image-to-text`.
- Multilingüismo limitado al conjunto de trece lenguas índicas enumerado en los tags.
- Ejecución mediante ONNX Runtime, lo que permite inferencia portable sin depender de un framework Python específico más allá de `onnxruntime`.
- No consta soporte documentado de tool calling, function calling, razonamiento multi-paso ni modo de razonamiento extendido.
- No consta capacidad de visión general fuera del OCR ni de audio.
- No hay información disponible sobre salida estructurada (por ejemplo, bounding boxes o XML de documento).

## Casos de uso

- Digitalización de archivos manuscritos en lenguas índicas: el modelo recibe escaneos de manuscritos en hindi, bengalí, tamil u otras de las trece lenguas y devuelve texto transcrito, sustituyendo al etiquetado manual en proyectos de preservación documental.
- Extracción de texto en documentos administrativos escaneados: formularios, actas o expedientes impresos en una o varias lenguas índicas, donde el modelo actúa como paso OCR previo a una capa de extracción de entidades.
- Lectura de cartelería y señalética en fotografías: el soporte de scene-text-recognition permite extraer texto de imágenes tomadas en la calle, útil en aplicaciones de traducción o accesibilidad visual sobre entornos con señalización en escrituras índicas.
- Automatización de entrada de datos en resonancias y archivos fotográficos: digitalización de notas manuscritas en campo mediante móvil o cámara, reduciendo el coste de transcripción manual por lengua.
- Procesamiento de corpus para investigación lingüística y filológica: conversión masiva de imágenes de documentos a texto para construir corpus en las trece lenguas soportadas, con especial valor para lenguas de bajos recursos como mni (manipuri).
- Integración en pipelines de OCR desplegados en servidor con ONNX Runtime: al distribuirse en ONNX y con un repositorio de 0,5 GB, puede embeberse en servicios de extracción documental con una huella de memoria moderada.
- Verificación y auditoría documental: extracción de texto de documentos operativos (facturas, recibos, certificados) para cotejo automático frente a registros digitales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

No constan cifras de exactitud (CER, WER) para ninguna de las trece lenguas, ni comparaciones con modelos rivales de OCR.

## Requisitos de hardware

- El tamaño del repositorio es de aproximadamente 0,5 GB en formato ONNX; la VRAM necesaria en inferencia no está documentada de forma explícita, pero por el tamaño del artefacto la carga de pesos completa cabe holgadamente en GPUs de gama media.
- GPU recomendadas: no disponibles en la documentación. Por tamaño del modelo, una RTX 3090 o RTX 4090 de 24 GB debería ser más que suficiente para cargar los pesos, aunque la memoria de activaciones para imágenes de alta resolución puede variar.
- Cabe en GPU de consumo (RTX serie 30/40, incluso tarjetas con 8 GB) por el tamaño del artefacto, si bien la memoria efectiva dependerá de la resolución de imagen empleada; este dato no está confirmado en la información proporcionada.
- Ejecución en CPU posible mediante ONNX Runtime, aunque no se han publicado cifras de latencia.
- Opciones de despliegue: ONNX Runtime es la librería oficial declarada; no se ha publicado compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Idiomas índicos | Formato | Licencia | Acceso |
|---|---|---|---|---|---|
| TIES-IndicOCR-Omni-v1 | OCR (manuscrito, escena, documento) | 13 (as, bn, gu, hi, kn, ml, mni, mr, or, pa, ta, te, ur) | ONNX | other | restringido (gated) |
| Alternativas de OCR multilingüe | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado en la información disponible modelos comparables de forma explícita; por tanto, la comparativa queda sin alternativas identificadas.

## Limitaciones y advertencias

- Acceso restringido: para descargar los pesos es necesario aceptar las condiciones en Hugging Face; sin esa aceptación el modelo no se puede usar.
- Licencia «other»: las condiciones de uso comercial no están especificadas en la información disponible, por lo que no puede asumirse permiso de uso comercial sin revisar los términos completos.
- Ausencia de benchmarks públicos: no hay cifras de CER/WER ni evaluaciones por lengua, lo que impide valorar la calidad esperada en producción.
- Riesgo de alucinación: como todo modelo de imagen-a-texto, puede generar texto no presente en la imagen, especialmente con manuscritos ambiguos o documentos degradados. Este riesgo no está cuantificado en la información disponible.
- Cobertura lingüística limitada a las trece lenguas índicas enumeradas; no consta soporte para latín, chino, árabe u otras escrituras.
- No hay documentación sobre sesgos por lengua ni sobre el rendimiento diferencial entre lenguas de mayor y menor recursos (por ejemplo, mni frente a hindi).
- No está documentado si el modelo ofrece salida estructurada con coordenadas, lo que puede limitar su uso en pipelines que requieran localización de texto.
- Sin información sobre consolidación de cuantizaciones, por lo que el despliegue en CPU o en hardware embebido debe evaluarse empíricamente.
- La fecha de creación del repositorio (noviembre de 2026) indica un modelo reciente y con poco historial de validación independiente (6 likes, 15 descargas en la información disponible).

## Enlaces

- Hugging Face: https://huggingface.co/TIESresearch/TIES-IndicOCR-Omni-v1

No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información proporcionada.
