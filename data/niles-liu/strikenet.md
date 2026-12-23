# niles-liu/strikenet

## Resumen

StrikeNet es una red neuronal convolucional (CNN) muy compacta, de 79.000 parámetros, desarrollada por niles-liu para detectar tachaduras (strikethrough) en palabras dentro de documentos escaneados. No es un modelo generativo: es un clasificador de imagen binario que recibe un recorte de palabra normalizado en escala de grises de 32×160 píxeles y devuelve un único logit que, tras aplicar sigmoide, indica la probabilidad de que esa palabra esté tachada.

El modelo resuelve un problema geométrico concreto: en páginas escaneadas, una línea fina de tachadura sobre una palabra sin ascendentes es pixel a pixel idéntica a una cadena de glifos normal, por lo que la geometría por sí sola no puede distinguirlas. StrikeNet actúa como árbitro en esos casos ambiguos dentro del paquete `pdf-strikethrough-detect`. En PDF nativos (born-digital) el paquete lee trazos vectoriales y anotaciones directamente y nunca invoca este modelo.

Su relevancia radica en su eficiencia extrema: se distribuye en formato ONNX, se ejecuta con ONNX Runtime sin dependencia de PyTorch, y está pensado para integrarse en pipelines de Document AI que procesan corpus regulatorios o redlines legales a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red neuronal convolucional) |
| Parametros totales | 79.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagen; entrada fija de 32×160 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre recortes de imagen, no sobre texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`strike_verdict_cnn.onnx`) con metadatos JSON (`strike_verdict_cnn.meta.json`) |

## Arquitectura y entrenamiento

StrikeNet es una CNN de 79.000 parámetros cuya entrada es un recorte estandarizado de una palabra, en escala de grises, de 32×160 píxeles, con tinta en positivo y altura normalizada. El recorte lo produce la función `pdf_strikethrough.cnn.std_crop`, y la geometría exacta queda registrada en `strike_verdict_cnn.meta.json` y se verifica al cargar el modelo mediante `cnn._check_geometry`, de modo que los recortes de entrenamiento e inferencia no puedan diferir en geometría. La salida es un único logit que, tras sigmoide, da la probabilidad de que la palabra esté tachada. Los umbrales de decisión registrados en los metadatos son `p_hi = 0.85` y `p_lo = 0.15`: por encima de `p_hi` la palabra se marca como tachada, por debajo de `p_lo` como limpia, y en la zona intermedia queda como "unsure". Solo `p_hi` decide qué se reporta; `p_lo` únicamente etiqueta el resto como limpio o incierto.

El apartado de procedencia de la model card es explícito: los pesos distribuidos (`version: v3-corpus`) no son reproducibles desde el repositorio del paquete. Son idénticos byte a byte en todas las versiones desde la 0.4.0 (julio de 2026) y son anteriores al script `training/train_strikenet.py`, que no los produjo. No se registran ni el conjunto de entrenamiento, ni la partición train/validation, ni los hiperparámetros, ni cómo se eligieron los umbrales 0.85/0.15. El repositorio sí incluye un script de reentrenamiento que entrena una versión de reemplazo sobre un conjunto de recortes etiquetados exportado por el detector, fija `p_hi`/`p_lo` a partir de datos reservados y deja constancia en los metadatos de la digestión del conjunto etiquetado, los recuentos de clases, el tamaño de validación, los hiperparámetros y las versiones de paquete, numpy y torch.

## Capacidades

- Clasificación binaria de imágenes: determina si un recorte de palabra está tachado o limpio, con una probabilidad continua como salida.
- Detección de tachaduras en documentos escaneados: actúa como árbitro en los casos en que la geometría del trazo es ambigua.
- Resolución parcial a nivel de carácter: el paquete que lo integra produce resolución parcial de palabras tachadas a nivel de carácter y markdown consciente de tachaduras.
- Umbrales configurables por llamada: `ScanConfig.recall_first(cnn_p_hi=…)` y `precision_first(cnn_p_hi=…)` permiten ajustar el compromiso entre exhaustividad y precisión.
- Ejecución sin PyTorch: funciona sobre ONNX Runtime, con verificación de digest antes de cargar el grafo para evitar sustitución del modelo.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni capacidades multilingües: es un clasificador de imagen especializado y de dominio muy acotado.

## Casos de uso

