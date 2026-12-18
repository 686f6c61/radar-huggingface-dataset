# Younicorn/whisper-medium-ONNX

## Resumen

Younicorn/whisper-medium-ONNX es una conversión a formato ONNX del modelo de reconocimiento automático de voz openai/whisper-medium, publicada por el usuario Younicorn. El repositorio empaqueta en un único lugar los grafos ONNX de los componentes del modelo (encoder y decoder) en varias precisiones (fp16, int16, q4f16 y q4), junto con sus pesos externos en ficheros `.onnx_data`. El objetivo es permitir la ejecución directa del modelo con ONNX Runtime desde Python, C++, C#, transformers.js o el navegador, sin depender de PyTorch.

El modelo base, whisper-medium, es un transformer encoder-decoder de OpenAI con aproximadamente 769 millones de parámetros, entrenado para transcripción y traducción de voz en más de 90 idiomas. Esta conversión cuantizada reduce el tamaño de los pesos hasta unos 516 MB en la variante q4f16, lo que facilita su despliegue en GPU de consumo, CPU y entornos web mediante WebGPU o WASM. La licencia es Apache 2.0, heredada del modelo original.

La relevancia actual radica en que las variantes cuantizadas permiten ejecutar un modelo de reconocimiento de voz de tamaño medio en hardware modesto, con cifras de WER publicadas por el autor y una fidelidad respecto al grafo float32 de referencia documentada para la variante int16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | no disponible (aproximadamente 769 M en el modelo base whisper-medium) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4f16 (4 bits pesos, compute fp16), q4 (4 bits pesos, compute fp32) |
| Idiomas soportados | 99 idiomas listados en la model card (en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos `.onnx_data` |
| Libreria | onnx |
| Tamano del repositorio | 10,7 GB |
| Modelo base | openai/whisper-medium |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo Whisper de OpenAI, un transformer encoder-decoder diseñado para reconocimiento automático de voz y traducción de voz. El encoder procesa la señal de audio convertida en espectrogramas log-Mel y el decoder genera el texto correspondiente. Esta conversión no introduce cambios arquitectónicos: se limita a exportar los grafos a ONNX y a cuantizar los pesos en distintas precisiones.

El autor documenta cuatro precisiones publicadas. La variante fp16 usa pesos y cómputo en float16; int16 emplea activaciones int16 y pesos int8 (A16W8); q4f16 usa pesos de 4 bits con cómputo float16; y q4 usa pesos de 4 bits con cómputo float32. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas del repositorio. Los grafos float32 de referencia no se publican. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset ni si hubo RLHF/DPO).

## Capacidades

- Reconocimiento automático de voz (transcripción de audio a texto).
- Traducción de voz entre idiomas (capacidad heredada del modelo Whisper base).
- Soporte multilingüe en 99 idiomas.
- Ejecución en múltiples plataformas mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Ejecución en GPU (CUDA), CPU, NPU y WebNN según la precisión seleccionada.
- No se documentan capacidades de tool calling, agentes, visión ni audio bidireccional.

## Casos de uso

- Transcripción de reuniones y notas de voz en producción: las variantes q4f16 y q4 reducen el tamaño a 516-613 MB, lo que permite desplegar el modelo en servidores con GPU de consumo o incluso en CPU para transcripciones por lotes.
- Subtitulado automático de vídeo en varios idiomas: el soporte de 99 idiomas y la capacidad de traducción de voz permiten generar subtítulos en tiempo casi real (14,6x tiempo real en GPU con q4f16 según el autor).
- Asistentes de voz en el navegador: las variantes compatibles con WebGPU y WASM permiten ejecutar la transcripción en cliente sin enviar audio a servidores externos, usando onnxruntime-web 1.30 o superior.
- Procesamiento de llamadas de atención al cliente: la variante q4 ofrece 1,8x tiempo real en CPU, adecuada para transcribir grabaciones en lotes en infraestructura sin GPU.
- Aplicaciones de accesibilidad: dictado y transcripción en tiempo real en dispositivos de consumo gracias a la baja huella de memoria (1,8-2,8 GB en las variantes medidas).
- Pipelines de análisis de audio en C++ o C#: la exportación ONNX permite integrar la transcripción en aplicaciones de escritorio nativas sin dependencias de Python.
- Investigación en ASR comparativa: las métricas de WER publicadas por el autor (fleurs-en, fleurs-fr, long-fr) facilitan la evaluación de variantes cuantizadas frente al modelo original.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | WER fleurs-en | WER fleurs-fr | WER long-fr | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 1.529 MB | 7,36 % | 6,42 % | 10,26 % | 13,2x tiempo real (GPU) | 2.811 MB |
| int16 | 1.517 MB | no disponible | no disponible | no disponible | no disponible | no disponible |
| q4f16 | 516 MB | 5,71 % | 6,34 % | 10,12 % | 14,6x tiempo real (GPU) | 1.795 MB |
| q4 | 613 MB | 6,28 % | 6,91 % | 7,57 % | 1,8x tiempo real | 1.907 MB |

La fidelidad de int16 respecto al grafo float32 es de 0,999 (similitud coseno). La memoria indicada corresponde a carga ligera del proceso; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- VRAM estimada: entre 1,8 GB (q4f16) y 2,8 GB (fp16) en carga ligera, según las mediciones del autor.
- GPU recomendadas: el autor midió con una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU con CUDA y al menos 3 GB de VRAM debería ser suficiente para las variantes cuantizadas.
- Cabe en GPU de consumo: sí, las variantes q4f16 y q4 (516-613 MB de pesos) caben en GPUs de gama media y baja; fp16 requiere algo más de memoria.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web (WebGPU y WASM, versión 1.30 o superior para WebGPU), WebNN y NPU para int16.
- Latencia y throughput: 13,2x tiempo real en GPU con fp16, 14,6x tiempo real en GPU con q4f16 y 1,8x tiempo real en CPU con q4, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Younicorn/whisper-medium-ONNX | ~769 M (base) | no disponible | ONNX cuantizado | apache-2.0 | Variantes fp16, int16, q4f16, q4; WER publicado por el autor |
| openai/whisper-medium | ~769 M | no disponible | PyTorch (safetensors) | apache-2.0 | Modelo original sin cuantizar; requiere PyTorch |
| openai/whisper-small | ~244 M | no disponible | PyTorch | apache-2.0 | Menor tamaño y menor precisión; no disponible en esta conversión ONNX |
| openai/whisper-large-v3 | ~1.550 M | no disponible | PyTorch | apache-2.0 | Mayor precisión y tamaño; no disponible en esta conversión ONNX |

No se dispone de datos comparativos de benchmarks entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el modelo base Whisper puede presentar sesgos de idioma y acento.
- Riesgo de alucinación: no documentado en la información disponible; los modelos Whisper pueden generar texto inventado en segmentos de silencio o ruido.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada; el soporte de 99 idiomas proviene de la model card del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base openai/whisper-medium.
- Caveats para producción: la variante int16 no tiene métricas de WER publicadas, solo fidelidad coseno de 0,999; los grafos float32 de referencia no se publican; en WebGPU es necesario onnxruntime-web 1.30 o superior, ya que la importación estándar de onnxruntime-web usa un proveedor WebGPU antiguo que puede dar salidas incorrectas con algunos grafos fp16; el repositorio ocupa 10,7 GB, lo que puede complicar su descarga en entornos con ancho de banda limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/whisper-medium-ONNX
- Modelo base: https://huggingface.co/openai/whisper-medium
