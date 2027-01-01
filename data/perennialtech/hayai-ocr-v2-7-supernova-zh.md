# perennialtech/hayai-ocr-v2.7-supernova-zh

## Resumen

hayai-ocr-v2.7-supernova-zh es un ajuste fino (fine-tune) de un modelo de vision-lenguaje especializado en OCR de comics y manga, desarrollado por perennialtech sobre el modelo base JustANormalTinkerer/hayai-ocr-v2.7-supernova. Su propósito es mejorar el reconocimiento de texto en chino simplificado y tradicional (manhua y manga) manteniendo la precisión en japones, coreano e ingles, con un enfoque claro en dialogos y narracion dentro de bocadillos de texto.

El modelo cuenta con aproximadamente 157 millones de parametros y emplea una arquitectura compuesta por un codificador de vision SigLIP2 NaFlex seguido de un decodificador de 12 capas con atencion GQA y un vocabulario de 16004 tokens. Reutiliza por completo la arquitectura, tokenizer y disposicion de tensores del modelo base (395 tensores en FP32), por lo que es un reemplazo directo (drop-in) sin cambios de integracion.

Su relevancia actual radica en que reduce el error de caracteres (CER) en comics chinos de un 20,77% a un 3,35% y multiplica por cinco los aciertos exactos (87,20% frente a 37,44%), ademas de mostrar un rendimiento muy alto en inferencia con ONNX y TensorRT-RTX (hasta 335 crops/s en lotes densos). Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP2 NaFlex (vision) + decodificador de 12 capas con atencion GQA |
| Parametros totales | 158.379.408 (~157M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (exportaciones ONNX); FP32 en el checkpoint safetensors; otras no disponibles |
| Idiomas soportados | zh (chino simplificado y tradicional), ja (japones), ko (coreano), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32, 395 tensores), ONNX (BF16, opset 23) |

## Arquitectura y entrenamiento

El modelo combina un codificador de vision SigLIP2 NaFlex con un decodificador autoregresivo de 12 capas que usa atencion con query grouping (GQA), con un vocabulario de 16004 tokens. Esta arquitectura esta disenada para conversion de imagen a texto (image-to-text) a nivel de recorte (crop), orientada al reconocimiento de texto en bocadillos y narracion de comics.

El entrenamiento consiste en un ajuste fino del modelo base JustANormalTinkerer/hayai-ocr-v2.7-supernova (commit b00317ed), manteniendo intactos la arquitectura, el tokenizer, el vocabulario y la disposicion de tensores. La adaptacion se centra en chino simplificado y tradicional manteniendo el rendimiento en japones, coreano e ingles. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF o DPO. El modelo exporta tambien versiones ONNX en BF16 (opset 23) con decodificadores de KV estatico (Concat-KV y ScatterElements) y tablas de embeddings en host para inferencia con TensorRT-RTX.

## Capacidades

- Reconocimiento de texto (OCR) en imagenes de comics y manga, a nivel de recorte.
- Especializacion en chino simplificado y tradicional, con precision preservada en japones, coreano e ingles.
- Conversion de imagen a texto (pipeline image-to-text) con precision de caracteres medida (CER) y acierto exacto (EM).
- Adaptado a dialogos y narracion en bocadillos de texto.
- Inferencia de alta velocidad mediante ONNX y TensorRT-RTX con KV estatico.
- Soporte de decodificacion greedy (se recomienda repetition_penalty=1.0 por los caracteres repetidos validos en CJK).
- Multilingue limitado a zh, ja, ko y en.
- No se indica soporte de tool calling, function calling, razonamiento multi-paso ni agentes.
- No se indica soporte de audio.

## Casos de uso

