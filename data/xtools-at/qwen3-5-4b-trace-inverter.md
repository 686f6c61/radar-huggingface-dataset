# xtools-at/Qwen3.5-4B-Trace-Inverter

## Resumen

Qwen3.5-4B-Trace-Inverter es un modelo experimental de 4.000 millones de parámetros, publicado por el usuario xtools-at, especializado en una tarea concreta: la inversión de trazas de razonamiento. Dado un problema, una respuesta final conocida y una o varias «burbujas» de razonamiento comprimidas, el modelo reconstruye una traza de razonamiento sintética detallada y plausible que conduce a esa respuesta. El modelo está construido como un adaptador sobre el checkpoint xtools-at/Qwen3.5-4B-MultiDistill-3xMerge-UNCENSORED-heretic, no como un fine-tune directo del modelo de referencia de Jackrong.

La relevancia de este checkpoint es metodológica: se enmarca en la línea de investigación sobre la reconstrucción de cadenas de pensamiento a partir de resúmenes visibles, documentada en el artículo arXiv:2603.07267 («How to Steal Reasoning Without Reasoning Traces»). A diferencia de la variante NoBubble, este modelo está condicionado por burbujas de razonamiento, que forman parte obligatoria de la entrada. No es un modelo de propósito general, sino una herramienta para investigación y generación de datos sintéticos de supervisión.

