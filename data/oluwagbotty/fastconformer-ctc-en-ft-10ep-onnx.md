# oluwagbotty/fastconformer-ctc-en-ft-10ep-onnx

## Resumen

El modelo `fastconformer-ctc-en-ft-10ep-onnx` es una exportación a ONNX del modelo NeMo FastConformer CTC `oluwagbotty/fastconformer-ctc-en-ft-10ep`, un sistema de reconocimiento automático del habla (ASR) en inglés afinado sobre el corpus CDLI Non-Standard Speech Dataset (Centre for Digital Language Inclusion, UCL). Lo desarrolla el usuario de Hugging Face `oluwagbotty` y su propósito es empaquetar en un único grafo ONNX todo el pipeline de NeMo —front-end de audio, encoder y decoder— de forma que un dispositivo solo necesite `onnxruntime` para transcribir audio de 16 kHz mono.

La relevancia de esta ficha radica en su orientación práctica: elimina la dependencia del framework NeMo en producción y ofrece una variante int8 de 184 MB (frente a 486 MB en fp32) que mantiene una precisión prácticamente idéntica. El modelo padre está entrenado sobre habla inglesa no estándar de Ruanda, un dominio poco cubierto por los ASR comerciales, y la licencia CC-BY-4.0 permite uso comercial con atribución.