- Traduccion y digitalizacion de manhua: el modelo puede procesar cada bocadillo de una pagina de manhua y extraer el texto en chino con una tasa de error de caracteres del 3,35%, integrandose en un pipeline previo de deteccion de bocadillos.
- Escaneo de manga japones con extraccion multilingue: al preservar la precision en japones (CER 1,68% en el set sintetico), permite digitalizar y catalogar mangas junto con chinos, coreanos e ingleses en un mismo flujo.
- Localizacion editorial de comics: los equipos de traduccion pueden obtener transcripciones por recorte y agilizar el flujo de subtitulado o rotulacion en castellano, proveyendo el texto transcrito a un traductor externo.
- Indexacion y busqueda sobre bibliotecas de comics: aplicar OCR por pagina permite construir indices de texto buscables y recuperar dialogos concretos de grandes catalogos, con alto rendimiento en lotes (hasta 335 crops/s en lotes densos).
- Moderacion y extraccion de metadatos en plataformas de contenido: deteccion automatizada de texto sensible en bocadillos de comics chinos o coreanos, revisando dialogos indicados por un detector de texto previo.
- Analitica de dialogos y estudios de corpus: extraccion masiva de texto de corpus de manhua chino para investigacion linguistica o mineria de datos, con electricidad suficiente para procesar miles de paginas por hora en una GTX 3080.
- Integracion en aplicaciones de lectura accesible: servir transcripciones en tiempo real o en lotes de comics para lectores con dificultades visuales o para funcionalidades de lectura en voz alta, aprovechando inferencia ONNX de baja latencia (8,4-36,6 ms por pagina/crop).

## Benchmarks y rendimiento

Evaluado en BF16 sobre NVIDIA GeForce RTX 3080 (max_new_tokens=256):

| Benchmark | Stock v2.7 Supernova | v2.7 Supernova ZH |
| :--- | :---: | :---: |
| Comics chinos held-out (1.055 crops) — CER / EM | 20,77% / 37,44% | 3,35% / 87,20% (3,25% extended patches) |
| Comics coreanos held-out (861 crops) — Resuelto / Hard tail / Full sl-CER | 6,28% / 33,02% / 11,74% | 2,14% / 17,91% / 5,36% (1,19% unanimous; 2,54% sp-CER) |
| JMangaBench_Read v1.3.3 Main (7.789) — Composite / 1-NED / EM / CER | 98,77 / 99,16 / 95,60% / 0,83% | 98,58 / 99,05 / 95,03% / 0,95% |
| JMangaBench_Read v1.3.3 SFX (380) — 1-NED / EM / CER / EM NFKC | 97,22 / 92,63% / 2,75% / 87,63% | 96,86 / 92,63% / 3,16% / 87,63% |
| JMangaBench_Hard v1.1 (2.980) — Score / EM / CER | 97,06 / 91,38% / 3,30% | 96,82 / 90,91% / 3,50% |
| hayai-synth-multilingual (ja / ko / en / zh CER) | 1,97% / 2,10% / 3,34% / 2,31% | 1,68% / 2,30% / 2,94% / 2,99% |

Rendimiento mediante Rust + TensorRT-RTX 1.8.2.18 con ONNX BF16 sobre RTX 3080 (SM 8.6):

| Carga de trabajo | Rendimiento (crops/s) | Latencia | Paridad de tokens vs PyTorch BF16 |
| :--- | ---: | :---: | :---: |
| Comics chinos (256 paginas, 1.115 crops, por paginas) | 118,9 | 36,64 ms/pagina | no disponible |
| Comics chinos (B = 1 / B = 12 denso) | 64,7 / 202,7 | 15,5 / 4,9 ms/crop | 99,0% |
| JMangaBench_Read (B = 1 / B = 12 denso) | 78,7 / 211,4 | 12,7 / 4,7 ms/crop | 100,0% |
| JMangaBench_Hard (B = 1 / B = 12 denso) | 118,9 / 335,1 | 8,4 / 3,0 ms/crop | 98,7% |

