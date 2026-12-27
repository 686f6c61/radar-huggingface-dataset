# Younicorn/opus-mt-pl-en-ONNX

## Resumen

`Younicorn/opus-mt-pl-en-ONNX` es una conversión a formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en` (polaco a inglés), desarrollado por el usuario Younicorn a partir del modelo original de Helsinki-NLP. Empaqueta en un único repositorio los grafos ONNX de todos los componentes del modelo en múltiples precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4), de modo que cualquier programa basado en ONNX Runtime (Python, C++, C#, transformers.js, navegador) puede cargarlos directamente sin necesidad de conversión.

El modelo está pensado para inferencia de traducción polaco-inglés en entornos muy diversos: desde GPU con CUDA o TensorRT hasta CPU, NPU, WebGPU y WASM. Su relevancia radica en que ofrece variantes cuantizadas con métricas de fidelidad respecto al grafo float32 de referencia (similitud coseno), lo que permite a los desarrolladores elegir el equilibrio entre tamaño, velocidad y calidad según el hardware objetivo. El repositorio mide 2,4 GB en total por contener todas las precisiones; cada variante individual ocupa entre 111 MB (q8) y 462 MB (int16).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder), exportada a grafos ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 estático (W8A8), q8 dinámico, yd-q4sf16 (4,5 bits de media, cómputo fp16), mxfp4 (bloques de 32, OCP Microscaling) |
| Idiomas soportados | polaco (pl), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-pl-en` pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura Marian (transformer encoder-decoder) entrenada para traducción automática neuronal. Esta versión no es un reentrenamiento, sino una exportación a grafos ONNX por componentes (`onnx/{component}_{precision}.onnx`) con los pesos externos almacenados en ficheros `*.onnx_data` junto a cada grafo.

Los grafos float32 de referencia se usaron para construir y validar el resto de precisiones, pero no se publican. Las variantes que perdieron calidad o no aportaron ventaja fueron eliminadas. La precisión `yd-q4sf16` ("Youni Dynamic") emplea 4,5 bits de media con cómputo en float16; `mxfp4` utiliza pesos en formato FP4 con bloques de 32 y una escala compartida (OCP Microscaling). No se dispone de información sobre los datos de entrenamiento originales, el número de tokens ni si hubo ajuste por RLHF o DPO en el modelo base.

## Capacidades

