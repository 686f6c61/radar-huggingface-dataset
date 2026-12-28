# zenithoo/TransFurMurr-1.0

## Resumen

TransFurMurr-1.0 es un etiquetador automático de imágenes (image tagger) especializado en ilustración furry. Lo desarrolla zenithoo y parte de un fine-tune completo de google/siglip2-so400m-patch16-naflex, un encoder de visión SigLIP 2 de 400M de parámetros con visión NaFlex de resolución y relación de aspecto variables.

En una única pasada devuelve tres salidas conjuntas: 14.494 etiquetas activas de e621 (sobre 14.542 salidas, con 48 etiquetas de bajo soporte enmascaradas), una clasificación de rating en tres clases (safe, questionable, explicit) y un embedding de imagen de 1.152 dimensiones para similitud y búsqueda inversa.

Es relevante porque cubre una tarea de nicho (etiquetado de arte furry con taxonomía e621) que los modelos genéricos no resuelven bien, y lo hace con una arquitectura que preserva la relación de aspecto sin redimensionado forzado, admitiendo presupuestos de tokens de 64 a 2.048 con los mismos pesos. El modelo está en producción en entail.dev desde el 26 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 So400m/16 NaFlex (ViT, 27 bloques, hidden 1.152, 16 cabezas, MLP 4.304, patch 16) con cabecera LateHead de patch-level y cabecera de rating |
| Parametros totales | 431.629.586 en el grafo ONNX; 433.597.973 entrenables durante el entrenamiento |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica como contexto de texto; presupuesto de tokens visuales de 64 a 2.048 (hasta 1.024 patches por imagen) |
| Tipos de cuantizacion | Exportación FP16 en ONNX; no se documentan otras cuantizaciones |
| Idiomas soportados | en |
| Licencia | mitnc-1.0 (licencia `other`) |
| Formato de pesos | ONNX FP16 (tagger_fp16.onnx y tagger_dual_fp16.onnx); el repo incluye también safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de los 27 bloques del encoder SigLIP 2 So400m/16 NaFlex. Cada imagen mantiene su relación de aspecto y se divide en parches de 16×16 píxeles, proyectados a 1.152 dimensiones con un embedding posicional 2D redimensionado bilinealmente. Sobre los tokens de parche actúan dos cabeceras: una LateHead que proyecta cada parche de 1.152 a 256 dimensiones y lo puntúa contra un embedding aprendido por etiqueta (matriz E de 14.542 × 256) mediante un smooth max enmascarado sobre los parches válidos, con β = 2.8594, escala a = 2.1797 y sesgo por etiqueta; y una cabecera MAP de SigLIP 2 (16 cabezas × 72, un probe) que produce el embedding agrupado de imagen de 1.152 dimensiones y una capa Linear(1152 → 3) para el rating.

El entrenamiento se realizó sobre un dataset de e621 con 4.095.534 imágenes y 14.542 etiquetas objetivo, durante 70,18 horas en una única GPU Lambda A10. Se procesaron 8.052.998 imágenes en total (unas 1,97 pasadas, 337.801 pasos); el checkpoint publicado es el EMA ema_007759374 (7.759.374 imágenes, paso 325.500). El lote fue de 32 a 256 patches, con una mezcla de resolución de 256/576/1.024 patches para el 80%/15%/5% de las imágenes. Se usó AdamW en bf16, learning rate de 1e-3 para las cabeceras y 2e-5 para el bloque superior del backbone con decaimiento por capa de 0,9, weight decay 0,05 y schedule de warmup del 3% seguido de coseno hasta cero. Las pérdidas fueron BCE ponderada por confianza (etiquetas, peso 1,0), sigmoid embedding loss (0,2) y cross-entropy (rating, 1,0), con EMA de 0,9995. Vías fallidas documentadas: Asymmetric Loss (γ− = 6) quedó por detrás del baseline BCE en 0,004-0,006 shared mAP y se detuvo en 3,26M imágenes; un ConvNeXt V2 base 384 fijo alcanzó 0,3463 shared mAP frente a 0,4169 (256 tokens) y 0,4555 (1.024 tokens) del fine-tune NaFlex. En el grafo ONNX exportado los embeddings de etiqueta se almacenan pre-multiplicados por β y se aplica el escalar a/β = 0,762029 tras el smooth max.

## Capacidades

- Etiquetado multi-etiqueta de imágenes: 14.494 etiquetas activas de e621 en categorías general, especie, personaje, copyright y meta.
- Clasificación de rating en tres clases: safe, questionable y explicit.
- Extracción de embedding de imagen de 1.152 dimensiones (token MAP-pooled de SigLIP 2, antes de la capa de rating), utilizable para similitud y búsqueda inversa de imágenes.
- Entrada de resolución variable que preserva la relación de aspecto (NaFlex), sin estiramiento, ajustando cada lado a un múltiplo de 16.
- Presupuesto de tokens configurable de 64 a 2.048 con los mismos pesos, permitiendo compromisos entre coste y precisión.
- Espacio de embeddings de etiqueta de 256 dimensiones (E, 14.542 × 256) cuyo ratio de participación es 209,75 de 256 dimensiones y con similitud coseno media entre pares de 0,2442.
- No dispone de generación de texto, razonamiento, tool calling ni capacidades de audio; la tarea es exclusivamente de clasificación de imágenes.

## Casos de uso

