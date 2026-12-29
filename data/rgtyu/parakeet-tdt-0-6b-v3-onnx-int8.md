# Rgtyu/parakeet-tdt-0.6b-v3-onnx-int8

## Resumen

Parakeet TDT 0.6B v3 (ONNX int8) es una exportación cuantizada del modelo de reconocimiento automático del habla (ASR) nvidia/parakeet-tdt-0.6b-v3, desarrollado originalmente por NVIDIA. La versión publicada por el usuario Rgtyu convierte el checkpoint original a formato ONNX y lo cuantiza a int8 mediante el script de exportación de sherpa-onnx, sin reentrenamiento, ajuste fino ni cambios en la arquitectura o el vocabulario subyacentes.

El modelo resuelve el problema de transcripción de voz a texto y su relevancia radica en que, al estar en ONNX int8, reduce el peso en disco y los requisitos de memoria respecto al checkpoint original, lo que facilita su despliegue en entornos de inferencia en CPU o GPU con poca VRAM usando el runtime sherpa-onnx. Se compone de tres grafos separados, encoder.int8.onnx, decoder.int8.onnx y joiner.int8.onnx, más el fichero tokens.txt, lo que refleja la estructura típica de un modelo TDT (Token-and-Duration Transducer).

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, se publicó el 29 de diciembre de 2026 y no está afiliado ni respaldado por NVIDIA. No se dispone de información sobre el número de parámetros activos, los idiomas soportados ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) exportada a ONNX con grafos encoder, decoder y joiner |
| Parametros totales | 0,6 mil millones (según el nombre del modelo base, no confirmado en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (int8): encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx; tokens.txt |

## Arquitectura y entrenamiento

El modelo subyacente es nvidia/parakeet-tdt-0.6b-v3, un modelo de la familia Parakeet con arquitectura TDT (Token-and-Duration Transducer), una variante de los transducers que predice tanto el token de salida como su duración, lo que permite decodificar secuencias de audio de forma eficiente sin un modelo de lenguaje externo. La ficha de esta exportación confirma que se han mantenido sin cambios la arquitectura y el vocabulario del checkpoint original.

No se dispone de información en la documentación facilitada sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO ni innovaciones técnicas específicas del proceso de entrenamiento del modelo base. La única transformación aplicada en este repositorio es la exportación a ONNX y la cuantización a int8 mediante el script de sherpa-onnx, sin reentrenamiento ni ajuste fino.

## Capacidades

- Reconocimiento automático del habla (ASR): transcripción de audio a texto, la única tarea declarada en el pipeline (automatic-speech-recognition).
- Inferencia en formato ONNX int8, optimizada para ejecutarse en runtimes compatibles con sherpa-onnx.
- Grafos separados de encoder, decoder y joiner, lo que expone la estructura interna del transducer TDT.
- Uso de un vocabulario externo mediante tokens.txt, que permite adaptar o inspeccionar el mapa de tokens.
- Soporte de tool calling / function calling: no disponible (no es una capacidad de un modelo ASR).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible, la ficha no lista idiomas soportados.
- Capacidades especiales (modo de pensamiento, visión, audio adicional): no disponible.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo puede convertir audio grabado en texto dentro de un pipeline de ASR en servidor usando sherpa-onnx, y su tamaño de 0,6 mil millones de parámetros en int8 lo hace adecuado para despliegue en máquinas modestas.
- Subtitulado automático de vídeo: al ser un transcriptor de un solo paso con decoder integrado en el transducer, puede generar subtítulos con marcas temporales si el runtime lo soporta.
- Atención al cliente y transcripción de grabaciones: se puede integrar en un backend para procesar audio entrante y producir texto que alimente un sistema de búsqueda o análisis.
- Procesamiento por lotes en CPU: al estar en ONNX int8, es candidato para ejecutar transcripciones masivas sin GPU, por ejemplo en pipelines de ETL de audio.
- Evaluación y benchmarking de ASR: el formato ONNX permite comparar el rendimiento del modelo cuantizado frente al checkpoint original en distintos hardware y medir la pérdida de precisión por la cuantización.
- Integración en aplicaciones embebidas o de borde: el runtime sherpa-onnx está orientado a despliegues ligeros, lo que permite usar el modelo en dispositivos con poca memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha no incluye métricas de WER, MMLU ni de ningún otro tipo, ni comparaciones cuantitativas con el checkpoint original.

## Requisitos de hardware

- No se dispone de datos de VRAM, latencia ni throughput en la documentación proporcionada.
- Al tratarse de una cuantización int8 de un modelo de 0,6 mil millones de parámetros, se espera una huella de memoria inferior a la del checkpoint original, pero no se ha confirmado en la ficha.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el formato ONNX int8 permite ejecución en CPU, por lo que el modelo es candidato para hardware sin GPU.
- Opciones de despliegue: sherpa-onnx es el runtime explícitamente indicado en los tags y en el proceso de exportación; el uso de vLLM, llama.cpp, Ollama o TGI no está documentado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Rgtyu/parakeet-tdt-0.6b-v3-onnx-int8 | 0,6B (según nombre) | no disponible | CC BY 4.0 | ONNX int8 | Hugging Face, 0 descargas |
| nvidia/parakeet-tdt-0.6b-v3 | no confirmado | no disponible | CC BY 4.0 (según la ficha) | formato original no disponible | Hugging Face |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información proporcionada otros modelos comparables con datos suficientes para una comparación cuantitativa.

## Limitaciones y advertencias

- La cuantización int8 puede introducir pérdida de precisión respecto al checkpoint original en float; no se han publicado métricas que la cuantifiquen.
- No hay información sobre sesgos conocidos del modelo ni sobre el rango de acentos o dominios evaluados.
- La lista de idiomas soportados no está disponible en la ficha, por lo que no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación: no evaluado en la documentación disponible.
- Licencia: CC BY 4.0, permite uso comercial con atribución; el repositorio declara que no está afiliado ni respaldado por NVIDIA y se distribuye "as is" sin garantías.
- Uso en producción: el repositorio tiene 0 descargas y 0 likes, y no se han publicado benchmarks; se recomienda validar contra el checkpoint original antes de usarlo en producción.
- Al ser un modelo ASR, no soporta tool calling, agentes ni razonamiento multi-paso; las etiquetas think no aparecen en la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Rgtyu/parakeet-tdt-0.6b-v3-onnx-int8
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Sherpa-ONNX (repositorio): https://github.com/k2-fsa/sherpa-onnx
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