- Traducción automática de polaco a inglés (pipeline `translation`).
- Ejecución en múltiples backends de ONNX Runtime: CUDA, TensorRT, CPU, NPU, WebNN, WebGPU y WASM.
- Soporte de navegador mediante `onnxruntime-web` 1.30 o superior (la importación `onnxruntime-web/webgpu` con `executionProviders: ["webgpu"]` es la que evita salidas incorrectas en algunos grafos fp16).
- Variantes optimizadas para distintos hardware: `fp16` (GPU/CPU/WebGPU/WASM), `fp8` (TensorRT/CUDA), `int16` (NPU/CPU/WebNN/WASM), `int8` (NPU/TensorRT/CPU/WebNN/WASM), `q8` (CPU/WASM), `mxfp4` (TensorRT/CPU, destinado a GPU con soporte FP4).
- No se declaran capacidades de tool calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Traducción de documentación técnica polaca a inglés en pipelines de CI/CD: los grafos ONNX se integran con ONNX Runtime para traducir ficheros Markdown o strings de recursos de forma reproducible y sin dependencias de Python pesadas.
- Traducción en el navegador sin servidor: con `onnxruntime-web` y WebGPU o WASM, una aplicación web puede traducir texto polaco localmente en el cliente, aprovechando variantes como `q8` (111 MB) o `fp16` (220 MB).
- Procesamiento por lotes en CPU en entornos sin GPU: la variante `q8` ofrece 17,8 ejecuciones por segundo en un Intel i7-8700K con 345 MB de memoria, adecuada para servidores de bajo coste o contenedores Edge.
- Atención al cliente multilingüe: traducción de conversaciones de usuarios polacos a inglés para su consumo por modelos o agentes que operen en inglés, con despliegue en NPU o WebNN mediante las variantes `int16`/`int8`.
- Traducción de contenido en aplicaciones móviles o embebidas: las variantes cuantizadas de menor tamaño (`q8`, `mxfp4`) permiten incluirlas en aplicaciones con restricciones de memoria al usar ONNX Runtime en NPU o CPU.
- Prototipado e investigación sobre cuantización de traducción: el repositorio publica métricas de fidelidad coseno frente al float32 (de 0,981 en `mxfp4` a 1,000 en `fp16`/`int16`), lo que sirve como base para comparar técnicas de cuantización en tareas reales de MT.
- Traducción en tiempo real en aplicaciones de escritorio (C++, C#): los grafos ONNX se cargan directamente desde esos lenguajes con ONNX Runtime sin depender de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, BLEU, etc.) en la información disponible. El autor sí publica métricas propias de fidelidad coseno frente al grafo float32 y velocidad/memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | Plataformas | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 220 MB | GPU, CPU, WebGPU, WASM | 1,000 | 41,5 ejec./s (GPU) | 1.229 MB |
| fp8 | 169 MB | TensorRT, CUDA | 0,998 | no medido | no medido |
| int16 | 462 MB | NPU, CPU, WebNN, WASM | 1,000 | no medido | no medido |
| int8 | 461 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,985 | 23,0 ejec./s (CPU) | 774 MB |
| q8 | 111 MB | CPU, WASM | 0,994 | 17,8 ejec./s | 345 MB |
| yd-q4sf16 | 163 MB | GPU, CPU, WASM | 0,990 | 39,8 ejec./s (GPU) | 997 MB |
| mxfp4 | 156 MB | TensorRT, CPU | 0,981 | no medido | no medido |

Una "ejecución" se define como una llamada a todos los componentes del modelo sobre entradas grabadas. La memoria indicada es el consumo del proceso con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 345 MB (`q8`, CPU) y ~1.229 MB (`fp16`, GPU) según el caso de la tabla de rendimiento; `int8` ronda los 774 MB y `yd-q4sf16` los 997 MB.
- GPU recomendadas: el autor midió con una NVIDIA RTX 4070 Ti (12 GB) en modo CUDA; las variantes `fp8` y `mxfp4` están pensadas para TensorRT y GPU con soporte FP4 respectivamente. No hay datos para A100, H100 u otras GPU.
- Cabe en GPU de consumo: sí, la RTX 4070 Ti medida (y previsiblemente cualquier GPU con ≥2 GB libres), dado que `fp16` ocupa solo 220 MB de pesos y ~1,2 GB de proceso total.
- Opciones de despliegue: ONNX Runtime en Python, C++ y C#; `onnxruntime-web` 1.30 o superior para navegador (WebGPU y WASM); TensorRT para `fp8`/`mxfp4`/`int8`; WebNN y NPU para `int16`/`int8`; soporte parcial de CPU/WASM para `q8`, `yd-q4sf16` y `mxfp4`.
- Latencia y throughput: 41,5 ejec./s en GPU con `fp16`, 39,8 ejec./s en GPU con `yd-q4sf16`, 23,0 ejec./s en CPU (i7-8700K) con `int8` y 17,8 ejec./s en CPU con `q8` (datos del autor con ONNX Runtime 1.29).
- Nota sobre `mxfp4`: ONNX Runtime 1.29 no tiene kernel para cómputo FP4, por lo que la fidelidad se midió decodificando los pesos a float16; no hay datos de velocidad ni memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-pl-en-ONNX | no disponible | no disponible | pl→en | Apache 2.0 | Hugging Face (ONNX, 7 precisiones) |
| Helsinki-NLP/opus-mt-pl-en (base) | no disponible | no disponible | pl→en | Apache 2.0 | Hugging Face (PyTorch/safetensors) |
| Otros modelos ONNX de OPUS-MT (otras parejas de idiomas) | no disponible | no disponible | por pareja | Apache 2.0 | Hugging Face (diversos autores) |

No se dispone de datos de benchmarks comparativos ni de parámetros de los modelos comparables en la información proporcionada. La diferencia clave frente al modelo base es el formato: esta versión ofrece grafos ONNX con múltiples precisiones cuantizadas y soporte multibackend (CUDA, TensorRT, CPU, NPU, WebGPU, WASM), mientras que el modelo original está orientado a PyTorch/transformers.

## Limitaciones y advertencias

- Solo traduce polaco a inglés; no hay soporte para otros idiomas ni para la dirección inglés-polaco.
- Riesgo de alucinación y errores propios de un modelo Marian entrenado con datos de OPUS; no hay evaluación publicada de calidad BLEU/COMET en esta versión.
- Sesgos heredados del modelo base y de los corpus de entrenamiento originales (no documentados en esta ficha).
- Longitud de contexto no especificada: los segmentos largos deben dividirse manualmente antes de traducir.
- En navegador, la importación `onnxruntime-web` estándar (no `/webgpu`) puede producir salidas incorrectas en algunos grafos `fp16`; es necesario onnxruntime-web 1.30 o superior.
- `mxfp4` requiere hardware con cómputo FP4 para aprovecharse; en ONNX Runtime 1.29 no hay kernel nativo y solo se validó la calidad decodificando a fp16.
- Las memorias de la tabla son de proceso con carga ligera; lotes mayores o el pool de memoria por defecto pueden incrementarlas notablemente.
- Licencia Apache 2.0, igual que el modelo base: uso comercial permitido bajo los términos de dicha licencia.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha (creado el 2026-12-27), sin validación de terceros; se recomienda verificar la fidelidad en el caso de uso propio antes de llevarlo a producción.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-pl-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-pl-en
