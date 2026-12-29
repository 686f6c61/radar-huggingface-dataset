# yaseralabbasi1/smart-my-files-agent-model

## Resumen
`yaseralabbasi1/smart-my-files-agent-model` es un clasificador de documentos de muy pequeño tamaño desarrollado por Yaseralabbasi1 ("Smart My Files" - asistente diario para documentos, citas y talentos, según la model card) y publicado en Hugging Face. El modelo resuelve una tarea acotada: clasificar texto de documentos y registrar metadatos asociados (fechas próximas, categorías), entrenado sobre un dataset propio de 2.400 filas (`smart-my-files-agent-dataset`) con las columnas descritas como "Rich Fallback Seed".

Técnicamente no es un modelo generativo de lenguaje, sino un clasificador basado en una arquitectura BiLSTM implementada en TensorFlow/Keras. El repositorio ocupa unos 0,2 GB e incluye el modelo guardado como `best_doc_classifier.keras`, el tokenizador, las clases y un informe de clasificación. Está etiquetado para árabe e inglés y cuenta con un espacio web (HTML+CSS+JS) que realiza inferencia local con aislamiento por `Device ID`. Su interés es principalmente anecdótico: ejemplifica un prototipo completo (datos, modelo y UI) más que un modelo reutilizable.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | BiLSTM (red recurrente bidireccional) implementada en TensorFlow/Keras |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada media de 12-13 palabras por registro en el dataset) |
| Tipos de cuantización | no disponible (pesos Keras estándar, float32 distribucional) |
| Idiomas soportados | árabe (ar), inglés (en) |
| Licencia | no disponible |
| Formato de pesos | `.keras` (`best_doc_classifier.keras`), más tokenizador y clases |
| Biblioteca | tensorflow / keras |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento
La model card describe un entrenamiento comparativo entre cuatro arquitecturas de clasificación: BiLSTM, GRU, Conv1D multiescala y BiLSTM con atención. Según la tabla publicada por el autor, tres de ellas (BiLSTM, Conv1D_MultiScale y BiLSTM_Attention) alcanzaron Accuracy 1,0 y Macro F1 1,0, mientras que GRU obtuvo Accuracy 0,3333 y Macro F1 0,1. Se seleccionó el BiLSTM como modelo final. Los datos provienen de un *fallback seed* propio, con 2.400 filas antes y después de la limpieza, 0 valores atípicos detectados mediante IQR y Z-Score, y una longitud media de texto de entre 12 y 13 palabras (Q1 = 12,0; Q3 = 13,0; cota superior IQR = 14,5).

No hay información sobre el número de tokens de entrenamiento, la composición lingüística del corpus, ni si se aplicaron técnicas de ajuste como RLHF o DPO (las cuantificaciones no aplican a un clasificador). El entrenamiento se realiza dentro de un cuaderno de Python que exporta también un informe de clasificación y un JSONL de previsualización (`data_studio_preview.jsonl`). Las métricas perfectas (1,0) con solo 2.400 filas indican un problema probablemente separable o un posible sobreajuste, dato relevante para quien evalúe el modelo.

## Capacidades
- Clasificación de texto de documentos en categorías predefinidas, entrenada sobre el dataset propio del autor.
- Predicción de citas o fechas próximas inferidas a partir del texto clasificado (la interfaz muestra "predicción de citas próximas").
- Procesamiento de entradas cortas (media de 12-13 palabras por registro).
- Soporte limitado de dos idiomas: árabe e inglés.
- Soporte de búsqueda y filtrado sobre el historial registrado desde la interfaz web del autor.
- Exportación e importación de datos en formato JSON desde la interfaz.
- No dispone de generación de texto libre, tool calling, razonamiento multi-paso ni atención multimodal.
- No implementa modo de pensamiento (etiquetas think) ni capacidades agente en el sentido habitual.

## Casos de uso
- Clasificación de expedientes personales: el modelo etiqueta automáticamente documentos del usuario (por ejemplo, facturas, contratos o cartas) en la categoría correspondiente, aprovechando que trabaja con textos cortos de 12-13 palabras por registro.
- Prototipado de asistentes de gestión documental: sirve como componente de demostración en un cuaderno de Keras para validar una arquitectura BiLSTM antes de escalar a un corpus real y a otro volumen de datos.
- Registro de citas y vencimientos: junto con la interfaz incluida, extrae y alerta de fechas próximas a partir de los documentos clasificados, mostrando el historial completo filtrable.
- Aplicaciones de privacidad local: el diseño con `Device ID` aísla los datos de cada dispositivo en el navegador, útil para escenarios donde el texto no debe salir del cliente.
- Educación técnica: comparar cuatro arquitecturas (BiLSTM, GRU, Conv1D multiescala) sobre un mismo dataset reproducible de 2.400 registros y revisar el informe de clasificación generado.
- Comprobación de pipelines de datos: el repositorio documenta limpieza, detección de atípicos con IQR y Z-Score y exportación a JSONL, reutilizable como plantilla de auditoría de datos para clasificadores de documentos.
- Evaluación de seguridad para desarrolladores: el caso sirve para ilustrar por qué una Accuracy de 1,0 en 2.400 muestras debe interpretarse con cautela (posible fuga o separabilidad trivial, no necesariamente generalización).

