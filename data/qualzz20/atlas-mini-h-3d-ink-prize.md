# Qualzz20/atlas-mini-h-3d-ink-prize

## Resumen

Atlas Mini H 3D Ink Prize es un modelo de segmentación 3D especializado en la detección de la superficie recto (la cara escrita) en escaneos CT de papiros de Herculano, en el marco del Vesuvius Challenge. Lo desarrolla Qualzz20 como un fine-tuning del modelo base scrollprize/g256_compassrope_qknorm_step_781000, reutilizando la arquitectura Atlas Mini H y el backbone oficial DINOvol. El modelo predice, para cada vóxel de un cubo CT de 128³, una banda de superficie recto y la normal de superficie asociada.

El modelo resuelve un problema muy concreto dentro del pipeline de lectura virtual de papiros carbonizados: identificar dónde está la superficie escribible antes de aplicar los modelos de detección de tinta. Su relevancia radica en que proporciona una predicción intermedia que alimenta la fase de 3D ink detection del Vesuvius Challenge, y en que libera los pesos entrenados junto con la receta exacta de entrenamiento y los manifiestos de ventanas, lo que permite reproducibilidad completa.

Se trata de un modelo de visión 3D (no un modelo de lenguaje): recibe un volumen CT uint8 de forma (128, 128, 128) ordenado z, y, x y devuelve band y normal por vóxel. El repositorio pesa 0,1 GB y contiene únicamente el decodificador entrenado, los últimos cuatro bloques del backbone y los parámetros de normalización final; el resto del backbone se carga desde su repositorio oficial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Atlas Mini H con backbone DINOvol (segmentación 3D densa) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de cubo CT 128×128×128 vóxeles) |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (modelo de visión 3D, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (atlas-mini-h-3DINKOK.safetensors) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Atlas Mini H, un segmentador 3D denso construido sobre el backbone DINOvol del proyecto ScrollPrize. La entrada es un cubo CT de 128³ vóxeles en formato uint8 ordenado z, y, x; la salida es una banda de superficie recto y una normal de superficie por vóxel. El checkpoint liberado contiene el decodificador entrenado, los últimos cuatro bloques del backbone y la normalización final; el resto del backbone se carga desde el repositorio oficial de DINOvol.

El entrenamiento se realizó con PyTorch 2.11.0 y CUDA 12.8 sobre una única RTX 5090, en dos fases: 12.000 pasos con el backbone congelado y 8.000 pasos adicionales con los últimos cuatro bloques y la normalización final entrenables, hasta un total de 20.000 pasos. Se usó el dataset ATLAS-15k (fijado en el commit fabd0c5) filtrando únicamente superficies con 3DINK_PRIZE_ALLOWED=true, que se emplean tanto para seleccionar cubos como para generar las etiquetas. El conjunto comprende 16.498 cubos de entrenamiento y 600 de validación; para la selección de checkpoint se usaron los primeros 300 cubos de validación en orden de nombre de fichero. La receta verifica que el cubo completo y su margen de etiqueta de 8 vóxeles queden por debajo de la región Z reservada en cada uno de los 13 volúmenes de referencia, y lee el CT original sin comprimir directamente desde S3.

## Capacidades

- Segmentación 3D de la superficie recto en escaneos CT de papiros de Herculano.
- Predicción de la normal de superficie por vóxel, útil para el trazado y el desenrollado de la superficie.
- Procesamiento de cubos CT de 128³ vóxeles en formato uint8 ordenado z, y, x.
- Integración en el pipeline de 3D ink detection del Vesuvius Challenge como predicción intermedia.
- Reproducibilidad completa: se publican la receta de entrenamiento, el manifiesto de entradas y el manifiesto de ventanas.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües; es un modelo puramente de visión 3D.

## Casos de uso

- Detección de superficie recto en papiros de Herculano: el modelo identifica la banda escribible en cada cubo CT de 128³, paso previo imprescindible para aplicar los modelos de detección de tinta sobre la superficie correcta.
- Alimentación del pipeline de 3D ink detection del Vesuvius Challenge: la predicción de banda y normal sirve como entrada intermedia para los modelos que reconstruyen la tinta, tal y como contemplan las reglas del premio.
- Trazado y desenrollado de la superficie: las normales por vóxel permiten construir mallas de superficie y guiar el desenrollado virtual del papiro.
- Reproducción y verificación de resultados: al liberarse la receta exacta, los manifiestos y el checkpoint, un investigador puede reentrenar y comparar métricas sobre los mismos 300 cubos de validación.
- Fine-tuning sobre nuevos volúmenes: el checkpoint sirve como punto de partida para adaptar el modelo a otros escaneos CT con características distintas, reutilizando el backbone DINOvol.
- Investigación en segmentación 3D médica o patrimonial: la combinación Atlas Mini H + DINOvol puede transferirse a otros problemas de segmentación de superficies en volúmenes CT.
- Evaluación comparativa de checkpoints: el modelo permite comparar variantes de Atlas Mini H sobre el mismo conjunto de validación con la métrica Dice de recto.

## Benchmarks y rendimiento

| Modelo | Métrica | Valor |
|---|---|---|
| Atlas Mini H 3D Ink Prize (paso 20.000, checkpoint EMA) | Recto Dice (300 cubos) | 0,87299 |
| Atlas Mini H original | Recto Dice (300 cubos) | 0,87315 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento se realizó en una RTX 5090, lo que sugiere que la inferencia cabe holgadamente en GPUs de consumo con suficiente memoria.
- GPU recomendadas: RTX 5090 (usada en el entrenamiento); cualquier GPU NVIDIA con CUDA 12.8 y memoria suficiente para cargar el backbone DINOvol y el decodificador.
- Cabe en GPU de consumo: sí, el entrenamiento completo se ejecutó en una única RTX 5090.
- Opciones de despliegue: inferencia directa con PyTorch mediante la función predict del paquete del repositorio; requiere clonar el repositorio de villa (dinovol) y configurar PYTHONPATH.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Recto Dice (300 cubos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas Mini H 3D Ink Prize | Segmentación 3D recto | Cubo CT 128³ | 0,87299 | MIT | Hugging Face |
| Atlas Mini H original | Segmentación 3D recto | Cubo CT 128³ | 0,87315 | no disponible en la información | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento es prácticamente idéntico al del Atlas Mini H original (0,87299 frente a 0,87315 de Dice), por lo que no supone una mejora medible en la métrica principal.
- El modelo solo predice la superficie recto y su normal; no detecta tinta por sí mismo, sino que actúa como paso intermedio del pipeline de 3D ink detection.
- Está entrenado exclusivamente sobre superficies filtradas por 3DINK_PRIZE_ALLOWED del dataset ATLAS-15k, lo que puede limitar su generalización a otros volúmenes o condiciones de escaneo no representadas.
- La validación se realizó sobre 300 cubos de un total de 600 de validación, seleccionados por orden de nombre de fichero, lo que puede introducir sesgo en la estimación.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- Licencia MIT, que permite uso comercial y modificación, pero el backbone DINOvol se carga desde su repositorio oficial y queda sujeto a su propia licencia.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de predicciones de superficie erróneas en regiones con poco contraste o artefactos de CT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qualzz20/atlas-mini-h-3d-ink-prize
- Modelo base: https://huggingface.co/scrollprize/g256_compassrope_qknorm_step_781000
- Atlas Mini H original: https://huggingface.co/Qualzz20/atlas-mini-h/tree/1a240d78b750c8adf9bb8129d4b42b2008f1ea8c
- Dataset ATLAS-15k: https://huggingface.co/datasets/Qualzz20/ATLAS-15k/tree/fabd0c5496d5584a5f4c5783ee60d471198e182f
- Receta publicada de Atlas Mini H: https://github.com/Qualzz/atlas-mini-h
- Repositorio ScrollPrize villa (dinovol): https://github.com/ScrollPrize/villa
- Reglas del Vesuvius Challenge (3D ink detection prize): https://scrollprize.org/prizes#3d-ink-detection-prize
