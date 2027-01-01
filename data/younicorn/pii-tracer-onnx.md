# Younicorn/PII-Tracer-ONNX

## Resumen

PII-Tracer-ONNX es la conversión a formato ONNX de perplexity-ai/PII-Tracer, un modelo de etiquetado de tokens (token classification) orientado a la detección y el enmascarado de información personal identificable (PII). Lo publica el usuario Younicorn en Hugging Face y su propósito es ofrecer una versión portable del modelo base para ejecutarse con ONNX Runtime en Python, C++, C#, navegador (WebGPU/WASM) o aceleradores NPU, sin depender de PyTorch.

El repositorio reúne todas las precisiones disponibles en un único lugar (`onnx/{componente}_{precision}.onnx` con pesos externos `*.onnx_data`), desde `fp16` (1.546 MB) hasta variantes dinámicas de 4 bits (`yd-q4mf16`, 488 MB). El modelo base procede de Perplexity AI y está etiquetado con la arquitectura qwen3 y licencia MIT.

Es relevante porque permite desplegar PII masking con bajos requisitos de memoria: las versiones de 4 y 8 bits caben con holgura en GPUs de consumo (el autor midió 37–43 ejecuciones por segundo en una RTX 4070 Ti) y algunas variantes están optimizadas para CPU, NPU y navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3 (tag `qwen3`), tarea de token classification; detalles del backbone no disponibles |
| Parametros totales | No disponible explícitamente; inferible en el orden de cientos de millones por el tamaño de los pesos (fp16: 1.546 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, q8f16 (pesos int8 + compute fp16), int16 (A16W8), int8 (W8A8), q8 (dinámico int8), yd-q4xf16 (dinámico ~5,3 bits), yd-q4mf16 (dinámico ~4,85 bits) |
| Idiomas soportados | Inglés y multilingüe (según la model card) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); no se publican los grafos float32 de referencia |

## Arquitectura y entrenamiento

El modelo es una tarea de token classification construida sobre un backbone de la familia Qwen3 (etiquetado `qwen3` en los tags del repositorio), propiedad de Perplexity AI. Esta versión es exclusivamente una conversión y cuantización a ONNX: el autor no ha reentrenado los pesos, sino que ha generado grafos ONNX en múltiples precisiones a partir del modelo original. Varios componentes forman el pipeline de inferencia (la model card menciona "every component", aunque no detalla el número ni cuáles son).

Para las cuantizaciones estándar (`q8f16`, `int8`, `q8`, `int16`) se emplean las herramientas de ONNX Runtime; las variantes `yd-q4xf16` y `yd-q4mf16` son un esquema propio denominado "Youni Dynamic" con 5,3 y 4,85 bits medios por peso respectivamente y computo en float16. El autor indica que las variantes que perdían calidad o no aportaban ganancias fueron descartadas, y no se publican los grafos float32 a partir de los cuales se construyen las demás precisiones. No hay información sobre el entrenamiento original del modelo base (datos, número de tokens, RLHF/DPO, innovaciones técnicas) en la información disponible.

## Capacidades

- Detección de información personal identificable (PII) como etiquetado de tokens, con objetivo de enmascarado (`pii_masking` en el pipeline y los tags).
- Clasificación de tokens por posición, apta para extraer y ocultar entidades sensibles en texto.
- Ejecución en múltiples entornos mediante ONNX Runtime: Python, C++, C#, `transformers.js`, WebGPU y WASM.
- Soporte multilingüe según la model card (aunque el modelo se etiqueta con idioma base inglés).
- Soporte de cuantización dinámica propia (Youni Dynamic) en 4 bits con computo fp16.
- No se documentan capacidades de generación, tool calling, agentes ni razonamiento multi-paso; es un modelo de clasificación, no generativo.

## Casos de uso

- Anonimización previa a registros de auditoría: se ejecuta el modelo sobre cada documento o mensaje entrante y se enmascaran las entidades PII detectadas antes de almacenar o loguear el texto en sistemas de producción.
- Enmascarado en el navegador con WebGPU o WASM: útil para procesar formularios o chats con datos sensibles sin enviar el texto a un servidor, lo que reduce la exposición de datos personales.
- Enmascarado en movimiento en APIs de atención al cliente: en versión `q8f16` o `yd-q4*` se puede integrar como paso previo a un LLM o a una base de datos para cumplir requisitos de protección de datos.
- Procesos por lotes en CPU con `int8` o `q8`: con 601–642 MB de memoria, aptos para servidores sin GPU que anonimizan grandes volúmenes de documentos en pipelines batch.
- Integración en dispositivos con NPU: la variante `int16` (601 MB, A16W8) está pensada para NPU y WebNN, útil en portátiles o equipos de borde con acelerador integrado.
- Aplicaciones de escritorio o móviles en C#/C++: los grafos ONNX se cargan directamente en runtime nativo sin PyTorch, simplificando la distribución y el tamaño de la aplicación.
- Etiquetado de datos sensibles en diferentes idiomas: para comprobaciones de privacidad en conjuntos multilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí ofrece métricas de fidelidad y velocidad respecto al grafo float32 de referencia y ejecuciones por segundo en hardware medido:

