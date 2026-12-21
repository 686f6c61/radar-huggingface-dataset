# wwangyyff/depth-anything-v2-small-lowbit

## Resumen

`wwangyyff/depth-anything-v2-small-lowbit` es un conjunto de cuantizaciones de terceros del modelo Depth Anything V2 Small, orientado a estimación de profundidad monocular relativa. Lo publica el usuario `wwangyyff` dentro del proyecto Extreme Quantize Anything y deriva del checkpoint oficial `depth-anything/Depth-Anything-V2-Small` (ViT-Small con cabecera DPT), bajo licencia Apache-2.0.

El problema que resuelve es la reducción drástica del coste de almacenamiento y despliegue de un modelo de profundidad: los pesos cuantizados ocupan entre 12,78 y 14,02 MB frente a los 99,22 MB del original, con una pérdida de precisión controlada en la variante INT3 G32 (94,29 % frente al 95,16 % del modelo de referencia en DA-2K). Es relevante porque permite ejecutar estimación de profundidad densa en dispositivos con memoria muy limitada, como móviles, drones o sistemas embebidos, sin necesidad de un teacher en tiempo de inferencia.

La información disponible no detalla el número de parámetros del modelo base ni la longitud de contexto (en un modelo de visión, el equivalente sería la resolución de entrada, que no se especifica).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Small) con cabecera DPT, según el modelo base Depth Anything V2 Small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada no especificada) |
| Tipos de cuantizacion | INT3 con grupos de 32 (G32), INT2 con grupos de 32, ternaria con grupos de 32 (objetivo cuadrático y variante GeoD); empaquetado adicional INT8 para tensores grandes en la variante INT3 |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache-2.0 para los pesos modificados; MIT para el loader incluido |
| Formato de pesos | NPZ personalizado (no compatible con `from_pretrained` de Transformers) |

## Arquitectura y entrenamiento

El modelo base es Depth Anything V2 Small, un Vision Transformer de tamaño small con cabecera de predicción densa tipo DPT que produce mapas de profundidad relativa (profundidad inversa: valores mayores indican puntos más cercanos). Esta versión no reentrena el modelo desde cero: aplica cuantización post-entrenamiento (PTQ) sobre 48 matrices de atención y MLP, usando grupos de 32 pesos de entrada por fila.

El proceso de calibración emplea 256 imágenes sin etiquetar de COCO val2017 con corrección de residuos. Cuatro proyecciones de entrada de la cabecera DPT se reajustan (refitting) con características del estudiante. La variante INT3 empaqueta además tensores grandes seleccionados en INT8 y usa escalas de grupo comprimidas, lo que explica que su archivo (12,837 MB) sea más pequeño que el INT2 (14,023 MB). Las dos variantes ternarias usan un objetivo cuadrático o GeoD, un optimizador ternario desarrollado por los autores. No se menciona RLHF, DPO ni datos de entrenamiento adicionales.

## Capacidades

- Estimación de profundidad monocular relativa a partir de una imagen RGB.
- Salida de profundidad inversa densa (mapa por píxel), con valores mayores para puntos más cercanos.
- No mide distancia en metros: la salida es relativa y requiere calibración posterior si se necesita escala métrica.
- No dispone de generación de texto, tool calling, capacidades de agente ni multilingües.
- No incluye modo de razonamiento ni etiquetas think.
- Compatible con CPU y GPU mediante el loader incluido (`depth_load.py`), que expande los pesos a FP32 en memoria.

## Casos de uso

