# perennialtech/hayai-ocr-v2.7-supernova-cjk-onnx

## Resumen
hayai-ocr-v2.7-supernova-cjk-onnx es la exportación cuantizada a ONNX Runtime (INT8 e INT4) del modelo óptico de reconocimiento de caracteres perennialtech/hayai-ocr-v2.7-supernova-cjk, un VLM especializado en OCR de cómics, manga y manhwa en chino (simplificado y tradicional), japonés, coreano e inglés. El checkpoint base tiene 158,4 M de parámetros (151,2 M activos) y combina un encoder SigLIP2 NaFlex con un proyector DSCProjector, fusion StaticDepthFusion, VisualCausalFlow y un decodificador GQA de 12 capas con vocabulario de 16.004 tokens.

El paquete publica dos variantes: INT8 quirúrgica (218,6 MB) e INT4 compacta (124,6 MB), ambas con kernels fusionados de CPU de onnxruntime y embeddings cuantizados GatherBlockQuantized. La INT8 recurre a MatMulIndex/MatMulInteger con bloques de 8 bits en las capas mlp.fc2 con outliers de activación del encoder, lo que evita la degradación de precisión que sufre la cuantización dinámica ingenua en japonés y coreano.

Su relevancia actual radica en que permite ejecutar OCR CJK de calidad casi BF16 en CPU de escritorio y dispositivos Android con 3-6 GB de RAM, sin dependencia de GPU, y con compatibilidad directa con el pipeline de dos archivos (prefill + decode) de la librería hayai-ocr.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP2 NaFlex + DSCProjector + StaticDepthFusion + VisualCausalFlow + decodificador GQA de 12 capas (vocab_size 16.004) |
| Parametros totales | 158,4 M (checkpoint base) |
| Parametros activos | 151,2 M (checkpoint base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 quirúrgica (dinámica MatMulInteger + MatMulNBits bloque 256 en capas 5, 9, 10 y 11) e INT4 simétrica con bloques de 128 (accuracy_level=4) |
| Idiomas soportados | chino (simplificado y tradicional), japonés, coreano, inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX opset 18 (dos archivos: hayai_prefill_*.onnx + hayai_decode_*.onnx) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del base: un encoder visual SigLIP2 con parches NaFlex de resolución dinámica, proyector DSCProjector, módulo StaticDepthFusion y VisualCausalFlow antes de un decodificador autorregresivo de 12 capas con atención grouped-query (GQA). El pipeline ONNX divide la inferencia en dos grafos: prefill (encoder más prefill del decodificador) y decode (pasos autorregresivos de un token sobre la caché KV). La interfaz de entrada/salida es dinámica en batch, n_patches, n_vis_tokens y past_seq_len.

La cuantización se ha diseñado de forma quirúrgica. La INT8 usa MatMulInteger en visión y decodificador, MatMulBits de bloque 256 con accuracy_level=4 en las cuatro capas mlp.fc2 del encoder con mayores outliers de activación (5, 9, 10 y 11), embeddings en INT8 con GatherBlockQuantized y kernels fusionados de ORT (SkipLayerNormalization, FastGelu, MultiHeadAttention, SimplifiedLayerNormalization, RotaryEmbedding, entre otros). La variante INT4 emplea MatMulBits simétrico de bloque 128 (accuracy_level=4). No se proporcionan datos sobre el conjunto de entrenamiento, el número de tokens ni el uso de RLHF/DPO; el modelo trabaja con una única región de texto recortada en RGB como entrada y devuelve texto UTF-8 plano.

## Capacidades
- OCR de texto impreso en chino simplificado y tradicional, japonés, coreano e inglés sobre recortes de cómic, manga y manhwa.
- Reconocimiento de onomatopeyas (SFX) japonesas, letras coreanas (Hangul) y texto combinado con kana.
- Salida de texto plano UTF-8 por región de imagen, orientada a pipelines de extracción de cajas ya detectadas.
- Ejecución en CPU de escritorio y en Android mediante onnxruntime >= 1.23 u onnxruntime-android >= 1.23.
- Compatibilidad directa con el backend "onnx" de la librería hayai-ocr y con clientes móviles como Kototoro.
- Batch y número de parches dinámicos (NaFlex) para adaptar la resolución a la complejidad del recorte.
- No se han documentado capacidades de tool calling, agentes, razonamiento multi-paso, visión general ni modo pensamiento; sus etiquetas no mencionan ninguna de ellas.

## Casos de uso
- Digitalización de mangas y cómics japoneses: el modelo reconoce diálogos, letras de panel y onomatopeyas sobre recortes previamente segmentados, con CER de 1,94 % en japonés en el conjunto sintético multilingüe (variante INT8), suficiente para generar capas de texto traducible.
- Traducción de manhwa coreano en producción: con CER de 7,25 % en el conjunto completo de cómics coreanos y 2,30 % en el subconjunto de alta confianza, permite extraer texto de letras y rotulaciones con una cifra de errores manejable antes de pasar a MT.
- Lectura de viñetas en aplicaciones móviles de escaneo: la variante INT4 (124,6 MB, unas 95 MiB menos de pico de RAM que INT8) cabe en Android con 3-4 GB de RAM y se ejecuta con onnxruntime-android, lo que la hace adecuada para apps de traducción en tiempo real sin conexión.
- Pipelines de extracción de texto para archivos chinos: en cómics chinos held-out (1.055 recortes) la INT8 logra CER 3,27 % y EM 87,01 %, utilizable para indexar o alertar de textos rotulados en colecciones digitales.
- Servicio HTTP de OCR en CPU: el par prefill/decode ONNX con kernels fusionados permite desplegar inferencia en servidores sin GPU con onnxruntime >= 1.23, evitando el coste de PyTorch en producción.
- Integración en herramientas de manga/scanlation: hayai-ocr soporta backend "onnx", de modo que el modelo se conecta como sustitución drop-in de los pesos FP32/BF16 manteniendo la misma interfaz de I/O.
- OCR de rótulos mixtos chino-inglés en documentación visual: la cobertura de los cuatro idiomas permite procesar carteles, cómics educativos o páginas de manual con mezcla de CJK e inglés sin cambiar de modelo.

## Benchmarks y rendimiento

| Benchmark | BF16 PyTorch (ref) | INT8 (218,6 MB) | INT4 (124,6 MB) |
|---|---|---|---|
| Cómics chinos held-out (1.055 recortes): CER / EM / bucles | 3,25 % / 87,20 % / 0 | 3,27 % / 87,01 % / 0 (1.016/1.055 exact) | 4,15 % / 86,16 % / 0 |
| Cómics y letras coreanas (862 resueltos): sl-CER / sp-CER / EM | 7,03 % / 7,44 % / 76,57 % | 7,25 % / 7,71 % / 75,87 % (925/1.016 exact) | 7,31 % / 7,63 % / 75,41 % (0 bucles) |
| Cómics coreanos alta confianza (610): sl-CER / sp-CER / EM / kana | 2,02 % / 2,43 % / 89,18 % / 0 | 2,30 % / 2,77 % / 88,69 % / 0 | 2,49 % / 2,85 % / 87,70 % / 0 |
| Cómics coreanos unánimes (508): sl-CER / EM / bucles | 1,39 % / 91,73 % / 0 | 1,44 % / 91,14 % / 0 | 1,78 % / 90,35 % / 0 |
| hayai-synth-multilingual (2.000): CER ja / ko / en / zh | 2,01 % / 2,73 % / 3,62 % / 3,46 % | 1,94 % / 2,70 % / 3,70 % / 3,58 % | 2,01 % / 3,08 % / 4,30 % / 4,29 % |

Las cifras proceden de la model card, evaluadas con onnxruntime en CPU (max_new_tokens=256, niveles NaFlex 128..1024, decodificación greedy). La variante INT8 se mantiene dentro de +0,02 pp en chino y +0,22 pp en coreano respecto a BF16 con p=1,0 en el contraste de Holm; la INT4 introduce una degradación mayor pero conserva cero bucles en los conjuntos coreanos. No se han publicado resultados de latencia ni de throughput completos en la información disponible (la sección de latencia móvil se corta en el texto fuente).

## Requisitos de hardware
- Inferencia en CPU: pensada para CPU de escritorio y servidor con onnxruntime >= 1.23, sin GPU.
- VRAM: no aplica con backend CPU; el modelo pesa 218,6 MB (INT8) o 124,6 MB (INT4) más la caché KV y las activaciones.
- RAM recomendada: 6 GB o más para la INT8 en escritorio y móvil; 3-4 GB para la INT4.
- GPU: no es requisito; para GPU se recomienda usar la versión TensorRT-RTX BF16 static-KV ONNX (opset 23) del repositorio base, no esta exportación CPU.
- Despliegue: onnxruntime (CPython y Android >= 1.23), biblioteca hayai-ocr con backend="onnx" y clientes móviles como Kototoro.
- Latencia y throughput: no disponibles en el extracto de la model card.

## Comparativa con modelos similares
No se han publicado en la información disponible comparativas con otros modelos de OCR CJK; la única referencia cuantitativa es el checkpoint BF16 base del mismo autor.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hayai-ocr-v2.7-supernova-cjk-onnx (INT8/INT4) | 158,4 M / 151,2 M activos | no disponible | zh, ja, ko, en | Apache 2.0 | Hugging Face y GitHub hayai-ocr |
| hayai-ocr-v2.7-supernova-cjk (BF16 PyTorch / TensorRT-RTX) | 158,4 M / 151,2 M activos | no disponible | zh, ja, ko, en | Apache 2.0 | Hugging Face |
| Otros modelos OCR CJK | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El modelo no realiza detección de cajas de texto: la entrada debe ser un recorte RGB de una única región; los errores de segmentación previa se trasladan directamente a la salida.
- La cuantización INT4 degrada más la precisión que la INT8 en chinos e inglés (CER 4,15 % frente a 3,27 % en cómics chinos; 4,30 % frente a 3,70 % en inglés), por lo que para uso comercial con presupuesto de memoria amplio se recomienda INT8.
- El alcance lingüístico se limita a chino simplificado y tradicional, japonés, coreano e inglés; no hay datos de cobertura de otros idiomas.
- Los benchmarks se han medido con decodificación greedy y max_new_tokens=256; la precisión en configuraciones diferentes no está documentada.
- La longitud de contexto del decodificador no se declara, por lo que no se recomienda su uso en recortes con secuencias de texto muy largas sin validación previa.
- La licencia Apache 2.0 permite uso comercial, pero la model card advierte de la falta de datos sobre sesgos y de una sección de latencia que no aparece completa en la información disponible.
- El modelo se ejecuta sobre onnxruntime >= 1.23; versiones anteriores no tienen garantizada la compatibilidad con los kernels fusionados (GatherBlockQuantized, MatMulNBits, SimplifiedLayerNormalization).

## Enlaces
- Hugging Face: https://huggingface.co/perennialtech/hayai-ocr-v2.7-supernova-cjk-onnx
- Modelo base: https://huggingface.co/perennialtech/hayai-ocr-v2.7-supernova-cjk
- Repositorio hayai-ocr: https://github.com/NopeNopeGuy/hayai-ocr
