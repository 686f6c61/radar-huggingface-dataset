# perennialtech/hayai-ocr-v2.7-supernova-zh

## Resumen

`hayai-ocr-v2.7-supernova-zh` es un modelo de visión-lenguaje especializado en OCR de cómic y manga, desarrollado por perennialtech como ajuste fino (fine-tune) directo de `JustANormalTinkerer/hayai-ocr-v2.7-supernova`. Su cometido es mejorar el reconocimiento de texto en chino simplificado y tradicional en manhua y cómics, manteniendo la precisión del modelo base en japonés, coreano e inglés. El modelo conserva íntegra la arquitectura del original: codificador visual SigLIP2 NaFlex más un decodificador autoregresivo de 12 capas con atención GQA y un vocabulario de 16.004 tokens.

Con 158,4 millones de parámetros (≈157 M según la model card) y un checkpoint FP32 de 395 tensores, el modelo está pensado para ejecutarse en GPU de consumo: en una RTX 3080 alcanza 118,2 recortes por segundo con `bs=32` en BF16 PyTorch, y hasta 211-335 recortes/s con los exports ONNX en TensorRT-RTX con KV estático. Su relevancia actual radica en que reduce el CER en cómic chino del 20,77 % al 3,35 % respecto al modelo base, a la vez que mantiene el rendimiento en el resto de idiomas CJK.

Se distribuye bajo licencia Apache 2.0, en formato safetensors y ONNX (BF16, opset 23), con 202 descargas y 2 likes en el Hub en el momento de redactar esta ficha (creado el 23 de diciembre de 2026, actualizado el 27 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: codificador SigLIP2 NaFlex + decodificador autoregresivo de 12 capas con GQA |
| Parametros totales | 158.379.408 (≈157 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada por recorte de texto, no de página completa) |
| Tipos de cuantizacion | FP32 (safetensors), BF16 (ONNX); no se documentan otras |
| Idiomas soportados | Chino (simplificado y tradicional), japones, coreano, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32), ONNX (BF16, opset 23) |

## Arquitectura y entrenamiento

El modelo hereda sin cambios la arquitectura del Hayai v2.7 Supernova: un codificador visual SigLIP2 con variante NaFlex (procesamiento adaptativo del número de parches) y un decodificador transformer de 12 capas con Grouped Query Attention (GQA). El vocabulario es de 16.004 tokens y el checkpoint se distribuye en un único `model.safetensors` FP32 con 395 tensores, junto con el código de modelo y procesador específico (`configuration_hayai.py`, `modeling_hayai.py`, `processing_hayai.py`) que requiere `trust_remote_code=True`.

El ajuste fino se orienta a incrementar la precisión en chino mediante datos de manhua y cómic, con foco en bocadillos de diálogo y narración. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO. El autor recomienda decodificación codiciosa con `repetition_penalty=1.0`, ya que en diálogo CJK los caracteres repetidos son válidos. Para el despliegue se han exportado versiones ONNX BF16 con dos variantes de decodificador (Concat-KV y ScatterElements con KV estático) y tablas de embeddings en el host para TensorRT-RTX.

## Capacidades

- Reconocimiento óptico de caracteres (image-to-text) sobre recortes de texto y bocadillos de diálogo en cómic/manga.
- Soporte multilingüe para chino simplificado y tradicional, japonés, coreano e inglés.
- Mejora específica en manhua/cómic chino (CER en Core 3,35 %; en japonés 1,68 %; coreano 2,30 %; inglés 2,94 % según hayai-synth-multilingual).
- Inferencia por lotes con grafos CUDA (`use_cuda_graph=True`) y procesamiento con `max_patches="auto"`.
- Exportación ONNX BF16 (opset 23) con decodificador de KV estático y tablas de embeddings host para TensorRT-RTX.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso: el modelo es un OCR/VLM especializado de extracción de texto.

## Casos de uso

- Digitalización de manhua y manga escaneados: alimentar recortes de cada bocadillo obtenidos con un detector de texto y obtener transcripciones limpias, con una reducción de 6× en CER en chino respecto al base.
- Pipelines de traducción de cómic: extraer el texto en chino, japonés o coreano y pasarlo a un traductor posterior, manteniendo consistencia en nombres y diálogo gracias a un CER bajo en Core (3,35 %) y JMangaBench (EM 95 %).
- Indexación y búsqueda de bibliotecas de cómic: generar texto extraído por página/cuadro para permitir búsqueda textual en colecciones de manhua, con 118,9 recortes/s con TensorRT-RTX para procesar 256 páginas en 36,64 ms/página.
- Lectura automatizada para accesibilidad: transcripción de diálogo en cómics CJK para lectores de pantalla o subtítulos en aplicaciones de lectura.
- Etiquetado de datos de entrenamiento: usar el OCR para anonimizar, clasificar o enriquecer corpus de imágenes con texto CJK.
- Aplicaciones de bajo coste en GPU de consumo: con 157 M de parámetros y ONNX BF16 cabe en RTX 3080 o superiores, permitiendo OCR local de manga sin depender de API externas.

## Benchmarks y rendimiento