- Moderación de contenido en plataformas de arte: el modelo devuelve el rating (safe, questionable, explicit) y las etiquetas en una pasada, permitiendo clasificar automáticamente subidas antes de su publicación con umbrales ajustables por clase.
- Etiquetado retroactivo de archivos de arte existentes: dado que cubre 14.494 etiquetas de la taxonomía e621, se puede aplicar sobre repositorios ya catalogados para normalizar y completar metadatos de forma masiva.
- Búsqueda inversa de imágenes: el embedding de 1.152 dimensiones, L2-normalizado por inference.py, permite construir un índice vectorial donde el producto escalar equivale a similitud coseno, útil para detectar duplicados o encontrar piezas relacionadas.
- Recomendación por similitud: el mismo embedding sirve para sugerir obras visualmente cercanas a partir de una de referencia, sin necesidad de entrenar un modelo adicional.
- Control de calidad en pipelines de curación de datos: el modelo puede filtrar o priorizar imágenes para conjuntos de entrenamiento según las etiquetas predichas y el rating.
- Análisis de taxonomía y estudio de la distribución del espacio de etiquetas: los embeddings de tag del LateHead agrupan contenido visual similar (por ejemplo, clústeres de bondage, posiciones sexuales, juguetes), lo que permite explorar relaciones entre conceptos.
- Reentrenamiento con datos propios: al ser un fine-tune completo de SigLIP 2, el modelo y su pipeline de entrenamiento sirven como base de partida para adaptar el etiquetado a otras taxonomías o dominios con el mismo esquema de cabeceras.

## Benchmarks y rendimiento

Únicamente se han publicado métricas internas del entrenamiento, que comparan variantes del propio modelo:

| Modelo / configuración | Shared mAP |
|---|---|
| TransFurMurr-1.0, 1.024 tokens | 0,4555 |
| TransFurMurr-1.0, 256 tokens | 0,4169 |
| ConvNeXt V2 base 384 (baseline fijo) | 0,3463 |

Además, la ejecución con Asymmetric Loss (γ− = 6) quedó entre 0,004 y 0,006 shared mAP por debajo del baseline BCE con el mismo número de imágenes. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K y similares) porque la tarea no corresponde a ellos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 431,6M de parámetros en FP16 el peso ronda los 0,86 GB, a lo que se suma la memoria de activaciones según el número de patches (hasta 1.024-2.048 tokens).
- GPU recomendadas: el entrenamiento se realizó en una Lambda A10, por lo que una GPU con al menos 24 GB de VRAM es un objetivo razonable para inferencia y para reentrenamiento parcial; no se publican recomendaciones específicas.
- Cabe en GPU de consumo: sí, en principio cualquier GPU con memoria suficiente para los pesos en FP16 y las activaciones; no se documentan pruebas concretas en RTX 4090 u otras.
- Opciones de despliegue: el repositorio incluye ONNX Runtime con un script inference.py independiente (tagger_fp16.onnx para etiquetas y rating; tagger_dual_fp16.onnx para etiquetas, rating y embedding). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / tokens | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TransFurMurr-1.0 | 431,6M (ONNX) | 64-2.048 tokens visuales | Etiquetado e621 + rating + embedding | mitnc-1.0 | Hugging Face (29 descargas) |
| google/siglip2-so400m-patch16-naflex | ~400M (base) | 64-2.048 tokens visuales | Clasificación imagen-texto genérica | Apache 2.0 (no confirmado en la información) | Hugging Face |

No se dispone de información sobre otros etiquetadores especializados comparables.

## Limitaciones y advertencias

- Contenido para adultos: el modelo está marcado como not-for-all-audiences y espera y produce etiquetas sexuales explícitas; su uso en entornos con menores o sin moderación previa requiere controles adecuados.
- Riesgo de alucinación: al ser un clasificador multi-etiqueta puede activar etiquetas con baja confianza; las 48 etiquetas con menos de 100 imágenes de entrenamiento están enmascaradas y no se predicen.
- Limitaciones de idioma: solo se documenta inglés (en); las etiquetas son identificadores de e621, no descripciones en lenguaje natural.
- Restricciones de licencia: licencia `other` con nombre mitnc-1.0 y enlace a LICENSE; se debe revisar el archivo de licencia antes de uso comercial, ya que no equivale a MIT estándar.
- Procedencia de datos: entrenado sobre imágenes de e621; los sesgos de la taxonomía y de la distribución de la plataforma condicionan su comportamiento, y el uso de las imágenes de entrenamiento puede tener implicaciones de derechos que no se detallan.
- Compromiso de precisión y coste: con 256 tokens el shared mAP baja a 0,4169 frente a 0,4555 a 1.024 tokens, por lo que la elección del presupuesto afecta a la calidad del etiquetado.
- Advertencia de producción: el checkpoint publicado es un EMA intermedio (paso 325.500) y los pesos se distribuyen en ONNX FP16; no se documentan métricas de calibración, cobertura de etiquetas fuera de e621 ni comportamiento ante dominios distintos.

## Enlaces

- Hugging Face: https://huggingface.co/zenithoo/TransFurMurr-1.0
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-naflex
- Referencias arXiv citadas en los tags: arxiv:2502.14786, arxiv:2307.06304, arxiv:2303.15343, arxiv:2301.00808, arxiv:2009.14119, arxiv:1802.03426
