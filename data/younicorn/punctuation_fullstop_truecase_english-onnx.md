# Younicorn/punctuation_fullstop_truecase_english-ONNX

## Resumen

`Younicorn/punctuation_fullstop_truecase_english-ONNX` es la exportación a formato ONNX del modelo `1-800-BAD-CODE/punctuation_fullstop_truecase_english`, una herramienta especializada en restaurar puntuación y mayúsculas en texto en inglés, tarea conocida como *punctuation restoration* y *truecasing*. El modelo base fue desarrollado por 1-800-BAD-CODE y esta variante ha sido empaquetada por Younicorn para su uso directo con ONNX Runtime desde Python, C++, C#, transformers.js y otros entornos.

El repositorio agrupa múltiples precisiones numéricas (fp32, fp16, fp8, int16, mxfp4 y q8) en un único lugar, con pesos externos en archivos `*.onnx_data`. Esta variedad permite elegir el equilibrio entre tamaño, velocidad y calidad según el hardware disponible, desde GPUs con TensorRT hasta CPUs sin aceleración.

Es relevante ahora porque la restauración de puntuación es un paso previo habitual en pipelines de transcripción automática (ASR) y en el postprocesado de texto generado por modelos de voz a texto, donde el texto crudo carece de signos y mayúsculas. La disponibilidad de versiones cuantizadas de bajo tamaño (hasta 53 MB) facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: punctuation_fullstop_truecase_english) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3 W8A8), int16 (A16W8), mxfp4, q8 (int8 dinamico) |
| Idiomas soportados | ingles (segun el nombre del modelo base; no confirmado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo base en la documentación disponible. El nombre del modelo (`punctuation_fullstop_truecase_english`) indica que realiza dos tareas conjuntas: inserción de puntuación (incluido el punto final, *fullstop*) y truecasing (restauración de mayúsculas y minúsculas). No se detallan los datos de entrenamiento, el número de tokens, ni si se aplicó RLHF o DPO.

La contribución de esta variante es el empaquetado en ONNX con seis precisiones distintas, todas derivadas del grafo fp32 de referencia. La fidelidad de cada precisión se mide por similitud coseno respecto a la salida del grafo fp32 sobre entradas reales. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas y no se listan.

## Capacidades

- Restauración de puntuación en texto en inglés (incluido el punto final).
- Truecasing: recuperación de mayúsculas y minúsculas en texto sin capitalización.
- Ejecución en múltiples backends mediante ONNX Runtime: GPU con CUDA, TensorRT, CPU, WebGPU, WASM, WebNN y NPU.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión, tool calling ni agentes. El modelo es una herramienta de postprocesado especializada.

## Casos de uso

- Postprocesado de transcripciones ASR: tras obtener texto sin puntuar de un sistema de reconocimiento de voz, el modelo inserta puntos, comas y mayúsculas para hacer el texto legible antes de mostrarlo o almacenarlo.
- Normalización de texto para subtítulos: en pipelines de generación de subtítulos automáticos, aplicar el modelo para añadir puntuación y capitalización que mejoren la lectura.
- Limpieza de texto extraído de fuentes sin formato: documentos, OCR o logs que llegan en minúsculas y sin signos pueden normalizarse antes de su indexación o publicación.
- Preprocesado para modelos posteriores: alimentar modelos de resumen o traducción con texto correctamente puntuado mejora la calidad de la entrada.
- Despliegue en entornos de borde: con la variante q8 (53 MB) o fp8, el modelo puede ejecutarse en CPUs, WASM o NPUs de dispositivos con recursos limitados.
- Servicio de alto rendimiento en GPU: con fp16 o fp8 en TensorRT se alcanzan velocidades del orden de 3.000 textos por segundo en una RTX 4070 Ti, adecuado para procesar grandes volúmenes de texto en lote.
- Integración en aplicaciones multiplataforma: al estar en ONNX, puede cargarse desde Python, C++, C# o transformers.js sin dependencias específicas de un framework de deep learning.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad (punct_f1 en punctuation fleurs-en, en %) y rendimiento medido en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Calidad (punct_f1, %) | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 105 MB | 80.16 | 3195.8 textos/s (GPU) | 323 MB |
| fp32 | 210 MB | 80.34 | 2625.2 textos/s (GPU) | 433 MB |
| fp8 | 53 MB | 80.53 | 3045.2 textos/s | 266 MB |
| int16 | 152 MB | 80.43 | no medido | no medido |
| mxfp4 | 77 MB | 81.41 | no medido | no medido |
| q8 | 53 MB | 80.09 | 218.2 textos/s (CPU) | 106 MB |

La velocidad y memoria de fp8 corresponden a la ganancia sobre fp16 en TensorRT aplicada a la fila fp16. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 106 MB (q8 en CPU) y 433 MB (fp32 en GPU) según la precisión y el backend; el proceso completo ocupa más memoria con lotes grandes o con el pool de memoria por defecto de ONNX Runtime.
- GPU recomendadas: cualquier GPU con CUDA para fp16/fp32/fp8; TensorRT para fp8 y mxfp4; la medición de referencia se hizo en una RTX 4070 Ti (12 GB).
- Cabe en GPUs de consumo: sí, todas las precisiones caben en GPUs consumer, incluso en tarjetas con poca VRAM, dado el reducido tamaño del modelo.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT (fp8, mxfp4), WebGPU, WASM, WebNN y NPU para int16.
- Latencia y throughput: hasta 3.195,8 textos/s en GPU con fp16 y 218,2 textos/s en CPU con q8, según las mediciones del autor.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base `1-800-BAD-CODE/punctuation_fullstop_truecase_english` es la referencia directa, pero no se han publicado métricas comparativas con otras alternativas de restauración de puntuación en la información disponible.

## Limitaciones y advertencias

- El modelo está orientado al inglés; no se documenta soporte multilingüe.
- No se dispone de información sobre sesgos, riesgo de alucinación ni comportamiento en dominios específicos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base original.
- Las métricas de calidad (punct_f1 en torno al 80 %) indican que la restauración no es perfecta y puede requerir revisión en textos críticos.
- La memoria y velocidad reportadas corresponden a condiciones concretas (RTX 4070 Ti, ONNX Runtime 1.29, carga ligera); lotes mayores o configuraciones por defecto consumen más recursos.
- La variante int16 y mxfp4 no tienen mediciones de velocidad ni memoria en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/punctuation_fullstop_truecase_english-ONNX
- Modelo base: https://huggingface.co/1-800-BAD-CODE/punctuation_fullstop_truecase_english
