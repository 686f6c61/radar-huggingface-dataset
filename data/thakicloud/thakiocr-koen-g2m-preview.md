# ThakiCloud/ThakiOCR-KOEN-G2M-Preview

## Resumen

ThakiOCR-KOEN-G2M-Preview es un reconocedor de líneas de texto (text-line OCR) para coreano e inglés desarrollado por ThakiCloud. Con 8,93 millones de parámetros, lee una imagen recortada de una sola línea de texto y devuelve su transcripción; no localiza texto en una página, por lo que debe combinarse con un detector de líneas o un modelo de layout. Está entrenado desde cero con una arquitectura convolucional CTC y se publica como vista previa de investigación.

El modelo se libera bajo licencia Apache-2.0 y se entrenó en 2,22 horas de GPU (una B200) sobre 40.000 pasos de batch 128, combinando recortes de líneas sintéticas de NVIDIA OCR-Synthetic-Multilingual-v1, recortes del split de entrenamiento del dataset AI Hub 71299 (documentos públicos coreanos) y líneas sintéticas de símbolos generadas por el propio autor.

Es relevante ahora porque demuestra que un modelo de menos de 9 millones de parámetros puede alcanzar un CER de 0,89% en líneas reales coreanas y un 94,2% de exactitud estricta en tokens críticos de un test de símbolos, superando ampliamente a su predecesor de 2,13 M. No obstante, el propio autor lo clasifica como NO-GO para producción: falló una de sus cinco puertas preregistradas (tokens de fecha) y recomienda la versión posterior R2 para uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con encoder convolucional (stem de 160 canales, bloques de convolución 1-D depthwise con kernel 5 y feed-forward con compuerta, LayerNorm) y cabeza lineal CTC |
| Parametros totales | 8.926.251 (cabeza 4.574.571 + encoder 4.351.680) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de una línea de imagen, ancho máximo de 2048 px tras redimensionar |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32) |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | safetensors (fp32, solo `state_dict`) |

## Arquitectura y entrenamiento

La red es un reconocedor CTC puramente convolucional. El encoder parte de un stem convolucional de 160 canales con etapas de stride 2, 2 y 2 solo en altura, aplica mean pooling sobre la altura, proyecta a 320 dimensiones y pasa por seis bloques de convolución 1-D depthwise (kernel 5) con feed-forward con compuerta y LayerNorm. La cabeza es una capa lineal densa a 14.251 clases (14.250 caracteres más el blank de CTC), con una clase por carácter (una sílaba Hangul equivale a una clase). El stride de salida es de 4 píxeles de ancho redimensionado por frame CTC, y la decodificación es CTC greedy (argmax, fusión de repeticiones y eliminación de blanks) sin modelo de lenguaje. El campo `heads` de `config.json` no se usa en esta variante de mezcla local.

El entrenamiento se hizo desde cero (inicialización aleatoria, no fine-tune) con AdamW, learning rate 5e-4, 2.000 pasos de warmup y semilla 42. Los datos se mezclaron con ratios fijos durante 40.000 pasos de batch 128 (5,12 M muestras): recortes de líneas renderizados de NVIDIA OCR-Synthetic-Multilingual-v1 (coreano e inglés), recortes de líneas y palabras del split oficial de entrenamiento de AI Hub 71299 y líneas sintéticas de símbolos (signos de moneda, fechas, números circulados, dígitos enmascarados) renderizadas con fuentes SIL OFL 1.1. El vocabulario parte de los 14.152 caracteres de ThakiOCR-KOEN-V1-Dense, más `￦` y `￥`, más 96 caracteres que aparecen al menos tres veces en las etiquetas. La normalización de etiquetas es NFC y espacio duro a espacio; no se aplica NFKC, por lo que `￦` (U+FFE6) y `₩` (U+20A9) se mantienen distintos.

## Capacidades

- Reconocimiento de texto en una sola línea de imagen en coreano e inglés, incluyendo sílabas Hangul completas como una única clase.
- Reconocimiento de tokens críticos: signos de moneda, fechas, números circulados y dígitos enmascarados, gracias al entrenamiento con líneas sintéticas específicas.
- Manejo de símbolos de won (`￦` y `₩`) y yen (`￥`) como caracteres diferenciados.
- Preprocesamiento integrado: transposición EXIF, escala de grises, redimensionado a altura 48 manteniendo proporción y rechazo de líneas de más de 2048 px de ancho.
- Decodificación greedy CTC sin modelo de lenguaje, lo que evita dependencias externas y reduce latencia.
- Inferencia en CPU o GPU mediante un script autocontenido (`inference.py`) que solo requiere torch, numpy, Pillow y safetensors.
- Procesamiento por lotes con relleno a la derecha en blanco hasta múltiplo de 16.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión general ni audio; es exclusivamente un reconocedor de líneas.

## Casos de uso

