# rorticus/nb-wav2vec2-300m-bokmaal-int8-onnx

## Resumen

`rorticus/nb-wav2vec2-300m-bokmaal-int8-onnx` es una exportación a ONNX con cuantización dinámica a int8 del modelo `NbAiLab/nb-wav2vec2-300m-bokmaal-v2`, desarrollado originalmente por la Biblioteca Nacional de Noruega (NbAiLab). Se trata de un modelo wav2vec2 de aproximadamente 300 millones de parámetros entrenado para reconocimiento automático del habla (ASR) en noruego bokmål, reempaquetado aquí para su uso en tareas de alineamiento forzado (forced alignment) a nivel de palabra.

El propósito práctico del repositorio es obtener marcas temporales de palabras a partir de audio y su transcripción: el modelo emite logits CTC con una trama cada 20 ms, que se alinean contra el texto de referencia. La cuantización int8 reduce el peso del repositorio a unos 0,3 GB, lo que facilita el despliegue en entornos con recursos limitados mediante onnxruntime.

Es relevante para pipelines de subtitulado, anotación fonética y sincronización de transcripciones en noruego, donde el coste computacional y el tamaño del modelo importan. No obstante, se trata de un artefacto derivado, sin descargas ni validación publicada en el momento de redactar esta ficha, por lo que debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder, cabeza CTC) |
| Parámetros totales | aproximadamente 300 M (heredados del modelo base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio variable; trama de salida cada 20 ms) |
| Tipos de cuantización | int8 dinámica (onnxruntime `quantize_dynamic`) |
| Idiomas soportados | nb (bokmål), no |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (int8); `vocab.json` para el mapeo de caracteres |

## Arquitectura y entrenamiento

La arquitectura subyacente es wav2vec2, un modelo de representación auto-supervisada del habla compuesto por un extractor de características convolucional y un encoder transformer, al que se añade una cabeza de clasificación CTC para la transcripción a nivel de carácter. El modelo base `NbAiLab/nb-wav2vec2-300m-bokmaal-v2` fue entrenado por la Biblioteca Nacional de Noruega sobre corpus de habla noruega bokmål; los detalles exactos de volumen de datos, composición del corpus y fases de ajuste no se recogen en la información disponible.

La contribución de este repositorio es puramente de empaquetado: exportación a ONNX y cuantización dinámica a int8 con `quantize_dynamic` de onnxruntime. La entrada es `input_values` en float32 con forma `[batch, samples]`, audio mono a 16 kHz normalizado a media cero y varianza unitaria por enunciado. La salida son logits CTC con una trama cada 20 ms; el fichero `vocab.json` mapea caracteres a identificadores, con `|` como separador de palabra y `[PAD]` como token en blanco. No se documentan innovaciones adicionales como decodificación especulativa ni atención lineal.

## Capacidades

- Reconocimiento automático del habla (ASR) en noruego bokmål mediante decodificación CTC.
- Alineamiento forzado (forced alignment) de audio y transcripción para obtener marcas temporales de palabra.
- Salida a nivel de carácter con resolución temporal de 20 ms por trama.
- Manejo de audio mono a 16 kHz con normalización por enunciado.
- Inferencia vía onnxruntime con pesos int8.
- Soporte multilingüe limitado a nb y no.
- No se documenta soporte de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Subtitulado sincronizado: dado un audio en bokmål y su transcripción, el modelo permite calcular los tiempos de inicio y fin de cada palabra para generar subtítulos alineados.
- Anotación de corpus lingüísticos: investigadores pueden obtener marcas temporales a nivel de palabra para estudios fonéticos o de duración silábica sin depender de servicios externos.
- Verificación de transcripciones: comparar los logits CTC con el texto de referencia ayuda a detectar desajustes entre audio y transcripción en conjuntos de datos.
- Búsqueda por palabra en archivos de audio: las marcas temporales permiten indexar y localizar fragmentos concretos de una grabación a partir de su transcripción.
- Pipelines de bajo consumo: la cuantización int8 y el formato ONNX permiten ejecutar el alineamiento en máquinas sin GPU dedicada mediante onnxruntime.
- Preprocesado para síntesis o doblaje: las duraciones por palabra obtenidas sirven para sincronizar voces generadas o para ajustar el ritmo en herramientas de doblaje.
- Evaluación de sistemas ASR: el alineamiento forzado permite comparar hipótesis de transcripción con la referencia temporal a nivel de palabra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con pesos int8 de aproximadamente 0,3 GB, la inferencia en CPU es viable y el consumo de memoria en GPU sería bajo.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de onnxruntime (por ejemplo, RTX 4090, A100, H100) podría ejecutar el modelo, aunque no hay datos de rendimiento publicados.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido del artefacto int8, aunque no se confirma en la información disponible.
- Opciones de despliegue: onnxruntime (CPU o GPU); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son adecuadas para este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| rorticus/nb-wav2vec2-300m-bokmaal-int8-onnx | ~300 M | no disponible | nb, no | apache-2.0 | ONNX int8 |
| NbAiLab/nb-wav2vec2-300m-bokmaal-v2 | ~300 M | no disponible | nb, no | apache-2.0 | safetensors/PyTorch |
| Modelos wav2vec2 multilingües (p. ej. XLS-R) | variable | no disponible | multilingüe | variable | PyTorch/ONNX |

La comparación directa con alternativas se limita al modelo base del que deriva; no se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Artefacto derivado sin descargas ni validación publicada; el rendimiento real no está contrastado.
- La cuantización int8 puede degradar ligeramente la precisión del alineamiento respecto al modelo en precisión completa.
- Solo cubre noruego bokmål (nb) y noruego (no); no es adecuado para otros idiomas.
- Requiere audio mono a 16 kHz normalizado por enunciado; entradas fuera de estas condiciones pueden producir resultados erróneos.
- Riesgo de alucinación y desajustes en la alineación con audio ruidoso, acentos marcados o transcripciones inexactas.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- No se documentan sesgos específicos; al tratarse de un modelo entrenado sobre corpus noruegos, puede reflejar sesgos de esos datos.
- No apto para tareas de generación de texto, tool calling ni agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rorticus/nb-wav2vec2-300m-bokmaal-int8-onnx
- Modelo base: https://huggingface.co/NbAiLab/nb-wav2vec2-300m-bokmaal-v2
- Organización NbAiLab en Hugging Face: https://huggingface.co/NbAiLab
