# Younicorn/wav2vec2-base-960h-ONNX

## Resumen

Younicorn/wav2vec2-base-960h-ONNX es una redistribucion en formato ONNX del modelo de reconocimiento automatico del habla (ASR) wav2vec2-base-960h, originalmente publicado por Facebook/Meta AI y posteriormente convertido a ONNX por la comunidad (onnx-community). Este repositorio concreto, mantenido por el usuario Younicorn, empaqueta en un unico lugar varias precisiones del grafo ONNX (fp16, int16 y q8f16) junto con sus pesos externos, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlas directamente sin necesidad de conversion adicional.

El modelo subyacente es un transformer encoder de tipo wav2vec2 con aproximadamente 95 millones de parametros, entrenado para transcripcion de voz a texto en ingles (el sufijo 960h hace referencia a las 960 horas de audio de LibriSpeech empleadas en el ajuste fino supervisado). No es un modelo generativo ni un LLM conversacional: su funcion es convertir audio en texto, y su relevancia actual radica en que las versiones ONNX cuantizadas permiten desplegar ASR en CPU, GPU, WebGPU e incluso aceleradores NPU con una huella de memoria muy reducida (del orden de 100-190 MB de pesos).

El repositorio tiene un tamano total de 0,4 GB y fue creado en diciembre de 2026. La licencia se declara como "other" con nombre "base-model-licence", remitiendo a la licencia del modelo base de onnx-community. No se han publicado datos de descargas ni de "me gusta" (0 en ambos casos), lo que sugiere un uso muy limitado o reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (wav2vec2), preentrenamiento auto-supervisado + ajuste fino CTC |
| Parametros totales | ~95 millones (wav2vec2-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada dependiente de la duracion del audio, tipicamente segmentos de pocos segundos) |
| Tipos de cuantizacion | fp16, int16 (A16W8), q8f16 (8-bit weights, float16 compute) |
| Idiomas soportados | ingles (entrenado sobre LibriSpeech 960h) |
| Licencia | other / base-model-licence (ver modelo base) |
| Formato de pesos | ONNX (grafo + pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base wav2vec2-base-960h sigue la arquitectura wav2vec2 de Meta AI: una red convolucional de extraccion de caracteristicas de audio que alimenta un transformer encoder, entrenado primero de forma auto-supervisada sobre audio sin etiquetar y posteriormente ajustado con supervision CTC sobre 960 horas de LibriSpeech en ingles. El resultado es un modelo de transcripcion de voz a texto que emite caracteres o tokens directamente, sin decodificador autorregresivo.

Esta version concreta no aporta entrenamiento nuevo: es una conversion a ONNX del checkpoint onnx-community/wav2vec2-base-960h-ONNX, con varias precisiones empaquetadas. Segun la model card, las variantes que perdian calidad fueron eliminadas y no se listan; los grafos float32 son la referencia a partir de la cual se construyen las demas y no se publican. La calidad se mide como fidelidad al float32 (similitud coseno de salidas sobre entradas reales) o con la metrica propia de la tarea (WER para ASR).

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles: transcripcion de audio a texto mediante decodificacion CTC.
- Alineacion audio-texto: la model card reporta metricas de "alignment" sobre el dataset fleurs-en_us.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y wasm.
- Soporte de aceleracion en GPU (fp16, q8f16), NPU (int16) y CPU (precisiones CPU indicadas en la model card).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es un modelo multimodal generativo: no genera texto libre ni mantiene conversaciones.

## Casos de uso

- Transcripcion de reuniones y notas de voz en ingles: el modelo convierte segmentos de audio en texto con una huella de memoria de ~100-190 MB, adecuado para ejecucion en portatiles o servidores modestos.
- Subtitulado automatico de contenido audiovisual en ingles: integrable en pipelines de procesamiento por lotes con ONNX Runtime, sin dependencia de GPU dedicada si se usa la precision CPU.
- Asistentes de voz embebidos: la variante int16 orientada a NPU permite desplegar ASR en dispositivos con aceleradores de bajo consumo.
- Aplicaciones web en el navegador: la variante q8f16 compatible con wasm/WebGPU posibilita transcripcion local en el cliente mediante transformers.js, sin enviar audio a un servidor.
- Preprocesado para pipelines de NLP: transcripcion previa de audio para alimentar modelos de analisis de sentimiento, resumen o busqueda sobre grabaciones.
- Prototipado rapido en Python/C#/C++: al estar en ONNX, se carga directamente en cualquier runtime sin conversion, lo que acelera la integracion en herramientas de escritorio.
- Evaluacion comparativa de precisiones: util para medir el compromiso calidad/velocidad/VRAM entre fp16, int16 y q8f16 en un mismo hardware.

## Benchmarks y rendimiento

Los datos disponibles en la model card son mediciones de la propia conversion ONNX (no benchmarks academicos estandar como WER sobre LibriSpeech test-clean). Se midieron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones solo-CPU.

| Precision | Tamano | Ejecuta en | Calidad (fidelidad a float32 / metrica) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 189 MB | GPU, WebGPU | alignment fleurs-en_us: within 100,00 % | 8,2 items/s | 851 MB |
| int16 | 122 MB | NPU | alignment fleurs-en_us: within 98,65 % | no medida | no medida |
| q8f16 | 109 MB | GPU, wasm | alignment fleurs-en_us: within 99,27 % | 8,1 items/s | 899 MB |

No se han publicado resultados de benchmarks estandar (WER sobre LibriSpeech, MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~851 MB para fp16 y ~899 MB para q8f16 en GPU (medido en RTX 4070 Ti); int16 orientado a NPU sin cifra de VRAM publicada.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y suficiente memoria (la medicion se hizo en RTX 4070 Ti de 12 GB, pero el modelo ocupa menos de 1 GB, por lo que cabe en GPUs mucho menores). Compatible con WebGPU para ejecucion en navegador.
- Cabe en GPU de consumo: si, con amplio margen; el consumo de VRAM es inferior a 1 GB en las precisiones medidas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, wasm, NPU via int16.
- Latencia y throughput: ~8,2 items/s en fp16 y ~8,1 items/s en q8f16 sobre RTX 4070 Ti; sin datos para int16 ni para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/wav2vec2-base-960h-ONNX | ~95 M | audio variable | ONNX (fp16, int16, q8f16) | other / base-model-licence | Hugging Face |
| onnx-community/wav2vec2-base-960h-ONNX (modelo base) | ~95 M | audio variable | ONNX | ver modelo base | Hugging Face |
| wav2vec2-base-960h original (Meta AI / Facebook) | ~95 M | audio variable | PyTorch (safetensors/bin) | ver model card original | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada; la unica diferencia documentada es el empaquetado de precisiones y el formato ONNX.

## Limitaciones y advertencias

- Solo ingles: el ajuste fino se realizo sobre LibriSpeech 960h, por lo que el rendimiento en otros idiomas no esta garantizado y probablemente sea deficiente.
- Modelo no generativo: no mantiene conversaciones, no hace tool calling ni razonamiento; su unica salida es la transcripcion.
- Riesgo de errores de transcripcion (WER) en audio con ruido, acentos no nativos, solapamiento de hablantes o vocabulario tecnico fuera del dominio de LibriSpeech.
- Licencia "other" con nombre "base-model-licence": las condiciones exactas de uso comercial deben verificarse en el modelo base (onnx-community/wav2vec2-base-960h-ONNX); no se detallan en este repositorio.
- Repositorio con 0 descargas y 0 "me gusta": sin validacion comunitaria documentada; conviene contrastar la integridad de los grafos antes de usarlo en produccion.
- La model card indica que los grafos float32 no se publican, por lo que no es posible reproducir la referencia de calidad dentro del propio repositorio.
- No se publican cifras de latencia ni VRAM para int16 ni para las precisiones CPU en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/wav2vec2-base-960h-ONNX
- Modelo base (ONNX): https://huggingface.co/onnx-community/wav2vec2-base-960h-ONNX
- Licencia del modelo base: https://huggingface.co/onnx-community/wav2vec2-base-960h-ONNX
