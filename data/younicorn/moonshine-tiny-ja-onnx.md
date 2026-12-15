# Younicorn/moonshine-tiny-ja-ONNX

## Resumen

Younicorn/moonshine-tiny-ja-ONNX es un repositorio de grafos ONNX derivados de UsefulSensors/moonshine-tiny-ja, un modelo de reconocimiento automático de habla (ASR) en japonés perteneciente a la familia Moonshine. El autor, Younicorn, publica en un único repositorio todas las precisiones del modelo base en formato ONNX con pesos externos (`*.onnx_data`), de modo que cualquier programa basado en ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente sin conversiones adicionales.

La relevancia de esta publicación radica en que facilita el despliegue del modelo ASR en entornos muy diversos —desde GPU con CUDA hasta CPU, WebGPU, WASM, NPU o WebNN— con un tamaño total de repositorio de 0,5 GB y variantes que van desde 37 MB (q8) hasta 109 MB (fp32). El modelo base es un modelo de transcripción de voz en japonés de tamaño "tiny", pensado para ejecución ligera y en el borde.

No se dispone de información detallada sobre la arquitectura interna, el número de parámetros ni la longitud de contexto del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Moonshine, ASR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp32, int16 (A16W8), q8 (int8 dinamico) |
| Idiomas soportados | japones (segun el sufijo `-ja` del modelo base) |
| Licencia | other (base-model-licence, heredada de UsefulSensors/moonshine-tiny-ja) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base (tipo de encoder/decoder, capas, mecanismos de atención) ni los datos de entrenamiento, número de tokens, composición del dataset o técnicas de ajuste como RLHF o DPO. El modelo pertenece a la familia Moonshine, orientada a reconocimiento automático de habla, y la variante concreta está especializada en japonés (`moonshine-tiny-ja`).

Lo que sí está documentado es el proceso de conversión a ONNX realizado por Younicorn: se publican grafos por componente y precisión con el patrón `onnx/{component}_{precision}.onnx`, acompañados de sus pesos externos. Las precisiones disponibles son fp16 (pesos y cómputo float16), fp32 (referencia en float32), int16 (activaciones int16 con pesos int8, A16W8) y q8 (int8 dinámico en pesos y activaciones). Las variantes que perdían calidad o no aportaban ganancias fueron eliminadas.

## Capacidades

- Reconocimiento automático de habla (ASR) en japonés, heredado del modelo base UsefulSensors/moonshine-tiny-ja.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Soporte de distintos backends de ejecución según la precisión: GPU CUDA, CPU, WebGPU, WASM, NPU y WebNN.
- Cuantización ligera para despliegue en dispositivos con recursos limitados (variante q8 de 37 MB).
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes, visión ni audio más allá de la transcripción de voz propia de un modelo ASR.

## Casos de uso

- Transcripción de voz en el navegador: la variante fp16 o fp32 puede cargarse con ONNX Runtime Web (WebGPU o WASM) para transcribir audio en japonés directamente en el cliente, sin enviar datos a un servidor.
- Aplicaciones de escritorio en C# o C++: los grafos ONNX se integran directamente en aplicaciones nativas mediante ONNX Runtime, permitiendo transcripción local sin dependencias de Python.
- Despliegue en dispositivos de borde con NPU: la variante int16 (A16W8) está pensada para NPU, WebNN y CPU, adecuada para dispositivos con aceleración de bajo consumo.
- Servicio de transcripción en CPU con recursos muy limitados: la variante q8 ocupa 37 MB y consume 72 MB de memoria, con 7,3 ejecuciones por segundo en un Intel i7-8700K, lo que permite servir transcripción en hardware modesto.
- Integración en pipelines de procesamiento de audio por lotes: con 43,0 ejecuciones por segundo en GPU (RTX 4070 Ti) en fp16 y 47,9 en fp32, es viable procesar grabaciones en lote en un servidor con GPU.
- Prototipado rápido de funcionalidades de voz en japonés: al publicarse todas las precisiones en un solo repositorio, se puede cambiar de fp32 a q8 según las restricciones de memoria sin cambiar de modelo ni de código de carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (WER, MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento proporcionados son métricas de ejecución del propio repositorio ONNX:

| Precision | Tamano | Ejecucion | Calidad (fidelidad a float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 55 MB | GPU, CPU, WebGPU, WASM | 0.999 | 43.0 runs/s (GPU) | 377 MB |
| fp32 | 109 MB | GPU, CPU, WebGPU, WASM | referencia | 47.9 runs/s (GPU) | 437 MB |
| int16 | 62 MB | NPU, CPU, WebNN, WASM | 0.999 | no disponible | no disponible |
| q8 | 37 MB | CPU, WASM | 0.850 | 7.3 runs/s | 72 MB |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. Una "run" corresponde a una llamada de todos los componentes sobre entradas grabadas. La fidelidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la memoria de proceso medida es de 377 MB (fp16), 437 MB (fp32) y 72 MB (q8) en carga ligera. Un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: la medición de referencia se hizo en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se documentan otras GPU concretas.
- Compatibilidad con GPU de consumo: sí, el modelo cabe holgadamente en cualquier GPU de consumo moderna, dado su tamaño (37-109 MB de pesos).
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js; backends GPU CUDA, CPU, WebGPU, WASM, NPU y WebNN.
- Latencia y throughput: 43,0 runs/s en fp16 y 47,9 runs/s en fp32 sobre RTX 4070 Ti; 7,3 runs/s en q8 sobre Intel i7-8700K. No hay datos de latencia por muestra individual.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo base UsefulSensors/moonshine-tiny-ja sería el punto de comparación natural (misma arquitectura, sin conversión ONNX), pero no se han facilitado sus especificaciones ni métricas de calidad.

## Limitaciones y advertencias

- La licencia es "other" (base-model-licence), heredada de UsefulSensors/moonshine-tiny-ja; es necesario consultar los términos del modelo base antes de cualquier uso comercial.
- La variante q8 reduce la fidelidad a 0.850 respecto a float32, lo que puede degradar la precisión de la transcripción; para producción con requisitos de calidad conviene fp16, fp32 o int16.
- No se documentan sesgos conocidos ni tasas de alucinación del modelo base.
- El modelo está especializado en japonés; no se garantiza su funcionamiento en otros idiomas.
- No se dispone de información sobre la longitud máxima de audio procesable ni sobre el contexto del modelo.
- El repositorio no incluye pipeline declarado en Hugging Face (`pipeline: no disponible`), por lo que la integración debe hacerse manualmente con ONNX Runtime.
- Las métricas de velocidad y memoria se midieron en condiciones concretas (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29); otros entornos pueden variar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-ja-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ja
- Licencia del modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ja
