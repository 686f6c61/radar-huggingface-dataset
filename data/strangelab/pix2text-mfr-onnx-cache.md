# strangelab/pix2text-mfr-onnx-cache

## Resumen

`strangelab/pix2text-mfr-onnx-cache` es una conversión a ONNX del modelo de reconocimiento de fórmulas matemáticas (MFR) de Pix2Text, publicada por Strange Lab. El modelo original, desarrollado por BreezeDeus, transcribe imágenes de fórmulas matemáticas recortadas a cadenas LaTeX. Esta versión mantiene intactos el encoder, el tokenizer y los parámetros FP32 del decoder originales, pero añade un mecanismo de caché de atención (KV-cache) exportado a ONNX para acelerar la decodificación autoregresiva.

La relevancia de esta ficha radica en que el paquete no cambia el modelo, sino la ruta de inferencia: reutiliza el estado de atención del decoder entre pasos de generación. Según el autor, esto reduce el tiempo mediano de reconocimiento en CPU de 186 ms a 92 ms sobre 32 recortes congelados de UniMER-Test, manteniendo las 32 cadenas LaTeX idénticas. En un navegador con ONNX Runtime Web (WASM), la mediana baja de 757 ms a 365 ms.

El paquete está pensado para integrarse en Pix2Text 1.1.7 y en aplicaciones web de OCR de fórmulas. El repositorio ocupa aproximadamente 0,1 GB y se distribuye con licencia MIT. Es importante no confundirlo con el modelo MFR 1.5, que tiene su propio paquete ONNX separado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (transformer) para image-to-text; exportado a ONNX con decoder cacheado |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (vocabulario de 1.200 tokens) |
| Tipos de cuantización | no disponible; el decoder conserva parámetros FP32 originales |
| Idiomas soportados | no disponible (la salida es LaTeX, independiente del idioma natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (`decoder_model_merged.onnx` y ficheros del encoder/tokenizer); no se indican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es el checkpoint MFR original de Pix2Text (`breezedeus/pix2text-mfr`), un encoder-decoder de visión transformado a ONNX. El encoder procesa la imagen recortada de la fórmula y el decoder genera la secuencia LaTeX token a token sobre un vocabulario de 1.200 tokens. Strange Lab no reentrena ni modifica los pesos: el encoder y el tokenizer coinciden con los ficheros del publicador original y el decoder mantiene los parámetros FP32.

La innovación técnica de este paquete es la exportación del decoder con caché de atención (`decoder_model_merged.onnx`), que evita recalcular las claves y valores de atención en cada paso de generación. Esto se traduce en una reducción de latencia sin cambios en la salida. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original dentro de la información proporcionada.

## Capacidades

- Reconocimiento de fórmulas matemáticas: convierte una imagen recortada de una ecuación en una cadena LaTeX.
- Salida con vocabulario LaTeX de 1.200 tokens del checkpoint MFR original.
- Decodificación con caché de atención para reducir latencia en CPU y en WASM.
- Ejecución en navegador mediante ONNX Runtime Web (WASM), con integración en OCR Buddy 2.6.1.
- Ejecución nativa en CPU con ONNX Runtime y `CPUExecutionProvider`.
- Compatibilidad con Pix2Text 1.1.7 mediante `LatexOCR` y `more_model_configs`.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalización de apuntes y libros científicos: el modelo transcribe recortes de ecuaciones a LaTeX para su inclusión en documentos editables, con latencia mediana de 92 ms en CPU tras el calentamiento.
- Integración en editores de fórmulas web: al ejecutarse en ONNX Runtime Web, permite reconocer fórmulas en el navegador sin enviar imágenes a un servidor, con una mediana de 365 ms en Chromium WASM.
- Pipeline de conversión de PDF técnicos: combinado con un detector de regiones de fórmula, se usa para extraer y reconstruir el contenido matemático de artículos y patentes.
- Herramienta de accesibilidad: convierte imágenes de fórmulas en texto LaTeX legible por lectores de pantalla y sintetizadores, reutilizando la misma ruta de inferencia en CPU.
- Preprocesado para entrenamiento de modelos matemáticos: genera pares imagen-LaTeX a partir de corpus de ecuaciones para aumentar datasets supervisados.
- Aplicación de escritorio offline: al no requerir GPU y caber en un repositorio de 0,1 GB, se despliega en equipos sin acelerador mediante ONNX Runtime con dos hilos de CPU.
- Integración en sistemas de gestión de contenido educativo: permite pegar una captura de una fórmula y obtener el LaTeX para publicarlo en un LMS.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son mediciones de latencia sobre 32 recortes congelados de UniMER-Test, sin métricas de precisión de reconocimiento (no se reportan tasas de acierto, BLEU ni exact match).

| Entorno | Decoder original | Decoder con caché |
|---|---|---|
| Pix2Text nativo en CPU (Apple M4, 2 hilos ONNX Runtime), mediana en caliente | 186 ms | 92 ms |
| OCR Buddy en Chromium WASM, mediana | 757 ms | 365 ms |

El autor indica que las 32 cadenas LaTeX se mantuvieron idénticas y que las decisiones de abstención también coincidieron en el caso del navegador. No se han publicado resultados de benchmarks de precisión en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el paquete está orientado a inferencia en CPU.
- GPU recomendadas: no se documentan; la ruta soportada es `CPUExecutionProvider` de ONNX Runtime.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,1 GB y el modelo se ejecuta en CPU (probado en Apple M4 con dos hilos).
- Despliegue nativo: ONNX Runtime con `CPUExecutionProvider` dentro de Pix2Text 1.1.7.
- Despliegue web: ONNX Runtime Web (WASM) en el navegador; requiere una build de OCR Buddy con soporte de caché para usar `decoder_model_merged.onnx`.
- Latencia estimada: mediana de 92 ms en CPU nativa y 365 ms en WASM tras el calentamiento, según las mediciones del autor.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Formato | Licencia | Enfoque |
|---|---|---|---|---|
| `strangelab/pix2text-mfr-onnx-cache` | Vision-encoder-decoder ONNX con decoder cacheado | ONNX | MIT | OCR de fórmulas a LaTeX, optimizado para CPU y navegador |
| `breezedeus/pix2text-mfr` | Vision-encoder-decoder (checkpoint original) | PyTorch | MIT | OCR de fórmulas a LaTeX, referencia de precisión |
| `strangelab/pix2text-mfr-1.5-onnx-cache` | Vision-encoder-decoder ONNX con decoder cacheado | ONNX | MIT | Versión equivalente para el modelo MFR 1.5 |

La comparación con alternativas de otros autores (por ejemplo, modelos de OCR de fórmulas basados en TrOCR o Nougat) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo reconoce fórmulas matemáticas recortadas; no realiza detección de región ni OCR de texto general.
- La caché de decodificación requiere una build compatible: OCR Buddy necesita una versión con soporte de caché para usar `decoder_model_merged.onnx`.
- No se han publicado métricas de precisión (exact match, BLEU) en la información disponible; solo latencia y conservación de las 32 cadenas de prueba.
- El vocabulario está limitado a los 1.200 tokens del checkpoint original, lo que puede restringir comandos LaTeX poco frecuentes.
- No hay datos sobre sesgos, tasas de alucinación ni comportamiento en idiomas distintos del matemático.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del checkpoint base y de las dependencias (Pix2Text, cnstd, cnocr) antes de desplegar en producción.
- El paquete se distribuye como artefacto ONNX sin garantías de mantenimiento; el autor original del modelo es BreezeDeus, no Strange Lab.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/pix2text-mfr-onnx-cache
- Decoder cacheado: https://huggingface.co/strangelab/pix2text-mfr-onnx-cache/blob/main/decoder_model_merged.onnx
- Modelo base original: https://huggingface.co/breezedeus/pix2text-mfr/tree/bea257edb2653f2ae413b084f2ac0e8299d08df0
- Paquete ONNX para MFR 1.5: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache
- Dataset UniMER-Test: https://huggingface.co/datasets/wanderkid/UniMER_Dataset/tree/2343ddd963290469da36ca83e3a56c66e068add9
- Código de OCR Buddy: https://github.com/Fanfulla/OCR-buddy/tree/ff41a02637e5c84c183bac29270d50aa8137b7b2
- Licencia MIT: https://huggingface.co/strangelab/pix2text-mfr-onnx-cache/blob/main/LICENSE
