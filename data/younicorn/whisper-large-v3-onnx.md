# Younicorn/whisper-large-v3-ONNX

## Resumen

whisper-large-v3-ONNX es una exportación a formato ONNX del modelo de reconocimiento automático del habla openai/whisper-large-v3, publicada por el usuario Younicorn. Reúne en un único repositorio los grafos ONNX de todos los componentes del modelo (encoder y decoder, incluida la variante merged del decoder) en varias precisiones, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente sin depender de PyTorch.

El modelo base, Whisper large-v3 de OpenAI, es un transformer encoder-decoder de aproximadamente 1550 millones de parámetros especializado en transcripción y traducción de voz, entrenado sobre cientos de miles de horas de audio multilingüe. Esta exportación no modifica la arquitectura ni el entrenamiento: se limita a convertir los pesos a ONNX y a ofrecer variantes cuantizadas (FP16, FP8 E4M3, 4 bits y 8 bits) con pesos externos en archivos `.onnx_data`.

Su relevancia práctica radica en que permite desplegar Whisper large-v3 en entornos donde PyTorch no está disponible o resulta pesado: aplicaciones web con WebGPU o WASM, servicios en C++ o C#, o inferencia acelerada en GPU de consumo. El autor publica métricas de WER, velocidad y memoria medidas en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29, lo que facilita elegir la precisión adecuada según el hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | Aproximadamente 1550 millones (modelo base openai/whisper-large-v3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (ventana de audio de 30 segundos propia de Whisper) |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), q4 (pesos 4 bits, computo float32), q4f16 (pesos 4 bits, computo float16), q8f16 (pesos 8 bits, computo float16) |
| Idiomas soportados | No disponibles en la model card; el modelo base Whisper large-v3 soporta transcripcion multilingue y traduccion al ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente a openai/whisper-large-v3: un transformer encoder-decoder que procesa espectrogramas Mel de audio de 30 segundos y genera tokens de texto. El encoder transforma el audio en representaciones y el decoder autoregresivo produce la transcripción, con tokens especiales para idioma, tarea (transcribir o traducir) y marcas de tiempo. El repositorio incluye los grafos por componente (`onnx/{component}_{precision}.onnx`), incluyendo el decoder fusionado (`decoder_model_merged`) en todas las precisiones excepto fp8.

No se ha realizado entrenamiento adicional en esta exportación: los pesos proceden del modelo base de OpenAI, entrenado con datos de audio multilingüe no detallados en la información proporcionada. La innovación técnica de este repositorio es la conversión y cuantización a ONNX: el autor indica que las variantes que perdían calidad o no aportaban ganancias fueron eliminadas, y que los grafos float32 de referencia no se publican. La fidelidad de fp8 respecto a float32 se mide con similitud coseno de 0,984 sobre entradas reales.

## Capacidades

- Transcripción automática de voz a texto en varios idiomas (el modelo base soporta multilingüe; la model card solo reporta evaluaciones en ingles y frances).
- Traducción de voz a texto en ingles (capacidad estándar de Whisper large-v3).
- Generación de marcas de tiempo en la transcripción (capacidad estándar de Whisper).
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, WebGPU y WASM.
- Inferencia en GPU con CUDA y TensorRT (precisión fp8), y en CPU con las variantes q4 y q8f16.
- No se mencionan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y llamadas en servidores sin PyTorch: cargando el grafo fp16 o q8f16 con ONNX Runtime en Python o C++, se obtienen transcripciones con marcas de tiempo sin instalar el stack de PyTorch, lo que reduce el tamaño de la imagen de despliegue.
- Aplicaciones web de dictado en el navegador: la variante q4f16 (979 MB) o q8f16 (1713 MB) puede ejecutarse con WebGPU o WASM mediante transformers.js, permitiendo transcripción local en el cliente sin enviar audio a un servidor.
- Subtitulado de vídeo en lote: el modo fp16 alcanza 11,5 veces tiempo real en GPU (RTX 4070 Ti), adecuado para procesar horas de material audiovisual generando transcripciones con timestamps.
- Servicio de transcripción en CPU para entornos sin GPU: la variante q4 (1085 MB) funciona a 1,0 vez tiempo real en un Intel i7-8700K con ONNX Runtime, suficiente para transcripción diferida o por lotes.
- Integración en aplicaciones de escritorio en C# o C++: los grafos ONNX se cargan directamente con ONNX Runtime, lo que permite incrustar transcripción en herramientas nativas de Windows o Linux sin dependencias de Python.
- Pipelines de accesibilidad y análisis de contenidos: transcripción de audio para generar índices de búsqueda o resúmenes posteriores, usando la variante fp8 en TensorRT para maximizar el rendimiento en GPU NVIDIA.
- Evaluación comparativa de precisiones: el repositorio permite medir el compromiso entre WER, velocidad y memoria de cada cuantización en el hardware propio antes de fijar una configuración de producción.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29). La fidelidad es la similitud coseno frente al grafo float32 sobre entradas reales (1 = idéntico); menor WER es mejor. La memoria es la del proceso en carga ligera.

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 3.089 MB | GPU, CPU, WebGPU, WASM | fleurs-en WER 6,72 %; fleurs-fr WER 3,52 %; long-fr WER 8,15 % | 11,5x tiempo real (GPU) | 5.275 MB |
| fp8 | 648 MB | TensorRT, CUDA | fidelidad a float32: 0,984 | no medida | no medida |
| q4 | 1.085 MB | CPU, WASM | fleurs-en WER 4,88 %; fleurs-fr WER 4,17 %; long-fr WER 7,62 % | 1,0x tiempo real | 2.833 MB |
| q4f16 | 979 MB | GPU, CPU, WebGPU, WASM | fleurs-en WER 5,18 %; fleurs-fr WER 4,02 %; long-fr WER 8,50 % | 12,4x tiempo real (GPU) | 2.909 MB |
| q8f16 | 1.713 MB | GPU, CPU, WASM | fleurs-en WER 4,90 %; fleurs-fr WER 3,90 %; long-fr WER 8,28 % | 12,9x tiempo real (GPU) | 3.791 MB |

