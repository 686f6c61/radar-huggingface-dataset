# subthx/ja-punct-onnx

## Resumen

ja-punct-onnx es una exportación ONNX del modelo AstroNier/japanese-punctuation-onnx, publicada por el usuario subthx para su uso en la herramienta de subtitulado subthx. Se trata de un modelo BERT a nivel de carácter, derivado de tohoku-nlp/bert-base-japanese-char-v3, especializado en una tarea muy concreta: predecir la puntuación de frontera de frase (cadena vacía, coma japonesa 、, punto japonés 。o signo de interrogación ？) para segmentar texto japonés en oraciones.

No es un modelo generativo ni un LLM conversacional. Su función es la de un componente auxiliar de preprocesado: dado un flujo de caracteres japoneses sin puntuación fiable (por ejemplo, transcripciones ASR o subtítulos), decide dónde termina una frase. El repositorio incluye dos exportaciones con eje de batch dinámico: una en fp16 orientada a CUDA y otra en int8 orientada a CPU, junto con un vocabulario de un carácter por token que elimina la dependencia de un tokenizador externo.

La relevancia es de nicho pero clara para pipelines de subtitulado y procesamiento de lengua japonesa: ofrece inferencia de baja latencia (del orden de milisegundos por frase) con un peso de repositorio de 0,3 GB y licencia Apache-2.0, lo que facilita su integración en producción sin coste de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT a nivel de caracter (transformer encoder), exportado a ONNX con eje de batch dinamico |
| Parametros totales | no disponible (modelo base BERT base; cifra exacta no publicada en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (dequantized fp16 para CUDA) e int8 (para CPU) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (punct.fp16.onnx, punct.int8.onnx) + vocab.txt |
| Clases de salida | 4: cadena vacia, 、, 。, ？ |
| Vocabulario | 1 caracter = 1 token (sin tokenizador externo) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo subyacente es tohoku-nlp/bert-base-japanese-char-v3, un BERT base que opera sobre caracteres japoneses en lugar de subpalabras, lo que resulta adecuado para una tarea de clasificación por posición de carácter como es la inserción de puntuación. Sobre esa base, AstroNier entrenó una cabeza de clasificación de cuatro clases (sin puntuación, coma, punto, interrogación) para la detección de fronteras de frase; subthx reexporta esos pesos a ONNX con eje de batch dinámico y dos precisiones.

No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en esta tarea). La innovación práctica del repositorio es de ingeniería de despliegue: exportación ONNX con batch dinámico, versiones fp16 e int8 y un vocabulario de un carácter por token que simplifica la integración al prescindir de un tokenizador externo.

## Capacidades

- Predicción de puntuación de frontera de frase en japonés con cuatro clases: ninguna, 、, 。y ？.
- Segmentación de texto japonés en oraciones (sentence-boundary splitting).
- Clasificación a nivel de carácter, adecuada para texto continuo sin puntuación (transcripciones, subtítulos).
- Inferencia ONNX con eje de batch dinámico, apta para procesar varias frases en paralelo.
- Dos variantes de precisión: fp16 para GPU CUDA e int8 para CPU.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni uso como agente.
- Capacidad multilingüe limitada al japonés.

## Casos de uso

- Subtitulado automático: el modelo inserta puntos y comas de frontera en transcripciones japonesas sin puntuar, permitiendo dividir el flujo en cues de subtítulo coherentes; es precisamente el uso para el que se publicó en subthx.
- Postprocesado de ASR: los sistemas de reconocimiento de voz japoneses suelen devolver texto sin puntuación; este modelo añade las fronteras de frase necesarias para legibilidad y para tareas posteriores de traducción o resumen.
- Segmentación previa a traducción automática: dividir correctamente en oraciones antes de enviar a un traductor mejora la calidad y evita cortes erróneos; el modelo actúa como paso previo barato.
- Indexación y búsqueda de texto: la segmentación por frases facilita la construcción de índices por oración y la recuperación de fragmentos en motores de búsqueda o sistemas RAG sobre corpus japoneses.
- Procesamiento por lotes en CPU: con la variante int8 y batch dinámico, se puede puntuar grandes volúmenes de texto en servidores sin GPU a un coste bajo.
- Pipelines de baja latencia en GPU: la variante fp16 permite puntuar en tiempo casi real dentro de un servicio de transcripción en directo.
- Limpieza de corpus para entrenamiento: normalizar la puntuación de datasets japoneses antes de usarlos en el ajuste de otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta cifras de latencia: aproximadamente 0,23 ms por cue con batch 32 en la variante fp16 (CUDA) y aproximadamente 3,5 ms por cue con batch 16 en la variante int8 (CPU).

## Requisitos de hardware

- VRAM estimada: muy baja; el modelo base es un BERT base y el repositorio completo ocupa 0,3 GB, por lo que la variante fp16 cabe holgadamente en cualquier GPU con unos pocos GB libres.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA para la variante fp16; no requiere A100 ni H100, una GPU de gama media es suficiente.
- GPU de consumo: sí, cabe en tarjetas consumer (por ejemplo, serie RTX 30/40) e incluso en GPUs de gama baja.
- CPU: la variante int8 está pensada para inferencia en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA); al ser ONNX puro, también puede servirse con otros runtimes compatibles con ONNX.
- Latencia y throughput: según la model card, unos 0,23 ms por cue en fp16 con batch 32 y unos 3,5 ms por cue en int8 con batch 16; el throughput escala con el batch dinámico.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| subthx/ja-punct-onnx | Puntuacion y segmentacion de frases | BERT a nivel de caracter (ONNX) | ja | Apache-2.0 | ONNX (fp16, int8) |
| AstroNier/japanese-punctuation-onnx | Puntuacion y segmentacion de frases | BERT a nivel de caracter (ONNX) | ja | Apache-2.0 | ONNX |
| tohoku-nlp/bert-base-japanese-char-v3 | Modelo base de representaciones | BERT a nivel de caracter | ja | no disponible en la informacion | safetensors / transformers |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación se limita a tarea, arquitectura, idioma, licencia y formato.

## Limitaciones y advertencias

- Modelo de nicho: solo realiza clasificación de puntuación; no genera texto ni responde a instrucciones.
- Entrenado exclusivamente para japonés; su uso con otros idiomas no es fiable.
- Riesgo de errores en fronteras ambiguas: la puntuación japonesa depende del contexto y el estilo, por lo que puede insertar o omitir comas y puntos de forma discutible.
- No se han publicado métricas de precisión ni de calidad en la información disponible, lo que dificulta estimar su fiabilidad en dominios distintos al de entrenamiento.
- La latencia declarada depende del hardware y del tamaño de batch; las cifras de la model card son orientativas y no verificables con los datos aportados.
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene conservar los avisos de atribución a AstroNier y Tohoku NLP.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción por terceros.
- Al ser una reexportación de un modelo de terceros, la calidad final depende del modelo original AstroNier/japanese-punctuation-onnx.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/subthx/ja-punct-onnx
- Modelo base: https://huggingface.co/AstroNier/japanese-punctuation-onnx
- Modelo base original de Tohoku NLP: https://huggingface.co/tohoku-nlp/bert-base-japanese-char-v3
- Proyecto subthx: https://github.com/kputuhuk/subthx
