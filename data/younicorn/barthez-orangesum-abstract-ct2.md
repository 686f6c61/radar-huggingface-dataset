# Younicorn/barthez-orangesum-abstract-CT2

## Resumen

barthez-orangesum-abstract-CT2 es una conversión a CTranslate2 del modelo moussaKam/barthez-orangesum-abstract, un modelo de resumen abstractivo en francés basado en la arquitectura BARThez (BART adaptado al francés). Lo publica el usuario Younicorn en Hugging Face con licencia Apache 2.0 y no aporta entrenamiento nuevo: se trata exclusivamente de una reempaquetado de los pesos originales en formato CTranslate2 para su uso con la librería homónima.

El modelo resuelve la tarea de generación de resúmenes abstractivos de documentos en francés, especialmente en el dominio de noticias y textos periodísticos, que es el corpus con el que se entrenó el modelo original (OrangeSum). Su relevancia es práctica: ofrece una versión optimizada para inferencia en CPU y GPU mediante CTranslate2, con dos variantes de precisión almacenadas (float16 e int8_float16) que permiten elegir el tipo de cómputo en el momento de la carga.

El repositorio ocupa 0,4 GB y contiene dos carpetas: float16 (283 MB) e int8_float16 (146 MB). No se dispone de información sobre parámetros totales, longitud de contexto ni idiomas soportados más allá de lo que se deduce del modelo base, por lo que esos datos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo BART (BARThez, adaptación al francés) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (esta última para CPU Intel) |
| Idiomas soportados | no disponible (el modelo base está orientado al francés) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas float16 e int8_float16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es BARThez, una adaptación de BART al francés desarrollada por moussaKam. BART es un transformer encoder-decoder con preentrenamiento mediante denoising (corrupción y reconstrucción de texto), y BARThez aplica ese esquema sobre corpus en francés. El modelo original barthez-orangesum-abstract se afina para resumen abstractivo sobre el corpus OrangeSum, compuesto por artículos periodísticos en francés y sus resúmenes.

Esta ficha corresponde únicamente a la conversión a CTranslate2: no se ha realizado entrenamiento adicional ni ajuste fino por parte de Younicorn. La conversión almacena dos variantes de precisión y permite seleccionar el tipo de cómputo en la carga, de modo que la carpeta float16 puede cargarse como float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 o int16 (esta última orientada a CPU Intel), mientras que int8_float16 ocupa la mitad y se carga como tipos int8. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de resúmenes abstractivos de textos en francés, principalmente de carácter periodístico.
- Generación de texto condicionada (encoder-decoder), útil para tareas de seq2seq.
- Inferencia optimizada mediante CTranslate2, con selección del tipo de cómputo en la carga.
- Ejecución en CPU (incluida la opción int16 para CPUs Intel) y en GPU.
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se ha documentado soporte multilingüe más allá del francés del modelo base.
- No se ha documentado modo thinking, visión ni audio.

## Casos de uso

- Resumen automático de noticias en francés: el modelo recibe un artículo periodístico y genera un resumen abstractivo, aprovechando el ajuste sobre OrangeSum.
- Generación de resúmenes en pipelines de procesamiento por lotes: al estar en formato CTranslate2, se puede integrar en servicios de inferencia que carguen la variante int8_float16 para reducir memoria y latencia.
- Síntesis de boletines y newsletters: condensar varios artículos en un resumen breve para su envío automatizado.
- Preprocesado de corpus documentales: reducir documentos largos a resúmenes antes de indexarlos en un sistema de búsqueda o RAG.
- Despliegue en CPU sin GPU: la variante int16 permite ejecutar el modelo en servidores Intel sin acelerador dedicado.
- Prototipado de aplicaciones de PLN en francés: punto de partida para evaluar resumen abstractivo antes de invertir en modelos mayores.
- Generación de resúmenes en entornos con restricciones de memoria: la carpeta int8_float16 (146 MB) cabe en dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el tamaño de los pesos (283 MB en float16, 146 MB en int8_float16) sugiere un consumo de memoria muy bajo, aunque no se especifica la VRAM exacta.
- GPU recomendadas: no disponibles; por el tamaño, cualquier GPU con al menos unos pocos GB de memoria libre debería poder alojar los pesos.
- GPU de consumo: previsiblemente cabe en GPUs de consumo, pero no se dispone de confirmación oficial.
- Opciones de despliegue: CTranslate2 (librería nativa), con selección de tipo de cómputo en la carga; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| barthez-orangesum-abstract-CT2 | no disponible | no disponible | Apache 2.0 | CTranslate2 | Conversión del modelo base |
| moussaKam/barthez-orangesum-abstract | no disponible | no disponible | no disponible | PyTorch (safetensors/bin) | Modelo original del que se deriva |
| Otros modelos de resumen en francés | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos |

## Limitaciones y advertencias

- Es una conversión de pesos, no un modelo entrenado desde cero: hereda todas las limitaciones del modelo base barthez-orangesum-abstract.
- El dominio principal es el periodismo en francés; el rendimiento en otros dominios o idiomas no está documentado.
- Riesgo de alucinación inherente a los modelos generativos de resumen: puede introducir información no presente en el texto fuente.
- No se han documentado sesgos específicos, pero el modelo base puede reflejar sesgos de su corpus de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- No se documentan garantías de calidad para producción ni evaluaciones reproducibles.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/barthez-orangesum-abstract-CT2
- Modelo base: https://huggingface.co/moussaKam/barthez-orangesum-abstract
- Librería CTranslate2: no disponible en la información proporcionada