La información pública disponible es escasa: no se publican datos de benchmarks, idiomas soportados ni configuración de arquitectura más allá de la familia Qwen3.5 y el tamaño de 4B. El repositorio ocupa 0,2 GB y no registra descargas ni «likes» en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (detalles internos no disponibles) |
| Parametros totales | 4B (según nombre del modelo; desglose no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la model card no especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador sobre modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la familia Qwen3.5, en concreto sobre el checkpoint xtools-at/Qwen3.5-4B-MultiDistill-3xMerge-UNCENSORED-heretic, con una relación de adaptador declarada (`base_model_relation: adapter`). No se detalla en la información disponible la arquitectura interna (número de capas, cabezas de atención, tipo de atención, ni si emplea decodificación especulativa u otras optimizaciones). Tampoco se especifica el número de tokens de entrenamiento ni la composición del dataset de preentrenamiento del modelo base.

El entrenamiento del adaptador utiliza 11.100 entradas de entrenamiento y 555 de evaluación procedentes de dos datasets: Jackrong/Claude-opus-4.6-TraceInversion-9000x (unas 8,67 mil filas) y Jackrong/Claude-opus-4.7-TraceInversion-5000x (unas 4,76 mil filas). Los campos clave se remapearon y convirtieron al dataset xtools-at/trace-inversion-opus-synthetic. La tarea de entrenamiento es la inversión de trazas: reconstruir una cadena de pensamiento plausible a partir de un problema, una respuesta final y burbujas de razonamiento comprimidas, respetando el orden lógico de las burbujas. No se indica si se aplicó RLHF, DPO u otra etapa de alineamiento.

## Capacidades

- Generación de trazas de razonamiento sintéticas condicionadas por burbujas de razonamiento comprimidas.
- Expansión de resúmenes de razonamiento en cadenas de pensamiento detalladas, manteniendo el orden lógico de las burbujas.
- Generación de texto conversacional (pipeline `text-generation`).
- Salida estructurada en un bloque delimitado por etiquetas think.
- Condicionamiento por respuesta final: el modelo usa la respuesta proporcionada como restricción de la traza generada.
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión, audio ni multilingüismo.

## Casos de uso

- Generación de datos sintéticos de supervisión: el modelo expande burbujas de razonamiento comprimidas en trazas completas que pueden servir como borradores para ajuste supervisado (SFT) posterior, siempre tras filtrado y verificación manual.
- Investigación en inversión de trazas: permite estudiar hasta qué punto es posible reconstruir cadenas de pensamiento a partir de resúmenes visibles, en línea con el artículo arXiv:2603.07267.
- Auditoría de explicaciones: dado un problema, una respuesta y un resumen de razonamiento, el modelo produce una traza candidata que un investigador puede comparar con la explicación original para detectar inconsistencias.
- Construcción de datasets de razonamiento para dominios concretos: a partir de problemas y respuestas ya validados, se generan trazas candidatas que luego se revisan antes de incorporarlas a un corpus de entrenamiento.
- Evaluación de modelos de razonamiento: las trazas generadas pueden usarse como material de contraste para medir la fidelidad de explicaciones producidas por otros sistemas.
- Docencia y divulgación técnica: reconstrucción de pasos intermedios plausibles para ilustrar cadenas de razonamiento en problemas matemáticos o lógicos, con la advertencia de que la traza es sintética y no verificada.
- Prototipado de pipelines de destilación: el modelo actúa como generador de trazas candidatas en un flujo de destilación de conocimiento hacia modelos más pequeños, sujeto a verificación posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 4B en precisión completa (FP16/BF16) se suele requerir del orden de 8-10 GB de VRAM, y en cuantizaciones de 4 bits del orden de 3-4 GB; estos valores son estimaciones generales para modelos de ese tamaño y no cifras publicadas por el autor.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por el tamaño del modelo (4B) es plausible en GPU de consumo con cuantización, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: la model card indica usar las clases de procesador y modelo de Qwen3.5 y su plantilla de chat para la inferencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xtools-at/Qwen3.5-4B-Trace-Inverter | 4B | No disponible | Inversión de trazas condicionada por burbujas | Apache 2.0 | Hugging Face |
| Jackrong/Trace-Inverter-4B | 4B (según nombre) | No disponible | Inversión de trazas condicionada por burbujas (referencia) | No disponible | Hugging Face |
| amkkk/Trace-Inverter-4B-NoBubble | 4B (según nombre) | No disponible | Inversión de trazas sin burbujas en el prompt | No disponible | Hugging Face |

Los tres modelos comparten la misma tarea y, en el caso de las dos variantes de xtools-at y amkkk, los mismos datasets de origen. La diferencia principal es que el modelo de xtools-at y el de Jackrong esperan burbujas de razonamiento en la entrada, mientras que la variante NoBubble las elimina del prompt de inferencia. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Las trazas generadas son reconstrucciones sintéticas, no el razonamiento privado original de Claude ni de ningún otro modelo fuente; deben etiquetarse como sintéticas.
- El modelo está condicionado por la respuesta final: puede producir una explicación convincente para una respuesta incorrecta.
- Requiere burbujas de razonamiento en la entrada; omitirlas queda fuera del diseño previsto y puede degradar la calidad.
- Riesgo de alucinación en pasos intermedios: es necesario verificar cálculos, ejecutar código y comprobar afirmaciones antes de reutilizar las trazas como supervisión.
- Uso previsto de investigación: no debe usarse como prueba de corrección ni para decisiones de alto impacto en ámbitos médico, legal o financiero.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto, lo que limita la evaluación de riesgos en producción.
- La licencia del adaptador es Apache 2.0, pero deben respetarse también los términos del modelo base y de los datasets de origen al usar o redistribuir las salidas.
- El modelo se declara como adaptador sobre un checkpoint base con la etiqueta «UNCENSORED-heretic»; conviene revisar las implicaciones de ese modelo base antes de un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xtools-at/Qwen3.5-4B-Trace-Inverter
- Modelo base: https://huggingface.co/xtools-at/Qwen3.5-4B-MultiDistill-3xMerge-UNCENSORED-heretic
- Modelo de referencia: https://huggingface.co/Jackrong/Trace-Inverter-4B
- Variante sin burbujas: https://huggingface.co/amkkk/Trace-Inverter-4B-NoBubble
- Dataset convertido: https://huggingface.co/datasets/xtools-at/trace-inversion-opus-synthetic
- Dataset de origen 1: https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x
- Dataset de origen 2: https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x
- Artículo: https://huggingface.co/papers/2603.07267 (arXiv:2603.07267, Zhang, Morris y Shmatikov, 2026)
