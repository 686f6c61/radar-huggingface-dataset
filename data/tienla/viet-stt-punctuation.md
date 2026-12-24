# tienla/viet-stt-punctuation

## Resumen
viet-stt-punctuation es una copia sin modificar del modelo CunCAPU de Cún Research, orientada a la restauración de puntuación y capitalización en vietnamita. Se publica bajo la cuenta de tienla, vinculada a la librería viet_stt, con los pesos cuantizados y empaquetados en ONNX. No incorpora pesos nuevos ni reentrenamiento: actúa como redistribución de la versión original, cuyo identificador exacto figura en el archivo SOURCE.txt del repositorio.

El problema que resuelve es habitual en transcripción automática de voz (ASR): los sistemas de reconocimiento suelen devolver texto en minúsculas y sin signos de puntuación, lo que obliga a una etapa posterior de etiquetado secuencial (token-classification) para insertar comas, puntos y mayúsculas. La ficha no aporta número de parámetros, longitud de contexto ni volumen de datos de entrenamiento, por lo que esas cifras se marcan como no disponibles.

Su relevancia es acotada: el repositorio declara 0 descargas y 0 me gusta en el momento de la consulta, el tamaño del repositorio es de 0,0 GB y la fecha de creación es del 24 de diciembre de 2026. Resulta útil sobre todo como artefacto de despliegue (ONNX) para pipelines de viet_stt, no como una contribución técnica independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado de tokens, pipeline token-classification; pesos en formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el tag base_model:quantized apunta a cun-research/CunCAPU cuantizado; la cuantizacion concreta no se detalla) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (el repositorio no declara safetensors ni GGUF) |

## Arquitectura y entrenamiento
Según la model card, se trata de una copia "íntegra" de CunCAPU, el modelo de Cún Research que añade puntuación y mayúsculas al vietnamita y que utiliza la librería viet_stt. El texto original está en vietnamita y el tag base_model indica una variante cuantizada del modelo base, empaquetada en ONNX para inferencia. No se especifican en la información disponible la arquitectura interna (por ejemplo, si es un transformer BERT-like), el número de capas, la dimensionalidad de las representaciones ni la precisión del ONNX exportado.

Tampoco hay datos sobre el entrenamiento: número de tokens, composición del corpus, uso de RLHF o DPO, o técnicas de destilación. La única innovación relevante es operativa: la redistribución mantiene intactos los pesos originales y preserva la licencia y el reconocimiento de atribución exigidos por CC BY-SA 4.0.

## Capacidades
- Restauración de puntuación en texto vietnamita obtenido de ASR (inserción de puntos, comas y otros signos) mediante etiquetado de tokens.
- Capitalización de palabras según las reglas del vietnamita (por ejemplo, inicio de frase y nombres propios, en la medida en que el modelo base lo cubra).
- Ejecución como pipeline de token-classification, lo que permite integrarlo en la librería viet_stt como etapa posterior al reconocimiento de voz.
- Inferencia en ONNX, pensada para despliegue en CPU o en entornos con requisitos de portabilidad, aunque no se detalla el backend concreto.
- Capacidades multilingües: solo vietnamita (tag vi); no se declaran otros idiomas.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso
- Post-procesado de transcripciones ASR en vietnamita: tras un modelo de reconocimiento de voz, aplicar el token-classifier para añadir puntuación y mayúsculas antes de mostrar el texto al usuario, mejorando la legibilidad de subtítulos y actas.
- Subtitulado automático de vídeo y audio: el modelo inserta pausas y signos en segmentos largos de habla, lo que facilita la segmentación de subtítulos y reduce la intervención manual del revisor.
- Generación de actas y notas de reuniones: aplicación sobre la salida de un servicio de transcripción en vietnamita para producir texto continuo con frases delimitadas, apto para búsqueda y archivado.
- Normalización de texto para sistemas de búsqueda y recuperación de información: reconstruir la puntuación y las mayúsculas permite indexar y buscar frases de forma más precisa en corpus de voz transcrita.
- Integración en pipelines de viet_stt: el repositorio se distribuye específicamente para esa librería, por lo que encaja como componente de la etapa de puntuación dentro de un flujo de extremo a extremo de voz a texto.
- Prototipado en entornos con restricciones de portabilidad: al estar en ONNX, puede cargarse en runtimes ONNX Runtime para pruebas con CPU o en dispositivos sin GPU, siempre que se verifique el preprocesado de tokens requerido por el modelo base.
- Evaluación comparativa de modelos de puntuación: sirve como referencia para medir el comportamiento de CunCAPU frente a otros modelos de token-classification en vietnamita, dado que conserva los pesos originales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; la información no indica el tamaño de los pesos ni la precisión del ONNX exportado.
- GPU recomendadas: no disponibles; el formato ONNX sugiere un despliegue flexible, pero no se han documentado modelos concretos ni requisitos de memoria.
- Cabe en GPU de consumo: no se puede confirmar; el tag base_model:quantized apunta a una variante cuantizada, lo que sugeriría un uso también en CPU y GPUs modestas, pero no hay cifras que lo respalden.
- Opciones de despliegue: ONNX Runtime (formato declarado); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además son irrelevantes para un modelo de token-classification.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| tienla/viet-stt-punctuation | no disponible | no disponible | CC BY-SA 4.0 | Hugging Face, ONNX, 0 descargas | Copia sin modificar de CunCAPU orientada a viet_stt |
| cun-research/CunCAPU | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face | Modelo base original de Cún Research; la ficha indica que los pesos son idénticos |
| Otros modelos de token-classification en vietnamita | no disponible | no disponible | no disponible | no disponible | No se han encontrado alternativas concretas en la información suministrada |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan análisis de sesgos en la información proporcionada; al ser una copia de un modelo entrenado en vietnamita, hereda cualquier sesgo del corpus original de CunCAPU.
- Riesgo de alucinación: en un modelo de etiquetado de tokens el riesgo se traduce en puntuación errónea o mayúsculas mal colocadas; no hay evaluación publicada de tasas de error.
- Contexto e idioma: solo vietnamita (vi); no se recomienda su uso con otros idiomas. La longitud de contexto máxima es desconocida, lo que impide garantizar el comportamiento en textos largos sin truncado.
- Licencia: CC BY-SA 4.0 exige mantener la misma licencia y la atribución en redistribuciones y obras derivadas, conforme a los archivos MODEL_LICENSE.md y NOTICE.md del repositorio. Para uso comercial conviene revisar los términos de compartición en igual condiciones.
- Repositorio sin tracción: 0 descargas y 0 me gusta, creado y actualizado el 24 de diciembre de 2026, lo que implica ausencia de validación comunitaria y de soporte por incidencias.
- Trazabilidad: el repositorio declara que los pesos no se modifican y remite a SOURCE.txt y SOURCE.txt para la versión original; si esos archivos no estuvieran disponibles en el repo, no se podría verificar la correspondencia exacta con CunCAPU.
- Producción: no hay guía de preprocesado, tokenizador, parámetros de decodificación ni ejemplos de integración publicados; el uso en producción requiere validar el pipeline completo con datos propios.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/tienla/viet-stt-punctuation
- Modelo base (CunCAPU): https://huggingface.co/cun-research/CunCAPU
- Archivos de atribución y licencia citados en la model card: SOURCE.txt, MODEL_LICENSE.md y NOTICE.md dentro del repositorio anfitrión.
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
