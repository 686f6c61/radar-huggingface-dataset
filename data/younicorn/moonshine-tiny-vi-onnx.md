# Younicorn/moonshine-tiny-vi-ONNX

## Resumen
moonshine-tiny-vi-ONNX es una conversión a formato ONNX del modelo de reconocimiento automático del habla (ASR) UsefulSensors/moonshine-tiny-vi, orientado a transcripción en vietnamita. Lo publica el usuario Younicorn y su valor principal es que reúne en un único repositorio todas las precisiones de cuantización (fp32, fp16, int16, q8 y q4) de cada componente del grafo, de modo que cualquier programa basado en ONNX Runtime puede cargarlas directamente tanto en Python, C++ o C# como en navegador mediante transformers.js.

El modelo es ligero: el grafo de referencia en fp32 ocupa 147 MB y las variantes cuantizadas bajan hasta los 40 MB (q8) o 63 MB (q4), lo que lo hace apto para despliegue en CPU, GPU, WebGPU y WASM. La familia moonshine-tiny del modelo base emplea una arquitectura encoder-decoder de tipo transformer para reconocimiento de voz. El repositorio tiene un tamaño total de 1,7 GB.

Es relevante ahora porque permite usar inferencia ASR cuantizada sin dependencias de frameworks pesados y con opciones de ejecución tan diversas como ONNX Runtime en servidor o WebGPU en el navegador. Sin embargo, el repositorio no publica datos de entrenamiento, benchmarks de precisión de transcripción ni guía de despliegue detallada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | encoder-decoder transformer (familia moonshine-tiny) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), q8 (int8 dinamico), q4 (pesos 4 bits, calculo float32) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | other (base-model-licence, heredada de UsefulSensors/moonshine-tiny-vi) |
| Formato de pesos | ONNX (con pesos externos *.onnx_data) |

