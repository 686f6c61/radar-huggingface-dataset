# Younicorn/whisper-base-ONNX

## Resumen

whisper-base-ONNX es una colección de grafos ONNX del modelo openai/whisper-base, publicada por el usuario Younicorn. Incluye el modelo de reconocimiento automático del habla (ASR) de OpenAI de 74 millones de parámetros convertido a ONNX Runtime en varias precisiones (fp16, q8f16, fp8 e int16), cada una con sus pesos externos en archivos `*.onnx_data`. El objetivo es ofrecer una versión portable del modelo base de Whisper que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargar directamente, tanto en servidor como en navegador.

El modelo resuelve la transcripción de audio a texto en más de 90 idiomas con una arquitectura encoder-decoder transformer de Whisper. Su relevancia actual reside en la cuantización a 8 bits y en el soporte WebGPU/WASM: la variante q8f16 ocupa 105 MB y alcanza 44,8x tiempo real en una RTX 4070 Ti, lo que permite ejecutar ASR en dispositivos con recursos limitados y en el navegador sin depender de servicios en la nube.

El repositorio ocupa 1,6 GB y se publicó el 12 de diciembre de 2026, con actualización el 31 de diciembre de 2026. La licencia es Apache 2.0, heredada de openai/whisper-base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 74 millones (modelo base de Whisper) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, q8f16 (8-bit pesos, computo fp16), fp8 E4M3 (W8A8), int16 (A16W8) |
| Idiomas soportados | Más de 90 (en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de openai/whisper-base: un transformer encoder-decoder con 74 millones de parámetros, diseñado para ASR multitarea (transcripción, traducción e identificación de idioma). El autor no publica detalles adicionales de entrenamiento en el repositorio; los datos de entrenamiento son los del modelo base de OpenAI (680.000 horas de audio etiquetado, según la documentación pública de Whisper), aunque la model card no lo detalla.

La innovación del repositorio es la conversión y cuantización a ONNX Runtime. Se ofrecen cuatro variantes: `fp16` (pesos y cómputo en float16), `q8f16` (pesos de 8 bits y cómputo en float16), `fp8` (pesos y activaciones FP8 E4M3, W8A8, para TensorRT y CUDA) e `int16` (activaciones int16 con pesos int8, A16W8, para NPU, CPU y WebNN). Los grafos float32 de referencia no se publican. El autor indica que se eliminaron las variantes que perdían calidad o no aportaban ganancia.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en más de 90 idiomas.
- Transliteración y traducción de audio a texto en inglés (capacidades estándar de Whisper).
- Detección de idioma en la entrada de audio.
- Ejecución portable con ONNX Runtime en Python, C++, C#, WebGPU, WASM y NPU.
- Soporte de WebGPU y WASM en navegador con onnxruntime-web 1.30 o superior.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de ASR puro.
- No incluye visión, audio-audio ni otras modalidades distintas de la transcripción.

## Casos de uso

- Transcripción de reuniones y llamadas en local: el modelo puede procesar audio en más de 90 idiomas y ejecutarse en CPU con la variante int16 o en GPU con fp16 a 38,7x tiempo real, adecuado para servidores sin acceso a la nube.
- Subtitulado automático de vídeo en el navegador: la variante q8f16 (105 MB) puede cargarse con onnxruntime-web 1.30 y WebGPU, permitiendo generar subtítulos sin enviar audio al servidor.
- Sistemas de atención al cliente con transcripción en tiempo real: la variante fp8 en TensorRT ofrece 39,1x tiempo real con 663 MB de memoria, adecuada para entornos con GPU modestas como la RTX 4070 Ti.
- Aplicaciones web de notas de voz: el modelo int16 está pensado para ejecutarse en NPU y WebNN, lo que permite transcripción en dispositivos de bajo consumo.
- Archivado y búsqueda de audio histórico: la colección cubre todos los idiomas de Whisper y permite transcripciones masivas en servidores con CPU y GPU sin dependencias propietarias.
- Investigación en ASR comparado: las variantes q8f16 y fp16 reportan WER sobre fleurs-en (11,15 % en fp16 y 11,34 % en q8f16), fleurs-fr (25,10 % y 25,63 %) y long-fr (30,54 % y 30,63 %), útiles para estudio de degradación por cuantización.

## Benchmarks y rendimiento

| Precision | Tamano | Calidad | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 146 MB | fleurs-en WER 11,15 %; fleurs-fr WER 25,10 %; long-fr WER 30,54 % | 1,000 | 38,7x tiempo real (GPU) | 755 MB |
| q8f16 | 105 MB | fleurs-en WER 11,34 %; fleurs-fr WER 25,63 %; long-fr WER 30,63 % | 1,000 | 44,8x tiempo real (GPU) | 721 MB |
| fp8 | 127 MB | No disponible | 0,996 | 39,1x tiempo real (GPU) | 663 MB |
| int16 | 131 MB | No disponible | 1,000 | No disponible | No disponible |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. Para fp8, velocidad y memoria son la ganancia sobre fp16 en TensorRT aplicada a la fila de fp16. Los WER de fleurs son de transcripción (cuanto menor, mejor) y la fidelidad es la similitud coseno con la salida del grafo float32.

## Requisitos de hardware

- VRAM estimada: los pesos de la variante q8f16 ocupan 105 MB y fp16 ocupa 146 MB. El proceso completo necesita 721 MB en q8f16 y 755 MB en fp16 en carga ligera.
- GPU recomendadas: RTX 4070 Ti (12 GB) con CUDA o TensorRT. No se especifican modelos superiores, aunque cualquier GPU con soporte ONNX Runtime CUDA debería ejecutar las variantes fp16, q8f16 y fp8.
- Cabe en GPU de consumo: sí, la RTX 4070 Ti (12 GB) es el resultado de referencia y cualquier GPU con más de 1 GB de VRAM en fp16 debería ser suficiente.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM, WebNN), TensorRT y CUDA para fp8.
- Latencia y throughput: 44,8x tiempo real con q8f16 en RTX 4070 Ti; 38,7x con fp16; 39,1x con fp8 en TensorRT. No hay datos para int16.
- En navegador: requiere onnxruntime-web 1.30 o superior; la variante q8f16 no carga con el import `onnxruntime-web` antiguo y algunos grafos fp16 dan salidas incorrectas en ese import.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| whisper-base-ONNX (este) | 74 M | No disponible | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74 M | No disponible | Apache 2.0 | Hugging Face |
| whisper-small | 244 M | No disponible | Apache 2.0 | Hugging Face |

No se ofrecen datos de benchmarks comparativos con otros modelos en la información proporcionada. whisper-base-ONNX se diferencia de openai/whisper-base por ofrecer formatos ONNX cuantizados con soporte de navegador y ejecución acelerada en ONNX Runtime, mientras que el modelo original usa pesos PyTorch.

## Limitaciones y advertencias

- Riesgo de alucinación: Whisper puede inventar texto en silencios o audio de baja calidad; no hay mitigación específica documentada en este repositorio.
- Sesgos conocidos: los del modelo base de OpenAI (sesgos de idioma, acento y contenido); no se documentan en esta model card.
- Idiomas: aunque soporta más de 90 idiomas, el rendimiento varía y los benchmarks publicados se limitan a inglés y francés.
- Licencia: Apache 2.0 permite uso comercial, pero no se indica ninguna restricción adicional.
- En navegador: la variante q8f16 no funciona con el import antiguo de onnxruntime-web y algunos grafos fp16 producen errores con él; es necesario onnxruntime-web 1.30 o superior.
- La variante fp8 tiene fidelidad 0,996 y no se reportan WER; la variante int16 no tiene datos de velocidad ni memoria.
- El repo ocupa 1,6 GB aunque cada variante carga un tamaño menor (105-146 MB).