Arquitectura FastConformer con decodificación CTC, contexto de audio variable (no hay ventana fija de tokens, sino longitud de muestras de audio), entrenamiento de 10 épocas sobre el modelo base y exportación verificada contra NeMo con coincidencia greedy en 50 de 50 grabaciones de test. El repositorio no incluye los pesos originales de NeMo, solo los grafos ONNX y el vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (transformer convolucional) con cabeza CTC |
| Parametros totales | no disponible (repo de 0,7 GB; fp32 ONNX 486 MB, int8 184 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de duración variable; entrada `audio` float32 [1, samples] a 16 kHz |
| Tipos de cuantizacion | fp32 (por defecto) e int8 dinámica en matmuls (convoluciones en 32 bits) |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`, `model.int8.onnx`), vocabulario en `labels.json` |

## Arquitectura y entrenamiento

El modelo es un FastConformer, variante de Conformer optimizada para ASR que combina bloques de atención y convoluciones para capturar dependencias locales y globales con menor coste computacional. La cabeza de salida es CTC (Connectionist Temporal Classification), lo que permite alinear audio y texto sin segmentaciones previas y decodificar de forma greedy: se toma el token de mayor probabilidad por frame, se fusionan repeticiones y se eliminan los blancos. La exportación ONNX integra el front-end de audio de NeMo (extracción de features), el encoder y el decoder en un solo grafo; las entradas son `audio` (float32, [1, samples]) y `length` (int64, [1]), y las salidas son `log_probs` ([1, frames, tokens+blank]) y `frames`.

El modelo padre se afinó durante 10 épocas sobre el CDLI Non-Standard Speech Dataset (UCL, 2025), financiado por UK International Development a través del programa AT2030 con apoyo de Google.org. Las grabaciones se hicieron en Ruanda en 2026, en interiores con bajo ruido, mediante una app de tableta, a partir de descripciones libres de imágenes y frases leídas. El dataset (`cdli/rwandan_english_nonstandard_speech_v1.0`) tiene acceso restringido y no se distribuye en este repositorio. La verificación de la exportación reporta la misma salida greedy que NeMo en 50 de 50 grabaciones de test, con una diferencia máxima de log-probabilidad de 0,0074.

## Capacidades

- Reconocimiento automático del habla en inglés a partir de audio de 16 kHz mono.
- Transcripción con decodificación CTC greedy (no se documenta decodificación con modelo de lenguaje externo).
- Ejecución ligera mediante `onnxruntime` sin dependencia de NeMo ni de PyTorch.
- Variante int8 apta para cualquier build de CPU de onnxruntime (convoluciones en 32 bits).
- Salida de log-probabilidades por frame, lo que permite post-procesado o decodificación personalizada.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada multilingüe ni modo de razonamiento.

## Casos de uso

- Transcripción en dispositivos sin GPU: el grafo ONNX con solo `onnxruntime` permite desplegar ASR en tablets, Raspberry Pi o portátiles modestos, usando la variante int8 de 184 MB.
- Accesibilidad para hablantes de inglés no estándar: el modelo se afinó sobre habla de Ruanda con acentos no canónicos, por lo que sirve para subtitular contenido de comunidades desatendidas por ASR comerciales.
- Dictado por voz en aplicaciones de escritorio: la entrada directa de muestras float32 y la salida de log-probabilidades facilitan integrar el modelo en apps de toma de notas sin servidor.
- Pre-procesado de corpus de voz: generar transcripciones preliminares de grabaciones en inglés para su posterior revisión humana en proyectos de anotación.
- Investigación en ASR de bajo recurso: como baseline reproducible sobre el dataset CDLI, con métricas WER/CER publicadas y comparación fp32/int8.
- Prototipado rápido con `onnxruntime` en CI: el tamaño reducido del int8 permite incluir el modelo en pipelines de test automatizados de transcripción.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 200 grabaciones de test estratificadas (WER y CER en porcentaje):

| Modelo | WER | CER |
|---|---|---|
| `model.onnx` (fp32) | 27,0 | 17,3 |
| `model.int8.onnx` | 27,4 | 17,8 |

La diferencia de WER entre int8 y fp32 es de +0,4 puntos (intervalo del 95 %: -0,4 a +1,2), por lo que no hay pérdida clara. No se publican resultados de benchmarks estándar (LibriSpeech, Common Voice, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; el grafo fp32 ocupa 486 MB y el int8 184 MB, por lo que la huella en memoria es del orden de esas cifras más buffers de activación.
- GPU: no se especifica; al ser ONNX puede ejecutarse en CPU y, potencialmente, con proveedores de ejecución para GPU (CUDA/TensorRT) si se configuran.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño del grafo, aunque no se documentan pruebas en RTX 4090, etc.
- Despliegue: `onnxruntime` (CPU para int8); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a ASR ONNX).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `oluwagbotty/fastconformer-ctc-en-ft-10ep-onnx` | FastConformer CTC | en | CC-BY-4.0 | ONNX | Afinado sobre habla no estándar de Ruanda |
| `oluwagbotty/fastconformer-ctc-en-ft-10ep` (padre) | FastConformer CTC | en | CC-BY-4.0 | NeMo | Requiere framework NeMo |
| Whisper (OpenAI) | Transformer encoder-decoder | multilingüe | MIT | múltiples | Referencia general; no comparable en dominio no estándar |
| Wav2Vec2 / HuBERT CTC | Transformer CTC | multilingüe | varias | PyTorch/ONNX | Alternativas CTC clásicas |

No se dispone de comparativas numéricas directas con estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Pocos hablantes y condiciones estrechas: 9 hablantes de test, mayoría hombres jóvenes, grabaciones en interior silencioso; el rendimiento en niños, otras discapacidades, entornos ruidosos, audio telefónico o habla con cambio de código es desconocido.
- Objetivos verbatim: las repeticiones por tartamudeo se transcriben literalmente y el modelo puede o no reproducirlas; los bloqueos y prolongaciones no son visibles en el texto.
- Las frases leídas son más fáciles: aparecen en las transcripciones de entrenamiento, por lo que los resultados con descripciones de imágenes son la mejor guía para habla abierta.
- No usar para decisiones sobre personas: prohibido diagnosticar o evaluar condiciones del habla, identificar hablantes o para fines clínicos, legales o policiales; los términos de CDLI prohíben re-identificar hablantes y crear voces que imiten a una persona.
- Riesgo de alucinación y errores de transcripción: una transcripción incorrecta puede cambiar el significado; se recomienda mostrar el texto al hablante antes de actuar sobre él.
- Licencia CC-BY-4.0: permite uso comercial con atribución; el dataset CDLI tiene acceso restringido y no se puede redistribuir desde este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oluwagbotty/fastconformer-ctc-en-ft-10ep-onnx
- Modelo padre: https://huggingface.co/oluwagbotty/fastconformer-ctc-en-ft-10ep
- Dataset CDLI: https://huggingface.co/datasets/cdli/rwandan_english_nonstandard_speech_v1.0
- Centro de origen: Centre for Digital Language Inclusion, UCL (2025); no se proporciona URL directa en la información disponible.
