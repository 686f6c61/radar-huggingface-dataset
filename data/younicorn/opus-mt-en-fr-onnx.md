# Younicorn/opus-mt-en-fr-ONNX

## Resumen

`Younicorn/opus-mt-en-fr-ONNX` es una redistribución en formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-fr` (inglés a francés), desarrollado originalmente por el grupo de investigación de Lenguajes Naturales de la Universidad de Helsinki dentro del proyecto OPUS. El modelo sigue la arquitectura Marian NMT, un transformer encoder-decoder entrenado específicamente para traducción neuronal, y esta versión lo empaqueta en múltiples precisiones numéricas para su despliegue en distintos entornos de ejecución.

El aporte práctico de esta ficha es la disponibilidad de grafos ONNX listos para usar en una amplia gama de precisiones (`fp16`, `fp8`, `int16`, `int8`, `q8`, `mxfp4`), lo que permite ejecutar traducción inglés-francés desde Python, C++, C#, navegadores (WebGPU/WASM) o dispositivos con NPU. El repositorio ocupa 3,5 GB en total y cada grafo individual pesa entre 107 MB y 438 MB según la precisión, lo que facilita la integración en aplicaciones con presupuestos de memoria muy ajustados.

La relevancia actual radica en la combinación de un modelo maduro y bien probado (con métricas chrF publicadas sobre el conjunto WMT en-fr) con un formato de despliegue moderno y multiplataforma, bajo licencia Apache 2.0, lo que lo hace apto para uso comercial sin restricciones significativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian NMT (transformer encoder-decoder) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estático), q8 (int8 dinámico), mxfp4 (4-bit float, bloques de 32) |
| Idiomas soportados | inglés (en), francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-en-fr`, un sistema de traducción neuronal basado en la arquitectura Marian NMT. Marian es un framework de transformer encoder-decoder diseñado específicamente para traducción automática, con atención multi-cabeza estándar y entrenamiento sobre corpus paralelos del proyecto OPUS. Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La innovación técnica de esta ficha no reside en la arquitectura del modelo original, sino en el proceso de conversión y cuantización a ONNX. El autor ha generado grafos en seis precisiones distintas, midiendo la fidelidad de cada una respecto al grafo de referencia en float32 (que no se publica) mediante similitud coseno sobre entradas reales. Las precisiones que perdían calidad o no aportaban ganancia fueron descartadas. Los grafos `fp8` y `mxfp4` están orientados a GPUs con soporte de cómputo en 4 y 8 bits (TensorRT, CUDA), mientras que `int8`, `q8` e `int16` están pensados para CPU, NPU, WebNN y WASM. La versión `mxfp4` utiliza el formato OCP Microscaling con bloques de 32 pesos y una escala compartida, y su calidad se midió decodificando los pesos a float16 porque ONNX Runtime 1.29 no dispone de kernel nativo para FP4 en la máquina de pruebas.

## Capacidades

- Traducción automática de inglés a francés (pipeline `translation`, tarea `text2text-generation`).
- Generación de texto condicionada a una secuencia de entrada (encoder-decoder).
- Ejecución en múltiples backends: Python, C++, C#, `transformers.js`, `onnxruntime-web` (WebGPU y WASM).
- Soporte de WebGPU en navegador con `onnxruntime-web` 1.30 o superior (la importación `onnxruntime-web/webgpu`).
- Soporte de WASM en navegador desde cualquiera de las dos importaciones.
- Ejecución en NPU mediante las precisiones `int16` e `int8`.
- No dispone de tool calling, function calling, modo de razonamiento, visión, audio ni capacidades de agente.

## Casos de uso

- Traducción de documentación técnica en pipelines de CI/CD: el grafo `q8` (107 MB) o `int8` (437 MB) puede integrarse en un paso de build que traduzca ficheros Markdown o cadenas de recursos antes de empaquetar la release, con 3,2 frases/s en CPU para `q8` o mayor velocidad en GPU con `fp16`.
- Traducción en el navegador sin backend: usando `onnxruntime-web` con WebGPU o WASM, el grafo `fp16` (212 MB) permite traducir texto en el cliente sin enviar datos a un servidor, útil para aplicaciones de privacidad o entornos offline.
- Atención al cliente en francés: el modelo puede traducir mensajes entrantes en inglés a francés en tiempo real dentro de un flujo multi-turno, aunque la longitud de contexto no está documentada y debe validarse empíricamente para conversaciones largas.
- Traducción de reseñas y contenido generado por usuarios: con `fp16` a 43,5 frases/s en una RTX 4070 Ti, es viable procesar lotes de reseñas o comentarios en un servicio de moderación o análisis de sentimiento.
- Despliegue en dispositivos con NPU: la precisión `int16` (438 MB) está pensada para NPU y WebNN, lo que permite ejecutar traducción en portátiles o dispositivos embebidos sin GPU dedicada.
- Traducción de subtítulos o transcripciones: el modelo puede traducir segmentos cortos de texto en un pipeline de post-procesado de vídeo, con la ventaja de que el grafo `q8` cabe en 328 MB de memoria en CPU.
- Integración en aplicaciones de escritorio C# o C++: al ser ONNX, se carga directamente con ONNX Runtime sin dependencias de Python, lo que simplifica el empaquetado en aplicaciones nativas.

