# Younicorn/whisper-large-v3-ONNX

## Resumen

whisper-large-v3-ONNX es una exportación a formato ONNX del modelo de reconocimiento automático del habla openai/whisper-large-v3, publicada por el usuario Younicorn. El repositorio reúne en un único lugar los grafos ONNX del modelo en cuatro precisiones distintas (fp16, q8f16, q4f16 y q4), con los pesos externos almacenados en ficheros `*.onnx_data` adyacentes, de modo que cualquier programa basado en ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

El propósito de esta ficha es facilitar el despliegue de Whisper large-v3 en entornos donde no se dispone de PyTorch o donde se necesita inferencia en navegador (WebGPU/WASM) o en CPU. La cuantización reduce el tamaño del modelo desde los 3.089 MB de la variante fp16 hasta los 979 MB de la variante q4f16, manteniendo una fidelidad alta respecto al grafo float32 de referencia y unos valores de WER (Word Error Rate) competitivos en los conjuntos de evaluación FLEURS.

El modelo base es un transformer encoder-decoder de OpenAI entrenado para transcripción y traducción de audio, con soporte para más de 90 idiomas. Esta exportación no modifica la arquitectura ni los pesos originales, sino que los convierte y cuantiza para su ejecución con ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.550 millones (modelo base whisper-large-v3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana fija de Whisper) |
| Tipos de cuantizacion | fp16, q8f16 (8 bits pesos, cómputo fp16), q4f16 (4 bits pesos, cómputo fp16), q4 (4 bits pesos, cómputo fp32) |
| Idiomas soportados | Más de 90 idiomas (en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Whisper large-v3 de OpenAI: un transformer encoder-decoder con atención estándar, entrenado sobre una gran cantidad de audio etiquetado multilingüe y con capacidad de transcripción y traducción. El encoder procesa espectrogramas log-mel de 30 segundos y el decoder genera tokens de texto de forma autorregresiva.

Esta exportación ONNX no introduce cambios en la arquitectura ni en el proceso de entrenamiento del modelo base. El autor ha generado los grafos ONNX a partir del modelo original y ha aplicado cuantización en dos variantes de precisión de pesos (8 bits y 4 bits) combinadas con dos precisiones de cómputo (fp16 y fp32). No se documenta en la model card información sobre datos de entrenamiento adicionales, RLHF/DPO ni innovaciones técnicas propias de esta conversión más allá de la cuantización y el empaquetado de pesos externos.

## Capacidades

- Reconocimiento automático del habla (transcripción) en más de 90 idiomas.
- Traducción de audio a texto en inglés (capacidad heredada de Whisper large-v3).
- Detección de idioma automática.
- Segmentación y transcripción de audio largo mediante ventanas de 30 segundos.
- Ejecución en múltiples backends: Python (onnxruntime), C++, C#, transformers.js, navegador con WebGPU o WASM.
- Soporte de cuantización agresiva (4 bits) para reducir requisitos de memoria.
- Compatibilidad con onnxruntime-web 1.30 o superior para WebGPU; WASM funciona con ambas importaciones.
- No se documentan capacidades de tool calling, agentes ni visión.

## Casos de uso

- Transcripción en navegador: mediante onnxruntime-web con WebGPU o WASM, la variante q4f16 (979 MB) permite transcribir audio directamente en el cliente sin enviar datos a un servidor, útil para aplicaciones de dictado o subtitulado en tiempo real.
- Servicio de subtitulado multilingüe: el modelo cubre más de 90 idiomas y puede integrarse en pipelines de generación de subtítulos para vídeo, usando la variante fp16 en GPU para maximizar calidad (WER 6,72 % en FLEURS-en).
- Atención al cliente con voz: transcripción de llamadas o mensajes de voz en centros de contacto, aprovechando la ventana de 30 segundos por segmento y la capacidad multilingüe para atender clientes en varios idiomas.
- Despliegue en CPU sin GPU: la variante q4 (1.085 MB, cómputo fp32) funciona en CPU a 1,0x tiempo real, adecuada para entornos sin acelerador gráfico como servidores modestos o dispositivos edge.
- Integración en aplicaciones .NET o C++: al ser grafos ONNX, pueden cargarse desde C# o C++ con ONNX Runtime, facilitando la incorporación de ASR en aplicaciones de escritorio nativas.
- Procesamiento por lotes de archivos de audio: la variante q8f16 (1.713 MB) ofrece un equilibrio entre tamaño y calidad (WER 4,90 % en FLEURS-en) para transcripción masiva de grabaciones en servidores con GPU moderada.
- Accesibilidad: generación de transcripciones para contenido audiovisual en aplicaciones de accesibilidad, con la ventaja de poder ejecutarse localmente y sin dependencia de APIs externas.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | WER FLEURS-en | WER FLEURS-fr | WER long-fr | Velocidad | Memoria |
|---|---|---|---|---|---|---|---|
| fp16 | 3.089 MB | GPU, CPU, WebGPU, WASM | 6,72 % | 3,52 % | 8,15 % | 11,5x tiempo real (GPU) | 5.275 MB |
| q8f16 | 1.713 MB | GPU, CPU, WebGPU, WASM | 4,90 % | 3,90 % | 8,28 % | 12,9x tiempo real (GPU) | 3.791 MB |
| q4f16 | 979 MB | GPU, CPU, WebGPU, WASM | 5,18 % | 4,02 % | 8,50 % | 12,4x tiempo real (GPU) | 2.909 MB |
| q4 | 1.085 MB | CPU, WASM | 4,88 % | 4,17 % | 7,62 % | 1,0x tiempo real | 2.833 MB |

La fidelidad se mide como similitud coseno de las salidas respecto al grafo float32 de referencia (1 = idéntico). La memoria indicada es la que ocupa el proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- VRAM estimada: entre 2,9 GB (q4f16) y 5,3 GB (fp16) en carga ligera, según la tabla del autor.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para fp16; RTX 4070 Ti (12 GB) fue la GPU de referencia en las mediciones. Para q4f16 o q8f16 bastan GPUs con 4-6 GB.
- Cabe en GPU de consumo: sí, la variante q4f16 (979 MB de pesos, 2,9 GB de proceso) cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores. La variante fp16 requiere al menos 6 GB.
- CPU: la variante q4 funciona en CPU a 1,0x tiempo real (medido en Intel i7-8700K).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web (WebGPU o WASM, versión 1.30 o superior para WebGPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el formato es ONNX y el modelo es de audio, no de texto generativo.
- Latencia y throughput: 11,5x a 12,9x tiempo real en GPU según precisión; 1,0x tiempo real en CPU con q4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| whisper-large-v3-ONNX (este) | 1.550 M | 30 s audio | ONNX (fp16, q8f16, q4f16, q4) | Apache 2.0 | Exportación cuantizada para ONNX Runtime |
| openai/whisper-large-v3 | 1.550 M | 30 s audio | PyTorch (safetensors) | Apache 2.0 | Modelo original, requiere PyTorch |
| whisper-large-v3-turbo | 809 M | 30 s audio | PyTorch | Apache 2.0 | Versión reducida del decoder, más rápida |
| whisper-medium | 769 M | 30 s audio | PyTorch | Apache 2.0 | Menor tamaño y calidad que large-v3 |

No se dispone de datos de benchmarks comparativos con otras exportaciones ONNX de Whisper en la información proporcionada.

## Limitaciones y advertencias

- La ventana de contexto de audio está fijada en 30 segundos por segmento; audios más largos requieren segmentación y ensamblado de transcripciones.
- La cuantización a 4 bits introduce degradación de calidad respecto a fp16, aunque los WER publicados son cercanos; conviene validar en el dominio concreto de uso.
- Los grafos float32 de referencia no se publican en el repositorio.
- En navegador, la importación estándar de onnxruntime-web usa un proveedor WebGPU antiguo en el que las capas de 8 bits (q8f16) no cargan y algunos grafos fp16 dan salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` (versión 1.30 o superior) para WebGPU.
- La variante q4 solo se ejecuta en CPU y WASM, no en GPU.
- El modelo hereda los sesgos y limitaciones de Whisper large-v3: posible alucinación en audio con ruido o silencios, y rendimiento desigual en idiomas de bajos recursos.
- No se documentan restricciones adicionales de licencia más allá de Apache 2.0, que permite uso comercial.
- El repositorio tiene un tamaño de 15,7 GB, lo que implica una descarga considerable si se quieren todas las precisiones.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/whisper-large-v3-ONNX
- Modelo base: https://huggingface.co/openai/whisper-large-v3