| Benchmark | v2.7 Supernova base | v2.7 Supernova ZH |
| :--- | :---: | :---: |
| Cómic chino (held-out, 1.055 recortes) — Core CER / EM | 20,77 % / 37,44 % | 3,35 % / 87,20 % (3,25 % con parches extendidos) |
| Cómic coreano (held-out, 861 recortes) — Resuelto (663) / Hard tail (163) / Full (826) sl-CER | 6,28 % / 33,02 % / 11,74 % | 2,14 % / 17,91 % / 5,36 % (1,19 % unánime; 2,54 % sp-CER) |
| JMangaBench_Read v1.3.3 Main (7.789) — Composite / 1-NED / EM / CER | 98,77 / 99,16 / 95,60 % / 0,83 % | 98,58 / 99,05 / 95,03 % / 0,95 % |
| JMangaBench_Read v1.3.3 SFX (380) — 1-NED / EM / CER / EM NFKC | 97,22 / 92,63 % / 2,75 % / 87,63 % | 96,86 / 92,63 % / 3,16 % / 87,63 % |
| JMangaBench_Hard v1.1 (2.980) — Score / EM / CER | 97,06 / 91,38 % / 3,30 % | 96,82 / 90,91 % / 3,50 % |
| hayai-synth-multilingual (ja / ko / en / zh CER) | 1,97 % / 2,10 % / 3,34 % / 2,31 % | 1,68 % / 2,30 % / 2,94 % / 2,99 % |

Rendimiento ONNX/TensorRT-RTX (BF16, RTX 3080, sin bucles de repetición):

| Carga | Rendimiento (recortes/s) | Latencia | Paridad de tokens vs. PyTorch BF16 |
| :--- | ---: | :---: | :---: |
| Cómic chino (256 páginas, 1.115 recortes, por lotes de página) | 118,9 | 36,64 ms/página | — |
| Cómic chino (B=1 / B=12 denso) | 64,7 / 202,7 | 15,5 / 4,9 ms/recorte | 99,0 % |
| JMangaBench_Read (B=1 / B=12 denso) | 78,7 / 211,4 | 12,7 / 4,7 ms/recorte | 100,0 % |
| JMangaBench_Hard (B=1 / B=12 denso) | 118,9 / 335,1 | 8,4 / 3,0 ms/recorte | 98,7 % |

Respecto a `sorryhyun/paddleocr-vl-1.8-manga-ft`, el modelo iguala su rendimiento dentro del ruido estadístico (p ≥ 0,46) con 3,8× más rendimiento (118,2 vs 30,9 recortes/s).

## Requisitos de hardware

- VRAM estimada: no se indica explícitamente, pero con 158 M de parámetros en FP32 (~0,63 GB solo pesos) y el codificador SigLIP2, cabe con holgura en GPUs de 8-12 GB; en BF16 el checkpoint ocupa aproximadamente la mitad.
- GPU validadas: NVIDIA RTX 3080 (SM 8.6) para PyTorch BF16 y TensorRT-RTX; por perfil de memoria es compatible con RTX 3090, RTX 4090, A10, A100, H100 y GPUs de consumo similares.
- Cabe en GPU de consumo: sí, la model card reporta benchmarks en una RTX 3080.
- Opciones de despliegue: PyTorch con `transformers` (requiere `trust_remote_code=True`), ONNX Runtime con `onnx/hayai-ocr-vision-bf16.onnx` y `onnx/hayai-ocr-decoder-static-bf16.onnx`, TensorRT-RTX 1.8.2.18, y decodificador Concat-KV en ONNX.
- Latencia y rendimiento: 64,7-118,9 recortes/s en B=1 según carga y 202,7-335,1 recortes/s en B=12 denso con TensorRT-RTX; 4,9-15,5 ms por recorte y 36,64 ms por página en cómic chino.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento OCR | Licencia | Disponibilidad |
| :--- | :---: | :--- | :--- | :---: | :--- |
| hayai-ocr-v2.7-supernova-zh | 158,4 M | Por recorte, no página completa | Core CER 3,35 % (chino); 2,14 % resuelto (coreano) | Apache 2.0 | Hugging Face |
| JustANormalTinkerer/hayai-ocr-v2.7-supernova (base) | ≈157 M | Por recorte | Core CER 20,77 % (chino); 6,28 % resuelto (coreano) | Apache 2.0 | Hugging Face |
| sorryhyun/paddleocr-vl-1.8-manga-ft | No disponible | No disponible | sl-CER 2,49 % resuelto; 17,44 % hard tail | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo acepta recortes de texto o bocadillo: requiere un detector previo; no soporta entradas de página completa.
- Enfoque en diálogo y narración; el rendimiento en texto no conversacional (por ejemplo, SFX) puede degradarse ligeramente.
- Regresión leve en JMangaBench_Read, JMangaBench_Hard y SFX respecto al modelo base (0,95 % vs 0,83 % CER en Main; 3,50 % vs 3,30 % en Hard), así como en coreano/zhe del set sintético multilingüe (zh 2,99 % vs 2,31 %).
- Debe usarse decodificación codiciosa con `repetition_penalty=1.0`; otros ajustes pueden producir artefactos en CJK.
- `trust_remote_code=True` es obligatorio: se ejecuta código personalizado del autor, lo que implica revisión de seguridad en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo derivado puede heredar sesgos del base y del dataset de manhua/cómic.
- Riesgo de alucinación de caracteres en recortes de baja calidad o tipografías SFX, como atestiguan los CER de hard tail (17,91 % en coreano).
- Contexto y lenguajes fuera de zh, ja, ko, en no están soportados ni validados.

## Enlaces

- Hugging Face: https://huggingface.co/perennialtech/hayai-ocr-v2.7-supernova-zh
- Modelo base: https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.7-supernova
- Alternativa comparada: https://huggingface.co/sorryhyun/paddleocr-vl-1.8-manga-ft
- Gráfico de calidad vs. velocidad: `assets/quality_vs_speed.svg` (incluido en el repo del modelo)
- Otros enlaces relevantes: no disponibles en la información proporcionada.