En el conjunto de comics coreanos held-out disjunto por artista (861 crops, 161 artistas), el modelo reduce el spaceless CER resuelto unas 3 veces frente a stock v2.7 (6,28% → 2,14%) y empata con sorryhyun/paddleocr-vl-1.8-manga-ft (2,49% resuelto / 17,44% hard tail / 5,55% full-corpus sl-CER) dentro del ruido estadistico (p ≥ 0,46), con 3,8 veces mas throughput (118,2 vs 30,9 crops/s).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con ~157M de parametros, la huella en FP32 sera de aproximadamente 0,6-0,7 GB para los pesos, y los datos de activacion y vision anaden un margen adicional no cuantificado.
- GPU recomendadas: NVIDIA RTX 3080 (benchmarks oficiales en BF16); se espera compatibilidad con GPUs con soporte BF16 y TensorRT-RTX.
- Cabe en GPU de consumo: si, se ha probado en RTX 3080 (SM 8.6) con BF16.
- Opciones de despliegue: transformers (con trust_remote_code=True), ONNX runtime y TensorRT-RTX (1.8.2.18) con decodificadores de KV estatico; no se documentan despliegues con llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: hasta 335,1 crops/s (JMangaBench_Hard, B=12 denso, 3,0 ms/crop) y 36,64 ms/pagina en comics chinos page-batched con TensorRT-RTX; 118,2 crops/s en PyTorch BF16 (bs=32) en RTX 3080.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hayai-ocr-v2.7-supernova-zh | ~157M | no disponible | CER 3,35% en comics chinos; 2,14% resuelto sl-CER en coreanos | Apache 2.0 | Hugging Face |
| hayai-ocr-v2.7-supernova (stock) | ~157M | no disponible | CER 20,77% en comics chinos; 6,28% sl-CER en coreanos | Apache 2.0 (base) | Hugging Face |
| sorryhyun/paddleocr-vl-1.8-manga-ft | no disponible | no disponible | 2,49% resuelto / 17,44% hard tail / 5,55% full-corpus sl-CER; 30,9 crops/s (bs=16) | no disponible | Hugging Face |
| perennialtech/hayai-ocr-v2.7-supernova-cjk (sucesor) | ~157M | no disponible | 1,47% vs 2,10% resolved sl-CER en coreano; precision china y japones equivalente | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Entrada unicamente a nivel de recorte (crop): requiere un detector previo de texto o bocadillos; no admite imagenes de pagina completa.
- Enfoque en dialogos: la adaptacion al chino esta orientada principalmente a bocadillos de texto y narracion.
- Riesgo de alucinacion en OCR: el modelo puede generar caracteres incorrectos o inventados, como muestran tasas de CER no nulas en todos los benchmarks (por ejemplo, 3,35% en comics chinos).
- Requiere trust_remote_code=True para cargar el codigo del modelo y del procesador (modeling_hayai.py, processing_hayai.py, configuration_hayai.py), lo que implica ejecutar codigo de terceros.
- Recomienda decodificacion greedy y repetition_penalty=1.0 para evitar errores con caracteres repetidos validos en dialogos CJK; otras estrategias pueden degradar la calidad.
- Sesgos conocidos: no se documentan sesgos especificos; el rendimiento puede variar segun el estilo artistico, la fuente o la resolucion del recorte.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y cumplimiento de sus terminos; no se indican restricciones adicionales.
- El modelo esta marcado como superseded (reemplazado) por perennialtech/hayai-ocr-v2.7-supernova-cjk, que mejora el OCR de comics coreanos y mantiene la precision china y japonesa; se recomienda considerar el sucesor para nuevos despliegues.
- Advertencia de produccion: el rendimiento de ONNX/TensorRT-RTX se documento en RTX 3080; otros entornos pueden requerir ajustes de exportacion o de lotes.

## Enlaces

- Hugging Face: https://huggingface.co/perennialtech/hayai-ocr-v2.7-supernova-zh
- Modelo base: https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.7-supernova
- Sucesor recomendado: https://huggingface.co/perennialtech/hayai-ocr-v2.7-supernova-cjk
- Modelo comparado: https://huggingface.co/sorryhyun/paddleocr-vl-1.8-manga-ft
- Grafico de calidad vs velocidad (asset del repo): assets/quality_vs_speed.svg (dentro del repositorio de Hugging Face)
