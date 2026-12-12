# Younicorn/mT5_multilingual_XLSum-ONNX

## Resumen

mT5_multilingual_XLSum-ONNX es la conversión a formato ONNX del modelo csebuetnlp/mT5_multilingual_XLSum, un modelo de resumen automático multilingüe basado en la arquitectura mT5 (Multilingual T5) de Google. Lo publica el usuario Younicorn como un repositorio único que empaqueta el mismo modelo en seis precisiones distintas (fp16, fp8, int16, mxfp4, q4f16 y yd-q4sf16), todas en formato ONNX con pesos externos (`.onnx_data`), de forma que cualquier runtime compatible con ONNX Runtime puede cargarlas directamente desde Python, C++, C# o transformers.js.

El modelo resuelve la tarea de resumen abstractivo de documentos en múltiples idiomas. mT5 es un transformer encoder-decoder preentrenado de forma multilingüe, y la variante XLSum fue afinada específicamente sobre el corpus XLSum, un conjunto de noticias con resúmenes profesionales en 45 idiomas. El resultado es un modelo capaz de generar resúmenes en el mismo idioma del texto de entrada.

La relevancia de esta ficha reside en el empaquetado: no es un modelo nuevo sino una distribución optimizada para despliegue. Ofrece alternativas de cuantización que van desde los 3.815 MB en fp16 hasta los 1.492 MB en yd-q4sf16, con métricas de calidad ROUGE-L medidas sobre CNN/DailyMail y OrangeSum, lo que permite elegir el equilibrio entre precisión, velocidad y memoria de vídeo según el hardware disponible. El repositorio ocupa 13,8 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, base del modelo csebuetnlp/mT5_multilingual_XLSum) |
| Parametros totales | no disponible (el modelo base mT5_multilingual_XLSum deriva de mT5-base; el autor no declara el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), mxfp4 (bloques de 32), q4f16, yd-q4sf16 (Youni Dynamic, 4,5 bits de media) |
| Idiomas soportados | no disponible en la model card (el modelo base XLSum cubre 45 idiomas) |
| Licencia | other, heredada del modelo base (base-model-licence) |
| Formato de pesos | ONNX con pesos externos `.onnx_data` |

## Arquitectura y entrenamiento

La arquitectura subyacente es mT5, un transformer encoder-decoder con atención completa y vocabulario multilingüe compartido, preentrenado por Google sobre el corpus mC4. La variante mT5_multilingual_XLSum fue afinada por csebuetnlp sobre el dataset XLSum, que empareja artículos de la BBC con resúmenes periodísticos profesionales en 45 idiomas. El modelo resultante está especializado en resumen abstractivo: recibe un documento y genera un resumen condensado en el mismo idioma.

Esta distribución ONNX no reentrena el modelo: convierte los grafos originales a ONNX y genera seis variantes de precisión. El autor indica que los grafos float32 son la referencia a partir de la cual se construyen las demás precisiones y que no se publican. Las variantes que perdían calidad fueron descartadas. La variante yd-q4sf16 ("Youni Dynamic") aplica 4,5 bits de media con cómputo en float16, una cuantización dinámica propia del autor. No se documentan en la model card detalles sobre el proceso de conversión (herramientas, calibración, dataset de calibración) ni sobre el entrenamiento original más allá de lo que declara el modelo base.

## Capacidades

- Resumen abstractivo de documentos en múltiples idiomas, generando el resumen en el idioma del texto de entrada.
- Generación de texto condicionada por la tarea de resumen (encoder-decoder con prompt de resumen).
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, WebGPU y wasm.
- Despliegue en GPU, CPU, NPU y WebGPU según la precisión elegida.
- Capacidades multilingües heredadas del modelo base XLSum (45 idiomas según el modelo original; la model card de esta conversión no detalla la lista).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido; es un modelo especializado en resumen.

## Casos de uso

- Resumen de noticias en producción: el modelo está afinado sobre XLSum y genera resúmenes periodísticos; la variante fp16 ofrece ROUGE-L de 20,55 % en CNN/DailyMail, adecuada para pipelines de agregación de noticias.
- Resumen multilingüe de artículos: al heredar el vocabulario mT5, puede resumir textos en distintos idiomas y devolver el resumen en el mismo idioma, útil para portales de contenido internacional.
- Despliegue en el navegador: la variante q4f16 (2.103 MB) y yd-q4sf16 (1.492 MB) se ejecutan en WebGPU y wasm, lo que permite resumir texto en el cliente sin enviar datos a un servidor.
- Resumen en dispositivos con poca VRAM: yd-q4sf16 requiere 1.485 MB de VRAM y alcanza 0,7 items/s en una RTX 4070 Ti, viable en GPUs de consumo modestas.
- Procesamiento en CPU: la variante yd-q4sf16 está marcada como ejecutable en CPU y wasm, útil para entornos sin GPU.
- Inferencia en NPU: la variante int16 (2.993 MB) está pensada para NPUs, con fidelidad 1.000 respecto al grafo float32, adecuada para edge devices con acelerador int8/int16.
- Servicio de resumen de documentos largos en backend: la variante fp16 con 4.186 MB de VRAM cabe en GPUs de 8 GB o más y puede servirse con ONNX Runtime en un microservicio.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones CPU-only. La calidad se mide con la métrica propia de la tarea (ROUGE-L, mayor es mejor) o con fidelidad al float32 (similitud coseno, 1 = idéntico).

