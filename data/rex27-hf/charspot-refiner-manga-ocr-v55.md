# rex27-HF/charspot-refiner-manga-ocr-v55

## Resumen

CharSpot-Refiner v5.5 es un modelo de OCR especializado en texto japones de manga, desarrollado por el usuario rex27-HF. Se trata de un checkpoint intermedio ("probe") de una familia de modelos propia, publicado bajo licencia Apache-2.0 con el objetivo explicito de ofrecer una alternativa comercialmente segura frente a modelos de OCR japones con procedencias de datos opacas o restrictivas. El modelo combina dos etapas: un detector denso de caracteres basado en HGNetV2-B2 con FPN y atencion QK-Norm, y un refinador unificado de 6 capas que resuelve simultaneamente el reconocimiento de caracteres y el orden de lectura bidireccional.

Con 11,57 millones de parametros, es un modelo extremadamente compacto (el repositorio ocupa 0,1 GB) disenado para inferencia de baja latencia: 4,51 ms de p50 en una GPU NVIDIA L4, lo que supone 2,2 veces mas rapido que su predecesor v5 Pilot. Su relevancia actual radica en dos factores: por un lado, alcanza un NED (normalized edit distance) del 97,08 sobre texto impreso en el benchmark propio JMangaBench_Read v1.3.3; por otro, toda su cadena de datos de entrenamiento es 100% sintetica y generada a partir de fuentes SIL OFL 1.1 y Apache-2.0, sin rastro de datasets con restricciones como Manga109 o AnimeText.

