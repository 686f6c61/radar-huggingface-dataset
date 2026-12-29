# perennialtech/hayai-ocr-v2.7-supernova-cjk-onnx

## Resumen

`hayai-ocr-v2.7-supernova-cjk-onnx` es la exportación a ONNX Runtime de CPU y dispositivos móviles del modelo OCR `perennialtech/hayai-ocr-v2.7-supernova-cjk`, un modelo de visión-lenguaje especializado en la lectura de texto en cómics, manga y manhwa en chino (simplificado y tradicional), japonés, coreano e inglés. Lo desarrolla el usuario de Hugging Face perennialtech y se publica el 29 de diciembre de 2026 bajo licencia Apache 2.0.

El modelo resuelve un problema concreto: la transcripción de regiones de texto recortadas de tiras cómicas mediante un VLM de 158,4 millones de parámetros (151,2 millones activos) con arquitectura SigLIP2 NaFlex más un decodificador GQA de 12 capas. Esta variante ONNX ofrece dos recetas cuantizadas, INT8 (218,6 MB) e INT4 (124,6 MB), que eliminan la dependencia de GPU y permiten ejecutar OCR multilingüe CJK en CPU de escritorio y en teléfonos Android con 3 a 6 GB de RAM.

Su relevancia ahora radica en que mantiene el contrato de dos ficheros (`hayai_prefill_*.onnx` y `hayai_decode_*.onnx`) del proyecto `hayai-ocr`, por lo que funciona como reemplazo directo (`backend="onnx"`) en clientes móviles existentes, y consigue prácticamente la misma precisión que el modelo BF16 de referencia con un coste de memoria muy inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP2 NaFlex + DSCProjector + StaticDepthFusion + VisualCausalFlow + decodificador GQA de 12 capas (`vocab_size = 16.004`) |
| Parametros totales | 158,4 M (checkpoint base) |
| Parametros activos | 151,2 M |
| Longitud de contexto | no disponible (se documenta `past_seq_len` dinámico en el KV cache y `max_new_tokens=256` en evaluación) |
| Tipos de cuantizacion | INT8 quirúrgico (dinámico `MatMulInteger` + bloques de 256 en 8 bits en capas `mlp.fc2` `{5, 9, 10, 11}` + embeddings `GatherBlockQuantized` INT8) e INT4 simétrico en bloques de 128 (`MatMulNBits`, `accuracy_level=4`) |
| Idiomas soportados | japonés, chino (simplificado y tradicional), coreano, inglés |
| Licencia | Apache License 2.0 |
| Formato de pesos | ONNX opset 18 (variantes INT8 de 218,6 MB e INT4 de 124,6 MB, en dos ficheros prefill y decode) |

## Arquitectura y entrenamiento

El pipeline es un VLM de visión-lenguaje con encoder visual SigLIP2 NaFlex, un proyector `DSCProjector`, fusión de profundidad estática (`StaticDepthFusion`) y flujo causal visual (`VisualCausalFlow`), seguido de un decodificador autoregresivo de 12 capas con atención GQA y vocabulario de 16.004 tokens. La exportación divide la inferencia en dos grafos: `hayai_prefill_*.onnx` ejecuta el encoder visual y el prefill, y `hayai_decode_*.onnx` realiza los pasos de decodificación token a token sobre el KV cache. Ambos aceptan dimensiones dinámicas (`batch`, `n_patches`, `n_vis_tokens`, `past_seq_len`).

La cuantización es «quirúrgica»: la cuantización dinámica ingenua colapsa en las capas `mlp.fc2` `{5, 9, 10, 11}` de SigLIP2, donde existen valores atípicos de activación de hasta aproximadamente 60 veces por parche bajo una única escala por tensor, lo que degrada la precisión en SFX japoneses y coreano entre 3 y 4,5 veces. Enrutar esas cuatro capas a `MatMulNBits` de 8 bits en bloques de 256 elimina el colapso. La variante INT8 usa kernels fusionados de CPU de ORT (`SkipLayerNormalization`, `FastGelu`, `MultiHeadAttention`, `RotaryEmbedding`, `GatherBlockQuantized`, `MatMulNBits`).

