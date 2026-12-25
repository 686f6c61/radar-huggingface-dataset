# nfa04/glm-ocr-onnx

## Resumen

GLM-OCR ONNX es una conversión a formato ONNX del modelo zai-org/GLM-OCR, un modelo de visión-lenguaje de 0,9 mil millones de parámetros orientado a OCR (reconocimiento óptico de caracteres), publicado por el usuario nfa04 en Hugging Face. No se trata de un modelo nuevo: el autor ha exportado los pesos originales a dos grafos ONNX (codificador visual y modelo de lenguaje con cabeza de salida) y los ha cuantizado a posteriori sin ningún tipo de reentrenamiento, ajuste fino ni datos de calibración.

El propósito es ejecutar lectura de líneas de escritura manuscrita con ONNX Runtime en dispositivos convencionales (CPU de escritorio, GPU integradas vía WebGPU y, mediante una variante específica, teléfonos Android con Qualcomm QNN). La cuantización reduce el peso del codificador visual a 8 bits y el del modelo de lenguaje a 4 bits, lo que permite que el conjunto (unos 727 MB en su configuración principal) quepa en hardware modesto.

Es relevante porque demuestra una ruta práctica para desplegar modelos de OCR basados en transformers en entornos sin GPU dedicada, incluyendo navegador y móvil, manteniendo la licencia MIT del modelo original (zai-org/GLM-OCR).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base GLM-OCR de zai-org; exportado a dos grafos ONNX: codificador visual y modelo de lenguaje) |
| Parametros totales | 0,9 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Peso entero post-entrenamiento con `onnxruntime` `MatMulNBits`: pesos del codificador visual a 8 bits (bloque 128), pesos del modelo de lenguaje y cabeza de salida a 4 bits (bloque 128), tabla de embeddings a int8 con una escala por fila; variante de navegador a 4 bits (bloque 32); variante de teléfono en fp16 sin cuantizar; activaciones en coma flotante |
| Idiomas soportados | No disponibles en la model card (el autor menciona pruebas con escritura manuscrita en alemán e inglés) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafo + `.data`), `embeddings.bin`, `vocab.txt` |

Ficheros principales:

| Fichero | Contenido | Tamano |
|---|---|---|
| `vision.onnx` | Codificador visual, pesos 8 bits | 430 MB |
| `vision-web.onnx` | Codificador visual, pesos 4 bits (WebGPU) | 261 MB |
| `text.onnx` | Modelo de lenguaje + cabeza de salida, pesos 4 bits | 297 MB |
| `text-lora.onnx` | `text.onnx` con entradas LoRA para adaptador personal | 297 MB |
| `train_step.onnx` + `.data` | Grafo de entrenamiento (pérdida y gradiente de adaptador) para LoRA en dispositivo | 27 + 587 MB |
| `embeddings.bin` | Tabla de vectores de palabra (59392 x 1536 int8 + 59392 escalas fp32) | 88 MB |
| `vision-gpu.part1.onnx` … `part5.onnx` | Codificador visual fp16 sin cuantizar, en 5 partes (QNN Android) | 870 MB |
| `vocab.txt` | 59246 tokens ordinarios, BPE a nivel de byte | 0,6 MB |
| `SHA256SUMS` | Sumas de verificación | — |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base zai-org/GLM-OCR (0,9 mil millones de parámetros), aunque la model card de esta conversión no detalla la arquitectura interna. La exportación reescribe el código sin alterar el cómputo: sustituye los objetos de caché y bucles de Python de `transformers` por entradas de tensor planas, convierte las capas `Conv3d`/`Conv2d` de parches en multiplicaciones matriciales y omite la cabeza de predicción multi-token (no usada para lectura). El export en fp32 reproduce los mismos tokens que el modelo original en PyTorch, verificado token a token en líneas de prueba.

No hubo ningún entrenamiento: ni reentrenamiento, ni ajuste fino, ni destilación, ni datos de calibración. La cuantización es post-entrenamiento, solo de pesos, con redondeo al más cercano (`MatMulNBits`). El vocabulario del tokenizador es el original. La variante de teléfono (`vision-gpu.part*.onnx`) es el codificador sin cuantizar en fp16, dividido en cinco grafos para evitar exceder la memoria de dispositivos Android de 6 GB al compilar para Qualcomm QNN. La variante LoRA añade entradas de adaptador al modelo de lenguaje y se acompaña de un grafo de entrenamiento (`train_step.onnx`) para ajuste LoRA en dispositivo.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes, con enfoque en lectura de líneas de escritura manuscrita.
- Generación de texto a partir de imagen como tarea principal (`image-to-text`).
- Ejecución en navegador mediante WebGPU (`vision-web.onnx` + `text.onnx` + `embeddings.bin` con onnxruntime-web).
- Ejecución en móvil Android con Qualcomm QNN mediante la variante en cinco partes fp16.
- Adaptación personal mediante LoRA en dispositivo (grafo `train_step.onnx` y `text-lora.onnx`).
- No hay información disponible sobre tool calling, agentes, razonamiento multi-paso ni capacidades multilingües declaradas.

## Casos de uso