El checkpoint publicado es un "pause snapshot": el autor lo libera antes de completar el entrenamiento a escala (Step 4) mientras prepara datos reales de escritura manual japonesa con licencia permisiva. Por tanto, el modelo es plenamente usable en inferencia para texto impreso, pero el propio autor reconoce una brecha significativa en texto no impreso (manuscrito, estilizado), donde el NED cae al 73,51.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Two-stage: Stage-1 HGNetV2-B2 + Stride-4 FPN + atencion QK-Norm (P4 global / P3 window-8); Stage-2 refinador unificado de 6 capas QK-Norm (d=256, 8 cabezas) para reconocimiento y orden de lectura |
| Parametros totales | 11,57 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje; procesa crops de imagen) |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en punto flotante; exportacion ONNX mencionada como compatible) |
| Idiomas soportados | Japones (kanji, hiragana, katakana) + ASCII + simbolos de manga |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`); exportacion ONNX indicada como soportada |

## Arquitectura y entrenamiento

La arquitectura se divide en dos etapas encadenadas. La Stage-1 es un detector denso de caracteres que parte de un backbone HGNetV2-B2, lo conecta a un FPN con stride 4 y aplica atencion QK-Norm con dos ramas: contexto global en P4 y ventana local de tamano 8 en P3. El detector trabaja con 9 buckets estaticos de relacion de aspecto (desde 768x128 hasta 128x768, con upscale maximo de 2,0x), usa objetivos CenterNet con media geometrica gaussiana y dispone de una cabeza explicita para furigana con umbral `tau_furi=0.50`. La Stage-2 es un refinador unificado de 6 capas con dimension 256 y 8 cabezas que realiza conjuntamente el reconocimiento contextual de caracteres y la prediccion del orden de lectura mediante atencion bidireccional por pares (`start`, `succ`, `pred`), incorporando canales de tamano relativo del caracter respecto al crop. Emplea 3 grafos CUDA con padding (`M_pad` en {16, 48, 128}) y 9 grafos Stage-1, con paridad bit-exacta 16/16 frente a ejecucion eager.

El vocabulario consta de 6.706 tokens que cubren kanji, hiragana, katakana, ASCII, simbolos de manga (corazones, circulos, flechas, notas musicales) y clusters de puntuacion vertical TCY (`!?`, `?!`, `!!`, `??`). La matriz `cls_head.weight` esta padding-eada a 6.720 filas por alineacion WGMMA de Hopper, por lo que debe recortarse a `[:6706]` en inferencia o exportacion ONNX. El entrenamiento usa el dataset sintetico Synth-v5.5, generado integramente a partir de 93 fuentes tipograficas deduplicadas con licencias SIL OFL 1.1 y Apache-2.0, con conversion gramatical de kana mediante Sudachi, perturbacion de contornos vectoriales Skia preservando huecos y corpora de texto japones de dominio publico o permisivos. El checkpoint publicado corresponde a 1,20 M de exposiciones en fase pre-cooldown del scheduler WSD (Warmup-Stable-Decay); el autor lo pausa antes del Step 4 a la espera de datos reales de escritura manual con licencia Apache-2.0 (menciona `llm-jp/jawildtext`).

## Capacidades

- Deteccion y reconocimiento de caracteres japoneses en globos de texto de manga, incluyendo kanji, hiragana, katakana y ASCII.
- Reconocimiento de furigana mediante cabeza dedicada con umbral configurable.
- Prediccion del orden de lectura bidireccional (lectura vertical y horizontal) integrada en la Stage-2.
- Manejo de simbolos de manga y puntuacion vertical TCY (`!?`, `?!`, `!!`, `??`).
- Procesamiento de 9 relaciones de aspecto distintas mediante buckets estaticos, con soporte de hasta 2,0x de upscale.
- Inferencia de baja latencia optimizada con grafos CUDA (p50 de 4,51 ms en L4).
- Exportacion a ONNX (el autor menciona compatibilidad ONNX-safe para el decodificador de orden de lectura).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo de OCR.

## Casos de uso

- Digitalizacion de manga para traduccion automatica: el modelo extrae texto japones de cada globo junto con su orden de lectura correcto, lo que permite alimentar pipelines de traduccion con secuencias ordenadas en lugar de texto desordenado. Su velocidad (4,51 ms por crop en L4) permite procesar volumenes grandes de paginas en minutos.
- Indexacion y busqueda de bibliotecas de manga: extraer el texto de cada panel para construir indices de busqueda full-text sobre colecciones escaneadas, aprovechando el NED del 97,08 en texto impreso.
- Preprocesamiento para TTS o audiolibros de manga: el orden de lectura bidireccional que predice el refinador es directamente reutilizable para sintetizar la narracion en el orden correcto, algo que los OCR genericos no ofrecen.
- Herramientas de accesibilidad para lectores con discapacidad visual: convertir globos de texto en audio o en texto ampliado, apoyandose en la licencia Apache-2.0 para integrarlo en productos comerciales sin obligaciones de atribucion adicionales.
- Analisis editorial y estadisticas de publicaciones: contar caracteres, medir densidad de texto por panel o detectar furigana para estudios de legibilidad en revistas, usando la cabeza de furigana dedicada.
- Integracion en apps de aprendizaje de japones: mostrar el texto reconocido junto con la lectura (furigana) y el orden de lectura para estudiantes, en un contexto donde la licencia permisiva del modelo y de sus datos de entrenamiento evita problemas de redistribucion.
- Procesamiento batch en produccion con ONNX Runtime o TensorRT: el modelo es lo bastante pequeno (11,57 M de parametros, 0,1 GB) para desplegarse en GPUs de consumo o incluso en CPU con cuantizacion, y los grafos CUDA precompilados reducen la latencia en servidores L4.

## Benchmarks y rendimiento

Resultados oficiales sobre JMangaBench_Read v1.3.3 (7.789 cajas reales de manga, RIN v1.2), evaluados con `tau_heat=0.45`, `nms_iou=0.35`, `tau_furi=0.50`:

| Modelo | Licencia | Parametros | L4 GPU p50 | Composite | Printed NED (CER / EM) | Non-Printed NED (CER / EM) | All CER (EM) | ocr_bench RealText CER |
|---|---|---|---|---|---|---|---|---|
| v5 Pilot (1,02 M cooled) | Apache-2.0 | 10,51 M | 9,91 ms | 84,46 | 96,85 (2,95% / 80,79%) | 72,07 (26,9% / 28,5%) | 6,97% (67,98%) | 0,1347 |
| v5.5 Probe (1,20 M pre-cool) | Apache-2.0 | 11,57 M | 4,51 ms | 85,29 | 97,08 (2,47% / 83,21%) | 73,51 (24,43% / 30,33%) | 6,23% (70,23%) | 0,1004 (EM 64%) |

El checkpoint v5.5 Probe mejora a su predecesor en todas las metricas reportadas: +0,23 puntos de NED en texto impreso, +1,44 en no impreso, +2,25 puntos de EM global y una reduccion del CER en `ocr_bench` de 0,1347 a 0,1004. No se han publicado comparaciones con modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (11,57 M de parametros), por lo que cabe holgadamente en cualquier GPU moderna.
- GPU validadas por el autor: NVIDIA L4 (referencia de latencia, 4,51 ms p50). Por tamano, deberia ejecutarse sin problema en RTX 4090, RTX 3090, A100, H100 y GPUs de gama media como RTX 3060.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU con soporte CUDA; tambien es viable en CPU para inferencia no interactiva.
- Opciones de despliegue: PyTorch nativo (script `charspot_v55.py` incluido), exportacion ONNX mencionada como soportada, y grafos CUDA precompilados (9 Stage-1 + 3 Stage-2) para reducir overhead en produccion. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: p50 de 4,51 ms por crop en L4; no se reporta throughput agregado ni latencia p99.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CharSpot-Refiner v5.5 | 11,57 M | Crop de imagen con buckets 768x128 a 128x768 | Printed NED 97,08; Non-Printed NED 73,51; 4,51 ms L4 | Apache-2.0 | Hugging Face (repo 0,1 GB) |
| CharSpot-Refiner v5 Pilot | 10,51 M | Igual | Printed NED 96,85; Non-Printed NED 72,07; 9,91 ms L4 | Apache-2.0 | Hugging Face (predecesor del mismo autor) |
| Otros modelos de manga-OCR | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros en la informacion proporcionada, por lo que la comparativa se limita a la version anterior del mismo autor.

## Limitaciones y advertencias

- Checkpoint intermedio: el modelo esta pausado en fase pre-cooldown (1,20 M exposiciones) y el autor preve continuar el entrenamiento (Step 4) cuando disponga de datos reales de escritura manual con licencia permisiva. Los pesos actuales no son la version final.
- Brecha en texto no impreso: el NED cae al 73,51 (CER 24,43%) frente al 97,08 en texto impreso, lo que refleja un rendimiento claramente inferior en manuscrito, estilizado o tipografias no cubiertas por las 93 fuentes sinteticas.
- Entrenamiento 100% sintetico: aunque la procedencia de datos es limpia, el modelo puede no generalizar bien a dominios visuales alejados de los crops sinteticos generados con Skia, como escaneos con ruido, degradacion JPEG severa o layouts atipicos.
- Vocabulario cerrado de 6.706 tokens: caracteres fuera de ese conjunto (simbolos raros, emoji no listados, latin extendido) no seran reconocidos correctamente.
- Solo japones: no soporta otros idiomas mas alla del japones y ASCII.
- Padding en `cls_head.weight`: la matriz esta padding-eada a 6.720 filas por alineacion WGMMA; es obligatorio recortar a `[:6706]` en inferencia o exportacion ONNX, de lo contrario se obtienen predicciones invalidas.
- Riesgo de alucinacion: como todo modelo perceptivo, puede producir caracteres plausibles pero incorrectos en regiones de bajo contraste o con oclusiones; en produccion conviene acompanar la salida de una puntuacion de confianza y validacion posterior.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias ni soporte; el modelo se publica "tal cual".
- Sin datos de sesgo: no se ha publicado un analisis de sesgos por tipo de fuente, genero editorial o region.

## Enlaces

- Hugging Face: https://huggingface.co/rex27-HF/charspot-refiner-manga-ocr-v55
- Repositorio del autor en Hugging Face: https://huggingface.co/rex27-HF
- No se han encontrado papers, blogs, repositorios de codigo independientes ni demos en la informacion disponible.
