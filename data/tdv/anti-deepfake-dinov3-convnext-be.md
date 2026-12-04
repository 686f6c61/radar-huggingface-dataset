# TDV/anti-deepfake-dinov3-convnext-be

## Resumen

El modelo `TDV/anti-deepfake-dinov3-convnext-be` es un detector de deepfakes en vídeo e imagen empaquetado para integración en el backend de la aplicación Flashmark. Se trata de un fine-tuning del checkpoint `convnext_weakfix_v3.pt` (28,12 millones de parámetros, 107,33 MB) entrenado originalmente en el repositorio `ManhQuangAI/anti-deepfake-dinov3-coursework`, que combina un backbone DINOv3 con una cabeza ConvNeXt-Tiny y un MLP de dos capas con activación GELU.

El modelo resuelve el problema de la verificación de identidad anti-spoofing en escenarios de KYC (know your customer): distingue selfies reales capturadas con la cámara del dispositivo frente a vídeos generados por modelos generativos de última generación. Según la model card, fue seleccionado tras evaluar siete modelos candidatos (SPSL FFT-CNN, EfficientNet-B4 SBI, ViT-Base/16, DINOv2-Reg4 y tres variantes fine-tuned de DINOv3) frente a cuatro selfies reales de Flashmark y veinte deepfakes generativos.

Su relevancia práctica reside en el empaquetado autocontenido: incluye código PyTorch independiente (`model.py`), un CLI de inferencia de vídeo (`predict_video.py`) y no requiere pesos de backbone externos ni dependencias de `transformers` ni descargas en caché en tiempo de ejecución. El repositorio ocupa 0,1 GB y la licencia es "other" (no especificada en detalle).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 backbone + ConvNeXt-Tiny + MLP de 2 capas con GELU (clasificador) |
| Parametros totales | 28,12 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma) |
| Licencia | other |
| Formato de pesos | PyTorch `.pt` (checkpoint completo: `backbone.*` + `head.*`) |

## Arquitectura y entrenamiento

La arquitectura combina un backbone DINOv3 (modelo de visión autosupervisado) con un extractor ConvNeXt-Tiny y una cabeza clasificadora MLP de dos capas con activación GELU. El checkpoint `convnext_weakfix_v3.pt` contiene tanto los pesos del backbone (`backbone.*`) como los de la cabeza (`head.*`). El preprocesado es fijo: redimensionado a 256×256 y normalización ImageNet. La etiqueta de salida es binaria (`0: REAL`, `1: FAKE`).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF/DPO (no aplicables a un clasificador de visión). El nombre del checkpoint (`weakfix_v3`) sugiere una iteración de corrección de casos débiles, pero no se aportan más detalles sobre el proceso. La innovación destacable es el empaquetado autocontenido: código de inferencia independiente sin dependencia de `transformers` ni de pesos de backbone externos, con decodificador de vídeo OpenCV y predictor thread-safe (`DINOv3ConvNeXtBEPredictor`).

## Capacidades

- Clasificación binaria de imagen/vídeo en REAL vs FAKE (detección de deepfake y anti-spoofing).
- Procesamiento de vídeo mediante muestreo uniforme de K=16 fotogramas con pooling de media (`pooling="mean"`), o modo `--scan-all-frames` para escaneo fotograma a fotograma (anti frame-injection).
- Clasificación de imagen individual (pipeline `image-classification`).
- Inferencia en GPU con latencia en caliente de 79,4 ms para 16 fotogramas.
- Integración como servicio FastAPI con predictor thread-safe.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un clasificador visual, no un modelo generativo).

## Casos de uso

- Verificación de identidad en KYC: el modelo evalúa vídeos de selfie capturados por el usuario y devuelve una probabilidad de falsedad; con umbral 0,50 logra 0 falsos positivos sobre 4 selfies reales y 20/20 detección de deepfakes en la evaluación del autor.
- Onboarding bancario o fintech: integrado como endpoint FastAPI (`/api/v1/deepfake/verify`), procesa el vídeo subido y devuelve el veredicto en ~80 ms en GPU, adecuado para flujos de registro en tiempo real.
- Detección de inyección de fotogramas: el modo `--scan-all-frames` escanea cada fotograma del vídeo (batch_size=32) para detectar ataques que insertan frames falsos entre frames reales.
- Moderación de contenido generado: clasificación de imágenes o vídeos sospechosos de ser sintéticos antes de su publicación en plataformas.
- Auditoría de material audiovisual: verificación por lotes de carpetas de vídeos mediante el CLI (`--video` apuntando a un directorio) para revisar material recibido.
- Pruebas de robustez de sistemas anti-spoofing: servir como baseline o componente de comparación frente a otros detectores (EfficientNet-B4 SBI, ViT-Base/16, DINOv2-Reg4) en evaluaciones internas.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre la evaluación del autor (4 selfies reales de Flashmark vs 20 deepfakes generativos de última generación, K=16 mean pooling):

