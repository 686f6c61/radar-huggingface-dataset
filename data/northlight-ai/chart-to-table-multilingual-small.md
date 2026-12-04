# northlight-ai/chart-to-table-multilingual-small

## Resumen

chart-to-table-multilingual-small es un modelo vision-lenguaje (VLM) de 257,5 millones de parámetros desarrollado por Northlight (Pankaj Garg) y publicado bajo licencia Apache-2.0. Su tarea es convertir imágenes de gráficos (barras, líneas, sectores, etc.) en tablas Markdown estructuradas, un paso previo habitual en pipelines de extracción de datos, análisis documental y RAG sobre informes. Se construye como un fine-tuning de ibm-granite/granite-docling-258M, un modelo de la familia Idefics3 que combina un codificador visual SigLIP2-base-patch16-512 con un decodificador de lenguaje Granite-165M.

El modelo se entrena en dos etapas (full_v3 y full_v4) exclusivamente sobre 72.000 gráficos sintéticos multilingües generados de forma programática (48.000 de la etapa v3 y 24.000 de la v4), sin etiquetas de profesor LLM ni datasets con licencias GPL o no comerciales. Cubre diez idiomas: inglés, alemán, francés, español, italiano, portugués, japonés, chino, árabe y ruso.

Su relevancia actual radica en tres factores: un tamaño reducido que permite ejecución en el navegador mediante ONNX Runtime Web (bundle q8 de 360,18 MB), una licencia permisiva sin restricciones de uso comercial y una orientación específica a la "de-plotización" de gráficos, una tarea donde los modelos generalistas suelen fallar por la ambigüedad de los ejes y las leyendas. La ficha se basa en la información publicada por el autor; los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Idefics3 (Idefics3ForConditionalGeneration): codificador SigLIP2-base-patch16-512 + decodificador Granite-165M |
| Parámetros totales | 257.517.120 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX q8 (bundle de 360,18 MB / 343,49 MiB); otros tipos no disponibles |
| Idiomas soportados | en, de, fr, es, it, pt, ja, zh, ar, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX; compatible con transformers.js |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Idefics3 de granite-docling-258M: un codificador visual SigLIP2-base-patch16-512 que procesa la imagen del gráfico y un decodificador de lenguaje Granite-165M que genera la tabla Markdown token a token. La tarea se formula como image-text-to-text, con el gráfico como entrada visual y una tabla en Markdown como salida textual estructurada.

El fine-tuning de Northlight se realizó en dos etapas consecutivas (full_v3 -> full_v4) sobre un total de 72.000 gráficos sintéticos multilingües generados de forma programática, distribuidos en 10 idiomas. El autor declara que el entrenamiento usa el 100% de datos sintéticos originales, sin etiquetas de profesor LLM y sin datasets GPL o no comerciales. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones de decodificación (especulativa, atención lineal, etc.); la información disponible se limita a la arquitectura base y al proceso de fine-tuning.

## Capacidades

- Conversión de imágenes de gráficos a tablas Markdown estructuradas (chart-to-table / de-plotting).
- Extracción de valores numéricos con preservación del formato local (locale-aware), relevante para separadores decimales y de miles en distintos idiomas.
- Procesamiento multilingüe de gráficos en en, de, fr, es, it, pt, ja, zh, ar y ru.
- Comprensión de gráficos de barras, líneas, sectores y otros formatos habituales de visualización de datos (según la naturaleza del dataset sintético de entrenamiento).
- Ejecución en navegador mediante transformers.js y ONNX Runtime Web, con bundle cuantizado q8.
- Inferencia local en CPU/GPU de consumo gracias a su tamaño reducido.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; el modelo está especializado en una única tarea de extracción.

## Casos de uso

- Digitalización de informes financieros: extraer tablas de gráficos en PDF o imágenes de informes trimestrales para alimentar hojas de cálculo o bases de datos, aprovechando la preservación del formato numérico local.
- Pipelines de RAG sobre documentos: convertir gráficos incrustados en Markdown tabular para que un LLM posterior pueda razonar sobre los datos sin necesidad de un modelo multimodal grande.
- Automatización de cuadros de mando: procesar capturas de paneles de BI y volcar sus series de datos a CSV o Markdown para su análisis posterior.
- Análisis de prensa y publicaciones científicas: extraer datos de gráficos en artículos multilingües (incluido árabe, japonés o chino) para revisiones sistemáticas o meta-análisis.
- Herramientas de accesibilidad: generar descripciones tabulares de gráficos para lectores de pantalla y usuarios con discapacidad visual.
- Aplicaciones web sin backend: usar el bundle ONNX q8 con transformers.js para ofrecer conversión de gráficos a tabla directamente en el navegador, sin enviar imágenes a un servidor.
- Extracción de datos en entornos con recursos limitados: desplegar el modelo en dispositivos de borde o portátiles sin GPU dedicada, dado su tamaño de 258M de parámetros.
- Normalización de datos multilingües: procesar gráficos en distintos idiomas dentro de una misma organización con un único modelo en lugar de varios especializados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). La métrica principal es DePlot Key-First RMS-F1 con tau=0,10; se incluyen también la variante estricta con preservación de título y, cuando está disponible, el F1 numérico.

