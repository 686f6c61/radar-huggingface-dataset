# Younicorn/wav2vec2-large-xlsr-53-english-ONNX

## Resumen

Younicorn/wav2vec2-large-xlsr-53-english-ONNX es una conversión a formato ONNX del modelo de reconocimiento automático de voz jonatasgrosman/wav2vec2-large-xlsr-53-english, publicado por el usuario Younicorn. No se trata de un modelo entrenado desde cero, sino de una redistribución de los pesos originales en grafos ONNX optimizados para distintos niveles de precisión, lo que permite su despliegue en entornos donde el formato nativo de PyTorch no es viable.

El modelo base es un wav2vec2 de tipo large preentrenado con XLSR-53 (multilingüe) y afinado para inglés, con aproximadamente 317 millones de parámetros. Su tarea es el reconocimiento automático de voz (ASR): transcribir audio en inglés a texto. La relevancia de esta versión ONNX radica en que ofrece tres precisiones distintas (fp16, int16 y q8f16) en un único repositorio, con pesos externos adjuntos, de modo que cualquier programa que use ONNX Runtime puede cargarlos directamente.

La ficha se centra en las características de la conversión ONNX, ya que el autor no documenta detalles del entrenamiento original. El tamaño total del repositorio es de 1,3 GB y la licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + atención, modelo base de jonatasgrosman/wav2vec2-large-xlsr-53-english) |
| Parámetros totales | no disponible (el modelo base wav2vec2-large ronda los 317 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada dependiente de la longitud del audio) |
| Tipos de cuantización | fp16, int16 (A16W8), q8f16 (8 bits pesos, cómputo fp16) |
| Idiomas soportados | inglés (modelo afinado para inglés; el preentrenamiento XLSR-53 es multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos `.onnx` con pesos externos `.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es wav2vec2, un modelo de reconocimiento de voz que combina un extractor de características convolucional con un transformer de atención. El modelo base fue preentrenado con XLSR-53 (multilingüe, 53 idiomas) y posteriormente afinado para inglés por jonatasgrosman. No se dispone de información sobre el número de tokens de audio, la composición del dataset de afinado ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta conversión no lo detalla.

La innovación de esta publicación es exclusivamente la conversión a ONNX: se generan grafos por componente y precisión (`onnx/{component}_{precision}.onnx`) con pesos externos, y se descartan las variantes que perdían calidad. El autor indica que los grafos float32 son la referencia a partir de la cual se construyen los demás y no se publican. Las precisiones publicadas son fp16 (pesos y cómputo float16), int16 (activaciones int16, pesos int8) y q8f16 (pesos de 8 bits, cómputo float16).

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés: transcripción de audio a texto.
- Alineación forzada (alignment) de audio y transcripción, según la métrica de calidad reportada sobre el dataset fleurs-en_us.
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, wasm y NPU.
- Despliegue con precisión reducida: fp16 para GPU/WebGPU, int16 para NPU y q8f16 para GPU/wasm.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es un modelo generativo de texto ni multimodal más allá del audio de entrada.

## Casos de uso

- Transcripción de reuniones y notas de voz en inglés: el modelo convierte audio en texto con un grafo ONNX q8f16 que ocupa 348 MB y puede ejecutarse en GPU o wasm, adecuado para aplicaciones web con transformers.js.
- Subtitulado automático de vídeo en inglés: la precisión fp16 (632 MB) ofrece una fidelidad del 99,66 % respecto a float32 en alineación, suficiente para generar subtítulos sincronizados.
- Despliegue en navegador: la variante q8f16 corre sobre wasm y WebGPU, lo que permite transcripción en cliente sin enviar audio a un servidor.
- Inferencia en NPU: la variante int16 (356 MB, A16W8) está pensada para aceleradores NPU, útil en dispositivos de borde con restricciones de energía.
- Alineación forzada para datasets de voz: el modelo puede alinear transcripciones con audio para construir corpus etiquetados, usando la métrica de alineación reportada.
- Integración en pipelines C++/C#: los grafos ONNX se cargan directamente en aplicaciones nativas sin dependencia de PyTorch, lo que simplifica el empaquetado en producción.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones solo para CPU. La calidad se mide como fidelidad a float32 (similitud coseno de salidas sobre entradas reales; 1 = idéntico) o con la métrica propia de la tarea (alineación fleurs-en_us).

| Precisión | Tamaño | Ejecuta en | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 632 MB | GPU, WebGPU | alineación fleurs-en_us: dentro del 99,66 % | 7,8 items/s | 1.253 MB |
| int16 | 356 MB | NPU | alineación fleurs-en_us: dentro del 98,75 % | no disponible | no disponible |
| q8f16 | 348 MB | GPU, wasm | alineación fleurs-en_us: dentro del 99,19 % | 7,5 items/s | 1.202 MB |

No se han publicado resultados de benchmarks estándar de ASR (WER sobre LibriSpeech, Common Voice, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 1.253 MB para fp16 y 1.202 MB para q8f16, medidos en RTX 4070 Ti.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 2 GB de VRAM para fp16/q8f16; la RTX 4070 Ti es la referencia medida. Para int16 se requiere hardware NPU.
- Cabe en GPU de consumo: sí, las variantes fp16 y q8f16 caben en GPUs de consumo con 2 GB o más de VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, wasm y NPU.
- Latencia y throughput: 7,8 items/s en fp16 y 7,5 items/s en q8f16 sobre RTX 4070 Ti; no hay datos para int16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/wav2vec2-large-xlsr-53-english-ONNX | no disponible (base ~317 M) | no disponible | 7,8 items/s fp16; fidelidad 99,66 % | Apache 2.0 | ONNX en HF |
| jonatasgrosman/wav2vec2-large-xlsr-53-english | ~317 M | no disponible | no disponible en esta ficha | Apache 2.0 | PyTorch en HF |
| whisper-large-v3 (referencia ASR) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con whisper-large-v3 no se puede completar con datos de la información proporcionada; se indica como referencia de categoría (ASR multilingüe) sin cifras verificadas.

## Limitaciones y advertencias

- Modelo especializado en inglés: no se garantiza un rendimiento adecuado en otros idiomas, aunque el preentrenamiento XLSR-53 sea multilingüe.
- Riesgo de alucinación en transcripciones: como todo modelo ASR, puede generar texto plausible en segmentos de audio ruidosos o silenciosos.
- Sesgos: no se documentan sesgos específicos; el modelo base puede reflejar sesgos de los datos de entrenamiento originales.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base jonatasgrosman/wav2vec2-large-xlsr-53-english.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la conversión a partir de ellos.
- Las variantes con pérdida de calidad fueron eliminadas; no se documenta qué variantes se descartaron ni sus métricas.
- Sin datos de benchmarks estándar de ASR (WER) en la información disponible; la calidad reportada es fidelidad a float32, no precisión absoluta de transcripción.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria del funcionamiento de los grafos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/wav2vec2-large-xlsr-53-english-ONNX
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-english
- ONNX Runtime: https://onnxruntime.ai/
- transformers.js: https://github.com/huggingface/transformers.js