## Arquitectura y entrenamiento
El modelo es una conversión a ONNX del modelo base moonshine-tiny-vi, que corresponde a la familia moonshine-tiny, una arquitectura de reconocimiento automático del habla basada en encoder-decoder transformer. Cada componente del grafo se exporta por separado (`onnx/{component}_{precision}.onnx`) con sus pesos externos asociados (`*.onnx_data`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO ni innovaciones de entrenamiento específicas. La model card solo documenta el proceso de cuantización: fueron eliminadas las variantes que perdían calidad o no aportaban beneficio, y se publica también el grafo fp32 de referencia. Se cuantizaron cinco precisiones con métricas de fidelidad (similitud coseno de las salidas frente al grafo fp32 en entradas reales): fp16 e int16 alcanzan 1.000, q8 llega a 0.999 y q4 baja a 0.915.

## Capacidades
- Reconocimiento automático del habla en vietnamita.
- Transcripción de audio mediante ONNX Runtime en múltiples lenguajes de programación (Python, C++, C#, transformers.js).
- Ejecución en CPU, GPU con CUDA, NPU/WebNN y navegador con WebGPU o WASM.
- Múltiples precisiones con distinto equilibrio de fidelidad, tamaño y velocidad.
- No consta soporte de tool calling, agentes, capacidades multilingües distintas del vietnamita, visión, audio aparte de la transcripción ni modo de razonamiento.

## Casos de uso
- Transcripción de audio en el navegador: con la precisión fp16 o q8 y onnxruntime-web 1.30 sobre WebGPU o WASM, el modelo puede transcribir audio en vietnamita sin servidor ni backend, reduciendo latencia y protegiendo la privacidad del usuario.
- Servicios de transcripción en servidor de bajo coste: la variante q8 (40 MB, 8,8 ejecuciones/s en CPU i7-8700K) permite atender transcripciones en CPU de forma económica en un servicio interno.
- Despliegue en dispositivos embebidos o NPU: la precisión int16 (A16W8) está pensada para NPU, CPU, WebNN y WASM, con 72 MB de peso, útil en hardware con memoria limitada.
- Transcripción offline en aplicaciones de escritorio multiplataforma: gracias a la librería ONNX Runtime se puede integrar en aplicaciones C++ o C# sin dependencias de frameworks de marcos deep learning.
- Pipelines de subtitulado en tiempo cuasi-real: la variante fp16 a 38,9 ejecuciones/s en GPU RTX 4070 Ti con 411 MB de memoria permite procesar audio en lotes moderados en una GPU de gama de consumo.
- Prototipado e integración web en transformers.js: el formato ONNX y la disponibilidad de todas las precisiones en un mismo repositorio facilitan pruebas de calidad/fidelidad sin conversiones manuales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de precisión de transcripción (WER, CER, MMLU, etc.) en la información disponible. La model card solo reporta métricas de fidelidad frente al grafo fp32 y velocidad/memoria de ejecución:

| Precision | Tamano | Plataformas | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 147 MB | GPU, CPU, WebGPU, WASM | referencia | 40,1 ejecuciones/s (GPU) | 473 MB |
| fp16 | 74 MB | GPU, CPU, WebGPU, WASM | 1.000 | 38,9 ejecuciones/s (GPU) | 411 MB |
| int16 | 72 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| q8 | 40 MB | CPU, WASM | 0.999 | 8,8 ejecuciones/s | 194 MB |
| q4 | 63 MB | CPU, WASM | 0.915 | 18,4 ejecuciones/s | 100 MB |

Mediciones realizadas con una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K, ONNX Runtime 1.29. Las velocidades corresponden a una ejecución completa de todos los componentes con entradas grabadas.

## Requisitos de hardware
- VRAM estimada: desde poco menos de 100 MB (q4) hasta aproximadamente 473 MB (fp32) en carga ligera, según las medidas publicadas.
- GPU recomendadas: la model card no prescribe modelos concretos; las pruebas se hicieron en RTX 4070 Ti. Con consumos de memoria en el rango de cientos de MB cabe con holgura en cualquier GPU de consumo con CUDA, como RTX 3060 o superiores.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con suficiente memoria (>0,5 GB), y también en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, ONNX Runtime GenAI y transformers.js), onnxruntime-web 1.30 o superior para navegador con WebGPU o WASM. No se menciona soporte específico de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 40,1 ejecuciones/s (fp32) y 38,9 (fp16) en GPU; 8,8 ejecuciones/s (q8) y 18,4 ejecuciones/s (q4) en CPU i7-8700K.
- Nota: int16 no incluye `decoder_with_past_model`, por lo que debe usarse el de fp16.

## Comparativa con modelos similares
| Modelo | Precisiones | Tamano | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moonshine-tiny-vi-ONNX | fp32, fp16, int16, q8, q4 | 40-147 MB por componente | vi | other (base-model-licence) | Hugging Face |
| UsefulSensors/moonshine-tiny-vi | no disponible | no disponible | vi | other (base-model-licence) | Hugging Face |
| moonshine-tiny-vi-ONNX (fp32) | referencia | 147 MB | vi | other | Hugging Face |

No constan en la información disponible otros modelos comparables de la misma categoría con datos específicos.

## Limitaciones y advertencias
- La fidelidad frente a fp32 de la variante q4 es 0.915, por lo que su calidad de transcripción puede ser inferior a la del resto; debe validarse en producción.
- No constan sesgos conocidos ni datos sobre el dominio de entrenamiento, porque la model card no los documenta.
- El riesgo de alucinación en ASR no se puede caracterizar sin benchmarks de WER/CER.
- Idioma limitado a vietnamita; no se indica soporte multilingüe.
- La licencia es "other" (base-model-licence): es necesario revisar la licencia de UsefulSensors/moonshine-tiny-vi antes de cualquier uso comercial.
- En int16 no existe `decoder_with_past_model`; hay que usar el de fp16.
- En navegador, la importación simple de onnxruntime-web con algunos grafos fp16 produce salidas incorrectas; es necesario usar onnxruntime-web 1.30+ con proveedor WebGPU.
- Las mediciones de velocidad y memoria se hicieron en un equipo concreto y en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-vi-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-vi
- Licencia base: https://huggingface.co/UsefulSensors/moonshine-tiny-vi
