# xThr45hx/Bonsai-27B-Tensor_G6

## Resumen

Bonsai-27B-Tensor_G6 es un paquete de programas NPU compilados para el acelerador Tensor G6 de Google (Pixel 11) que ejecutan el modelo Bonsai-27B de PrismML, un modelo multimodal de 27.000 millones de parámetros cuantizado a 1 bit por peso. Lo publica el usuario xThr45hx y se apoya en el motor `bonsai_npu` del repositorio pixel-tensor-npu. El modelo base es `prism-ml/Bonsai-27B-gguf`, derivado a su vez de Qwen3.6-27B de Alibaba Cloud bajo licencia Apache-2.0.

El problema que resuelve es la inferencia de un modelo de 27B en un dispositivo móvil sin GPU dedicada: todas las multiplicaciones de matrices de pesos se ejecutan en la NPU del Tensor G6, con pesos nativos de 1 bit (width code 0) y escalas fp16. El repositorio ocupa 8,4 GB y los programas compilados suman 4,7 GB (3,9 GB para las 63 capas del tronco y 0,55 GB para el drafter).

Es relevante porque demuestra inferencia local de un modelo de 27B con visión en un teléfono: según la model card, alcanza 6,41 tok/s en prosa y 11,69 tok/s en código con decodificación especulativa, con coincidencia bit a bit verificada frente a llama.cpp en el silicio del Tensor G6. La arquitectura del modelo es un híbrido Qwen3.5 con 48 capas DeltaNet y 16 capas de atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: 48 capas DeltaNet + 16 capas de atención (63 capas de tronco) |
| Parametros totales | 27B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se mencionan buckets de contexto en la atención KV int4 y una prueba con prompt de 5.462 tokens) |
| Tipos de cuantizacion | 1 bit nativo (width code 0) con escalas fp16; GGUF complementarios Q1_0, Q4_1 (drafter) y Q8_0 (mmproj de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (los programas compilados con el Tensor SDK de Google no quedan cubiertos por la licencia MIT del runtime) |
| Formato de pesos | Programas NPU binarios (.bin) por capa + GGUF para vocabulario, embeddings, drafter y visión |

## Arquitectura y entrenamiento

El modelo subyacente es Bonsai-27B de PrismML, construido a partir de Qwen3.6-27B de Alibaba Cloud (Apache-2.0). La arquitectura es híbrida: 48 capas DeltaNet (atención lineal con estado recurrente) y 16 capas de atención estándar, con atención KV cuantizada a int4 organizada en buckets de contexto. Los pesos originales se recodifican al formato de 1 bit propio de la NPU del Tensor G6, con escalas en fp16.

Este repositorio no contiene pesos entrenados nuevos: son los pesos de Bonsai-27B re-encodificados y compilados con el Tensor SDK de Google para ejecutarse en la NPU. Se incluyen 69 programas NPU más 65 variantes T=4 que comparten pesos: capas fusionadas de DeltaNet + MLP + proyección de entrada, capas de atención, 4 partes del LM-head, programas de estado de DeltaNet y los programas de tronco, contexto y Markov del drafter DSpark. La compilación de pesos de 1 bit nativos (width code 0) sustituyó a una versión previa con compresión Huffman, reduciendo la latencia por capa de 2.270 µs a 1.342 µs. No se dispone de datos sobre el conjunto de entrenamiento, número de tokens, ni si hubo RLHF o DPO, más allá de que el modelo base deriva de Qwen3.6-27B.

## Capacidades

- Generación de texto en modo chat, con decodificación especulativa mediante el drafter DSpark.
- Capacidades de visión (pipeline image-text-to-text) a través de `Bonsai-27B-mmproj-Q8_0.gguf`; la primera palabra con visión tarda unos 35 s (o unos 75 s en modo detallado) y requiere unos 8 GB de RAM libre.
- Procesamiento de contexto largo: una prueba con prompt de tipo needle de 5.462 tokens devolvió la respuesta correcta.
- Ejecución de todas las multiplicaciones de matrices de pesos en la NPU del Tensor G6.
- Precisión numérica verificada: los logits coinciden con llama.cpp en CPU (coseno ≥ 0,99997 y texto greedy idéntico).
- No se indica soporte de tool calling, function calling, agentes ni capacidades de audio en la información disponible.

## Casos de uso

- Chat local en el Pixel 11: ejecutar un modelo de 27B en el propio teléfono con el motor `bonsai_npu` en modo `--chat`, sin depender de la nube y con ~5,1 GB de dma-buf reservados por el motor.
- Generación de código en el dispositivo: el modo código alcanza 11,69 tok/s con el drafter, adecuado para autocompletar fragmentos o asistir en edición de código sin conexión.
- Descripción y análisis de imágenes en el dispositivo: la integración de visión permite procesar imágenes de la cámara o de la galería localmente; conviene modo no detallado para reducir el tiempo hasta la primera palabra a unos 35 s.
- Asistente sobre documentos largos: la prueba con un prompt de 5.462 tokens con respuesta correcta sugiere uso para preguntas sobre textos extensos almacenados localmente.
- Prototipado de inferencia en NPU: el repositorio incluye variantes T=4 y programas de estado, útil para evaluar rendimiento y consumo energético (0,49 J por token de prompt) en investigación sobre aceleradores móviles.
- Redacción de texto largo en movilidad: 6,41 tok/s en prosa con generación greedy permiten escribir respuestas o resúmenes de cientos de tokens con bajo consumo de CPU (0,13 núcleos para el proceso).
- Evaluación comparativa de formatos de cuantización en NPU: los pesos de 1 bit nativos con escalas fp16 sirven como referencia reproducible frente a la versión Huffman previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son mediciones de la model card:

| Métrica | Valor |
|---|---|
| Coincidencia de logits frente a llama.cpp (CPU) | coseno ≥ 0,99997, texto greedy idéntico |
| Latencia por capa de 27B (1 bit nativo) | 1.342 µs (frente a 2.270 µs con Huffman) |
| Velocidad de decodificación en NPU, prosa | 6,41 tok/s (greedy, con drafter) |
| Velocidad de decodificación en NPU, código | 11,69 tok/s (greedy, con drafter) |
| Prompt de 5.462 tokens (needle) | respuesta correcta; prefill 13,3 tok/s; ~10 tok/s de generación |
| Energía por token de prompt | 0,49 J |
| Uso de CPU del proceso | 0,13 núcleos |
| Tiempo de carga | ~5 s |
| Tiempo hasta la primera palabra con visión | ~35 s (~75 s en modo detallado) |

## Requisitos de hardware

- Dispositivo objetivo: Google Tensor G6, Pixel 11 (mediciones hechas en Pixel 11 Pro XL).
- VRAM/RAM: el motor reserva ~5,1 GB de dma-buf y debe arrancarse con al menos ~7 GB de RAM libre; la visión necesita unos 8 GB de RAM libre.
- No cabe en GPU de consumo convencional: los programas están compilados para la NPU del Tensor G6, no para CUDA ni ROCm.
- Opciones de despliegue: motor `bonsai_npu` y página web `bonsai-web` del repositorio pixel-tensor-npu, con `build.sh` en `models/bonsai27`; requiere compilar `atomic-llama-cpp-turboquant` (commit 8d93507) y ejecutar como root (`su`).
- Los GGUF complementarios (`Bonsai-27B-Q1_0.gguf`, `Bonsai-27B-dspark-Q4_1.gguf`, `Bonsai-27B-mmproj-Q8_0.gguf`) se descargan por separado desde `prism-ml/Bonsai-27B-gguf`, revisión f10afb355f104535e3e3e98cf7ab7795c72bd292.
- Latencia y throughput: ver tabla de benchmarks (1.342 µs por capa, 6,41-11,69 tok/s de decodificación, 13,3 tok/s de prefill).
- El proceso se ejecuta en terminal con `LD_LIBRARY_PATH=/system/lib64:/vendor/lib64 ./bonsai_npu ... -t 4`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en dispositivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai-27B-Tensor_G6 | 27B, 1 bit nativo en NPU | no disponible (probado con 5.462 tokens) | 6,41 tok/s prosa, 11,69 tok/s código en Pixel 11 Pro XL | Apache-2.0; programas NPU fuera de la MIT del runtime | Hugging Face, 178 descargas |
| prism-ml/Bonsai-27B-gguf (base) | 27B, GGUF Q1_0 | no disponible | Sin programa NPU; ejecutable en CPU/servidor con llama.cpp | Apache-2.0 | Hugging Face |
| Qwen3.6-27B (modelo fuente) | 27B | no disponible | No optimizado para NPU Tensor G6 | Apache-2.0 | Alibaba Cloud |
| Modelos móviles de ~3B en dispositivo | ~3B | no disponible | No disponible para comparación directa | variables | ecosistema GGUF |

No se dispone de datos de benchmarks comunes (MMLU, HumanEval, GSM8K) para comparar de forma objetiva con estas alternativas.

## Limitaciones y advertencias

- El paquete es específico del Tensor G6 y del Pixel 11: no es portable a otras NPU ni a GPU estándar.
- Los programas se compilaron con el Tensor SDK de Google y no están cubiertos por la licencia MIT del runtime; hay que revisar `LICENSE.txt` y `NOTICE.txt` antes de redistribuir.
- Requiere ejecución como root (`su`) y la compilación del motor depende de una versión concreta (`atomic-llama-cpp-turboquant`, commit 8d93507).
- El consumo de memoria es elevado para un móvil: ~5,1 GB de dma-buf y al menos ~7 GB de RAM libre (8 GB con visión).
- La latencia hasta la primera palabra con visión es alta (35 s, 75 s en modo detallado), no apta para interacción fluida con imágenes.
- La cuantización a 1 bit puede degradar tareas de razonamiento fino y matemáticas; la model card solo verifica coincidencia de logits frente a llama.cpp, no calidad en benchmarks.
- No se indica el conjunto de idiomas soportados; no se garantiza calidad en castellano.
- El modelo deriva de Qwen3.6-27B: hereda los sesgos y riesgos de alucinación del modelo fuente, sin evaluaciones publicadas en esta ficha.
- La página web de chat (`bonsai-web`) también requiere `su`; el uso en producción depende de permisos de sistema.
- Las cifras de rendimiento son mediciones del autor en un dispositivo concreto (Pixel 11 Pro XL) y pueden variar según versión de firmware y térmica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xThr45hx/Bonsai-27B-Tensor_G6
- Modelo base GGUF: https://huggingface.co/prism-ml/Bonsai-27B-gguf
- Repositorio del motor NPU (código): https://github.com/xThr45hx-npu/pixel-tensor-npu
- Instrucciones del motor para bonsai27: https://github.com/xThr45hx-npu/pixel-tensor-npu/tree/main/models/bonsai27#chat-page-and-vision
- Dependencia de compilación: https://github.com/AtomicBot-ai/atomic-llama-cpp-turboquant