## Benchmarks y rendimiento
Resultados comparativos publicados en la model card (modelos entrenados por el autor sobre su dataset):

| Modelo | Accuracy | Macro F1 |
|---|---:|---:|
| BiLSTM (seleccionado) | 1,0 | 1,0 |
| GRU | 0,3333 | 0,1 |
| Conv1D_MultiScale | 1,0 | 1,0 |
| BiLSTM_Attention | 1,0 | 1,0 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible. Las métricas anteriores proceden exclusivamente del informe interno del autor y no son comparables con los benchmarks habituales de modelos generativos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible con precisión; el repositorio pesa 0,2 GB y corresponde a un clasificador pequeño, por lo que cabe holgadamente en cualquier GPU con 1-2 GB de VRAM y también en CPU.
- GPU recomendadas: cualquiera con TensorFlow/Keras o TensorFlow Lite; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en cualquier GPU de gama media (GTX 1650, RTX 3060, integradas) y en CPU de portátil.
- Opciones de despliegue: TensorFlow/Keras (entorno nativo del modelo), conversión a TensorFlow Lite para móvil o navegador; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no tiene sentido para un clasificador Keras).
- Latencia y throughput: no disponibles de forma explícita; por el tamaño y la tarea de clasificación de textos de 12-13 palabras, cabe esperar latencias de milisegundos en CPU, aunque el autor no publica mediciones.

## Comparativa con modelos similares
No se dispone de modelos comparables publicados junto con esta ficha ni de resultados en benchmarks comunes. Como referencia de categoría, un clasificador de documentos entrenado sobre corpus propios suele compararse con modelos pequeños tipo `distilbert-base-multilingual-cased` o `xlm-roberta-base` afinados para clasificación, pero no hay datos de la ficha que permitan establecer una comparación cuantitativa. Por tanto:

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yaseralabbasi1/smart-my-files-agent-model` | no disponible | no disponible (entrada media de 12-13 palabras) | Accuracy 1,0 / F1 1,0 sobre dataset propio | no disponible | Hugging Face, 0 descargas, 1 like |
| Alternativas mBERT/DistilBERT afinadas | no disponible en la ficha | no disponible en la ficha | no disponible en la ficha | no disponible en la ficha | no disponible en la ficha |

## Limitaciones y advertencias
- Sesgos desconocidos: no se ha publicado información sobre la composición demográfica, dialectal o temática del dataset de entrenamiento.
- Riesgo de alucinación: no aplica a un clasificador, pero el modelo puede asignar una clase incorrecta con alta confianza (no se documenta calibración ni umbrales de rechazo).
- Generalización dudosa: una Accuracy y un F1 de 1,0 en solo 2.400 filas y entradas de 12-13 palabras son señales típicas de sobreajuste o de un problema trivialmente separable; los resultados fuera del dataset propio probablemente serán mucho más bajos.
- Limitaciones de idioma: cobertura únicamente en árabe e inglés; no soporta castellano ni otros idiomas.
- Limitaciones de contexto: las entradas son muy cortas (media de 12-13 palabras); documentos largos deberán trocearse manualmente y el modelo no mantiene estado conversacional.
- Licencia no disponible: al no indicarse licencia, el uso comercial no está autorizado de forma explícita; debe consultarse con el autor antes de integrar el modelo en producción.
- Mantenimiento y procedencia: 0 descargas, 1 like y repositorio creado el 26 de diciembre de 2026; se trata de un prototipo personal, sin documentación en inglés ni hoja de modelo en el sentido estándar.
- No se especifica el vocabulario del tokenizador ni los nombres de las clases, lo que dificulta reutilizarlo en otros pipelines sin inspeccionar los archivos del repositorio.
- La interfaz web realiza inferencia en el cliente con aislamiento por `Device ID`; el nivel de seguridad de ese aislamiento no está auditado y no debe considerarse equivalente a cifrado en reposo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yaseralabbasi1/smart-my-files-agent-model
- Dataset asociado: https://huggingface.co/datasets/yaseralabbasi1/smart-my-files-agent-dataset
- Espacio (interfaz de la aplicación): enlace no disponible en la información proporcionada
- Paper, blog y repositorio de código: no disponibles en la información proporcionada