No se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF o DPO. El tamaño de la reparto de la exportación es de 0,3 GB.

## Capacidades

- OCR de regiones de texto recortadas en formato de imagen RGB, con salida en texto plano UTF-8.
- Reconocimiento en chino simplificado, chino tradicional, japonés, coreano e inglés, incluyendo manga y manhwa.
- Manejo de texto japonés con efectos de sonido (SFX) y de texto coreano con mezcla de hangul y latín.
- Inferencia en CPU y dispositivos móviles Android mediante `onnxruntime` y `onnxruntime-android` (versión 1.23 o superior).
- Compatibilidad directa con el proyecto `hayai-ocr` mediante `backend="onnx"` y con clientes móviles ONNX Runtime como Kototoro.
- No se documentan capacidades de tool calling, agentes, visión general fuera del OCR ni razonamiento multi-paso.

## Casos de uso

- Digitalización de manga y cómics en aplicaciones móviles: el modelo recibe el recorte de cada bocadillo o cartela y devuelve el texto en japonés, chino o coreano, ejecutándose en el propio teléfono con 3 a 4 GB de RAM en la variante INT4, lo que permite traducción o búsqueda sin enviar imágenes a la nube.
- Escaneo de manhwa coreano en producción editorial: con 91,10% de exactitud de coincidencia en el conjunto de evaluación coreano (861 recortes, sin bucles de repetición), es adecuado para pipelines de digitalización asistida con revisión humana posterior.
- Aplicaciones de lectura de cómics para personas con discapacidad visual: la salida de texto UTF-8 se pasa a un motor TTS, con OCR por recorte de región para mantener la latencia baja en CPU.
- Indexación y búsqueda de texto dentro de bibliotecas de manga: extraer el texto de cada panel y almacenarlo en un índice permite búsquedas por diálogo o personaje en colecciones escaneadas.
- Integración en clientes de lectura como Kototoro: el contrato de dos ficheros ONNX (`hayai_prefill` y `hayai_decode`) y las dimensiones dinámicas permiten reemplazar el modelo actual sin cambios en el código cliente.
- Procesado por lotes en servidores sin GPU: con la variante INT8 (218,6 MB) y kernels fusionados de CPU, se puede ejecutar OCR masivo en servidores de bajo coste con una pérdida de exactitud de solo 0,02 puntos porcentuales en chino respecto a BF16.
- Limpieza de corpus multilingüe sintético: dado que en el conjunto `hayai-synth-multilingual` (2.000 muestras) alcanza tasas de error de caracteres de 1,94% en japonés, 2,70% en coreano, 3,70% en inglés y 3,58% en chino, resulta útil para verificar o etiquetar textos generados en esos idiomas.

## Benchmarks y rendimiento

Evaluación con `onnxruntime` en CPU (`max_new_tokens=256`, niveles de parche NaFlex extendidos de 128 a 1024, decodificación voraz):

| Benchmark | BF16 PyTorch (ref) | INT8 (218,6 MB) | INT4 (124,6 MB) |
|---|---|---|---|
| Cómics chinos (retenido, 1.055 recortes) — CER / EM / bucles | 3,25% / 87,20% / 0 | 3,27% / 87,01% / 0 (1.016/1.055 exactos) | 4,15% / 86,16% / 0 |
| Cómics coreanos (retenido, 861 recortes) — sl-CER / sp-CER / EM | 1,47% / 1,94% / 91,10% | 1,46% / 1,92% / 91,10% (0 bucles) | 1,59% / 2,01% / 90,20% (0 bucles) |
| Cómics coreanos (retenido, 480 unánimes) — sl-CER / EM / fugas de kana | 0,98% / 95,00% / 0 | 0,98% / 95,00% / 0 | 1,02% / 94,38% / 0 |
| Cómics coreanos (retenido) — cola difícil (163) / total (826) sl-CER | 17,14% / 4,67% | 17,56% / 4,75% (826/861 exactos) | 19,26% / 5,20% |
| `hayai-synth-multilingual` (2.000: ja / ko / en / zh CER) | 2,01% / 2,73% / 3,62% / 3,46% | 1,94% / 2,70% / 3,70% / 3,58% | 2,01% / 3,08% / 4,30% / 4,29% |

