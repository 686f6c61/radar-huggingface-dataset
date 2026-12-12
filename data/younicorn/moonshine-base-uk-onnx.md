# Younicorn/moonshine-base-uk-ONNX

## Resumen

Moonshine-base-uk-ONNX es una conversión a formato ONNX del modelo de reconocimiento automático de voz (ASR) UsefulSensors/moonshine-base-uk, especializado en ucraniano. Lo publica el usuario Younicorn y su aportación principal no es el modelo en sí, sino el empaquetado: reúne en un único repositorio los grafos ONNX de distintas precisiones (fp16, int16, q4, q8 y variantes dinámicas propias "Youni Dynamic"), de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

El modelo base pertenece a la familia Moonshine de UsefulSensors, orientada a transcripción de audio con una arquitectura de encoder-decoder optimizada para eficiencia en inferencia frente a los modelos tipo Whisper. La conversión mantiene esa arquitectura y añade cuantizaciones que reducen el peso desde 368 MB en fp16 hasta 168 MB en yd-q4sf16, lo que facilita el despliegue en CPU, GPU, WebGPU y NPUs.

Es relevante ahora porque ofrece una vía práctica para integrar ASR en ucraniano en aplicaciones locales o en el navegador sin depender de servicios en la nube, con varias opciones de compromiso entre tamaño y fidelidad respecto al grafo float32 de referencia. El repositorio ocupa 2,4 GB en total al incluir todas las precisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | encoder-decoder tipo transformer (familia Moonshine), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4, q4f16, q8, q8f16, yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16 |
| Idiomas soportados | ucraniano (modelo base -uk); no se detallan otros |
| Licencia | other (base-model-licence, heredada de UsefulSensors/moonshine-base-uk) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Moonshine-base de UsefulSensors, un sistema ASR encoder-decoder pensado para transcripción de audio con menor coste computacional que alternativas como Whisper. La model card de esta conversión no detalla el número de parámetros, los datos de entrenamiento ni el proceso de ajuste (RLHF, DPO u otros), por lo que esa información debe consultarse en el repositorio del modelo base.

La innovación de esta ficha es el proceso de cuantización y exportación: cada componente del modelo se publica como `onnx/{component}_{precision}.onnx` con sus pesos externos al lado. Las variantes "Youni Dynamic" aplican precisión mixta (por ejemplo, 4,85 bits de media en yd-q4mf16 o 9,0 bits en yd-q8xf16) y se midieron por su fidelidad al grafo float32 mediante similitud coseno sobre entradas reales. Las variantes que perdían calidad se descartaron y no aparecen listadas.

## Capacidades

- Reconocimiento automático de voz (ASR) en ucraniano: transcripción de audio a texto.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js.
- Despliegue en CPU, GPU, WebGPU, wasm y NPU según la precisión elegida.
- Variantes de precisión mixta con fidelidad alta al float32 (hasta 1.000 en varias configuraciones).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento; es un modelo ASR puro.

## Casos de uso

- Transcripción de reuniones y entrevistas en ucraniano: el modelo convierte audio a texto en local, sin enviar datos a servicios externos, usando la variante fp16 en GPU o q8 en CPU según el hardware disponible.
- Subtitulado automático de vídeo: integración en pipelines de procesamiento multimedia que generan subtítulos en ucraniano a partir de la pista de audio.
- Aplicaciones web en el navegador: las variantes fp16 y q4f16 con soporte WebGPU permiten transcripción en cliente vía transformers.js sin backend propio.
- Asistentes de voz y dictado: la variante int16 orientada a NPU facilita el despliegue en dispositivos de borde con aceleración dedicada.
- Archivado y búsqueda de contenido audiovisual: transcripción masiva por lotes en CPU con q4 (268 MB) o q8 (187 MB) para indexar y buscar dentro de grabaciones.
- Investigación en ASR para lenguas eslavas: el empaquetado de múltiples precisiones permite comparar el impacto de la cuantización en el WER sobre el mismo modelo base.
- Prototipado rápido: al cargarse directamente con cualquier programa de ONNX Runtime, sirve para validar integraciones antes de pasar a producción.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (WER, MMLU, etc.). Solo incluye métricas de fidelidad al grafo float32 y tamaños de cada precisión:

| Precision | Tamano | Ejecuta en | Fidelidad a float32 |
|---|---|---|---|
| fp16 | 368 MB | GPU, WebGPU | 1.000 |
| int16 | 129 MB | NPU | 1.000 |
| q4 | 268 MB | CPU | 0.962 |
| q4f16 | 170 MB | GPU, WebGPU | 0.976 |
| q8 | 187 MB | CPU | 0.875 |
| q8f16 | 239 MB | GPU, wasm | 1.000 |
| yd-q4mf16 | 175 MB | GPU, CPU, wasm | 0.987 |
| yd-q4sf16 | 168 MB | GPU, CPU, wasm | 0.982 |
| yd-q4xf16 | 185 MB | GPU, CPU, wasm | 0.990 |
| yd-q8mf16 | 234 MB | GPU, CPU, wasm | 1.000 |
| yd-q8xf16 | 246 MB | GPU, CPU, wasm | 1.000 |

No se han publicado resultados de benchmarks (WER u otros) en la informacion disponible. Las cifras de velocidad y VRAM no se incluyen en la tabla de la model card.

## Requisitos de hardware

- VRAM estimada: no se publican cifras de VRAM por precisión; el mayor grafo (fp16, 368 MB) es holgadamente pequeño para cualquier GPU moderna.
- GPU recomendadas: la model card cita mediciones en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA; cualquier GPU con soporte CUDA o WebGPU puede ejecutar las variantes correspondientes.
- Cabe en GPU de consumo: sí, todas las precisiones son de tamaño reducido (entre 129 MB y 368 MB) y caben en GPUs de consumo e incluso en iGPU con WebGPU.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js; CPU, GPU (CUDA), WebGPU, wasm y NPU según la variante.
- Latencia y throughput: no disponibles; la model card indica que las cifras de velocidad y VRAM solo se dan donde se midieron en las condiciones propias de cada precisión, y no se incluyen en el texto proporcionado.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/moonshine-base-uk-ONNX | ASR encoder-decoder (Moonshine) | ucraniano | ONNX (multiples precisiones) | other (base-model-licence) | Hugging Face |
| UsefulSensors/moonshine-base-uk | ASR encoder-decoder (Moonshine) | ucraniano | pesos originales (no ONNX) | other (base-model-licence) | Hugging Face |
| Whisper (variantes multilingues) | ASR encoder-decoder | multilingue | varios | MIT (modelo original) | Hugging Face, OpenAI |

No se dispone de datos de rendimiento comparativo (WER) en la informacion proporcionada para establecer una comparación cuantitativa con Whisper u otras alternativas.

## Limitaciones y advertencias

- Modelo especializado en ucraniano: no se documentan otros idiomas, por lo que su uso en castellano u otras lenguas no está garantizado.
- La variante q8 presenta una fidelidad de solo 0.875 respecto a float32, lo que puede degradar la calidad de transcripción; conviene validar el WER en el dominio de uso antes de adoptarla.
- No se publican métricas de calidad ASR (WER) ni de sesgo; el riesgo de errores de transcripción en audio con ruido, acentos o vocabulario técnico no está cuantificado.
- Licencia "other" heredada del modelo base: es imprescindible revisar los términos de UsefulSensors/moonshine-base-uk antes de un uso comercial.
- El repositorio completo ocupa 2,4 GB; conviene descargar solo la precisión necesaria.
- Es una conversión de terceros (Younicorn), no una publicación oficial de UsefulSensors; la responsabilidad de validación recae en quien la despliega.
- No incluye funciones de puntuación, diarización ni traducción; es únicamente transcripción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-base-uk-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-uk
- Licencia del modelo base: https://huggingface.co/UsefulSensors/moonshine-base-uk