## Benchmarks y rendimiento

Los datos de calidad y rendimiento publicados por el autor se midieron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se mide como similitud coseno respecto al grafo float32 sobre entradas reales (1 = idéntico). La calidad de traducción se mide con chrF sobre el conjunto WMT en-fr.

| Precisión | Tamaño | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 212 MB | GPU, CPU, WebGPU, WASM | chrF 62,06 (WMT en-fr) | 43,5 frases/s (GPU) | 621 MB |
| fp8 | 163 MB | TensorRT, CUDA | fidelidad 0,998 | 42,9 frases/s | 554 MB |
| int16 | 438 MB | NPU, CPU, WebNN, WASM | fidelidad 1,000 | no disponible | no disponible |
| int8 | 437 MB | NPU, TensorRT, CPU, WebNN, WASM | fidelidad 0,983 | no disponible | 737 MB |
| q8 | 107 MB | CPU, WASM | chrF 62,12 (WMT en-fr) | 3,2 frases/s | 328 MB |
| mxfp4 | 148 MB | TensorRT, CPU | chrF 62,32 (WMT en-fr) | no disponible | no disponible |

Notas: la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`. La calidad de `mxfp4` se midió decodificando los pesos a float16, ya que ONNX Runtime 1.29 no dispone de kernel FP4 en la máquina de pruebas. Las celdas vacías indican que no se midió en las condiciones propias de esa precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 328 MB (`q8`) y 737 MB (`int8`) de memoria de proceso en carga ligera; `fp16` requiere 621 MB y `fp8` 554 MB. Un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la referencia medida; `fp8` y `mxfp4` requieren GPUs con soporte de cómputo en 8 y 4 bits (TensorRT, CUDA). Cualquier GPU con CUDA y al menos 1 GB de VRAM libre debería poder ejecutar `fp16`.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1 GB de VRAM libre para `fp16`; `q8` funciona en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` con WebGPU o WASM (versión 1.30 o superior para WebGPU), TensorRT para `fp8` y `mxfp4`, WebNN y NPU para `int16` e `int8`.
- Latencia y throughput estimados: 43,5 frases/s en GPU con `fp16`, 42,9 frases/s con `fp8` en TensorRT, 3,2 frases/s en CPU con `q8`. Para el resto de precisiones no se han publicado datos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-en-fr-ONNX | no disponible | no disponible | chrF 62,06–62,32 (WMT en-fr) | Apache 2.0 | ONNX, 6 precisiones |
| Helsinki-NLP/opus-mt-en-fr | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 | PyTorch (transformers) |
| Otros modelos OPUS-MT en-fr | no disponible | no disponible | no disponible | Apache 2.0 | PyTorch |

La comparativa se limita al modelo base y a otros modelos de la familia OPUS-MT, ya que no se dispone de datos de benchmarks de alternativas en la información proporcionada. La ventaja diferencial de esta ficha frente al modelo base es el formato ONNX con múltiples precisiones y la posibilidad de ejecución en navegador, NPU y entornos sin Python.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser un modelo entrenado sobre corpus OPUS, puede heredar sesgos de los datos de traducción.
- Riesgo de alucinación: como todo modelo de traducción neuronal, puede producir traducciones plausibles pero incorrectas en frases ambiguas o dominios especializados; no se han publicado evaluaciones de fidelidad semántica más allá de chrF.
- Limitaciones de contexto o idioma: solo soporta inglés y francés; la longitud máxima de contexto no está documentada y debe validarse empíricamente. La precisión `mxfp4` no tiene kernel nativo en ONNX Runtime 1.29, por lo que su velocidad y memoria no están medidas y su uso real requiere GPUs con cómputo FP4.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información proporcionada.
- Caveats para producción: los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad declarada sin el original. La precisión `int8` tiene fidelidad 0,983 respecto a float32, lo que puede ser aceptable para traducción general pero debe validarse en dominios sensibles. El uso de WebGPU requiere `onnxruntime-web` 1.30 o superior; la importación antigua puede producir salidas incorrectas con algunos grafos `fp16`.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-fr-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-fr