| Dataset (slice) | DePlot F1 locale-aware | DePlot F1 estricto | F1 numérico |
|---|---|---|---|
| ChartQA (EN, N=200) | 67,88 | 45,32 | 88,60 (tau=0,05) |
| ChartX (EN, N=150) | 56,97 | 37,03 | no disponible |
| PolyChartQA-Blind (EN, N=50) | 53,38 | 46,78 | no disponible |
| PolyChartQA-Blind (FR, N=50) | 54,90 | 49,16 | no disponible |
| PolyChartQA-Blind (ES, N=50) | 49,31 | 43,00 | no disponible |
| PolyChartQA-Blind (JA, N=50) | 49,80 | 46,15 | no disponible |
| PolyChartQA-Blind (RU, N=50) | 48,49 | 42,70 | no disponible |
| PolyChartQA-Blind (ZH, N=50) | 45,36 | 41,95 | no disponible |
| PolyChartQA-Blind (AR, N=50) | 26,85 | 24,52 | no disponible |

El rendimiento es notablemente inferior en árabe (26,85) que en el resto de idiomas, lo que sugiere una cobertura de entrenamiento desigual. No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp16 para los 257,5M de parámetros (aproximadamente 0,5 GB de pesos); el bundle ONNX q8 ocupa 360,18 MB.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en GPU de consumo: sí, en todas las GPU con al menos 2 GB de VRAM; incluso en CPU y en el navegador.
- Opciones de despliegue: transformers (Python), ONNX Runtime, ONNX Runtime Web, transformers.js, y servidores compatibles con la pipeline image-text-to-text (vLLM y TGI no están confirmados para esta arquitectura en la información disponible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chart-to-table-multilingual-small | 257,5M | no disponible | Chart-to-table multilingüe | Apache-2.0 | Hugging Face, ONNX, navegador |
| ibm-granite/granite-docling-258M (base) | 258M | no disponible | Document understanding | Apache-2.0 | Hugging Face |
| Google DePlot | no disponible | no disponible | Chart-to-table (EN) | no disponible | Referencia académica |
| Modelos VLM generalistas de mayor tamaño | >2B | variable | Multitarea | variable | Hugging Face |

La comparación directa con DePlot y con modelos generalistas no está disponible con datos numéricos en la información proporcionada. El modelo base granite-docling-258M es la referencia más cercana en arquitectura y tamaño, pero no se han publicado métricas comparativas entre ambos en esta ficha.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El rendimiento en árabe es sustancialmente inferior al resto de idiomas (26,85 frente a 45-68 en otros), lo que limita su uso en ese idioma.
- El entrenamiento se basa exclusivamente en datos sintéticos generados de forma programática; el rendimiento en gráficos reales con ruido, estilos atípicos o baja resolución puede degradarse.
- No se documentan el número de tokens de entrenamiento ni la composición detallada del dataset, lo que dificulta evaluar la cobertura de dominios.
- Riesgo de alucinación en valores numéricos y etiquetas de ejes, especialmente en gráficos densos o con leyendas ambiguas.
- El autor advierte que la superposición de preentrenamiento heredada del checkpoint upstream de IBM no está verificada más allá de la model card de IBM.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero conviene revisar las condiciones del modelo base.
- No se documenta soporte de tool calling ni de razonamiento multi-paso; el modelo está especializado en una única tarea.
- La longitud de contexto no está disponible, lo que impide planificar el procesamiento de gráficos con muchas series o leyendas extensas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/northlight-ai/chart-to-table-multilingual-small
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-258M
- Demo en el navegador: https://huggingface.co/spaces/northlight-ai/chart-to-table-demo
- Perfil del autor: https://huggingface.co/pankajmlai
- Organización Northlight: https://huggingface.co/northlight-ai
- Dataset ChartQA: https://huggingface.co/datasets/vis-nlp/ChartQA
- Dataset ChartX: https://huggingface.co/datasets/InternScience/ChartX
- Dataset PolyChartQA: https://huggingface.co/datasets/Mike33/PolyChartQA
