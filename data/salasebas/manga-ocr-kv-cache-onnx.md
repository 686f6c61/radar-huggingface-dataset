# salasebas/manga-ocr-kv-cache-onnx

## Resumen

`salasebas/manga-ocr-kv-cache-onnx` es una exportación a ONNX del decodificador del modelo de OCR para manga `kha-white/manga-ocr-base`, con estado de atención cacheado (KV cache). El autor, salasebas, mantiene los pesos originales sin cambios y solo reempaqueta el decodificador para que pueda ejecutarse de forma eficiente en el navegador mediante ONNX Runtime Web, concretamente en la extensión Yomi, que traduce manga en contexto.

El problema que resuelve es de eficiencia en inferencia autoregresiva: las exportaciones ONNX previas de manga-ocr no incluían caché en el decodificador, por lo que cada token generado reprocesaba todos los tokens anteriores y recalculaba las claves y valores de atención cruzada sobre las 197 posiciones del encoder. Con este export, cada paso lee un único token y reutiliza el estado cacheado, lo que reduce el tiempo de lectura de 46 páginas de prueba japonesas de 114,7 s a 12,4 s con idéntica salida de texto.

La relevancia actual es doble: por un lado, demuestra una técnica de exportación que `optimum` no cubre (decodificador BERT con caché); por otro, habilita OCR de manga en el cliente, sin servidor, con modelos cuantizados int8 de apenas 27 MB para el decodificador. El modelo hereda la arquitectura y el entrenamiento del original: un encoder ViT y un decodificador tipo BERT con vocabulario japonés de 6144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ViT + decodificador tipo BERT con atención cruzada (exportado a ONNX con KV cache) |
| Parametros totales | no disponible (repo de 0,1 GB; decodificador fp32 108 MB, int8 27 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 197 posiciones de encoder; decodificación autoregresiva con `past` creciente (límite no especificado) |
| Tipos de cuantizacion | fp32 y int8 dinámico (ONNX Runtime) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`cross_kv.onnx`, `cross_kv_int8.onnx`, `decoder_step.onnx`, `decoder_step_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo original `kha-white/manga-ocr-base` combina un encoder de visión tipo ViT que produce un `last_hidden_state` de forma `[batch, 197, 768]` con un decodificador tipo BERT que atiende de forma cruzada a esas 197 posiciones. Este repositorio no reentrena nada: exporta únicamente el decodificador a ONNX con dos grafos separados. El primero, `cross_kv`, calcula una vez por lote las claves y valores de atención cruzada a partir de la salida del encoder, con forma de salida `[batch, 2, 2, 12, 197, 64]` (lote, capa, clave/valor, cabeza, posición, dimensión de cabeza). El segundo, `decoder_step`, procesa un token por paso con `input_ids` de forma `[batch, 1]`, `self_kv` acumulado y `cross_kv` reutilizado, devolviendo `logits` de forma `[batch, 6144]` y el nuevo `present_self_kv`.

La innovación técnica es la inclusión de caché de auto-atención y el precálculo de la atención cruzada, algo que `optimum` no puede exportar para un decodificador BERT. El script `export-manga-ocr-kv.py` construye el forward del decodificador a partir de las capas propias del modelo y valida los logits cacheados contra el decodificador completo de Transformers, con una diferencia máxima de 1,1 × 10⁻⁵. Los ficheros se generaron desde el commit `aa6573bd10b0d446cbf622e29c3e084914df9741` con PyTorch 2.15.0, Transformers 4.57.6 y ONNX Runtime 1.32.0, y dos ejecuciones producen ficheros idénticos byte a byte. No se detallan datos de entrenamiento ni procesos de RLHF/DPO en la información disponible.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre recortes de viñetas de manga en japonés, con salida de texto.
- Decodificación autoregresiva por token con caché de auto-atención y atención cruzada precalculada.
- Ejecución en navegador mediante ONNX Runtime Web (caso de uso de la extensión Yomi).
- Procesamiento por lotes de recortes: todos los recortes de un lote comparten longitud y pueden eliminarse filas de recortes terminados del eje de lote de `self_kv` y `cross_kv`.
- Restricción de generación heredada del modelo original: se prohíbe repetir cualquier secuencia de 3 tokens.
- No soporta tool calling, function calling, agentes, visión general, audio ni modo de razonamiento: es un OCR especializado de un solo idioma.

## Casos de uso

- Traducción de manga en el navegador: la extensión Yomi ejecuta estos ficheros con ONNX Runtime Web para leer y traducir viñetas in situ, sin enviar imágenes a un servidor; el KV cache reduce el tiempo de lectura de 46 páginas de 114,7 s a 12,4 s.
- Digitalización de colecciones de manga: procesamiento por lotes de recortes de viñetas para extraer texto japonés y alimentar pipelines de traducción o indexación, aprovechando el precálculo de `cross_kv` una sola vez por lote.
- Aplicaciones móviles o de escritorio offline: con el decodificador int8 de 27 MB y el encoder ViT de `onnx-community/manga-ocr-base-ONNX`, el conjunto cabe en dispositivos con recursos limitados y funciona sin conexión.
- Herramientas de accesibilidad para lectores de manga: superposición de texto reconocido sobre la imagen original en tiempo real, con latencia baja gracias a la decodificación de un token por paso.
- Investigación en exportación ONNX: el script y los grafos sirven de referencia para exportar decodificadores BERT con caché cuando `optimum` no lo soporta, validando logits contra Transformers con un error máximo de 1,1 × 10⁻⁵.
- Creación de datasets de texto japonés a partir de cómics: extracción masiva de diálogos para corpus lingüísticos o entrenamiento de modelos de traducción, con salida determinista y verificable por SHA-256 de los ficheros.

## Benchmarks y rendimiento

| Metrica | Sin cache (export previo) | Con cache (este repo) |
|---|---|---|
| Tiempo de lectura, 46 paginas japonesas de prueba | 114,7 s | 12,4 s |
| Salida de texto | identica | identica |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). El único dato de rendimiento es la comparación de tiempos de lectura en las páginas de prueba de Yomi.

## Requisitos de hardware

- VRAM estimada: muy baja; el decodificador int8 ocupa 27 MB y el fp32 108 MB, más el encoder ViT externo (no incluido en este repo).
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU y en navegador. En servidor, cualquier GPU moderna (A100, H100, RTX 4090) sobra para este modelo, pero no es el objetivo del export.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU, al estar pensado para ONNX Runtime Web.
- Opciones de despliegue: ONNX Runtime (nativo y Web), con los grafos `cross_kv` y `decoder_step`; requiere el encoder ViT de `onnx-community/manga-ocr-base-ONNX` y el `vocab.txt` de `kha-white/manga-ocr-base`.
- Latencia y throughput: 12,4 s para 46 páginas en el escenario medido por el autor (entorno no detallado); no se especifican más cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cache en decodificador | Licencia | Formato |
|---|---|---|---|---|---|
| salasebas/manga-ocr-kv-cache-onnx | no disponible (decodificador 108 MB fp32 / 27 MB int8) | 197 posiciones de encoder | Si (self y cross) | Apache 2.0 | ONNX |
| onnx-community/manga-ocr-base-ONNX | no disponible | 197 posiciones de encoder | No | Apache 2.0 | ONNX |
| kha-white/manga-ocr-base | no disponible | 197 posiciones de encoder | No (PyTorch) | Apache 2.0 | safetensors / PyTorch |

La diferencia principal frente a las alternativas es la caché de atención: los exports previos reprocesan todos los tokens y recalculan la atención cruzada en cada paso, lo que multiplica el coste. No se dispone de datos de benchmarks comparativos adicionales.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en OCR de manga en japonés; no es un modelo de propósito general y no soporta otros idiomas ni tareas.
- No incluye el encoder ViT: es obligatorio combinarlo con el de `onnx-community/manga-ocr-base-ONNX`, lo que añade una dependencia externa.
- Todos los recortes de un lote deben compartir longitud; los recortes terminados deben eliminarse manualmente del eje de lote de `self_kv` y `cross_kv`.
- La posición del nuevo token se deduce de la longitud de la dimensión `past`; un manejo incorrecto del estado puede degradar la salida.
- Restricción heredada de generar sin repetir secuencias de 3 tokens, que puede afectar a textos con repeticiones legítimas.
- Riesgo de alucinación y errores de reconocimiento en viñetas con ruido, tipografías atípicas o furigana, inherente al modelo base.
- Licencia Apache 2.0, que permite uso comercial, pero conviene conservar la atribución a Maciej Budyś (kha-white) y al autor del export.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/salasebas/manga-ocr-kv-cache-onnx
- Modelo base: https://huggingface.co/kha-white/manga-ocr-base
- Export ONNX del encoder (onnx-community): https://huggingface.co/onnx-community/manga-ocr-base-ONNX
- Repositorio de Yomi: https://github.com/salasebas/yomi
- Repositorio original de manga-ocr: https://github.com/kha-white/manga-ocr