| Precision | Tamano | Ejecucion | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.546 MB | GPU, CPU, WebGPU, WASM | 1.000 | 43,3 runs/s (GPU) | 1.523 MB |
| q8f16 | 792 MB | GPU, CPU, WebGPU, WASM | 1.000 | 39,1 runs/s (GPU) | 1.069 MB |
| int16 | 601 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| int8 | 601 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,907 | 7,1 runs/s (CPU) | 643 MB |
| q8 | 642 MB | CPU, WASM | 0,996 | 1,3 runs/s | 692 MB |
| yd-q4xf16 | 523 MB | GPU, CPU, WebGPU, WASM | 0,955 | 37,8 runs/s (GPU) | 745 MB |
| yd-q4mf16 | 488 MB | GPU, CPU, WebGPU, WASM | 0,913 | 38,4 runs/s (GPU) | 709 MB |

Una "run" corresponde a una llamada de todos los componentes del modelo sobre las mismas entradas grabadas. El autor indicó que los valores vacíos no fueron medidos en las condiciones propias de esa precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,5 GB en `fp16`, 1,1 GB en `q8f16`, 745 MB en `yd-q4xf16`, 709 MB en `yd-q4mf16`, 692 MB en `q8`, 643 MB en `int8` (medidos a baja carga; aumentan con un lote mayor o el pool de memoria por defecto de ONNX Runtime).
- GPU recomendadas: RTX 4070 Ti (12 GB) es la GPU en la que el autor midió 37–43 ejecuciones/s; cualquier GPU de consumo con ≥2 GB de VRAM puede usar las variantes de 8 y 4 bits.
- Cabe en GPU de consumo: sí; el autor midió la compacta `yd-q4mf16` de 488 MB, apta para GPUs con 4 GB o equipos integrados.
- CPU: el `int8` rinde 7,1 runs/s y el `q8` 1,3 runs/s en un Intel i7-8700K con ONNX Runtime 1.29.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, `transformers.js`, WebGPU (con `onnxruntime-web/webgpu` 1.30 o posterior), WASM, WebNN, TensorRT y NPU.
- Latencia y throughput estimados: los datos de la tabla anterior son la única referencia; no hay cifras para latencia individual.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de detección de PII en la información proporcionada, por lo que la comparación detallada no está disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PII-Tracer-ONNX (este modelo) | no disponible (fp16: 1.546 MB) | no disponible | 43,3 runs/s en GPU (fp16); fidelidad documentada por precisión | MIT | ONNX en Hugging Face |
| perplexity-ai/PII-Tracer (base) | no disponible | no disponible | no disponible | MIT | Hugging Face |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado benchmarks de precisión, recall o F1 sobre conjuntos de PII; las métricas proporcionadas son de fidelidad a la salida float32, no de rendimiento en la tarea.
- No se detalla la composición del entrenamiento del modelo base; los sesgos y coberturas idiomáticas no están documentados.
- La fidelidad de `int8` (0,907) y `yd-q4mf16` (0,913) con respecto a fp32 puede degradar la detección; conviene validar en un conjunto propio antes de producción.
- El grafo float32 de referencia no está publicado, por lo que no se puede reproducir la medida de fidelidad exactamente.
- Los valores de memoria se midieron a baja carga con ONNX Runtime 1.29; el pool de memoria por defecto y lotes mayores consumen más.
- En navegador, las capas de 8 bits no cargan con el import antiguo `onnxruntime-web`; se requiere `onnxruntime-web/webgpu` 1.30 o posterior, y con el import antiguo algunos grafos `fp16` dan salidas incorrectas.
- El repositorio ocupa 12,7 GB en total al alojar todas las precisiones, aunque cada ejecución carga solo uno de los grafos.
- La licencia MIT permite uso comercial con atribución, pero conviene confirmar los términos y la procedencia de los pesos de perplexity-ai/PII-Tracer.
- El modelo está pensado para enmascarado, no para generación; no debe usarse como LLM.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Younicorn/PII-Tracer-ONNX
- Modelo base: https://huggingface.co/perplexity-ai/PII-Tracer