No se han publicado resultados de benchmarks comparativos frente a modelos de la competencia en la información disponible. La sección de latencia y memoria en Android de la model card aparece truncada, por lo que no se dispone de cifras concretas de latencia.

## Requisitos de hardware

- La variante INT8 requiere aproximadamente 6 GB de RAM en teléfonos y es la opción por defecto en CPU de escritorio; la variante INT4 está pensada para dispositivos móviles con 3 a 4 GB de RAM o presupuestos estrictos de descarga, con unos 95 MiB menos de RAM pico que INT8.
- No requiere GPU: la inferencia se realiza en CPU mediante `onnxruntime >= 1.23` o `onnxruntime-android >= 1.23`.
- Si se desea aceleración en GPU, el repositorio base `perennialtech/hayai-ocr-v2.7-supernova-cjk` incluye ONNX BF16 con KV estático para TensorRT-RTX (opset 23), además de pesos PyTorch FP32/BF16.
- Opciones de despliegue: `onnxruntime` en Python mediante la librería `hayai_ocr` (`backend="onnx"`), clientes móviles Android basados en `onnxruntime-android` como Kototoro, y ONNX con TensorRT-RTX en el repositorio base.
- Latencia y throughput: no disponible en la información proporcionada (la sección de mediciones en Android está truncada).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables (mismos parámetros, misma tarea o misma licencia) en la información proporcionada. La única referencia directa disponible es el modelo sin cuantizar de la misma familia, con estas diferencias:

| Aspecto | hayai-ocr-v2.7-supernova-cjk (base) | Esta variante ONNX INT8 | Esta variante ONNX INT4 |
|---|---|---|---|
| Formato | PyTorch FP32/BF16 y ONNX GPU TensorRT-RTX BF16 | ONNX opset 18 INT8, dos ficheros | ONNX opset 18 INT4, dos ficheros |
| Destino de ejecución | GPU y servidores | CPU de escritorio y móviles con 6 GB o más | Móviles de 3 a 4 GB de RAM |
| Precisión en chino (EM) | 87,20% | 87,01% | 86,16% |
| Precisión en coreano (EM) | 91,10% | 91,10% | 90,20% |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |

## Limitaciones y advertencias

- El modelo está especializado en OCR de regiones de texto; no se describe como un VLM de propósito general y no cubre tareas fuera de image-to-text.
- Idiomas limitados a chino (simplificado y tradicional), japonés, coreano e inglés; no se documenta soporte de otras lenguas.
- La cola difícil del conjunto coreano presenta un sl-CER del 17,56% en INT8 y del 19,26% en INT4, sensiblemente peor que la media, lo que indica dificultad con casos atípicos y recomienda revisión humana en esos casos.
- La variante INT4 degrada la precisión de forma apreciable en chino (EM del 86,16% frente al 87,20% de BF16) y en coreano (CER del 3,08% frente al 2,73% en `hayai-synth-multilingual`); para producción se recomienda INT8 salvo que el límite de RAM sea estricto.
- El uso de cuantización dinámica ingenua sobre estas capas colapsa la precisión; cualquier recalibración o reexportación debe respetar el tratamiento por bloques de las capas `mlp.fc2` de SigLIP2.
- Riesgo de alucinación de texto en recortes con caracteres muy pequeños, degradados o artefactos; la evaluación usa decodificación voraz con `max_new_tokens=256`, por lo que salidas muy largas pueden truncarse.
- Requiere `onnxruntime >= 1.23` (o `onnxruntime-android >= 1.23`) para aprovechar los kernels fusionados; versiones anteriores pueden fallar o degradar el rendimiento.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales documentadas, siempre que se conserve el aviso de licencia y atribución.

## Enlaces

- Hugging Face: https://huggingface.co/perennialtech/hayai-ocr-v2.7-supernova-cjk-onnx
- Modelo base: https://huggingface.co/perennialtech/hayai-ocr-v2.7-supernova-cjk
- Proyecto `hayai-ocr`: https://github.com/NopeNopeGuy/hayai-ocr
