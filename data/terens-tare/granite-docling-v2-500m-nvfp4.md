# terens-tare/granite-docling-v2-500m-nvfp4

## Resumen

`terens-tare/granite-docling-v2-500m-nvfp4` es una conversión comunitaria a formato GGUF del modelo Granite Docling v2 de IBM, en su variante de aproximadamente 500 millones de parámetros y cuantizada en NVFP4 (punto flotante de 4 bits nativo de las GPU NVIDIA Blackwell). Según los metadatos del Hub, los pesos suman 576.574.722 parámetros y el repositorio ocupa 0,3 GB, lo que sitúa el artefacto en la categoría de modelos ultraligeros para tareas de comprensión de documentos.

Granite Docling está orientado a la interpretación de documentos (extracción de estructura, tablas, fórmulas y texto con coordenadas, en la línea de los modelos Docling). Esta variante concreta sólo redistribuye los pesos con una cuantización NVFP4 bajo licencia Apache 2.0, sin que la model card publique detalles de arquitectura, datos de entrenamiento ni resultados de evaluación.

Su relevancia práctica es acotada pero real: permite desplegar un modelo de análisis documental de menos de 600 millones de parámetros en entornos con memoria muy limitada y en GPU Blackwell con soporte NVFP4, algo útil para pipelines de extracción documental a gran escala donde el coste por página es crítico. Al no existir información pública sobre el proceso de cuantización ni sobre la pérdida de calidad asociada, debe tratarse como un artefacto experimental publicado el 25 de diciembre de 2026 y sin descargas ni validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre del modelo indica Granite Docling v2; la model card no especifica la arquitectura) |
| Parametros totales | 576.574.722 (metadatos del Hub) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (según el nombre del repositorio); etiqueta del Hub: gguf |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, aparentemente con cuantización NVFP4 (el repositorio ocupa 0,3 GB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura en la model card, que se limita a declarar la licencia Apache 2.0. El identificador del repositorio apunta a una conversión de Granite Docling v2 a 500 M, un modelo de la familia Docling de IBM diseñada para comprensión de documentos. El tamaño de los pesos (576,5 millones de parámetros) encaja con un modelo de la escala de 500 M, pero no se publica el número de capas, dimensiones ocultas, tipo de atención ni ventana de contexto.

Tampoco se documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni el procedimiento de cuantización aplicado por `terens-tare`: método de calibración, niveles de escala, granularidad de bloque o si se preservaron pesos sensibles en precisión superior. La referencia más cercana disponible es la modelación pública del modelo educativo original de IBM, y la información del pipeline de conversión a GGUF no está disponible.

## Capacidades

- Comprensión de documentos, deducida del nombre de la familia Granite Docling (no documentada en esta ficha de modelo).
- Extracción de estructura documental (texto, tablas, fórmulas, coordenadas) presumiblemente heredada del modelo base, sin detalle en la model card.
- Generación de texto descriptivo a partir de entradas documentales, según la finalidad típica de un modelo Docling.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.
- Visión general, audio o vídeo: no disponible en la información proporcionada; Docling suele operar sobre representaciones de página, pero no se especifica aquí.

## Casos de uso

- Digitalización masiva de archivos PDF con coste por página mínimo: un modelo de 576 M de parámetros cuantizado a 4 bits se puede ejecutar en lotes sobre la capa de extracción documental, siempre que se valide la calidad frente al Granite Docling base, ya que no hay datos publicados sobre la degradación por cuantización.
- Pipeline de extracción de tablas y fórmulas en facturas y bases de datos tabulares: el modelo se encargaría de convertir páginas escaneadas a estructuras reutilizables (JSON o Markdown), integrándose como paso previo al enriquecimiento con un LLM mayor.
- Despliegue en GPU con soporte NVFP4 (familias Blackwell): al aprovechar el formato nativo de punto flotante de 4 bits, la inferencia puede ejecutarse con kernels optimizados en hardware compatible, reduciendo la huella de memoria frente a cuantizaciones GGUF estándar de tipo `Q4_K_M`.
- Análisis documental en el borde o en entornos con VRAM muy limitada: con un repo de 0,3 GB, el modelo cabe en GPUs de gama de entrada, portátiles con GPU discreta y dispositivos con aceleración de tensores, lo que permite procesar documentos localmente sin salida a la nube.
- Enriquecimiento de bases de conocimiento corporativas: la extracción de texto con estructura permite construir índices RAG más ricos (con filas de tabla y bloques de fórmula preservados) combinando este modelo con un embedding ligero y un modelo de generación.
- Evaluación comparativa de cuantizaciones: dado que el repositorio es una conversión comunitaria de un modelo oficial, sirve como punto de referencia para medir la pérdida de exactitud de NVFP4 frente a FP16/BF16 en tareas específicas de extracción documental.
- Investigación sobre cuantización NVFP4: útil para verificar el comportamiento de modelos de visión documental de pequeño tamaño bajo cuantizaciones de 4 bits y detectar qué formatos de salida (tablas, fórmulas, coordenadas) degradan antes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K, DocVQA, OmniDocBench ni ninguna otra métrica para esta conversión, ni se han encontrado comparaciones con el modelo base Granite Docling v2 original.

## Requisitos de hardware

- VRAM estimada para la inferencia: el repositorio ocupa 0,3 GB, de modo que con una cuantización NVFP4 el fichero de pesos cabe en torno a 0,3 GB de VRAM, más los buffers de activaciones y de la página de imagen de entrada (no disponibles).
- GPU recomendadas: NVIDIA Blackwell (familia B100/B200/RTX 50) para aprovechar las instrucciones NVFP4; con GPU Hopper o Ampere habría que confirmar si el runtime GGUF soporta deconversión de FP4, ya que la compatibilidad exacta no está documentada.
- ¿Cabe en GPU de consumidor? Sí, cabe en cualquier GPU de gama de entrada con al menos 2-4 GB de VRAM efectiva, pero se requiere verificar el soporte de NVFP4 en el backend de inference elegido.
- Opciones de despliegue: el formato es GGUF, por lo que los runtimes candidatos son `llama.cpp` (si soporta NVFP4), `Ollama` (requiere importar el GGUF) y otros motores con soporte GGUF; vLLM y TGI requieren convertirlo a safetensors, ya que GGUF no es un formato directo de esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| terens-tare/granite-docling-v2-500m-nvfp4 | 576.574.722 | No disponible | No disponible | Apache 2.0 | GGUF comunitario en Hugging Face, fecha de creación 2026-12-25 |
| Granite Docling v2 (modelo base de IBM) | Escala ~500 M | No disponible en esta ficha | No disponible | Apache 2.0 (según la familia Granite) | Hipótesis de referencia; no se han consultado sus datos en esta búsqueda |
| Otras variantes cuantizadas de Granite Docling | No disponible | No disponible | No disponible | Apache 2.0 | No disponible en la información proporcionada |

No es posible establecer una comparativa numérica con alternativas (por ejemplo, los modelos de la familia Docling original) sin datos de benchmarks publicados para el modelo base ni para esta conversión.

## Limitaciones y advertencias

- La model card está completamente vacía: no se documenta arquitectura, idiomas, contexto ni proceso de cuantización, por lo que no se puede verificar la fidelidad de los pesos NVFP4 frente al modelo base.
- La cuantización NVFP4 puede degradar la exactitud en tareas de precisión, especialmente en fórmulas matemáticas y estructura de tablas; no existe validación publicada de ese impacto.
- Riesgo de alucinación en la extracción documental: no disponible; ningún modelo de este tipo está exento y no se han publicado controles.
- Sesgos conocidos: no disponibles; sin información del dataset de entrenamiento del modelo base.
- Restricciones de licencia: Apache 2.0, permite uso comercial sin restricciones si se atribuye y se conserva la licencia; conviene verificar la licencia del modelo base en IBM Granite Docling antes de producción.
- El repositorio procede de un tercero (`terens-tare`) y no consta validación por parte del equipo de modelos de IBM; conviene auditar los ficheros GGUF (hashes, metadatos y tensores) antes de uso.
- Sin descargas ni likes en el momento de la consulta; sin issues ni discusiones que indiquen pruebas de la comunidad.
- Compatibilidad de runtime NVFP4 sin documentar, y prohibida la suposición de que `llama.cpp` o `Ollama` lo acepten sin conversión adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/terens-tare/granite-docling-v2-500m-nvfp4
- No se han encontrado en la búsqueda otros enlaces (paper, repositorio, demo o blog del autor) asociados a este repositorio.
