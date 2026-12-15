# Younicorn/Qwen3-ForcedAligner-0.6B-ONNX

## Resumen

Qwen3-ForcedAligner-0.6B-ONNX es una conversión a formato ONNX del modelo Qwen/Qwen3-ForcedAligner-0.6B-hf, un modelo de alineación forzada (forced alignment) de audio y texto desarrollado por el equipo Qwen de Alibaba. La conversión ha sido realizada por el usuario Younicorn y publica en un único repositorio múltiples grafos ONNX con distintas precisiones (fp16, int16, int8, q4, q4f16, q8 y una variante propietaria denominada yd-q4sf16), lo que permite ejecutar el modelo en ONNX Runtime desde Python, C++, C#, transformers.js o entornos web (WebGPU/WASM).

El modelo resuelve el problema de alinear una transcripción de texto con su correspondiente audio, obteniendo marcas temporales por palabra o segmento. Con 0,6 mil millones de parámetros, está pensado para ejecutarse en hardware modesto: la variante q4f16 ocupa 1.185 MB y alcanza 24,7 ejecuciones por segundo en una RTX 4070 Ti, mientras que la variante q8 baja a 920 MB y funciona en CPU. Es relevante ahora porque facilita integrar alineación forzada en pipelines de producción sin depender de GPU de gran tamaño, usando un formato de despliegue portable y estandarizado como ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ForcedAligner, tipo qwen3_asr) |
| Parametros totales | 0,6B (según el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8), q4 (W4A32), q4f16 (W4A16), q8 (int8 dinámico), yd-q4sf16 (4,5 bits de media, cómputo fp16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (*.onnx_data) |

## Arquitectura y entrenamiento

La model card del repositorio no describe la arquitectura interna del modelo base más allá de la etiqueta `qwen3_asr`, que indica que pertenece a la familia Qwen3 orientada a reconocimiento y procesamiento de voz. El modelo tiene 0,6B de parámetros y está diseñado específicamente para tareas de alineación forzada sobre audio. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La contribución técnica de este repositorio es la conversión y cuantización a ONNX: se publican grafos por componente y precisión (`onnx/{component}_{precision}.onnx`) con pesos externos, y se documenta la fidelidad de cada precisión respecto al grafo float32 de referencia mediante similitud coseno sobre entradas reales. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. La variante `yd-q4sf16` (Youni Dynamic) usa 4,5 bits de media con cómputo en float16 y no incluye `embed_tokens`, por lo que debe tomarse el de la variante `fp16`.

## Capacidades

- Alineación forzada de texto y audio: obtiene marcas temporales de palabras o segmentos sobre una transcripción dada.
- Procesamiento de audio en formato ASR (etiqueta `qwen3_asr` del modelo base).
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, NPU y TensorRT.
- Múltiples precisiones para adaptarse a distintos entornos: GPU (fp16, q4f16, yd-q4sf16), CPU (int8, q4, q8) y aceleradores dedicados (int16, int8).
- No se documentan capacidades de generación de texto libre, razonamiento, código, tool calling ni agentes en la información disponible.

## Casos de uso

- Subtitulado automático con marcas temporales: dado un audio y su transcripción, el modelo alinea cada palabra con su instante de inicio y fin, permitiendo generar subtítulos sincronizados. La variante q4f16 a 24,7 ejecuciones por segundo en GPU lo hace viable para procesar horas de audio en minutos.
- Análisis de locuciones y métricas de habla: en aplicaciones de evaluación de pronunciación o entrenamiento oral, la alineación forzada permite medir duraciones por palabra y detectar pausas o ritmos anómalos.
- Indexación y búsqueda de contenido audiovisual: al obtener tiempos por palabra se pueden construir índices que permitan saltar a fragmentos concretos de un vídeo o pódcast a partir de una consulta textual.
- Integración en aplicaciones web y de escritorio: gracias a los grafos ONNX con soporte para transformers.js, WebGPU y WASM, el modelo puede ejecutarse en el navegador o en clientes ligeros sin infraestructura GPU en servidor.
- Pipelines de transcripción en producción con CPU: la variante q8 (920 MB, 0,55 ejecuciones por segundo en CPU) permite desplegar alineación en servidores sin GPU para volúmenes moderados de audio.
- Investigación en procesamiento de voz: el repositorio ofrece siete precisiones con fidelidad medida frente a float32, útil para estudiar el impacto de la cuantización en tareas de alineación.
- Despliegue en dispositivos con NPU: las variantes int16 e int8 están orientadas a NPU, WebNN y TensorRT, adecuadas para edge computing en dispositivos con aceleradores dedicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye mediciones de fidelidad, velocidad y memoria por precisión, realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.837 MB | GPU, CPU, WebGPU, WASM | 1.000 | 26,7 runs/s (GPU) | 2.367 MB |
| int16 | 1.405 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| int8 | 1.405 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,996 | 1,7 runs/s | 1.471 MB |
| q4 | 2.099 MB | CPU, WASM | 0,999 | 1,3 runs/s | 2.115 MB |
| q4f16 | 1.185 MB | GPU, CPU, WebGPU, WASM | 0,999 | 24,7 runs/s (GPU) | 1.715 MB |
| q8 | 920 MB | CPU, WASM | 0,999 | 0,55 runs/s | 995 MB |
| yd-q4sf16 | 895 MB | GPU, CPU, WASM | 0,999 | 24,1 runs/s (GPU) | 1.757 MB |

Una ejecución equivale a una llamada de todos los componentes sobre entradas grabadas. Los valores vacíos en la tabla original no se midieron en las condiciones propias de esa precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 995 MB (q8, CPU) y 2.367 MB (fp16 en GPU), según la precisión y el tamaño de lote. Los valores son el consumo del proceso en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen más.
- GPU recomendadas: la model card solo aporta mediciones sobre una NVIDIA RTX 4070 Ti de 12 GB. No se documentan recomendaciones para A100, H100 u otras GPU.
- Cabe en GPU de consumo: sí, la RTX 4070 Ti (12 GB) se usa como referencia y las variantes q4f16 (1.715 MB) e yd-q4sf16 (1.757 MB) dejan margen amplio.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, NPU y TensorRT. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 26,7 runs/s en GPU con fp16, 24,7 runs/s con q4f16, 24,1 runs/s con yd-q4sf16; en CPU, 1,7 runs/s con int8, 1,3 runs/s con q4 y 0,55 runs/s con q8.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El único punto de referencia es el modelo base Qwen/Qwen3-ForcedAligner-0.6B-hf, del que esta conversión deriva y del que no se detallan métricas de rendimiento en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Younicorn/Qwen3-ForcedAligner-0.6B-ONNX | 0,6B | no disponible | apache-2.0 | ONNX |
| Qwen/Qwen3-ForcedAligner-0.6B-hf | 0,6B | no disponible | apache-2.0 | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni riesgos de alucinación específicos; al ser un modelo de alineación forzada, su salida depende de la transcripción proporcionada.
- No se especifican los idiomas soportados, por lo que la cobertura multilingüe es desconocida.
- Los grafos float32 de referencia no se publican: solo están disponibles las precisiones cuantizadas listadas.
- La variante yd-q4sf16 no incluye `embed_tokens`; es obligatorio tomar el de la variante fp16, lo que añade una dependencia entre componentes.
- La fidelidad de int8 es 0,996 frente a float32, ligeramente inferior al resto de precisiones (0,999 o 1.000).
- Las mediciones de velocidad y memoria se realizaron en un único entorno (RTX 4070 Ti e i7-8700K con ONNX Runtime 1.29); el rendimiento en otro hardware puede diferir.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3-ForcedAligner-0.6B-hf.
- El repositorio tiene un tamaño de 13,7 GB porque incluye todas las precisiones; descargar solo los ficheros necesarios.
- El modelo tiene 41 descargas y 1 like en el momento de la consulta, por lo que su validación comunitaria es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/Qwen3-ForcedAligner-0.6B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B-hf
