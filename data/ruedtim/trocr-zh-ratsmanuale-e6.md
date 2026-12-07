# ruedtim/trocr-zh-ratsmanuale-e6

## Resumen

trocr-zh-ratsmanuale-e6 es un modelo de reconocimiento de texto manuscrito (HTR) desarrollado por el Staatsarchiv des Kantons Zürich (Archivo Estatal del Cantón de Zúrich) para la transcripción automática de los *Ratsmanuale*, los libros de actas del consejo de la ciudad de Zúrich entre 1484 y 1798. Se trata de un fine-tuning de TrOCR base (333,9 millones de parámetros) sobre el modelo `dh-unibe/trocr-kurrent-XVI-XVII`, especializado en escritura kurrent alemana de los siglos XVI a XVIII.

El modelo resuelve un problema muy concreto: la lectura automática de manuscritos históricos con convención diplomática (ortografía y mayúsculas originales, grafías como `uͦ`, marcas de guion `¬`, abreviaturas tal como aparecen escritas). Trabaja línea a línea sobre recortes de imagen, no sobre páginas completas, y su salida es texto plano en alemán histórico.

Es relevante porque forma parte de una familia de modelos del mismo proyecto archivístico y porque, pese a ser el más débil de la familia cuando se evalúa de forma individual (CER del 5,04 % frente al 4,74 % del mejor modelo), se conserva deliberadamente como segunda voz en los sistemas de votación por línea (ROVER): sus errores son distintos de los de los demás modelos y su inclusión reduce el error del texto combinado. La licencia es MIT y los pesos están en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VisionEncoderDecoderModel (TrOCR base): encoder ViT + decoder transformer autorregresivo |
| Parametros totales | 333.921.792 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (max_new_tokens recomendado: 64 por línea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | de (alemán histórico, escritura kurrent) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | image-to-text (reconocimiento de texto manuscrito, HTR) |
| Modelo base | dh-unibe/trocr-kurrent-XVI-XVII (MIT) |
| Tamano del repositorio | 1,3 GB |
| Entrada | recorte de una línea de imagen RGB |

## Arquitectura y entrenamiento

El modelo es un `VisionEncoderDecoderModel` de la familia TrOCR en su variante base. El encoder procesa el recorte de imagen de una línea y el decoder genera la secuencia de caracteres de forma autorregresiva. Los pesos descienden de la cadena `microsoft/trocr-base-handwritten` → `dh-unibe/trocr-kurrent` → `dh-unibe/trocr-kurrent-XVI-XVII`, un linaje ya adaptado a escritura kurrent alemana de los siglos XVI y XVII por el Digital Humanities Center de la Universidad de Berna.

El fine-tuning se realizó sobre el split de entrenamiento del dataset `staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii-lines` (60.692 líneas), durante 6 épocas de las 10 previstas, con parada manual. Hiperparámetros: learning rate 3e-5, batch 16 × 2 con acumulación de gradiente, precisión fp32, aumento de datos activado, semilla 42. El entrenamiento se ejecutó en una Apple M2 Max (MPS) y duró 10 horas. La CER de validación (2.000 líneas, decodificación greedy) por época fue de 5,19 / 4,87 / 4,71 / 4,70 / 4,60 / 4,40 %. El autor documenta una particularidad técnica: la pérdida de entropía cruzada propia del modelo, porque transformers 4.57 desplaza las etiquetas de `VisionEncoderDecoderModel` una segunda vez por defecto. La entrada esperada es un recorte de línea construido como el polígono de la línea unido a una banda alrededor de la línea base (0,8 × el interlineado de la página por arriba, 0,4 × por abajo), porque aproximadamente el 10 % de los polígonos de Transkribus son bandas finas por defecto que cortan ascendentes y descendentes.

## Capacidades

- Reconocimiento de texto manuscrito histórico (HTR) línea a línea sobre imágenes de documentos.
- Lectura de escritura kurrent alemana de los siglos XVI a XVIII.
- Salida con convención diplomática: ortografía y mayúsculas originales, grafías especiales (`uͦ`), marcas de guion al final de línea (`¬`) y abreviaturas tal como están escritas.
- Decodificación con búsqueda por haces (beam search; el autor evalúa con beam 4).
- Funciona como segunda voz en sistemas de votación por línea (ROVER) junto a otros modelos y a transcripciones de Transkribus.
- No soporta tool calling, function calling, agentes, visión general, audio ni modo de razonamiento: es un modelo especializado de image-to-text.
- Capacidad multilingüe: no disponible; está entrenado únicamente para alemán histórico.

## Casos de uso

- Digitalización de los Ratsmanuale de Zúrich: el modelo transcribe los recortes de línea de los libros de actas del consejo (1484-1798) y su salida se combina con la de otros modelos en una votación ROVER para producir el texto final del proyecto. Es adecuado porque está entrenado exactamente sobre ese corpus y esa convención de transcripción.
- Segunda voz en ensembles de HTR: en la relectura del proyecto, e6 participa en las votaciones de 1484-1599 (junto a v3, kraken-zh-kanzlei-v3 y dos modelos TrOCR más), 1600-1699 (v3 + e6 + texto de Transkribus) y 1700-1757 (v4wr + e6 + Transkribus). Su valor está en que sus errores difieren de los del resto y reducen la CER combinada (por ejemplo, v3 + e6 + Transkribus baja al 4,13 % frente al 8,78 % de Transkribus solo).
- Investigación en humanidades digitales: transcripción de fuentes primarias alemanas de la Edad Moderna para su análisis lingüístico, histórico o jurídico, respetando la grafía original.
- Creación de corpus anotados: generación de transcripciones preliminares que después se corrigen manualmente, reduciendo el coste de la transcripción humana en archivos.
- Procesamiento por lotes de colecciones archivísticas: al ser un modelo pequeño (334 M de parámetros) y con licencia MIT, puede desplegarse localmente para procesar grandes volúmenes de recortes de línea sin depender de servicios externos.
- Reentrenamiento y adaptación: sirve como punto de partida (fine-tuning) para otras colecciones de escritura kurrent o documentos alemanes históricos con convenciones diplomáticas similares.
- Integración en pipelines de archivo con Transkribus: el modelo puede combinarse con las lecturas de Transkribus en la fase de votación, tal como hace el proyecto de origen.

## Benchmarks y rendimiento

CER sobre texto normalizado NFC con espacios colapsados, beam 4, sobre las 7.813 líneas de test de `staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii-lines` (volúmenes completos excluidos del entrenamiento). La referencia son las transcripciones del proyecto (estado GT o FINAL), por lo que las cifras mezclan errores del modelo con errores de las transcripciones.

| Modelo | Todas | 1500s | 1600s | 1700s | Portadas |
|---|---:|---:|---:|---:|---:|
| v5 | 4,74 | 3,21 | 4,33 | 4,97 | 2,26 |
| v2 | 4,80 | 4,07 | 4,34 | 5,01 | 2,57 |
| v3 | 4,87 | 3,83 | 4,50 | 5,07 | 2,52 |
| v4wr | 4,88 | 3,85 | 4,73 | 4,99 | 2,35 |
| e6 (este modelo) | 5,04 | 4,93 | 4,62 | 5,20 | 2,70 |

Rendimiento como voz en votación (5.068 líneas de test en las que Transkribus mantuvo su lectura previa a la corrección):

| Configuracion | CER |
|---|---:|
| Transkribus solo | 8,78 % |
| v2 solo | 4,51 % |
| Voto v2 + e6 + Transkribus | 4,23 % |
| Voto v3 + e6 + Transkribus | 4,13 % |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 334 M de parámetros en fp32, el peso de los pesos ronda 1,3 GB; con activaciones y procesamiento de imagen, cabe holgadamente en GPUs con 4-6 GB de VRAM. No se han publicado cifras oficiales de VRAM ni de latencia.
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor entrenó en una Apple M2 Max (MPS). Para producción a escala, una RTX 4090, A100 o H100 ofrecen margen de sobra, aunque el cuello de botella probablemente sea el preprocesado de imágenes, no el modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos 4-6 GB de VRAM (por ejemplo, RTX 3060 en adelante).
- Opciones de despliegue: transformers (`VisionEncoderDecoderModel` + `TrOCRProcessor`), que es el método documentado por el autor. Otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este modelo y su compatibilidad no está confirmada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trocr-zh-ratsmanuale-e6 | 334 M | no disponible (64 tokens/línea recomendado) | 5,04 % | MIT | Hugging Face |
| trocr-zh-ratsmanuale-v5 | 334 M | no disponible | 4,74 % | MIT | Hugging Face |
| trocr-zh-ratsmanuale-v2 | 334 M | no disponible | 4,80 % | MIT | Hugging Face |
| Transkribus (referencia del proyecto) | no disponible | no disponible | 8,78 % (sobre 5.068 líneas) | propietaria | servicio comercial |

Dentro de la familia del proyecto, e6 es el modelo con mayor CER individual; v5 es el mejor modelo único para todos los periodos. La comparación con modelos externos de HTR (Kraken, TrOCR original de Microsoft, otros) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es el modelo más débil de su familia en evaluación individual (CER 5,04 % frente a 4,74 % de v5); el autor lo conserva por su diversidad de errores, no por su precisión aislada.
- Especializado exclusivamente en escritura kurrent alemana de los Ratsmanuale de Zúrich (1484-1798); su rendimiento fuera de ese dominio no está documentado.
- Entrada restringida a recortes de una línea con un formato concreto (polígono unido a banda de 0,8 × interlineado arriba y 0,4 × abajo); otros recortes pueden funcionar, pero el modelo no los ha visto durante el entrenamiento.
- Las cifras de CER mezclan errores del modelo con errores de las transcripciones de referencia (estado GT o FINAL), por lo que el error real podría ser distinto.
- Riesgo de alucinación en caracteres y abreviaturas: al ser un modelo generativo autorregresivo, puede producir lecturas plausibles pero incorrectas en pasajes degradados o grafías poco frecuentes.
- Limitaciones de contexto: la generación está pensada para líneas individuales (max_new_tokens 64); no procesa páginas completas ni documentos largos de una vez.
- Sesgos conocidos: no se han documentado sesgos específicos más allá del dominio restringido del corpus de entrenamiento (actas administrativas de Zúrich).
- Licencia MIT para el repositorio, con aviso de copyright del Digital Humanities Center de la Universidad de Berna en el archivo NOTICE; no se documentan restricciones adicionales para uso comercial.
- Para producción, conviene usar el modelo dentro de un ensemble o con revisión humana, dado su CER individual y la naturaleza histórica del material.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruedtim/trocr-zh-ratsmanuale-e6
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii-lines
- Dataset complementario (definición de GT y FINAL): https://huggingface.co/datasets/staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii
- Modelo base: https://huggingface.co/dh-unibe/trocr-kurrent-XVI-XVII
- Modelo antecesor del base: https://huggingface.co/dh-unibe/trocr-kurrent
- Modelo original de Microsoft: https://huggingface.co/microsoft/trocr-base-handwritten
