# Younicorn/d1-omni-600M-ONNX

## Resumen

d1-omni-600M-ONNX es una exportación a formato ONNX del modelo base LiquidAI/d1-omni-600M, publicada por el usuario Younicorn. El repositorio agrupa en un único espacio varias precisiones del modelo (fp16, fp8, int16 y una cuantización dinámica propia llamada yd-q4sf16), de modo que cualquier programa compatible con ONNX Runtime puede cargarlas directamente desde Python, C++, C#, WebGPU o transformers.js.

El modelo base pertenece a la familia d1-omni de LiquidAI, con 600 millones de parámetros y capacidades multimodales (el repositorio incluye componentes de visión, aunque no en todas las precisiones). La relevancia de esta exportación radica en que elimina la dependencia de frameworks propietarios o de PyTorch para desplegar el modelo, facilitando su integración en entornos de producción heterogéneos (CPU, GPU, NPU, navegador) con distintos compromisos entre tamaño, latencia y fidelidad numérica.

El repositorio ocupa 4,5 GB e incluye pesos externos en archivos `*.onnx_data`. La licencia es la LFM Open License v1.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/d1-omni-600M; familia d1-omni, presumiblemente híbrida) |
| Parámetros totales | 600M (según el nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16, fp8 (FP8 E4M3, W8A8), int16 (A16W8), yd-q4sf16 (Youni Dynamic, ~4,5 bits de media, cómputo fp16) |
| Idiomas soportados | no disponible (los benchmarks incluidos evalúan tareas en inglés, francés y alemán) |
| Licencia | LFM Open License v1.0 (licencia "other") |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tamaños por precisión (según la model card):

| Precisión | Tamaño | Plataformas |
|---|---|---|
| fp16 | 1.712 MB | GPU, CPU, WebGPU, WASM |
| fp8 | 779 MB | TensorRT, CUDA |
| int16 | 1.264 MB | NPU, CPU, WebNN, WASM |
| yd-q4sf16 | 720 MB | GPU, CPU, WASM |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo base en la documentación disponible. El nombre "d1-omni" y la presencia de un componente de visión en las precisiones fp16, int16 y yd-q4sf16 sugieren un modelo multimodal de la familia d1-omni de LiquidAI, pero no se detallan el tipo de bloque (transformer, híbrido, SSM), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La contribución técnica de esta exportación es la conversión a grafos ONNX con múltiples precisiones y una cuantización dinámica propia (Youni Dynamic, yd-q4sf16) que promedia 4,5 bits por peso manteniendo el cómputo en fp16. La model card indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas, y que los grafos float32 de referencia no se publican.

## Capacidades

- Clasificación de texto: sentimiento, prioridad y equipo de tickets, toxicidad y clasificación zero-shot (evaluado en inglés, francés y alemán).
- Clasificación de imágenes zero-shot (CIFAR-10 y STL-10), lo que confirma capacidades de visión en las precisiones que incluyen el componente `vision` (fp16, int16, yd-q4sf16; no en fp8).
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, WebGPU, WASM, TensorRT, CUDA, NPU y WebNN.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling ni agentes en la información disponible.

## Casos de uso

- Clasificación de sentimiento en atención al cliente: el modelo obtiene 65,33 % en el benchmark sentiment-fr en fp16 e int16, y 61,67 % en yd-q4sf16, por lo que es adecuado para triaje automático de mensajes en francés con latencia baja.
- Priorización de tickets de soporte: las tareas tickets-priority-en y tickets-priority-de alcanzan 43,33 % y 42,00 % en fp16 respectivamente, lo que permite integrar el modelo en un pipeline de enrutamiento de incidencias con umbrales de confianza.
- Enrutamiento de tickets por equipo: tickets-team-en (51,33 %) y tickets-team-de (36,00 %) en fp16 permiten asignar automáticamente incidencias al equipo responsable.
- Moderación de contenido: toxicity-en alcanza 94,00 % y toxicity-fr 74,67 % en fp16, útil para filtrado previo de comentarios en plataformas con contenido generado por usuarios.
- Clasificación zero-shot de imágenes: los resultados de 82,00 % top-1 en CIFAR-10 y 95,20 % top-1 en STL-10 en fp16 habilitan etiquetado automático de imágenes sin reentrenamiento.
- Despliegue en navegador o dispositivos sin GPU: la precisión yd-q4sf16 (720 MB, 411,1 textos/s en GPU, 1.531 MB de memoria) y la variante int16 (para NPU, WebNN y WASM) permiten ejecutar el modelo en entornos de borde o web.
- Servicio de inferencia de alta concurrencia en GPU: la variante fp16 alcanza 422,1 textos/s en una RTX 4070 Ti con 2.497 MB de memoria, adecuada para servicios de clasificación en tiempo real.

## Benchmarks y rendimiento

Resultados publicados en la model card (puntuaciones de clasificación y zero-shot; fidelidad = similitud coseno frente al grafo float32):

| Tarea | fp16 | int16 | yd-q4sf16 |
|---|---|---|---|
| sentiment-fr | 65,33 % | 65,33 % | 61,67 % |
| tickets-priority-de | 42,00 % | 37,67 % | 39,00 % |
| tickets-priority-en | 43,33 % | 45,00 % | 43,33 % |
| tickets-team-de | 36,00 % | 33,33 % | 36,67 % |
| tickets-team-en | 51,33 % | 51,00 % | 49,33 % |
| toxicity-en | 94,00 % | 94,33 % | 95,33 % |
| toxicity-fr | 74,67 % | 75,00 % | 78,00 % |
| zeroshot-fr | 67,67 % | 67,67 % | 69,00 % |
| zero-shot cifar10 (top-1) | 82,00 % | 82,00 % | 82,00 % |
| zero-shot stl10 (top-1) | 95,20 % | 95,20 % | 95,20 % |

Rendimiento y memoria (RTX 4070 Ti 12 GB, Intel i7-8700K, ONNX Runtime 1.29):

| Precisión | Velocidad | Memoria del proceso |
|---|---|---|
| fp16 | 422,1 textos/s (GPU) | 2.497 MB |
| yd-q4sf16 | 411,1 textos/s (GPU) | 1.531 MB |
| fp8 | no medido | no medido |
| int16 | no medido | no medido |

La precisión fp8 declara fidelidad 1.000 frente al grafo float32.

## Requisitos de hardware

- VRAM estimada: entre ~0,8 GB (fp8, 779 MB de pesos) y ~1,7 GB (fp16, 1.712 MB de pesos); el proceso completo en fp16 consume 2.497 MB de memoria y en yd-q4sf16 1.531 MB.
- GPU recomendadas: cualquier GPU con CUDA para fp16 y yd-q4sf16; TensorRT o CUDA para fp8. Los datos publicados se midieron en una NVIDIA RTX 4070 Ti (12 GB).
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2-3 GB de VRAM libre para fp16, y en torno a 1,5 GB para yd-q4sf16.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM, WebNN, NPU), TensorRT para fp8. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 422,1 textos/s en fp16 y 411,1 textos/s en yd-q4sf16 sobre RTX 4070 Ti; no se publican latencias por petición ni mediciones en CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia interna, las distintas precisiones del propio repositorio compiten entre sí:

| Variante | Tamaño | Calidad | Velocidad GPU | Memoria |
|---|---|---|---|---|
| fp16 | 1.712 MB | Referencia (incluye visión) | 422,1 textos/s | 2.497 MB |
| fp8 | 779 MB | Fidelidad 1.000 (sin visión) | no disponible | no disponible |
| int16 | 1.264 MB | Similar a fp16 | no disponible | no disponible |
| yd-q4sf16 | 720 MB | Ligeramente inferior en sentiment-fr | 411,1 textos/s | 1.531 MB |

## Limitaciones y advertencias

- La variante fp8 no incluye el componente de visión; para tareas de imagen debe usarse fp16.
- Los grafos float32 de referencia no se publican, por lo que la fidelidad solo puede verificarse frente a los valores declarados en la model card.
- Algunas tareas de clasificación tienen puntuaciones bajas (tickets-team-de 36,00 %, tickets-priority-de 42,00 % en fp16), lo que limita su uso directo en producción sin validación adicional.
- No se documentan sesgos conocidos, riesgos de alucinación ni idiomas soportados oficialmente; los benchmarks solo cubren inglés, francés y alemán.
- La licencia LFM Open License v1.0 es de tipo "other": deben revisarse sus términos antes de uso comercial.
- El repositorio tiene solo 40 descargas y 0 likes, y fue creado en diciembre de 2026; es una exportación de terceros, no oficial de LiquidAI.
- No se dispone de información sobre la longitud de contexto ni sobre el comportamiento en tareas generativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/d1-omni-600M-ONNX
- Modelo base: https://huggingface.co/LiquidAI/d1-omni-600M
- Licencia (enlace declarado en la model card): https://huggingface.co/LiquidAI/d1-omni-600M
