# Yash03813/SmolLM2-135M-Steer-ONNX

## Resumen

SmolLM2-135M-Steer-ONNX es una exportación a formato ONNX del modelo base HuggingFaceTB/SmolLM2-135M, publicada por el usuario Yash03813. Su particularidad es que no se trata de una conversión estándar: el grafo ONNX ha sido modificado para aceptar una máscara de atención aditiva en 4D de tipo float32 (`[1, 1, q_len, kv_len]`) en lugar de la máscara binaria int64 en 2D habitual. Esto permite aplicar sesgos escalares directamente sobre los logits pre-softmax de la atención, técnica conocida como attention steering.

El modelo está pensado para ejecutarse en el navegador mediante `onnxruntime-web` (WASM), con el objetivo de alimentar la demo interactiva SteerLM Web, donde el usuario puede arrastrar controles sobre palabras anteriores para modular la generación en tiempo real. Se distribuyen dos variantes de pesos: una cuantizada dinámicamente a INT8 (~250 MB) y una de referencia en FP32 (~653 MB).

Por su tamaño (135 millones de parámetros) y su enfoque experimental, es relevante para desarrolladores interesados en técnicas de control de inferencia sin reentrenamiento y en despliegues ligeros en cliente, no como un modelo de propósito general para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de SmolLM2-135M), 30 capas, GQA con 3 cabezas KV, head dim 64 |
| Parametros totales | 135 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8 dinamica (MatMul) y FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp32.onnx`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-135M: un transformer causal de 30 capas con atención por grupos (GQA) de 3 cabezas KV, dimensión de cabeza 64 y vocabulario de 49.152 tokens. El modelo original fue entrenado por Hugging Face; no se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación de esta exportación reside en el contrato de entrada del grafo ONNX. La máscara de atención pasa a ser un tensor float32 de forma `[1, 1, q_len, kv_len]` que actúa como sesgo aditivo pre-softmax: valores `0.0` para atención normal, `+w` para los tokens que se desean reforzar (con `w` típicamente en el rango [0, 5]) y `-1e9` para las posiciones causales o enmascaradas. Las cachés KV se exponen como 30 pares de tensores planos (`past_key_{0..29}`, `past_value_{0..29}`) de forma `[1, 3, past_len, 64]`, lo que facilita la reutilización de prefijos en el navegador. La salida de logits se limita al último token (`logits_to_keep=1`), con forma `[1, 1, 49152]`.

## Capacidades

- Generación de texto autoregresiva en inglés (heredada de SmolLM2-135M; el resto de idiomas no está confirmado en la información disponible).
- Control de la generación mediante sesgos aditivos sobre los logits de atención (attention steering), aplicables a cualquier token o span del contexto.
- Reutilización de prefijos de caché KV para pausar y rebobinar la generación.
- Ejecución en navegador mediante `onnxruntime-web` (WASM) sin backend.
- Ejecución local en Python con `onnxruntime` (CPUExecutionProvider).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Demos interactivas de steering en navegador: el modelo alimenta SteerLM Web, donde el usuario ajusta sesgos sobre palabras concretas y compara salidas guiadas frente a no guiadas, todo en cliente sin servidor.
- Investigación sobre control de inferencia: permite experimentar con sesgos pre-softmax en un modelo pequeño y rápido, sin necesidad de reentrenar ni de infraestructura GPU.
- Educación y prototipado de ONNX: sirve como ejemplo práctico de un grafo ONNX con máscara de atención 4D y cachés KV planas, útil para quienes diseñan sus propias exportaciones.
- Aplicaciones web offline de generación de texto muy ligera: con la variante INT8 (~250 MB) puede integrarse en una PWA que funcione sin conexión en equipos modestos.
- Pruebas de concepto de edición de estilo o sesgo léxico: aplicar un sesgo positivo a un token concreto permite favorecer ciertas continuaciones, útil para estudiar sesgos del modelo base.
- Benchmarking de runtime en navegador: comparar latencia y consumo de memoria de `onnxruntime-web` frente a ejecución nativa con el mismo grafo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en ejecución CPU/WASM; en GPU, la variante INT8 ocupa ~250 MB de pesos y la FP32 ~653 MB, más las cachés KV (30 capas × 2 × 3 cabezas × 64 dim × longitud × 4 bytes).
- GPU recomendadas: no se especifican; el modelo está orientado a CPU y a WASM en navegador.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en equipos sin GPU dedicada.
- Opciones de despliegue: `onnxruntime` (Python, CPUExecutionProvider), `onnxruntime-web` (WASM en navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es ONNX con contrato de entrada personalizado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| SmolLM2-135M-Steer-ONNX | 135 M | No disponible | ONNX (INT8/FP32) | Apache-2.0 | Exportación con attention steering para navegador |
| HuggingFaceTB/SmolLM2-135M | 135 M | No disponible en la informacion | safetensors | Apache-2.0 | Modelo base original, sin modificación de máscara |
| Exportaciones ONNX comunitarias de SmolLM2-135M | 135 M | No disponible | ONNX | Apache-2.0 | Máscara de atención 2D binaria estándar, sin steering |

La diferencia clave frente al modelo base y a las exportaciones ONNX convencionales es el contrato de máscara 4D float32, que habilita el steering en inferencia; el resto de características (tamaño, arquitectura, licencia) se heredan del modelo original.

## Limitaciones y advertencias

- Hereda las limitaciones de SmolLM2-135M: alucinaciones frecuentes, razonamiento limitado y conocimiento factual escaso por su tamaño.
- Los sesgos de atención superiores a ~3.5–5.0 degradan la fluidez de la generación, según advierte el autor.
- El contrato de entrada es incompatible con runtimes ONNX estándar que esperan máscaras 2D int64; requiere adaptar el código de inferencia.
- No se documentan idiomas soportados ni longitud de contexto máxima; conviene validar ambos antes de usarlo en producción.
- Uso previsto declarado: demos interactivas en dispositivo e investigación; no está pensado como modelo de producción.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y esta exportación no ofrecen garantías de calidad.
- No se documenta soporte de tool calling, agentes ni multilingüismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yash03813/SmolLM2-135M-Steer-ONNX
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Demo en navegador (SteerLM Web): https://yash-kumar-tech.github.io/steer-lm-web/
- Repositorio GitHub: https://github.com/Yash-Kumar-tech/steer-lm-web