- Visión en dispositivos móviles: la variante INT3 G32 ocupa 12,84 MB en disco, lo que permite integrarla en aplicaciones Android o iOS con presupuesto de memoria muy ajustado para efectos de desenfoque de fondo o realidad aumentada.
- Drones y robótica embebida: la estimación relativa de profundidad a baja resolución es suficiente para evitación de obstáculos cercanos y navegación reactiva, donde no se requiere escala métrica exacta.
- Segmentación asistida por profundidad: usar el mapa de profundidad como entrada auxiliar para separar primer plano y fondo en pipelines de edición de imagen o vídeo.
- Control de calidad en cámaras de bajo coste: verificar coherencia de escenas o detectar oclusiones en sistemas de vigilancia con hardware limitado.
- Prototipado e investigación en cuantización extrema: el repositorio sirve como referencia reproducible para estudiar el compromiso entre bits por peso y precisión en tareas densas de visión.
- Aplicaciones de realidad aumentada en gafas o visores: la variante ternaria (12,78 MB) reduce el coste de memoria a cambio de una precisión menor (82,79 % en DA-2K), aceptable en superposición de objetos sin interacción física.

## Benchmarks y rendimiento

Evaluación sobre DA-2K (1.033 imágenes, 2.068 comparaciones de pares de puntos; los empates cuentan como error):

| Modelo | Tamano (MB) | Pares correctos / 2.068 | Precisión DA-2K (%) |
|---|---:|---:|---:|
| Original (referencia) | 99,218 | 1.968 | 95,16 |
| INT3 G32 | 12,837 | 1.950 | 94,29 |
| INT2 G32 | 14,023 | 1.831 | 88,54 |
| Ternaria G32 | 12,780 | 1.712 | 82,79 |
| Ternaria GeoD G32 | 12,780 | 1.675 | 81,00 |

Los propios autores advierten que DA-2K se consultó durante el desarrollo, por lo que estos resultados deben interpretarse como exploratorios. No se han publicado otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el loader expande los pesos a FP32, por lo que el consumo en memoria se aproxima al del modelo original (del orden de cientos de MB, sin cifra confirmada).
- GPU recomendadas: no disponibles. El modelo es lo bastante pequeño para ejecutarse en CPU, según el ejemplo de inferencia con `--device cpu`.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM, aunque no se aportan medidas.
- Opciones de despliegue: el loader propio `depth_load.py` con Python 3.12 y la arquitectura upstream de Depth-Anything-V2. No es compatible con `from_pretrained` de Transformers, ni se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Precisión DA-2K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth Anything V2 Small (original) | no disponible | no disponible | 95,16 % | Apache-2.0 | Hugging Face |
| Este modelo (INT3 G32) | no disponible | no disponible | 94,29 % | Apache-2.0 | Hugging Face |
| Este modelo (ternaria G32) | no disponible | no disponible | 82,79 % | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos de profundidad comparables (por ejemplo, variantes Base o Large de Depth Anything V2) en la información proporcionada.

## Limitaciones y advertencias

- La salida es profundidad relativa inversa; no debe interpretarse como distancia en metros sin calibración adicional.
- La evaluación en DA-2K se realizó con conocimiento del benchmark durante el desarrollo, por lo que los números son exploratorios y pueden estar sesgados.
- El formato NPZ es personalizado: no funciona con `from_pretrained` de Transformers y requiere el loader incluido y la arquitectura upstream.
- El loader expande los pesos a FP32, de modo que el ahorro de memoria es de almacenamiento, no necesariamente de memoria en tiempo de ejecución.
- La variante ternaria pierde más de 12 puntos porcentuales de precisión frente al original; solo es recomendable cuando el presupuesto de memoria es extremo.
- No hay información sobre sesgos, robustez ante dominios distintos de COCO o comportamiento con imágenes de resolución inusual.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria aparente.
- Licencia Apache-2.0 para los pesos y MIT para el código del loader; deben respetarse ambas notas y los términos upstream de Depth Anything V2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wwangyyff/depth-anything-v2-small-lowbit
- Modelo base: https://huggingface.co/depth-anything/Depth-Anything-V2-Small
- Repositorio upstream Depth-Anything-V2: https://github.com/DepthAnything/Depth-Anything-V2
- Paper Depth Anything V2: https://arxiv.org/abs/2406.09414
- Paper Qronos: https://arxiv.org/abs/2505.11695
- Dataset DA-2K: https://huggingface.co/datasets/depth-anything/DA-2K
- Dataset COCO: https://cocodataset.org/#download
