# rex27-HF/charspot-refiner-manga-ocr-v4

## Resumen

CharSpot-Refiner v4 es un modelo de OCR especializado en texto japonés de manga, desarrollado por el usuario rex27-HF y publicado bajo licencia Apache-2.0. Se trata de un sistema no autorregresivo de dos etapas que combina un detector de caracteres basado en HGNetV2-B2 con un refinador transformer bidireccional, y que está diseñado para ejecutarse en entornos de borde (edge AI) gracias a su reducido tamaño: 13,05 millones de parámetros y 29,27 MB en ONNX FP16.

El modelo aborda un problema concreto del ecosistema OCR para manga: los modelos existentes de mayor tamaño, como mayocream/manga-ocr-onnx (140M parámetros, 440 MB) o PaddleOCR-VL-1.8-GGUF (más de 900M parámetros, 1.733 MB), o bien arrastran licencias restrictivas por el uso de Manga109, o bien sacrifican precisión en recortes reales no vistos. CharSpot-Refiner v4 se entrena exclusivamente con datos sintéticos permisivos (Synth-v3.5 Ultra), sin Manga109, sin CC-BY-NC y sin GPL/AGPL, y reporta un CER de 0,1110 en texto real no visto, superando a los citados modelos.

La relevancia actual del modelo radica en su combinación de licencia completamente permisiva, huella mínima y rendimiento competitivo en condiciones de cero filtrado de datos reales, lo que lo hace apto para producción comercial y despliegue en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos etapas: detector HGNetV2-B2 con atención 2D sincos (P4) y FPN stride-4 + clasificador ArcFace y refinador transformer bidireccional de 3 capas con sesgo geométrico |
| Parametros totales | 13,05 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo no autorregresivo, procesa recortes de imagen) |
| Tipos de cuantizacion | FP32 y FP16 nativo (ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt), ONNX (FP16 y FP32), vocab.json, config.json |

## Arquitectura y entrenamiento

El modelo se estructura en dos etapas. La etapa 1 (stage1_fp16.onnx, 15,55 MB) emplea un backbone HGNetV2-B2 con atención 2D sincos sin compuerta sobre P4, un FPN stride-4 de 256 dimensiones, cabeza de mapa de calor CenterNet Focal, cabeza de cajas L1/GIoU, un clasificador explícito de furigana (is_ruby) y recolección bilineal de características subpíxel sobre 6.654 clases canónicas japonesas (JIS-L1 y JIS-L2 completos, kana, puntuación y ASCII). La etapa 2 (stage2_fp16.onnx, 13,72 MB) es un clasificador coseno/ArcFace (s=24, m=0.20) seguido de un refinador transformer bidireccional de 3 capas con sesgo geométrico, entrenado con dropout de modalidad visual a nivel de token (p=0,22) y corrupción de gemelos visuales por IoU de trazos top-16.

El entrenamiento se realizó exclusivamente sobre Synth-v3.5 Ultra: 320.000 recortes únicos, 6,66 millones de caracteres renderizados y 576.000 exposiciones de entrenamiento, generados con uharfbuzz y skia-python. Se usaron 61 fuentes japonesas OFL-1.1/Apache-2.0 (disjuntas de las 6 fuentes OOD de evaluación), 89.955 frases japonesas permisivas (OmniAICreator/Japanese-Roleplay-Dialogues Apache-2.0, llm-jp/hh-rlhf-12k-ja MIT, globis-university/aozorabunko-clean CC-BY-4.0) verificadas con cero solapamiento de 5-gramas contra el benchmark real, y 619 fondos de anime/ilustración permisivos (Apache-2.0 y CC0-1.0). No se documenta uso de RLHF ni DPO.

El post-procesado incluye bucketing con preservación de aspecto y relleno negro a 320², umbral de pico tau_heat = 0,45, filtro de furigana tau_furi = 0,50, NMS de picos duplicados con Box-IoU consciente de escala (>0,45) y solapamiento de centro (<0,36 · min(w,h)), y ordenación geométrica 2D con PCA-deskew, TCY-aware y guarda horizontal para banners anchos.

## Capacidades

- Detección y reconocimiento de texto japonés en recortes de manga, incluyendo kanji de JIS-L1 y JIS-L2, kana, puntuación y ASCII.
- Clasificación explícita de furigana (is_ruby) para separar anotaciones ruby del texto principal.
- Manejo de texto vertical y horizontal mediante ordenación geométrica 2D con PCA-deskew y guarda para banners anchos.
- Robustez ante fondos oscuros, color complejo, densidad de múltiples columnas y tipografías no vistas (evaluación OOD con fuentes retenidas).
- Procesamiento no autorregresivo: una sola pasada por etapa, sin generación secuencial de tokens.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües limitadas a japonés e inglés (el inglés se cubre vía ASCII en el vocabulario).
- Modo thinking, visión general, audio: no disponible (es un OCR especializado, no un modelo multimodal general).

## Casos de uso

