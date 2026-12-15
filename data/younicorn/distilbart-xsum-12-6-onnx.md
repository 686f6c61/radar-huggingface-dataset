# Younicorn/distilbart-xsum-12-6-ONNX

## Resumen

DistilBART-xsum-12-6-ONNX es una exportación a formato ONNX del modelo de resumen de texto `sshleifer/distilbart-xsum-12-6`, publicada por el usuario Younicorn. El modelo base es un DistilBART (variante destilada de BART) con 12 capas de codificador y 6 de decodificador, afinado para la tarea de resumen abstractivo sobre el conjunto de datos XSum. Esta versión ONNX empaqueta el modelo en múltiples precisiones (fp16, fp8, int16, q4f16 y q8) dentro de un mismo repositorio, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargar los grafos directamente sin depender de PyTorch.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada y portable del modelo original, con pesos externos (`*.onnx_data`) y métricas de fidelidad respecto al grafo float32 de referencia. El repositorio ocupa 4,9 GB e incluye variantes que cubren desde GPU de consumo hasta CPU y WebAssembly. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART destilado (encoder-decoder transformer, 12 capas encoder / 6 capas decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (W8A8), int16 (A16W8), q4f16 (4-bit pesos, compute fp16), q8 (int8 dinamico) |
| Idiomas soportados | no disponibles (modelo base entrenado principalmente en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `sshleifer/distilbart-xsum-12-6` es un DistilBART, una destilación de BART con 12 capas en el codificador y 6 en el decodificador, afinado para resumen abstractivo sobre el corpus XSum. La model card de esta exportación no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información corresponde al modelo original y no se reproduce aquí.

La innovación técnica de esta ficha es la exportación multimensión a ONNX: los grafos se publican en cinco precisiones distintas, con pesos externos separados, y se documenta la fidelidad de cada una respecto al grafo float32 de referencia mediante similitud coseno (1 = idéntico). Las variantes que perdieron calidad o no aportaron ventaja fueron eliminadas. El grafo float32 de referencia no se publica.

## Capacidades

- Generación de resumen abstractivo de artículos y documentos en inglés.
- Ejecución en múltiples backends ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT.
- Soporte de cuantización para despliegue en GPU, CPU, NPU y navegador.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni multilingüismo.
- No se documenta modo thinking ni capacidades de visión o audio.

## Casos de uso

- Resumen automático de noticias: el modelo está afinado sobre XSum, un corpus de artículos de la BBC, por lo que es adecuado para generar resúmenes de una frase de noticias en inglés.
- Integración en aplicaciones web del lado del cliente: la variante q4f16 (353 MB) o q8 (359 MB) puede cargarse con transformers.js y WebGPU/WASM para resumir texto sin enviar datos a un servidor.
- Procesamiento por lotes en CPU: la variante q8 (0,42 artículos/s, 700 MB) permite resumir documentos en entornos sin GPU, como funciones serverless o contenedores ligeros.
- Servicio de resumen en GPU de consumo: la variante fp16 (715 MB, 5,4 artículos/s en RTX 4070 Ti) ofrece el mejor equilibrio entre fidelidad y velocidad para un servicio de resumen en producción.
- Despliegue en TensorRT: la variante fp8 (513 MB, fidelidad 0,995 respecto a float32) está pensada para entornos NVIDIA con TensorRT.
- Aplicaciones embebidas o de borde: la variante int16 (975 MB, fidelidad 0,998) está orientada a NPU, CPU, WebNN y WASM, útil en dispositivos con aceleradores de inferencia.

## Benchmarks y rendimiento

| Precision | Tamano | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 715 MB | rougeL 22,14 % (cnn-dailymail) | 5,4 articulos/s (GPU) | 1.179 MB |
| fp8 | 513 MB | fidelidad a float32: 0,995 | no disponible | no disponible |
| int16 | 975 MB | fidelidad a float32: 0,998 | no disponible | no disponible |
| q4f16 | 353 MB | rougeL 23,49 % (cnn-dailymail) | 5,7 articulos/s (GPU) | 835 MB |
| q8 | 359 MB | rougeL 22,35 % (cnn-dailymail) | 0,42 articulos/s (CPU) | 700 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La memoria indicada es la del proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- VRAM estimada: entre 700 MB (q8 en CPU) y 1.179 MB (fp16 en GPU) en carga ligera; el pool de memoria por defecto de ONNX Runtime puede incrementar el consumo.
- GPU recomendadas: NVIDIA RTX 4070 Ti (medida de referencia); cualquier GPU con CUDA para fp16, fp8 y q4f16; TensorRT para fp8.
- Cabe en GPU de consumo: sí, todas las variantes caben en GPUs de 8 GB o menos en carga ligera.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM, WebNN, TensorRT.
- Latencia y throughput: 5,4 artículos/s (fp16 en GPU), 5,7 artículos/s (q4f16 en GPU), 0,42 artículos/s (q8 en CPU). No se publican latencias por artículo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/distilbart-xsum-12-6-ONNX | no disponible | no disponible | rougeL 22,14-23,49 % (cnn-dailymail) | apache-2.0 | Hugging Face, formato ONNX |
| sshleifer/distilbart-xsum-12-6 | no disponible | no disponible | no disponible en esta ficha | apache-2.0 | Hugging Face, formato PyTorch |
| Otros modelos de resumen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- El modelo base está entrenado principalmente en inglés; no se documentan idiomas soportados y el rendimiento en castellano no está garantizado.
- Es un modelo de resumen abstractivo y puede generar contenido no fiel al texto original (alucinaciones).
- No se documentan sesgos conocidos en la model card, pero al derivar de un corpus de noticias (XSum) puede heredar sesgos de ese dominio.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `sshleifer/distilbart-xsum-12-6`.
- El grafo float32 de referencia no se publica, por lo que la reproducibilidad exacta respecto a la referencia no es posible fuera de las métricas reportadas.
- Las variantes fp8 e int16 no tienen mediciones de velocidad ni memoria en la model card.
- El repositorio ocupa 4,9 GB, lo que puede ser excesivo para entornos con almacenamiento limitado; conviene descargar solo la precisión necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/distilbart-xsum-12-6-ONNX
- Modelo base: https://huggingface.co/sshleifer/distilbart-xsum-12-6
