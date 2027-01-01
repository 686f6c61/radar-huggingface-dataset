# Younicorn/Qwen3-ForcedAligner-0.6B-ONNX

## Resumen

Younicorn/Qwen3-ForcedAligner-0.6B-ONNX es el repositorio de grafos ONNX de todas las precisiones del modelo base Qwen/Qwen3-ForcedAligner-0.6B-hf, un modelo de alineación forzada de audio y transcripción (forced alignment) de 0,6 mil millones de parámetros desarrollado originalmente por Qwen. El modelo resuelve el problema de asignar marcas temporales precisas a cada palabra o token de una transcripción sobre el audio correspondiente, una tarea de etiquetado de tokens (token-classification) propia de pipelines de ASR y posprocesado de subtítulos.

La aportación de este repositorio es la conversión a ONNX con múltiples precisiones (fp16, int16, int8, q8, yd-q4sf16, q4f16 y q4) para que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlas directamente, incluyendo ejecución en navegador mediante WebGPU y WASM. El repositorio ocupa 14,2 GB y recoge todas las variantes en `onnx/{component}_{precision}.onnx`.

Es relevante ahora porque ofrece una vía de despliegue multiplataforma y cuantizada de un modelo de alineación multilingüe (11 idiomas) bajo licencia Apache-2.0, con datos de fidelidad frente al grafo float32 entorno al 0,999 en las variantes cuantizadas y hasta 26,7 ejecuciones por segundo en GPU RTX 4070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3-ForcedAligner, tarea token-classification; grafos ONNX por componente) |
| Parametros totales | 0,6B (según nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 estático (W8A8), q8 dinámico, yd-q4sf16 (4,5 bits promedio, cómputo fp16), q4f16 (pesos 4 bits, cómputo fp16), q4 (pesos 4 bits, cómputo fp32) |
| Idiomas soportados | zh, en, yue, fr, de, it, ja, ko, pt, ru, es |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

Este repositorio no incluye información sobre la arquitectura interna ni sobre el entrenamiento del modelo base; solo distribuye grafos ONNX de componentes separados del Qwen/Qwen3-ForcedAligner-0.6B-hf. Los grafos se almacenan como `onnx/{component}_{precision}.onnx`, con los pesos externos en archivos adyacentes `*.onnx_data`, y el decoder puede aparecer fusionado o como par separado. Las variantes cuantizadas se generaron desde grafos float32 de referencia que no se publican; las variantes que perdieron calidad o no aportaron ventajas fueron eliminadas.

La tarea declarada es token-classification aplicada a alineación forzada, con salida de similitud coseno frente al grafo float32 de referencia de 0,999 en int8, q8, yd-q4sf16, q4f16 y q4, y 1,000 en fp16 e int16. La variante yd-q4sf16 no incluye `embed_tokens` y debe tomar ese componente de la versión fp16.

## Capacidades

- Alineación forzada de transcripciones a audio con marcas temporales por token o palabra.
- Etiquetado de tokens (pipeline token-classification) sobre entradas alineadas.
- Soporte multilingüe declarado en 11 idiomas: chino, inglés, cantonés (yue), francés, alemán, italiano, japonés, coreano, portugués, ruso y español.
- Ejecución en GPU con CUDA, en CPU, en NPU, WebNN, TensorRT y en navegador mediante WebGPU y WASM.
- Compatibilidad directa con cualquier programa ONNX Runtime en Python, C++, C# y transformers.js.
- Precisions de 4 y 8 bits para despliegue con memoria reducida.
- No se documentan capacidades de generación de texto libre, tool calling, agentes ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Subtitulado automático con marcas temporales por palabra: tras transcribir con un ASR, el alineador asigna el tiempo exacto de inicio y fin de cada token; la variante fp16 en GPU a 26,7 ejecuciones por segundo permite procesar clips en tiempo casi real.
- Sincronización de karaoke o resaltado de letras: la salida token-classification por token permite animar cada palabra en el instante correcto sobre un reproductor web, cargando los grafos q4f16 o yd-q4sf16 con onnxruntime-web y WebGPU.
- Generación de SRT/VTT de alta precisión: para segmentos largos donde el ASR solo ofrece marcas aproximadas, el alineador refina los tiempos por palabra antes de exportar a los formatos de subtítulo estándar.
- Etiquetado de corpus de habla para entrenamiento ASR: se usa para obtener alineaciones palabra-audio masivas en 11 idiomas y construir datasets con marcas temporales, ejecutando la variante int8 sobre CPU a 1,5 ejecuciones por segundo.
- Búsqueda y recorte por palabra en archivos de audio y vídeo: dado un término transcrito, la alineación permite localizar y recortar automáticamente el fragmento exacto donde se pronuncia, en herramientas de edición o indexación de archivos.
- Aplicaciones de accesibilidad en el navegador: lectura sincronizada de transcripciones y resaltado de la palabra activa en tiempo real, ejecutando la variante q8 (920 MB) o fp16 con WASM/WebGPU sin servidor.
- Verificación de locución o doblaje: comparar el tiempo esperado de cada palabra de un guion con la alineación real para detectar desfases o palabras omitidas en piezas grabadas.

## Benchmarks y rendimiento

La model card publica métricas de precisión y rendimiento del repositorio ONNX medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29; una ejecución equivale a una llamada de cada componente sobre entradas grabadas.

| Precisión | Tamaño | Ejecuta en | Fidelidad (vs. float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.837 MB | GPU, CPU, WebGPU, WASM | 1,000 | 26,7 ejecuciones/s (GPU) | 2.367 MB |
| int16 | 1.405 MB | NPU, CPU, WebNN, WASM | 1,000 | No disponible | No disponible |
| int8 | 1.405 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,999 | 1,5 ejecuciones/s (CPU) | 1.472 MB |
| q8 | 920 MB | CPU, WASM | 0,999 | 0,55 ejecuciones/s | 995 MB |
| yd-q4sf16 | 895 MB | GPU, CPU, WebGPU, WASM | 0,999 | 24,1 ejecuciones/s (GPU) | 1.757 MB |
| q4f16 | 1.185 MB | GPU, CPU, WebGPU, WASM | 0,999 | 24,7 ejecuciones/s (GPU) | 1.715 MB |
| q4 | 2.099 MB | CPU, WASM | 0,999 | 1,3 ejecuciones/s | 2.115 MB |

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según memoria de proceso medida: 2.367 MB en fp16, 1.757 MB en yd-q4sf16, 1.715 MB en q4f16, 1.472 MB en int8, 995 MB en q8 y 2.115 MB en q4 a carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime requiere más.
- GPU recomendadas: según las mediciones, una NVIDIA RTX 4070 Ti (12 GB) con CUDA ejecuta fp16 a 26,7 ejecuciones/s, yd-q4sf16 a 24,1 ejecuciones/s y q4f16 a 24,7 ejecuciones/s; no se aportan medidas de A100, H100 ni otras RTX.
- Cabe en GPU de consumo: con los datos de memoria, cualquiera de las variantes GPU (entre 1,7 y 2,4 GB de proceso) entra en RTX 4070 Ti y, previsiblemente, en cualquier GPU con al menos 4 GB, aunque solo se han medido en la RTX 4070 Ti.
- Opciones de despliegue: ONNX Runtime 1.29 (Python, C++, C#, CUDA), TensorRT (int8), WebNN (int16/int8), NPU (int16/int8), onnxruntime-web 1.30 o superior para WebGPU y WASM (WASM funciona en cualquier versión), y transformers.js; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: medidos en la tabla anterior (26,7 ejecuciones/s en GPU con fp16; 1,5 ejecuciones/s en CPU con int8; 0,55 ejecuciones/s con q8; 1,3 ejecuciones/s con q4); en int16 no se publican.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento de alineación |
|---|---|---|---|---|---|
| Younicorn/Qwen3-ForcedAligner-0.6B-ONNX | 0,6B | No disponible | Apache-2.0 | Hugging Face (ONNX, 14,2 GB) | Fidelidad 0,999-1,000 frente a float32; hasta 26,7 ejecuciones/s en GPU |
| Qwen/Qwen3-ForcedAligner-0.6B-hf | 0,6B | No disponible | Apache-2.0 | Hugging Face | No disponible en esta información |
| Otros alineadores forzados (p. ej. WhisperX, MFA) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos sobre alternativas cuantizadas ONNX de alineación forzada para una comparativa numérica; los modelos de alineación clásicos (WhisperX, Montreal Forced Aligner) no aparecen en la información proporcionada y sus parámetros y resultados no se han verificado en esta ficha.

## Limitaciones y advertencias

- El despliegue en navegador con WebGPU exige onnxruntime-web 1.30 o superior e importar `onnxruntime-web/webgpu`; con la importación simple `onnxruntime-web`, las capas de 8 bits de yd-q4sf16 no cargan y algunos grafos fp16 ofrecen salidas incorrectas.
- yd-q4sf16 no incluye `embed_tokens`: hay que tomarlo del componente fp16, por lo que no es un paquete autónomo.
- Los grafos float32 de referencia no se publican, lo que limita la reproducción exacta de las mediciones de fidelidad.
- Las variantes q8, q4 y q4f16 reducen la velocidad en CPU (0,55 y 1,3 ejecuciones/s) y consumen más memoria que int8 en el caso de q4 (2.115 MB frente a 1.472 MB).
- La ejecución en NPU, TensorRT, WebNN e int16 no tiene mediciones propias de velocidad ni memoria publicadas; las filas vacías de la tabla original indican que no se midieron en sus condiciones.
- El modelo está entrenado para alineación sobre transcripciones derivadas de audio; las alucinaciones o desalineaciones no se documentan, pero no hay métricas de error de alineación (p. ej. precisión de marcas temporales) publicadas.
- La información de sesgos, contextos máximos y robustez lingüística no está disponible; los idiomas listados proceden de las etiquetas del modelo base.
- El repositorio pesa 14,2 GB porque incluye todas las precisiones; hay que descargar solo la variante y componentes necesarios para evitar consumo innecesario de disco.
- Uso comercial permitido por la licencia Apache-2.0, pero verificar la licencia del modelo base Qwen/Qwen3-ForcedAligner-0.6B-hf, que es igualmente Apache-2.0 según la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/Qwen3-ForcedAligner-0.6B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B-hf
- ONNX Runtime: https://onnxruntime.ai/ (no enlazado en la información; referencia oficial del runtime)
- onnxruntime-web (WebGPU/WASM): no disponible enlace directo en la información proporcionada.
