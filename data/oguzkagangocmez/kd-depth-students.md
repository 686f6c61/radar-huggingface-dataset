# oguzkagangocmez/kd-depth-students

## Resumen

kd-depth-students es una colección de seis redes de estimación de profundidad monocular métrica para escenas de interior, desarrolladas por oguzkagangocmez como proyecto de la asignatura CS466 Deep Learning en la Universidad de Özyeğin (otoño de 2026). El objetivo es obtener modelos de profundidad precisos y muy ligeros mediante destilación de conocimiento desde Depth Anything V2 Small (24,8M de parámetros) hacia estudiantes de tipo FastDepth, aprovechando que solo se dispone de un pequeño porcentaje de etiquetas de profundidad reales sobre NYU Depth V2.

La propuesta combina aprendizaje semi-supervisado y destilación: el profesor genera objetivos de profundidad inversa sobre todas las imágenes y los estudiantes se entrenan con pérdidas de escala invariable (SILog) en las imágenes etiquetadas y pérdidas L1 invariantes a escala y desplazamiento frente al profesor en el resto. Los estudiantes pequeños (3,15M de parámetros) alcanzan un AbsRel de 0,151 en test con solo un 25% de etiquetas, mientras que el estudiante EfficientNetV2-S (20,70M) logra 0,142 en validación con un 5% de etiquetas.

El interés práctico reside en el reducido coste computacional: 0,74 GFLOPs y 8,5 ms de latencia para la variante pequeña a 256×192, lo que permite desplegar estimación de profundidad métrica en tiempo real sobre hardware modesto. El repositorio incluye código de carga, pesos en safetensors y métricas de validación por variante, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder estilo FastDepth; encoder ImageNet (MobileNetV3-Large, EfficientNet-B3 o EfficientNetV2-S) y decoder con skips en strides 16, 8, 4 y 2 |
| Parametros totales | 3,15M (`small-*`), 11,28M (`b3-*`), 20,70M (`v2s-*`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada fija 256×192 RGB) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors, con `modeling.py` y `config.json` en el repositorio |

## Arquitectura y entrenamiento

Cada estudiante sigue un esquema encoder-decoder tipo FastDepth. El encoder es un backbone preentrenado en ImageNet: MobileNetV3-Large para las variantes `small-*`, EfficientNet-B3 para `b3-*` y EfficientNetV2-S para `v2s-*`. El decoder, de 32 canales en las variantes pequeñas y 64 en las demás, concatena conexiones residuales en strides 16, 8, 4 y 2, cada una seguida de una convolución depthwise-separable. La salida es una sigmoide escalada al rango 0,001–10 m, lo que produce profundidad métrica directa sin escalado por imagen.

El entrenamiento usa tres pérdidas: SILog sobre las imágenes etiquetadas, L1 invariante a escala y desplazamiento frente a la profundidad inversa del profesor sobre todas las imágenes, y una pérdida de coincidencia de gradientes multi-escala en los bordes. Se emplean 24k pasos con batch 8 y AdamW con schedule one-cycle. En las recetas con etiquetas parciales, el peso del profesor decae a cero durante la segunda mitad del entrenamiento y se desactiva sobre las imágenes etiquetadas. La variante `b3-5pct` añade perturbaciones fuertes (cambios de color y desenfoque) a la entrada del estudiante en las imágenes no etiquetadas, mientras el objetivo del profesor se calcula sobre la imagen limpia. El conjunto de datos es NYU Depth V2: 46.248 imágenes en total, con subconjuntos etiquetados del 1% (462), 5% (2.312) y 25% (11.562).

## Capacidades

- Estimación de profundidad monocular métrica en interiores, con salida en metros (0,001–10 m) a resolución 256×192, reescalable a la resolución original.
- Inferencia ligera: 0,74 GFLOPs y 8,5 ms por imagen en las variantes `small-*`; 2,95 GFLOPs y 16,7 ms en `b3-*`; 6,66 GFLOPs y 20,7 ms en `v2s-*` (Apple M4 Pro, batch 1).
- Interfaz uniforme para las seis variantes mediante `load_student` y `predict`, que acepta una imagen PIL y devuelve un array numpy HxW en metros.
- Aprendizaje semi-supervisado: las variantes con etiquetas parciales mantienen una precisión cercana a la supervisión completa con una fracción mínima de anotaciones.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de regresión densa.

## Casos de uso

- Robótica móvil de interior: la variante `small-5pct` proporciona mapas de profundidad métrica a 8,5 ms por fotograma, suficiente para navegación reactiva y evitación de obstáculos en tiempo real sobre CPU o GPU integrada.
- Realidad aumentada en dispositivos móviles: con 3,15M de parámetros y 0,74 GFLOPs, la variante pequeña puede ejecutarse en el propio teléfono para oclusión y colocación de objetos virtuales en escenas interiores.
- Reconstrucción 3D de interiores: la salida métrica directa (sin escalado por imagen) permite alimentar pipelines de fotogrametría o SLAM denso sin calibración adicional de escala.
- Automatización de inventario y medición: en aplicaciones de reforma o inmobiliarias, el modelo estima distancias reales a paredes y muebles a partir de una sola fotografía, útil para presupuestos preliminares.
- Visión para drones de interior: la variante `v2s-5pct` ofrece la mejor precisión (AbsRel 0,142 en validación) con 20,7 ms de latencia, adecuada para planificación de trayectorias en espacios cerrados.
- Prototipado académico y docencia: el repositorio incluye código, logs y el informe del proyecto, lo que facilita reproducir experimentos de destilación y aprendizaje semi-supervisado con un coste de entrenamiento bajo.
- Preprocesado para segmentación o detección: el mapa de profundidad puede usarse como canal adicional en modelos de segmentación semántica de interiores para mejorar la separación de instancias.