- Digitalización de manga para editoriales: el modelo detecta y reconoce bocadillos y texto suelto en recortes reales con un CER de 0,1110, lo que permite automatizar la extracción de diálogos para traducción o catalogación sin incurrir en licencias restrictivas derivadas de Manga109.
- Traducción automática de manga en producción: al ser Apache-2.0 y pesar 29,27 MB en FP16, puede integrarse en pipelines comerciales de traducción junto a un modelo de traducción ja→es, extrayendo primero el texto con CharSpot-Refiner v4.
- Despliegue en dispositivos de borde: con 13,05M de parámetros y 29,27 MB, cabe en móviles, Raspberry Pi o navegadores vía ONNX Runtime, permitiendo OCR de manga offline sin conexión.
- Limpieza de archivos escaneados: el filtro de furigana y la ordenación geométrica 2D facilitan separar anotaciones ruby del texto principal en obras con furigana denso.
- Procesamiento de paneles con fondos complejos: los resultados en dark_off (0,1181) y color_complex (0,4818) lo hacen adecuado para páginas con tramas, degradados y fondos ilustrados.
- Investigación en OCR con datos sintéticos: al publicar el pipeline de entrenamiento y las fuentes permisivas, sirve como referencia reproducible para estudiar el impacto de datos sintéticos en OCR de manga.
- Moderación y accesibilidad: extracción de texto de manga para lectores de pantalla o para filtrar contenido en plataformas de publicación.

## Benchmarks y rendimiento

| Modelo | Licencia | Params | Tamano disco | RealText CER ↓ | Real Exact Match ↑ | clean_v ↓ | dense_mc ↓ | horiz ↓ | dark_off ↓ | color_complex ↓ | OOD CER ↓ | BlankFP ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CharSpot-Refiner v4 (FP32 PyTorch / ORT) | Apache-2.0 | 13,05M | 51,5 MB | 0,1110 | 52,0% | 0,0333 | 0,0219 | 0,0374 | 0,1181 | 0,4818 | 0,0486 | 0,0% |
| CharSpot-Refiner v4 (FP16 ONNX) | Apache-2.0 | 13,05M | 29,3 MB | 0,1123 | 52,0% | — | — | — | — | — | — | 0,0% |
| mayocream/manga-ocr-onnx (Manga109-s) | Apache-2.0* | 140M | 440 MB | 0,1190 | — | 0,013 | 0,000 | 0,021 | 0,150 | 0,664 | — | — |
| PaddleOCR-VL-1.8-GGUF | Apache-2.0 | 900M+ | 1.733 MB | 0,1430 | — | 0,033 | 0,164 | 0,118 | 0,181 | 0,373 | — | — |

El modelo reporta cero NaN (nan_count = 0) en las 50 muestras reales no vistas, tanto en FP32 como en FP16 ONNX. Frente a mayocream/manga-ocr-onnx supone 10,7 veces menos parámetros y 15,0 veces menos huella en disco.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (29,27 MB de pesos más activaciones de un backbone B2 y un transformer de 3 capas sobre recortes de 320²).
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime, incluidas RTX 4090, A100 y H100 para lotes grandes; también GPUs integradas y aceleradores de borde.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU; también en CPU y en dispositivos ARM.
- Opciones de despliegue: ONNX Runtime (referencia oficial en inference_reference.py), conversión a TensorRT, ejecución en navegador vía onnxruntime-web, y despliegue en dispositivos de borde. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo OCR no generativo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto | CER real | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CharSpot-Refiner v4 | 13,05M | No aplica (no autorregresivo) | 0,1110 | Apache-2.0 | Hugging Face, ONNX + PyTorch |
| mayocream/manga-ocr-onnx | 140M | No aplica | 0,1190 | Apache-2.0* (entrenado con Manga109-s) | Hugging Face, ONNX |
| PaddleOCR-VL-1.8-GGUF | 900M+ | No disponible | 0,1430 | Apache-2.0 | Hugging Face, GGUF |

CharSpot-Refiner v4 ofrece el menor tamaño y el mejor CER real entre los tres, con la ventaja adicional de no depender de Manga109 ni de datos CC-BY-NC. PaddleOCR-VL-1.8-GGUF es un modelo de mayor tamaño y propósito más general, con peor CER en texto real pero mejor en color_complex (0,373 frente a 0,4818).

## Limitaciones y advertencias

- El modelo está especializado en japonés de manga; no es un OCR general ni un modelo multimodal, y su cobertura de inglés se limita a caracteres ASCII del vocabulario.
- El CER en color_complex es relativamente alto (0,4818), lo que indica dificultades con fondos de color muy complejos.
- El exact match real es del 52,0%, por lo que aproximadamente la mitad de los recortes no se reconocen de forma exacta; conviene usar el modelo dentro de un pipeline con revisión o corrección posterior.
- Al entrenarse solo con datos sintéticos, puede presentar degradación ante tipografías, estilos de dibujo o artefactos de escaneo no representados en Synth-v3.5 Ultra.
- Riesgo de alucinación: al ser un clasificador sobre 6.654 clases, puede asignar caracteres plausibles a regiones ambiguas; el BlankFP reportado es 0,0%, pero no se documenta el comportamiento en imágenes fuera de dominio.
- La licencia Apache-2.0 permite uso comercial, pero el autor advierte que el modelo se entrenó sin Manga109, CC-BY-NC ni GPL/AGPL; conviene verificar la procedencia de los datos si se redistribuye.
- No se documentan sesgos sociales específicos; el riesgo principal es de exactitud en dominios visuales no cubiertos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/rex27-HF/charspot-refiner-manga-ocr-v4
- Referencia de implementación: inference_reference.py incluido en el repositorio
- Configuración: config.json incluido en el repositorio
- Vocabulario: vocab.json incluido en el repositorio
- Logs de evaluación: eval_v4_best.json y onnx_stats.json incluidos en el repositorio
- Paper, blog o demo: no disponible