| Metrica | Valor |
|---|---|
| ROC-AUC (real vs 20 fakes generativos) | 100,0% (1,0000) |
| Rango P(Fake) en selfies reales (N=4) | 0,0218 – 0,0294 (media 0,0250) |
| Rango P(Fake) en 20 ataques generativos | 0,8777 – 0,9750 (media 0,9625) |
| Margen de separación (ΔP) | +0,9375 (+0,9474 con topk_5) |
| Falsas alarmas a umbral 0,50 | 0/4 (100% de reales aceptados) |
| Recall de ataques a umbral 0,50 | 20/20 (100% de detección) |
| Detección de CanonSwap difícil | 0,9742 |
| Latencia en GPU en caliente (16 fotogramas) | 79,4 ms |
| VRAM CUDA pico (B=16) | 565,8 MB (~5,5% de 10 GB) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: 565,8 MB en pico con batch de 16 fotogramas (medido en CUDA); el modelo completo pesa 107,33 MB.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre; probado en un entorno con 10 GB de VRAM (según la model card, ~5,5% de uso).
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060 en adelante) e incluso en GPUs integradas con suficiente memoria.
- Opciones de despliegue: PyTorch nativo, CLI `predict_video.py`, servicio FastAPI con `DINOv3ConvNeXtBEPredictor` (thread-safe). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este clasificador).
- Latencia y throughput: 79,4 ms en caliente para 16 fotogramas en GPU; el modo `--scan-all-frames` usa batch_size=32.

## Comparativa con modelos similares

La model card menciona que se evaluaron siete modelos candidatos, pero solo se nombran algunos sin aportar sus métricas individuales. Comparativa cualitativa con los candidatos citados:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3-ConvNeXt-Tiny (este) | 28,12 M | no aplica | ROC-AUC 1,0000 en la evaluación del autor | other | Hugging Face |
| EfficientNet-B4 SBI | no disponible | no aplica | no disponible (evaluado, no rankeado #1) | no disponible | no disponible |
| ViT-Base/16 | no disponible | no aplica | no disponible (evaluado, no rankeado #1) | no disponible | no disponible |
| DINOv2-Reg4 | no disponible | no aplica | no disponible (evaluado, no rankeado #1) | no disponible | no disponible |

No se dispone de datos comparativos cuantitativos de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Regla crítica de preprocesado: debe mantenerse `face_crop=False` (encuadre completo de cámara). Recortes ajustados de cara (por ejemplo, recortes de 200×200 o Haar a 1,3×) elevan las puntuaciones de selfies reales de ~0,025 hasta 0,77–0,97, provocando falsos positivos.
- Evaluación muy reducida: solo 4 selfies reales y 20 deepfakes generativos; el ROC-AUC de 100% no es estadísticamente representativo y puede no generalizar a otras condiciones de captura, dispositivos o generadores.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con un conjunto limitado, puede presentar sesgo hacia las condiciones de iluminación, glare de pantalla y ruido ISO presentes en la muestra de evaluación.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea (falsos positivos/negativos) fuera de la distribución de entrenamiento.
- Licencia "other": las condiciones exactas de uso comercial no están especificadas en la model card; es necesario contactar con el autor antes de un despliegue en producción.
- Dependencia de los pesos originales: el checkpoint deriva de `ManhQuangAI/anti-deepfake-dinov3-coursework`; conviene verificar la licencia del modelo base.
- Sin soporte multilingüe ni de texto: es exclusivamente un clasificador visual binario.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/TDV/anti-deepfake-dinov3-convnext-be
- Modelo base: https://huggingface.co/ManhQuangAI/anti-deepfake-dinov3-coursework
- Repositorio GitHub de origen: https://github.com/QuangManhAI/deepfake-ViT