Nota del autor: no existe `decoder_model_merged` en fp8; debe usarse el de fp16. Las celdas vacías de velocidad y memoria indican que no se midieron en las condiciones propias de esa precisión. No se han publicado resultados de benchmarks adicionales (como MMLU o HumanEval, no aplicables a un modelo ASR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 5,3 GB de memoria de proceso según la medición del autor; en q4f16, unos 2,9 GB; en q8f16, unos 3,8 GB; en q4 (CPU), unos 2,8 GB de RAM.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA para fp16, q4f16 y q8f16; TensorRT para fp8. El autor midió con una RTX 4070 Ti de 12 GB.
- Cabe en GPU de consumo: sí, todas las variantes caben en GPUs de 8 GB o más; las cuantizadas q4f16 y q8f16 caben incluso en GPUs de 4-6 GB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM), TensorRT para fp8; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: 11,5x tiempo real en fp16 con GPU, 12,4x en q4f16, 12,9x en q8f16 y 1,0x en q4 con CPU (i7-8700K), según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/whisper-large-v3-ONNX | ~1550 M | No disponible (ventana de audio de 30 s) | WER fleurs-en 4,88-6,72 % segun precision | Apache 2.0 | Hugging Face (ONNX) |
| openai/whisper-large-v3 | ~1550 M | Ventana de audio de 30 s | Referencia float32 del que derivan estos grafos | Apache 2.0 | Hugging Face (PyTorch) |
| openai/whisper-large-v2 | ~1550 M | Ventana de audio de 30 s | No disponible en la informacion | Apache 2.0 | Hugging Face |
| whisper-large-v3-turbo | ~809 M | Ventana de audio de 30 s | No disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Whisper porque la información proporcionada no incluye otros modelos ASR; no se dispone de datos de benchmarks de las alternativas en esta ficha.

## Limitaciones y advertencias

- Alucinaciones: como todo modelo Whisper, puede generar texto plausible en segmentos con silencio, ruido o audio de baja calidad; conviene validar transcripciones en producción.
- Sesgos: el modelo base se entrenó con datos multilingües no detallados; pueden existir sesgos de idioma, acento y dominio no cuantificados en la model card.
- Idiomas: la model card no enumera los idiomas soportados; las métricas publicadas solo cubren ingles y frances.
- Licencia: Apache 2.0, permisiva para uso comercial, heredada de openai/whisper-large-v3; no se añaden restricciones adicionales en la model card.
- Caveats de producción: la memoria medida corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más. No hay `decoder_model_merged` en fp8. Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad frente a ellos sin el modelo original.
- Repositorio con muy poca tracción (33 descargas, 0 likes) y sin pipeline declarado; conviene verificar la integridad de los archivos antes de usarlo en producción.
- El tamaño del repositorio (15,7 GB) incluye todas las precisiones; en despliegue solo debe descargarse la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/whisper-large-v3-ONNX
- Modelo base: https://huggingface.co/openai/whisper-large-v3
