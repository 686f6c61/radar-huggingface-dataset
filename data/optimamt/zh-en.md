# OptimaMT/zh-en

## Resumen

OptimaMT/zh-en es un modelo de traducción automática chino-inglés derivado de Xenova/opus-mt-zh-en, que a su vez es una exportación a ONNX del modelo OPUS-MT de la Universidad de Helsinki. Se distribuye como un reemplazo directo (drop-in) del modelo base: mismos pesos y mismos tokens de salida, pero con un decodificador fusionado reconstruido que reduce el consumo de memoria y acelera la inferencia en ONNX Runtime.

La modificación es puramente a nivel de grafo: se reconstruye únicamente el fichero `onnx/decoder_model_merged_quantized.onnx`, moviendo la proyección de salida del decodificador fuera de sus dos ramas. El resto de ficheros son idénticos byte a byte al original. Con `disable_quant_qdq = 1` se obtiene un modo rápido de ONNX Runtime que, según el autor, es entre 2,3 y 2,5 veces más rápido y consume aproximadamente la mitad de memoria.

Es relevante para despliegues ligeros en navegador, escritorio o CPU sin GPU, donde el coste de memoria y la latencia importan. Forma parte de una colección de 51 pares de traducción bajo la misma receta, y se usa en producción en la aplicación de escritorio OpenCircle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, familia OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (q8 en el ejemplo de uso); fichero `decoder_model_merged_quantized.onnx` |
| Idiomas soportados | chino (zh) y ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (transformers.js) |
| Vocabulario | 65.001 tokens |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Xenova/opus-mt-zh-en (revision `39d480d52a9e`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de la familia Marian, la arquitectura empleada por OPUS-MT de la Universidad de Helsinki. No se dispone de información sobre el número de parámetros totales ni sobre el volumen o composición del dataset de entrenamiento original en la información proporcionada.

La innovación de esta variante es de ingeniería de despliegue, no de entrenamiento: se ha reconstruido el decodificador fusionado cuantizado moviendo la proyección de salida fuera de sus dos ramas (cambio solo de grafo), y se aprovecha el modo rápido de ONNX Runtime mediante `disable_quant_qdq = 1`. Según el autor, esto produce las mismas traducciones que el original con BLEU 22,34 y chrF 52,63 en FLORES-200 devtest (1.012 frases, decodificación greedy). Los pesos no se han reentrenado ni ajustado.

## Capacidades

- Traducción de texto de chino a inglés, tarea única del pipeline `translation`.
- Generación determinista con decodificación greedy según la evaluación reportada.
- Inferencia en CPU mediante ONNX Runtime y en JavaScript vía transformers.js.
- Ejecución con cuantización q8 y opciones de sesión específicas para el modo rápido.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al par zh-en.

## Casos de uso

- Traducción en el navegador: con transformers.js y el dtype q8, el modelo puede ejecutarse del lado del cliente sin enviar texto a un servidor, útil para privacidad en aplicaciones web de traducción.
- Traducción de pantalla en escritorio: es el caso real de OpenCircle, que traduce texto en pantalla en Windows y Linux; el bajo consumo de memoria (266-290 MiB tras la carga) lo hace viable en equipos sin GPU.
- Procesamiento por lotes en CPU: pipelines de localización que traducen grandes volúmenes de texto chino a inglés en servidores sin acelerador, aprovechando el modo rápido de ONNX Runtime.
- Preprocesado de datos: traducción de corpus chinos a inglés antes de tareas posteriores de análisis, indexación o búsqueda.
- Aplicaciones de escritorio integradas: traducción de subtítulos, documentación o interfaces en herramientas nativas ligeras.
- Prototipado rápido: validación de flujos de traducción zh-en en entornos JavaScript o Python con dependencias mínimas (onnxruntime, sentencepiece, numpy).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| FLORES-200 devtest (1.012 frases), BLEU | 22,34 |
| FLORES-200 devtest (1.012 frases), chrF | 52,63 |
| Modo | Greedy, mismas traducciones que el original |

Memoria tras la carga (según el autor):

| Configuracion | Linux | Windows |
|---|---:|---:|
| `disable_quant_qdq = 1` | 544 → 290 MiB (-47 %) | 518 → 266 MiB (-49 %) |
| Valores por defecto de ONNX Runtime | 290 → 226 MiB (-22 %) | 202 → 171 MiB (-16 %) |

Medido con ONNX Runtime 1.31.1, CPU, 4 hilos. El autor reporta una aceleración de 2,3 a 2,5 veces en modo rápido. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para CPU. Memoria tras la carga de 266-290 MiB en modo rápido y 171-226 MiB con los valores por defecto.
- GPU: no requerida; no se documentan requisitos de GPU.
- Cabe en cualquier equipo de consumo: el tamaño del repositorio es de 0,1 GB.
- Despliegue: transformers.js (`@huggingface/transformers`), ONNX Runtime, y script Python con onnxruntime, sentencepiece y numpy.
- Latencia y throughput: no se proporcionan cifras absolutas; solo la aceleración relativa de 2,3-2,5 veces respecto al original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| OptimaMT/zh-en | no disponible | no disponible | zh, en | CC BY 4.0 | ONNX |
| Xenova/opus-mt-zh-en | no disponible | no disponible | zh, en | CC BY 4.0 | ONNX |
| Helsinki-NLP/opus-mt-zh-en | no disponible | no disponible | zh, en | CC BY 4.0 | safetensors/PyTorch |

Respecto a Xenova/opus-mt-zh-en, la diferencia es el decodificador fusionado reconstruido: mismas traducciones y licencia, con menor memoria y mayor velocidad en modo rápido. Respecto al OPUS-MT original de Helsinki-NLP, este último se distribuye en formato PyTorch y no incluye la optimización de ONNX Runtime.

## Limitaciones y advertencias

- Solo traduce de chino a inglés; no cubre la dirección inversa ni otros pares.
- Alucinación y errores de traducción propios de un modelo Marian de tamaño moderado, especialmente en dominios especializados o texto ambiguo.
- No se dispone de información sobre sesgos específicos del modelo en la documentación proporcionada.
- La licencia CC BY 4.0 permite uso comercial con atribución; es necesario citar a OPUS-MT (Universidad de Helsinki), la exportación de Xenova y la modificación de OptimaMT.
- La optimización depende de la opción `disable_quant_qdq = 1` de ONNX Runtime; con los valores por defecto la ganancia es menor.
- Solo se reconstruye el decodificador fusionado cuantizado; el resto de ficheros son idénticos al original, por lo que cualquier limitación del modelo base se mantiene.
- No se documentan límites de longitud de contexto; conviene validar secuencias largas antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OptimaMT/zh-en
- Modelo base: https://huggingface.co/Xenova/opus-mt-zh-en
- OPUS-MT original: https://huggingface.co/Helsinki-NLP/opus-mt-zh-en
- Repositorio OptimaMT: https://github.com/AmerAlreyahi/OptimaMT
- Colección de 51 pares: https://huggingface.co/collections/OptimaMT/optimamt-lighter-opus-mt-onnx-models-6af228dc9cd91f015e56e869
- Informe del método: https://github.com/AmerAlreyahi/OptimaMT/blob/main/REPORT.md
- Resultados interactivos: https://huggingface.co/spaces/OptimaMT/results
- Script de traducción: https://github.com/AmerAlreyahi/OptimaMT/blob/main/scripts/translate.py
- OpenCircle: https://github.com/AmerAlreyahi/OpenCircle
