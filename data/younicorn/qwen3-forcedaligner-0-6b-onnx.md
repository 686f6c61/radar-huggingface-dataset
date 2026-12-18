# Younicorn/Qwen3-ForcedAligner-0.6B-ONNX

## Resumen

Qwen3-ForcedAligner-0.6B-ONNX es la exportación a formato ONNX del modelo Qwen/Qwen3-ForcedAligner-0.6B-hf, un modelo de 0,6 mil millones de parámetros especializado en alineación forzada (forced alignment) de audio y texto, es decir, la tarea de token-classification que asigna marcas temporales a cada unidad textual respecto a una grabación de voz. La conversión la publica el usuario Younicorn y reúne en un único repositorio múltiples precisiones (fp16, int16, int8, q8, q4f16, q4 y una variante propietaria yd-q4sf16) para su ejecución con cualquier runtime compatible con ONNX Runtime, incluido el navegador mediante WebGPU y WASM.

El modelo base procede de la familia Qwen3 y está orientado a pipelines de reconocimiento de voz (ASR) y subtitulado, donde se necesita sincronizar transcripciones con el audio. Su relevancia actual radica en que ofrece una alternativa cuantizada y portable que puede desplegarse tanto en GPU de consumo como en CPU, NPU o entornos web sin necesidad de infraestructura de servidor dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (modelo base Qwen3-ForcedAligner-0.6B-hf); exportado a grafos ONNX |
| Parametros totales | 0,6B (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 estático (W8A8), q8 dinámico, yd-q4sf16 (4,5 bits de media), q4f16 (4 bits, cómputo fp16), q4 (4 bits, cómputo fp32) |
| Idiomas soportados | zh, en, yue, fr, de, it, ja, ko, pt, ru, es |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX del checkpoint Qwen/Qwen3-ForcedAligner-0.6B-hf, construido sobre la arquitectura Transformer de la familia Qwen3. La tarea es token-classification aplicada a alineación forzada: dado un audio y su transcripción, el modelo predice la posición temporal de cada token o unidad textual. No se dispone de información detallada sobre la composición del dataset de entrenamiento, el número de tokens procesados ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal de este repositorio es la ingeniería de cuantización y empaquetado: cada componente del modelo se distribuye en múltiples precisiones dentro de un mismo repositorio (`onnx/{component}_{precision}.onnx`), con una variante propietaria denominada Youni Dynamic (`yd-q4sf16`) que promedia 4,5 bits y mantiene cómputo en float16. El autor reporta fidelidad (similitud coseno frente al grafo float32 de referencia) de 1,000 en fp16 e int16, 0,999 en q8, yd-q4sf16, q4f16 y q4, y 0,996 en int8. Los grafos float32 de referencia no se publican.

## Capacidades

- Alineación forzada de audio y texto con marcas temporales por token (token-classification).
- Soporte multilingüe en 11 idiomas: chino, inglés, cantonés, francés, alemán, italiano, japonés, coreano, portugués, ruso y español.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Ejecución en GPU (CUDA), CPU, NPU, TensorRT y WebNN según la precisión elegida.
- Inferencia en navegador con onnxruntime-web 1.30 o superior (WebGPU) y WASM.
- No se documentan capacidades de generación de texto libre, tool calling, agentes ni visión; el modelo está especializado en la tarea de alineación.

## Casos de uso

- Subtitulado automático sincronizado: a partir de una transcripción ASR y el audio original, el modelo asigna marcas temporales por token para generar subtítulos con tiempos precisos; su tamaño de 0,6B permite ejecutarlo en CPU o GPU de consumo.
- Karaoke y resaltado de palabras en reproductores: la alineación token a token permite resaltar la palabra activa en tiempo real durante la reproducción, con la variante q4f16 o fp16 en GPU para baja latencia.
- Edición y verificación de transcripciones: dado un texto corregido manualmente, el modelo recalcula los tiempos para detectar desajustes entre audio y transcripción en flujos de control de calidad.
- Búsqueda por fragmentos dentro de audio: indexar grabaciones largas usando las marcas temporales por token para localizar pasajes concretos en archivos de entrevistas, podcasts o reuniones.
- Procesamiento en navegador sin servidor: con onnxruntime-web 1.30+ y WebGPU o WASM, integrar la alineación en aplicaciones web cliente para herramientas de accesibilidad o edición de vídeo ligera.
- Despliegue en dispositivos con NPU: las variantes int16 e int8 (A16W8 y W8A8) están pensadas para NPU, TensorRT y WebNN, útiles en entornos embebidos o de bajo consumo.
- Generación de datasets de entrenamiento ASR: alinear transcripciones existentes con audio para producir corpus etiquetados temporalmente que alimenten modelos de reconocimiento de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad y rendimiento de las distintas precisiones, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.837 MB | GPU, CPU, WebGPU, WASM | 1,000 | 26,7 runs/s (GPU) | 2.367 MB |
| int16 | 1.405 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 1.405 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,996 | 1,7 runs/s (CPU) | 1.471 MB |
| q8 | 920 MB | CPU, WASM | 0,999 | 0,55 runs/s | 995 MB |
| yd-q4sf16 | 895 MB | GPU, CPU, WebGPU, WASM | 0,999 | 24,1 runs/s (GPU) | 1.757 MB |
| q4f16 | 1.185 MB | GPU, CPU, WebGPU, WASM | 0,999 | 24,7 runs/s (GPU) | 1.715 MB |
| q4 | 2.099 MB | CPU, WASM | 0,999 | 1,3 runs/s | 2.115 MB |

Una ejecución ("run") corresponde a una llamada de todos los componentes sobre entradas grabadas.

## Requisitos de hardware

- VRAM estimada: entre 995 MB (q8 en CPU) y 2.367 MB (fp16 en GPU) según la precisión; el repositorio completo ocupa 13,7 GB.
- GPU recomendadas: cualquier GPU con CUDA para las variantes fp16, yd-q4sf16 y q4f16; el autor midió con una RTX 4070 Ti (12 GB) a 24-27 runs/s.
- Cabe en GPU de consumo: sí, las variantes fp16 y q4f16 caben en tarjetas con 4 GB o más de VRAM; las variantes CPU (q8, q4) no requieren GPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30+ con WebGPU o WASM, TensorRT e WebNN para las variantes int8 e int16.
- Latencia y throughput: 26,7 runs/s en GPU con fp16, 24,7 runs/s con q4f16, 24,1 runs/s con yd-q4sf16; en CPU, 1,7 runs/s con int8, 1,3 runs/s con q4 y 0,55 runs/s con q8.
- Nota: la variante yd-q4sf16 no incluye `embed_tokens`; debe tomarse el de fp16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ForcedAligner-0.6B-ONNX (este) | 0,6B | no disponible | apache-2.0 | ONNX cuantizado (7 precisiones) | Hugging Face |
| Qwen/Qwen3-ForcedAligner-0.6B-hf (base) | 0,6B | no disponible | apache-2.0 | safetensors (presumible) | Hugging Face |
| Otros modelos de alineación forzada | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no incluye datos de benchmarks ni de modelos comparables de la misma categoría; la única comparación documentada es frente al propio modelo base y al grafo float32 de referencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el mismo sentido que en modelos generativos, pero la alineación puede producir marcas temporales incorrectas en audio ruidoso o con transcripciones erróneas; no se documentan tasas de error.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el soporte se limita a los 11 idiomas listados y no se especifica el rendimiento por idioma.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, heredada del modelo base.
- Caveats para producción: en navegador es obligatorio onnxruntime-web 1.30 o superior para WebGPU; con el import plano `onnxruntime-web` las capas de 8 bits (yd-q4sf16) no cargan y algunos grafos fp16 dan salidas incorrectas. La variante yd-q4sf16 requiere el `embed_tokens` de fp16. Los grafos float32 de referencia no se publican, por lo que la fidelidad no puede verificarse de forma independiente contra ellos. La memoria reportada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/Qwen3-ForcedAligner-0.6B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B-hf
