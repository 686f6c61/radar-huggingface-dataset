# Sporer/sherpa-onnx-indic-conformer-600m-ctc-ne-int8

## Resumen

El modelo `sherpa-onnx-indic-conformer-600m-ctc-ne-int8` es una conversión a ONNX con cuantización int8 de la rama CTC del modelo multilingüe `ai4bharat/indic-conformer-600m-multilingual` de AI4Bharat, especializada en reconocimiento automático del habla (ASR) para nepalí. Lo publica el usuario Sporer como artefacto listo para su uso con el runtime sherpa-onnx, sin reentrenamiento: se toma el encoder original, se cuantiza dinámicamente a int8 y se "hornea" una máscara de vocabulario nepalí de 257 columnas en la cabeza CTC para que el modelo funcione como un CTC NeMo monolingüe estándar.

El problema que resuelve es la fricción de desplegar ASR multilingüe de 600M parámetros en entornos sin GPU: al empaquetar solo la rama CTC y cuantizar a int8, el resultado es un artefacto de 0,7 GB que se ejecuta en CPU con sherpa-onnx (versión 1.13.5 o superior). La arquitectura subyacente es un Conformer de 600M parámetros con decodificación CTC, derivado del modelo IndicConformer de AI4Bharat.

Es relevante para quien necesite transcripción de voz en nepalí en producción sobre hardware modesto, con licencia MIT y sin dependencias de frameworks pesados. El autor reporta en FLEURS un WER del 23,9% frente al 33,3% de un baseline Omnilingual 1B, aunque con un RTF de 1,047 en CPU, lo que indica decodificación en tiempo real ajustada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) con cabeza CTC, exportado a ONNX |
| Parametros totales | 600M (según el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana dependiente del chunking de sherpa-onnx) |
| Tipos de cuantizacion | int8 dinámica en el encoder |
| Idiomas soportados | nepalí (ne) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.int8.onnx` + `tokens.txt`) |

## Arquitectura y entrenamiento

El modelo base es un Conformer de 600M parámetros de AI4Bharat, diseñado para ASR multilingüe de lenguas índicas. La rama utilizada aquí es la CTC: un encoder Conformer que combina convoluciones y auto-atención, seguido de una proyección lineal que produce logits sobre el vocabulario. En esta conversión no hay reentrenamiento ni ajuste fino: el autor aplica cuantización dinámica a int8 sobre el encoder y restringe la cabeza CTC a las 257 columnas correspondientes al vocabulario nepalí, de modo que el artefacto resultante se comporta como un modelo CTC monolingüe de NeMo.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que estos detalles pertenecen al modelo base y no se reproducen en la model card. La innovación técnica destacable es el procedimiento de "bake" (`bake_ctc.py ne`) que fija la máscara de vocabulario en la cabeza CTC, permitiendo que sherpa-onnx lo cargue como un CTC NeMo convencional sin lógica multilingüe adicional.

## Capacidades

- Reconocimiento automático del habla (ASR) en nepalí, con salida de texto sin puntuación.
- Decodificación CTC greedy, adecuada para streaming y para procesamiento por lotes.
- Ejecución en CPU mediante sherpa-onnx, sin requisito de GPU.
- Modelo monolingüe: no realiza traducción ni detección de idioma.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio más allá de la entrada de voz para transcripción.
- Capacidad multilingüe limitada al nepalí (el vocabulario de otras lenguas del modelo base queda enmascarado).

## Casos de uso

- Transcripción de reuniones y notas de voz en nepalí: el modelo convierte audio en texto sobre CPU, lo que permite integrarlo en servidores sin GPU para actas y resúmenes posteriores.
- Subtitulado de contenido audiovisual en nepalí: al ejecutarse con sherpa-onnx en modo offline, se puede procesar por segmentos y generar subtítulos sin depender de servicios en la nube.
- Atención al cliente por voz en nepalí: transcripción de llamadas para su análisis, clasificación y registro en sistemas CRM, con la ventaja de la licencia MIT para uso comercial.
- Investigación lingüística y corpus de habla nepalí: generación de transcripciones a escala para estudios fonéticos o entrenamiento de modelos posteriores, con la advertencia de verificar el WER en el dominio concreto.
- Aplicaciones de accesibilidad: dictado y conversión de voz a texto para usuarios nepalíes en dispositivos de gama baja, gracias a la cuantización int8 y al bajo consumo de memoria.
- Despliegue en el borde (edge): integración en dispositivos embebidos o Raspberry Pi con sherpa-onnx, donde un modelo de 0,7 GB en int8 es viable frente a alternativas de mayor tamaño.
- Preprocesamiento de pipelines de datos: transcripción masiva de audio nepalí antes de tareas de NLP como búsqueda, resumen o moderación.

## Benchmarks y rendimiento

Evaluación reportada por el autor sobre un subconjunto de test de FLEURS (120 enunciados, 93 puntuados, sin dígitos), normalización NFKC + minúsculas + conversión traditional-to-simplified + eliminación de puntuación, sherpa-onnx 1.13.8, CPU, 4 hilos. La puntuación es 100 × (1 − métrica principal); para estas lenguas la métrica principal es el WER.

| Modelo | Score | WER | CER | RTF |
|---|---:|---:|---:|---:|
| Este modelo (int8) | 76,1 | 23,9% | 6,6% | 1,047 |
| Omnilingual 1B (baseline) | 66,7 | 33,3% | 7,9% | 0,802 |

Advertencia del autor: los datos de entrenamiento originales podrían incluir FLEURS, por lo que conviene verificar el rendimiento en audio fuera de dominio. El RTF cercano a 1,0 en CPU indica que la decodificación es más lenta que la de los modelos transducer comparados, atribuible al encoder de 600M parámetros.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; en GPU, el artefacto int8 de 0,7 GB requiere aproximadamente 1-2 GB de memoria.
- GPU recomendadas: no es necesario GPU; en caso de usarse, cualquier GPU con al menos 2 GB (GTX 1650, RTX 3050 en adelante) es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna; también en CPU sin aceleración.
- Opciones de despliegue: sherpa-onnx (versión 1.13.5 o superior, obligatorio), con API `OfflineRecognizer.from_nemo_ctc`; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput: RTF de 1,047 en CPU con 4 hilos según la evaluación del autor, es decir, aproximadamente tiempo real; el throughput escala con el número de hilos y la frecuencia de la CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (FLEURS ne) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (int8) | 600M | no disponible | 23,9% | MIT | Hugging Face |
| Omnilingual 1B (baseline) | 1B | no disponible | 33,3% | no disponible | no disponible |
| Modelo base IndicConformer 600M | 600M | no disponible | no disponible | MIT | Hugging Face (AI4Bharat) |

La comparación se limita a los datos publicados por el autor; no se dispone de resultados de otros sistemas ASR en nepalí en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación y errores de transcripción: el WER del 23,9% en FLEURS implica que aproximadamente una de cada cuatro palabras puede ser incorrecta en ese dominio.
- Sesgos: no se documentan sesgos específicos, pero al derivar de un modelo multilingüe entrenado con datos de AI4Bharat, puede heredar desequilibrios de representación dialectal o de género.
- Limitaciones de idioma: solo nepalí; el vocabulario de otras lenguas queda enmascarado y no se puede recuperar sin rehacer el "bake".
- Sin puntuación en la salida: el modelo no genera signos de puntuación, lo que exige postprocesado para textos legibles.
- Dependencia de versión: requiere sherpa-onnx 1.13.5 o superior; en 1.13.4 algunas frases decodifican a cadena vacía por un problema de cancelación en float32 durante la normalización por características.
- Riesgo de contaminación de benchmarks: los datos de entrenamiento originales podrían incluir FLEURS, por lo que el WER reportado podría estar optimista; se recomienda evaluar en audio propio.
- Licencia: MIT, lo que permite uso comercial, pero se debe mantener la atribución a AI4Bharat según la licencia del modelo base.
- Para producción: el RTF cercano a 1,0 en CPU limita el throughput; para cargas concurrentes conviene escalar horizontalmente o usar GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sporer/sherpa-onnx-indic-conformer-600m-ctc-ne-int8
- Modelo base: https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
- Modelo hermano en hindi: https://huggingface.co/Sporer/sherpa-onnx-indic-conformer-600m-ctc-hi-int8
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- AI4Bharat: https://ai4bharat.org/