- Procesamiento de redlines regulatorios: el paquete `pdf-strikethrough-detect` usa StrikeNet para recuperar palabras tachadas en corpus escaneados de agencias reguladoras (Copyright Office, FDIC, EPA, CEQ, CCPA/CPPA), donde las tachaduras indican cambios normativos y su omisión altera el significado del documento.
- Digitalización de contratos y documentos legales escaneados: permite reconstruir qué cláusulas fueron eliminadas en versiones sucesivas de un contrato, algo que la geometría sola no puede resolver en palabras sin ascendentes.
- Generación de markdown fiel al original: el pipeline produce markdown consciente de tachaduras, útil para convertir archivos escaneados a formatos editables sin perder la información de qué texto fue eliminado.
- Auditoría de documentos públicos: al procesar corpus regulatorios con tachaduras, permite verificar qué se eliminó entre versiones y trazarlo de forma reproducible (cada palabra tachada del corpus de evaluación está fijada con sha256).
- Integración en pipelines de Document AI con OCR: funciona con backends como RapidOCR o Azure Document Intelligence, adjudicando los recortes de la capa `auto`/`review` que el OCR y la geometría morfológica no resuelven con confianza.
- Reentrenamiento para dominios específicos: el script `training/train_strikenet.py` permite exportar recortes puntuados con `pdf-strikethrough detect scan.pdf --ocr rapidocr --dump-crops crops_out/`, etiquetarlos y entrenar un modelo de reemplazo adaptado a un tipo de documento concreto.

## Benchmarks y rendimiento

Las métricas publicadas miden el pipeline completo (geometría de trazo, palabras OCR y este modelo en conjunto), no el modelo aislado.

| Metrica | Valor | Fuente |
|---|---|---|
| Recuperación de tachaduras en ruta escaneada (RapidOCR) | 97,3% | `scanned_recovery.py`, 3 documentos / 24 páginas / 2.165 tachaduras conocidas |
| Recuperación de tachaduras en ruta escaneada (Azure DI) | 98,1% con `confidence_free()`; 95,6% con la calibración DI por defecto | mismo harness, palabras de Azure Document Intelligence |
| Detecciones vectoriales nativas confirmadas por la señal de flag | 99,8% | `confirmation_rate.py` en v0.14.2 (contexto; ruta nativa, no este modelo; la 0.15.0 ya no lee el flag) |

El corpus de evaluación es un conjunto público y reproducible de 10 documentos regulatorios (US Copyright Office, FDIC, CEQ ×2, EPA ×3, California CCPA/CPPA, código de desarrollo de Gretna LA) con 55,7k palabras tachadas, cada una fijada con sha256. No existe todavía una cifra de precisión/exhaustividad del modelo aislado sobre datos reservados; haría falta un conjunto etiquetado que el modelo no haya visto, como documentos publicados después de julio de 2026 o un reentrenamiento sobre un conjunto etiquetado registrado.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima. Con 79.000 parámetros el modelo ocupa del orden de cientos de kilobytes en pesos, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente para la inferencia. Si se usa GPU, cualquier tarjeta consumer (RTX 4090, RTX 3060, etc.) sirve sin limitación.
- Cabe en consumer GPU: sí, en cualquier GPU consumer y también en CPU.
- Opciones de despliegue: ONNX Runtime (la librería declarada del modelo), a través del paquete `pdf-strikethrough-detect` con `st.ensure_model(...)` y `st.detect_pdf(...)`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información disponible. StrikeNet es un clasificador binario de imagen de dominio muy específico (tachaduras en recortes de palabra) y no hay alternativas de la misma categoría documentadas en la información proporcionada.

## Limitaciones y advertencias

- Los pesos distribuidos no son reproducibles: son idénticos desde la versión 0.4.0 (julio de 2026) y son anteriores al script de entrenamiento del repositorio. No se registran el conjunto de entrenamiento, la partición ni los hiperparámetros.
- No se registra cómo se eligieron los umbrales 0.85/0.15; el código de la primera versión los describe como guardrails, sin más justificación.
- No existe una cifra de precisión/exhaustividad del modelo aislado sobre datos reservados; las métricas publicadas son del pipeline completo.
- No se registra si los documentos del corpus de evaluación se solapan con los datos de entrenamiento del modelo.
- Es un clasificador de imagen de entrada fija (32×160 píxeles en escala de grises): no procesa texto, no tiene capacidades generativas ni multilingües, y no soporta tool calling ni agentes.
- La geometría del recorte está fijada en los metadatos y se verifica al cargar; usar recortes con otra geometría provoca error.
- Licencia MIT: permisiva para uso comercial, pero conviene conservar el aviso de copyright y revisar la procedencia de los pesos si se requiere trazabilidad completa.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, mitigable ajustando `p_hi` con `recall_first` o `precision_first`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niles-liu/strikenet
- Repositorio del paquete: https://github.com/niles-liu/pdf-strikethrough-detect
- Arquitectura del pipeline: https://github.com/niles-liu/pdf-strikethrough-detect#how-it-works