- Digitalización de documentos públicos coreanos: el modelo reconoce líneas de texto de documentos escaneados con un CER del 0,89% en líneas reales, adecuado para pipelines de extracción de texto tras un detector de líneas.
- Extracción de importes y fechas en facturas o formularios: su entrenamiento específico con líneas de símbolos (94,2% de exactitud estricta en tokens críticos) lo hace útil para validar campos monetarios y fechas, aunque con la cautela de la puerta I4 fallida.
- OCR de líneas en capturas de pantalla o interfaces: al aceptar imágenes de una línea con redimensionado a altura 48, puede integrarse en herramientas de accesibilidad o extracción de texto de UI.
- Preprocesamiento para sistemas de búsqueda documental: reconocer líneas de texto coreano e inglés para indexar contenido de archivos escaneados antes de un motor de búsqueda.
- Análisis de documentos mixtos coreano-inglés: su vocabulario bilingüe permite procesar líneas que mezclan ambos idiomas sin cambiar de modelo.
- Prototipos de investigación en OCR ligero: con 8,93 M de parámetros y 2,22 horas de GPU de entrenamiento, sirve como base reproducible para estudiar reconocedores CTC de bajo coste.
- Validación de pipelines de OCR: al ser un modelo pequeño y autocontenido, se puede usar como referencia rápida en pruebas de integración de detectores de líneas y decodificadores CTC.

## Benchmarks y rendimiento

| Conjunto | Descripción | Métrica | Este modelo | A (2,13 M) | S1 (2,13 M) |
|---|---|---|---|---|---|
| Symbol test | 5.991 líneas sintéticas autogeneradas, sin solapamiento con entrenamiento | exactitud estricta de token crítico | 94,2% | 40,2% | 35,7% |
| Symbol test | mismo conjunto | CER | 0,40% | 10,38% | 12,91% |
| Real holdout, lines | 70 líneas de un volumen reservado de AI Hub 71299 Training | CER | 0,89% | 6,33% | 1,60% |
| Real holdout, all | 526 recortes (456 palabras + 70 líneas) del mismo volumen | CER | 1,11% | 8,48% | 2,50% |
| Real holdout, all | mismo conjunto | filas con dígitos, exactas | 98,7% | 94,6% | 97,3% |
| Real holdout, all | mismo conjunto | tokens de fecha exactos | 3/4 | 4/4 | 4/4 |

Las puertas preregistradas fueron: I1 exactitud de token crítico (superada), I2 familia del signo del won al 99,9% (superada), I3 CER en líneas reales por debajo de S1 (superada), I4 tokens de fecha (fallada, 3/4 frente a 4/4). El autor clasifica el modelo como A1_GEN2_NO_GO y no reclama estado del arte.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 8,93 M de parámetros en fp32 (unos 36 MB de pesos), la inferencia cabe holgadamente en cualquier GPU consumer, incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes, cualquier GPU con al menos 2 GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en todas las GPU modernas e incluso en sistemas integrados.
- Opciones de despliegue: el repositorio incluye `inference.py` autocontenido (torch, numpy, Pillow, safetensors) con CLI y API Python. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento consumió 2,22 horas de GPU en una B200 para 40.000 pasos de batch 128.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiOCR-KOEN-G2M-Preview | 8,93 M | ko, en | línea de imagen, ancho máx. 2048 px | Apache-2.0 | Hugging Face |
| ThakiOCR-KOEN-G2M-R2 | no disponible | ko, en | línea de imagen | no disponible | Hugging Face (versión posterior, 80.000 pasos más) |
| ThakiOCR-KOEN-V1-Dense (A) | 2,13 M | ko, en | línea de imagen | no disponible | Referencia interna del autor |
| S1 (interno) | 2,13 M | ko, en | línea de imagen | no disponible | Referencia interna del autor |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Estado de vista previa de investigación: el autor lo clasifica como NO-GO para producción por fallar la puerta I4 (tokens de fecha, 3/4 frente a 4/4 de los modelos de referencia).
- No localiza texto en una página: requiere un detector de líneas o modelo de layout previo.
- Rechaza líneas de más de 2048 px de ancho tras el redimensionado en lugar de comprimirlas, lo que puede perder contenido en líneas muy largas.
- Decodificación greedy CTC sin modelo de lenguaje: puede producir errores en texto ambiguo o con caracteres poco frecuentes.
- Normalización NFC sin NFKC: `￦` (U+FFE6) y `₩` (U+20A9) se tratan como caracteres distintos, lo que puede generar discrepancias en comparaciones.
- Idiomas limitados a coreano e inglés; no cubre otros alfabetos.
- Riesgo de alucinación en caracteres no vistos durante el entrenamiento, especialmente en dominios alejados de documentos públicos coreanos y líneas sintéticas.
- No se distribuyen datos de entrenamiento: los originales de AI Hub y los recortes derivados permanecen en almacenamiento interno de ThakiCloud.
- Licencia Apache-2.0 para código y pesos, pero el NOTICE atribuye datos CC BY 4.0, fuentes SIL OFL 1.1 y AI Hub; conviene revisar las obligaciones de atribución en uso comercial.
- Existe una versión posterior (R2) con menor CER en los siete conjuntos de desarrollo del autor, por lo que esta versión queda como referencia histórica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/ThakiOCR-KOEN-G2M-Preview
- Versión posterior R2: https://huggingface.co/ThakiCloud/ThakiOCR-KOEN-G2M-R2
- Dataset NVIDIA OCR-Synthetic-Multilingual-v1: https://huggingface.co/datasets/nvidia/OCR-Synthetic-Multilingual-v1
- Model card en coreano: MODEL_CARD.ko.md (incluida en el repositorio del modelo)