- Digitalización de notas manuscritas en aplicaciones de toma de notas: el modelo lee líneas de escritura y produce texto, pensado para ejecutarse en CPU de escritorio sin GPU dedicada con ONNX Runtime.
- OCR en navegador sin servidor: con `vision-web.onnx`, `text.onnx` y `embeddings.bin` ejecutados mediante onnxruntime-web con WebGPU, se puede ofrecer lectura de manuscritos en una web sin enviar imágenes a un backend.
- OCR en teléfonos Android: la variante en cinco partes fp16 para QNN permite ejecutar el codificador visual en dispositivos con 6 GB de memoria, compilando cada parte por separado.
- Adaptación a la letra del usuario: el grafo `train_step.onnx` y `text-lora.onnx` permiten ajustar un adaptador LoRA en el propio dispositivo para mejorar la lectura de una caligrafía concreta.
- Pipelines de extracción de texto en documentos escaneados: integrable en flujos de digitalización de archivos con CPU, dado que el conjunto principal pesa unos 727 MB y no requiere GPU.
- Prototipado e investigación en OCR con modelos de visión-lenguaje: al ser una conversión ONNX de un modelo MIT, sirve para experimentar con cuantización y despliegue en entornos con restricciones de memoria.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye una evaluación de tasa de error de carácter (CER) sobre 68 líneas de escritura manuscrita del autor (alemán e inglés, puntuación estricta, cambiando el codificador visual y manteniendo el modelo de lenguaje a precisión completa):

| Configuracion | CER |
|---|---|
| `vision-web.onnx` (4 bits, bloque 32) + LM precision completa | 13,3 % |
| Codificador 8 bits, mismo tamano de bloque + LM precision completa | 11,5 % |
| `vision.onnx` (8 bits) + `text.onnx` (4 bits) | 10,9 % |

La combinación `vision-web.onnx` + `text.onnx` (4 bits) no se evaluó como par.

Tiempos de una pasada de visión sobre una línea de 10 x 100 parches, medidos en un escritorio con Ryzen y Radeon 780M:

| Ejecucion | Tiempo |
|---|---|
| `vision.onnx`, ONNX Runtime (Python, CPU), 8 hilos | 1,8 s |
| `vision-web.onnx`, ONNX Runtime (Python, CPU), 8 hilos | 1,5 s |
| `vision-web.onnx`, onnxruntime-web 1.30, WebGPU (Chromium, Radeon 780M) | 3,1 s |
| `vision.onnx`, onnxruntime-web, wasm, 1 hilo | 36,5 s |

La salida de la ejecución WebGPU coincide con la de CPU con una diferencia de aproximadamente 1e-3.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el conjunto principal (`vision.onnx` 430 MB + `text.onnx` 297 MB + `embeddings.bin` 88 MB) suma unos 815 MB de pesos; con activaciones en fp32 puede requerir memoria adicional no cuantificada en la model card.
- No se recomiendan GPU concretas (A100, H100, RTX 4090): la model card describe ejecución en CPU de escritorio y en GPU integrada vía WebGPU; no hay datos de GPU dedicadas.
- Cabe en GPU de consumo integrada: probado en Radeon 780M mediante WebGPU; también en CPU de escritorio.
- Teléfonos Android: variante en cinco partes fp16 (870 MB en total) para QNN; el autor indica que compilar el codificador completo (868 MB) superaba 3,3 GB de memoria en un teléfono con 6 GB.
- Opciones de despliegue: ONNX Runtime (Python 1.24), plugin de Flutter (1.28), onnxruntime-web 1.30 con WebGPU, Qualcomm QNN para Android. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 1,8 s (codificador 8 bits en CPU, 8 hilos), 1,5 s (4 bits en CPU), 3,1 s (WebGPU en Radeon 780M), 36,5 s (wasm, 1 hilo) por línea de 10 x 100 parches.
- No probado en teléfonos según la model card.

## Comparativa con modelos similares

No disponible. La model card no proporciona comparativas con otros modelos de OCR ni con el modelo base zai-org/GLM-OCR en formato PyTorch más allá de la verificación de tokens idénticos en el export fp32.

## Limitaciones y advertencias

- No es un modelo nuevo: es una conversión y cuantización de zai-org/GLM-OCR; las preguntas sobre la conversión deben dirigirse al autor de la conversión (nfa04), no a zai-org.
- El redondeo de pesos provoca diferencias ligeras en la salida respecto al modelo original; no se garantiza identidad de resultados.
- La variante de 4 bits del codificador visual (`vision-web.onnx`) pierde precisión: CER de 13,3 % frente a 10,9 % con la configuración principal.
- No se ha probado en teléfonos; la variante QNN se describe como diseñada para ello, pero sin resultados de pruebas publicados.
- El autor no declaró idiomas soportados; las pruebas se limitan a alemán e inglés, por lo que no hay garantía para otros idiomas.
- Riesgo de alucinación no evaluado ni documentado en la model card.
- Sesgos no documentados.
- La cabeza de predicción multi-token se omitió en la exportación (no se usa para lectura).
- Licencia MIT heredada del modelo base: permite uso comercial con atribución; no se indican restricciones adicionales.
- Despliegue probado con versiones concretas (ONNX Runtime 1.24 en Python, 1.28 en Flutter, 1.30 en onnxruntime-web); otras versiones pueden no funcionar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nfa04/glm-ocr-onnx
- Modelo base: https://huggingface.co/zai-org/GLM-OCR
- Código del modelo original: https://github.com/zai-org/GLM-OCR