## Benchmarks y rendimiento

Resultados en test (654 imágenes de NYU Depth V2, recorte Eigen, 256×192 reescalado a 640×480, profundidad métrica sin escalado por imagen):

| Variante | Etiquetas reales | AbsRel ↓ | RMSE ↓ | δ1 ↑ | Mismo estudiante sin profesor |
|---|---|---|---|---|---|
| `small-1pct` | 1% (462) | 0,166 | 0,581 | 0,753 | 0,195 |
| `small-5pct` | 5% (2.312) | 0,155 | 0,553 | 0,778 | 0,166 |
| `small-25pct` | 25% (11.562) | 0,151 | 0,542 | 0,788 | 0,154 |

Resultados en validación (1.000 imágenes de 25 habitaciones reservadas, 256×192, sin recorte; conjunto más difícil que test):

| Variante | Estudiante | Etiquetas reales | AbsRel ↓ | RMSE ↓ | δ1 ↑ | Sin profesor |
|---|---|---|---|---|---|---|
| `b3-5pct` | EfficientNet-B3, 11,28M | 5% (2.312) | 0,147 | 0,570 | 0,802 | 0,152 (3 semillas) |
| `v2s-5pct` | EfficientNetV2-S, 20,70M | 5% (2.312) | 0,142 | 0,568 | 0,806 | 0,145 (1 semilla) |
| `v2s-100pct` | EfficientNetV2-S, 20,70M | 100% (46.248) | 0,136 | 0,540 | 0,827 | 0,136 (este modelo) |

Referencias del autor: el mismo estudiante pequeño con todas las etiquetas obtiene 0,150 en test; el profesor Depth Anything V2 Small, tras ajustar escala y desplazamiento por imagen con la profundidad real, alcanza 0,062, cifra que constituye solo una cota superior porque requiere la profundidad real en test.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para cualquiera de las variantes en FP32 (3,15M–20,70M de parámetros); el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el autor reporta latencias medidas en una GPU Apple M4 Pro.
- Cabe en GPU de consumo: sí, en todas las tarjetas modernas (GTX 1050, RTX 3050, RTX 4090) e incluso en CPU para la variante `small-*`.
- Opciones de despliegue: PyTorch nativo con `modeling.py` del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 8,5 ms (`small-*`), 16,7 ms (`b3-*`) y 20,7 ms (`v2s-*`) por imagen a 256×192 y batch 1 en Apple M4 Pro; no se publican cifras de throughput en otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | AbsRel (NYUv2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kd-depth-students `small-25pct` | 3,15M | 256×192 | 0,151 (test) | MIT | Hugging Face |
| kd-depth-students `v2s-5pct` | 20,70M | 256×192 | 0,142 (validación) | MIT | Hugging Face |
| Depth Anything V2 Small (profesor) | 24,8M | resolución propia del modelo | 0,062 (cota superior con ajuste por imagen) | no disponible en la información | no disponible en la información |
| FastDepth (referencia arquitectónica) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada; las cifras del profesor corresponden a una cota superior y no son directamente comparables con las de los estudiantes.

## Limitaciones y advertencias

- Entrenado exclusivamente en NYU Depth V2 (interiores): el rendimiento en escenas exteriores, nocturnas o con iluminación atípica no está evaluado y probablemente degrade.
- Rango de profundidad limitado a 0,001–10 m; objetos o paredes más lejanos quedan saturados en el extremo superior.
- Las variantes `b3-*` y `v2s-*` solo se evaluaron en validación y nunca en test, por lo que sus cifras no son comparables con la tabla de test.
- Las métricas de las variantes con etiquetas parciales usan una única semilla (seed 0) elegida por validación; el autor reporta variabilidad de ±0,002 en AbsRel entre semillas para `b3-5pct`.
- Riesgo de alucinación estructural: al ser un modelo de regresión densa, puede suavizar bordes finos o inventar geometría plausible en regiones ambiguas (superficies reflectantes, cristales, texturas repetitivas).
- No se documentan sesgos demográficos ni geográficos, pero el dataset de interior estadounidense puede infrarepresentar tipologías de vivienda de otras regiones.
- Licencia MIT: permite uso comercial y modificación con atribución; no se especifican restricciones adicionales.
- Para producción conviene validar la calibración métrica en el dominio objetivo, ya que la salida absoluta depende de la distribución de profundidades de NYU Depth V2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oguzkagangocmez/kd-depth-students
- Repositorio del proyecto (código, logs e informe): https://github.com/oguz-kagan-gocmez-edu/knowledge-distillation-depth
- Dataset NYU Depth V2: no disponible enlace directo en la información proporcionada
- Paper de Depth Anything V2 (profesor): no disponible enlace en la información proporcionada