| Precision | Tamano | Calidad | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 3.815 MB | cnn-dailymail ROUGE-L 20,55 %; orangesum ROUGE-L 17,09 % | 0,6 items/s | 4.186 MB |
| fp8 | 1.277 MB | fidelidad a float32 0,998 | no disponible | no disponible |
| int16 | 2.993 MB | fidelidad a float32 1,000 | no disponible | no disponible |
| mxfp4 | 2.064 MB | cnn-dailymail ROUGE-L 19,78 %; orangesum ROUGE-L 17,40 % | no disponible | no disponible |
| q4f16 | 2.103 MB | cnn-dailymail ROUGE-L 20,31 %; orangesum ROUGE-L 17,95 % | 0,6 items/s | 1.818 MB |
| yd-q4sf16 | 1.492 MB | cnn-dailymail ROUGE-L 21,43 %; orangesum ROUGE-L 17,53 % | 0,7 items/s | 1.485 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. Las cifras anteriores son mediciones del autor sobre la tarea de resumen, no comparaciones con terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: 4.186 MB en fp16, 1.818 MB en q4f16 y 1.485 MB en yd-q4sf16 (medidos en RTX 4070 Ti).
- GPU recomendadas: RTX 4070 Ti (hardware de referencia del autor); cualquier GPU con al menos 2 GB de VRAM para las variantes q4f16 y yd-q4sf16, y 4-5 GB para fp16.
- Cabe en GPU de consumo: sí; las variantes q4f16 y yd-q4sf16 caben en GPUs de 2 GB o más, y fp16 en GPUs de 4-5 GB o más.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), WebGPU, wasm, TensorRT (para fp8 y mxfp4), compiladores para mxfp4, y NPU para int16.
- Latencia y throughput: 0,6 items/s en fp16 y q4f16, 0,7 items/s en yd-q4sf16, medidos en RTX 4070 Ti. No se publican cifras para fp8, int16 ni mxfp4.
- Las variantes fp8 y mxfp4 requieren hardware con soporte FP8/FP4 (TensorRT); int16 requiere NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mT5_multilingual_XLSum-ONNX (este) | no disponible (mT5-base) | no disponible | Resumen multilingüe, 6 precisiones ONNX | other (base-model-licence) | Hugging Face, ONNX |
| csebuetnlp/mT5_multilingual_XLSum | no disponible (mT5-base) | no disponible | Resumen multilingüe (modelo base) | other | Hugging Face, PyTorch |
| mT5-base (google) | ~580 M (referencia habitual de mT5-base) | 512 tokens (referencia habitual) | Preentrenamiento multilingüe genérico | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parámetros, enfoque y licencia; los datos de mT5-base son de referencia general y no están confirmados en la model card de esta conversión.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: hereda todos los sesgos y limitaciones del modelo base csebuetnlp/mT5_multilingual_XLSum.
- Riesgo de alucinación inherente a los modelos generativos de resumen: puede introducir información no presente en el documento original.
- La model card no documenta la lista de idiomas soportados ni la longitud de contexto; se desconoce si la conversión ONNX preserva exactamente el comportamiento multilingüe del original.
- Licencia "other" heredada del modelo base: es necesario revisar los términos de csebuetnlp/mT5_multilingual_XLSum antes de uso comercial.
- Los grafos float32 de referencia no se publican, por lo que no es posible verificar la fidelidad de forma independiente.
- No se documentan cifras de velocidad ni VRAM para fp8, int16 ni mxfp4, lo que dificulta planificar el despliegue en esos backends.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- El rendimiento medido (0,6-0,7 items/s) es bajo para servicios de alto throughput; conviene evaluar el despliegue en lote.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/mT5_multilingual_XLSum-ONNX
- Modelo base: https://huggingface.co/csebuetnlp/mT5_multilingual_XLSum
- Licencia del modelo base: https://huggingface.co/csebuetnlp/mT5_multilingual_XLSum
- ONNX Runtime: https://onnxruntime.ai/
