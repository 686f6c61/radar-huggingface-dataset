# oguzkagangocmez/kd-depth-students

## Resumen

`kd-depth-students` es una colección de seis redes compactas para estimación de profundidad monocular métrica en interiores, desarrolladas por Oguz Kagan Gocmez en el marco de un proyecto de la asignatura CS466 Deep Learning de la Universidad Özyeğin (otoño de 2026). El modelo resuelve un problema práctico: obtener profundidad métrica (en metros, rango 0,001–10 m) con muy pocas etiquetas reales de profundidad, aprovechando destilación de conocimiento desde Depth Anything V2 Small (24,8M parámetros) sobre imágenes sin etiquetar del dataset NYU Depth V2.

La arquitectura es un encoder–decoder de estilo FastDepth: el encoder es un backbone preentrenado en ImageNet (MobileNetV3-Large para los estudiantes pequeños, EfficientNet-B3 y EfficientNetV2-S para los mayores) y el decoder concatena conexiones skip en los strides 16, 8, 4 y 2 con convoluciones depthwise-separable. El estudiante más pequeño tiene solo 3,15M parámetros y 0,74 GFLOPs a 256×192, con una latencia de 8,5 ms en una GPU Apple M4 Pro.

La relevancia actual reside en demostrar que la destilación semi-supervisada permite a redes de 3M de parámetros acercarse a un estudiante entrenado con todas las etiquetas (AbsRel 0,155 frente a 0,150 en test con solo el 5% de etiquetas reales), lo que abarata enormemente el despliegue de estimación de profundidad en dispositivos con recursos limitados. El repositorio ocupa 0,3 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder–decoder estilo FastDepth (backbone ImageNet + decoder con skips) |
| Parametros totales | 3,15M (`small-*`), 11,28M (`b3-*`), 20,70M (`v2s-*`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada 256×192) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (carga vía `modeling.py` con `safetensors` y `huggingface_hub`) |

## Arquitectura y entrenamiento

El estudiante es una red encoder–decoder. El encoder es un backbone preentrenado en ImageNet: MobileNetV3-Large para las variantes `small-*`, EfficientNet-B3 para `b3-*` y EfficientNetV2-S para `v2s-*`. El decoder tiene 32 canales en las variantes pequeñas y 64 en las mayores, concatena conexiones skip en los strides 16, 8, 4 y 2, cada una seguida de una convolución depthwise-separable, y la salida es una sigmoide escalada al rango 0,001–10 m. La entrada es un tensor RGB de forma (B, 3, 192, 256) en [0, 1] y la salida es profundidad en metros con forma (B, 192, 256).

El entrenamiento combina tres pérdidas: SILog de Eigen et al. (2014) sobre las imágenes etiquetadas; L1 invariante a escala y desplazamiento frente a la profundidad inversa del profesor, y una pérdida de coincidencia de gradientes multi-escala (edge loss), ambas tomadas de MiDaS (Ranftl et al., 2022). El schedule es de 24.000 pasos, batch 8 y AdamW con one-cycle. Las variantes `small-5pct`, `small-25pct`, `b3-5pct` y `v2s-5pct` aplican un desvanecimiento del profesor y lo mantienen fuera de las imágenes etiquetadas; las variantes `b3-5pct` y `v2s-5pct` añaden además perturbación fuerte (cambios de color y desenfoque) en la entrada del estudiante para las imágenes sin etiquetar, mientras el objetivo del profesor proviene de la imagen limpia, como en Depth Anything (Yang et al., CVPR 2024). El profesor es Depth Anything V2 Small, con 24,8M parámetros y 45 ms de latencia a su tamaño de entrada nativo.

## Capacidades

- Estimación de profundidad monocular métrica en interiores, con salida en metros (rango 0,001–10 m).
- Predicción densa por píxel a resolución de trabajo 256×192, reescalable a 640×480 mediante `predict`.
- Aprendizaje con pocas etiquetas: las variantes `*-5pct` y `*-1pct` funcionan con el 1% o el 5% de las etiquetas reales de NYU Depth V2.
- Seis variantes intercambiables con la misma interfaz (`load_student`), lo que permite elegir entre latencia y precisión.
- Inferencia en CPU/GPU consumer gracias al reducido número de parámetros (desde 3,15M).
- No soporta tool calling, agentes, texto ni multilingüismo: es exclusivamente un modelo de visión.

## Casos de uso

- Robótica móvil de interior: el estudiante `small-*` a 8,5 ms por frame permite estimación de profundidad en tiempo real (>100 FPS) en un robot con GPU integrada, suficiente para evitación de obstáculos en pasillos y habitaciones.
- Realidad aumentada en móvil: `b3-5pct` (11,28M parámetros, 2,95 GFLOPs) ofrece un equilibrio entre precisión y coste para colocar objetos virtuales sobre superficies con profundidad métrica en interiores.
- Reconstrucción 3D de escenas domésticas: `v2s-5pct` o `v2s-100pct` proporcionan mapas de profundidad métricos que, combinados con la intrinsics de la cámara, permiten generar nubes de puntos de habitaciones para inventario o modelado.
- Automatización de interiores y domótica: un modelo de 3M de parámetros puede ejecutarse en un dispositivo embebido para detectar obstáculos y distancias en un hogar sin depender de la nube.
- Generación de datos sintéticos y aumento de dataset: usar las predicciones del estudiante como pseudoetiquetas de profundidad para preentrenar otros modelos o aumentar datasets de visión con anotaciones densas baratas.
- Investigación en destilación semi-supervisada: el repositorio incluye código, logs y el informe, lo que lo convierte en una base reproducible para experimentar con recetas de destilación y pocas etiquetas en tareas de regresión densa.
- Control de calidad en captura de imágenes: estimar la profundidad de una escena para validar que una foto cumple requisitos de encuadre o distancia en aplicaciones de documentación.

## Benchmarks y rendimiento

Resultados en test (654 imágenes de NYU Depth V2, recorte Eigen, 0,001–10 m, profundidad métrica sin escalado por imagen; predicción a 256×192 reescalada a 640×480):

| Variante | Etiquetas reales | Receta | Test AbsRel ↓ | Test RMSE ↓ | Test δ1 ↑ | Mismo estudiante, solo etiquetas |
|---|---|---|---|---|---|---|
| `small-1pct` | 1% (462) | profesor en todas + edge loss (E4) | 0,166 | 0,581 | 0,753 | 0,195 |
| `small-5pct` | 5% (2.312) | E4, profesor se desvanece | 0,155 | 0,553 | 0,778 | 0,166 |
| `small-25pct` | 25% (11.562) | igual que `small-5pct` | 0,151 | 0,542 | 0,788 | 0,154 |

Resultados en validación (1.000 imágenes de 25 habitaciones reservadas, 256×192, sin recorte; no comparables con la tabla de test):

| Variante | Estudiante | Etiquetas reales | Val AbsRel ↓ | Val RMSE ↓ | Val δ1 ↑ | Solo etiquetas |
|---|---|---|---|---|---|---|
| `b3-5pct` | EfficientNet-B3, 11,28M | 5% (2.312) | 0,147 | 0,570 | 0,802 | 0,152 (3 semillas) |
| `v2s-5pct` | EfficientNetV2-S, 20,70M | 5% (2.312) | 0,142 | 0,568 | 0,806 | 0,145 (1 semilla) |
| `v2s-100pct` | EfficientNetV2-S, 20,70M | 100% (46.248) | 0,136 | 0,540 | 0,827 | 0,136 |

Referencias del autor: el mismo estudiante con todas las etiquetas obtiene 0,150 en test; el profesor, tras ajustar escala y desplazamiento a la profundidad real de cada imagen de test, obtiene 0,062 (cota superior, requiere profundidad real en test). En validación, el estudiante pequeño obtiene 0,159 con 5% de etiquetas y 0,153 con todas, de modo que `v2s-5pct` supera al estudiante pequeño entrenado con todas las etiquetas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 3,15M–20,70M de parámetros, los pesos en fp32 ocupan aproximadamente 13 MB–83 MB, y en fp16 la mitad. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: Apple M4 Pro (mediciones del autor: 8,5 ms, 16,7 ms y 20,7 ms para `small-*`, `b3-*` y `v2s-*` respectivamente, batch 1 a 256×192); cualquier GPU NVIDIA consumer (RTX 3060, RTX 4090) o incluso CPU moderna es suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales; también en dispositivos embebidos con aceleración.
- Opciones de despliegue: el repositorio proporciona `modeling.py` con `load_student` y `predict`, que requiere `torch`, `torchvision`, `safetensors` y `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de visión).
- Latencia y throughput: 8,5 ms (`small-*`, 0,74 GFLOPs), 16,7 ms (`b3-*`, 2,95 GFLOPs) y 20,7 ms (`v2s-*`, 6,66 GFLOPs) a 256×192, batch 1, en Apple M4 Pro. El profesor tarda 45 ms a su tamaño de entrada nativo.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | AbsRel (NYU test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kd-depth-students` `small-5pct` | 3,15M | 256×192 | 0,155 | MIT | Hugging Face |
| `kd-depth-students` `v2s-5pct` | 20,70M | 256×192 | 0,142 (validación) | MIT | Hugging Face |
| Depth Anything V2 Small (profesor) | 24,8M | tamaño nativo | 0,062 (tras ajuste de escala/desplazamiento) | No disponible en la información | No disponible en la información |
| FastDepth (referencia arquitectónica) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros en la información proporcionada para establecer una comparación cuantitativa homogénea con otros modelos de profundidad monocular.

## Limitaciones y advertencias

- Entrenado exclusivamente en interiores (NYU Depth V2): el rendimiento en escenas exteriores no está validado y probablemente degrade.
- Rango métrico fijado a 0,001–10 m; objetos más lejanos quedan saturados.
- Resolución de trabajo baja (256×192) con reescalado a 640×480: los bordes finos pueden perder definición.
- Las variantes `b3-*` y `v2s-*` solo se evaluaron en validación, nunca en test; sus números no son directamente comparables con los de las variantes `small-*`.
- El profesor Depth Anything V2 Small se usa en la destilación; conviene revisar los términos de la licencia del profesor si se redistribuyen derivados, aunque la licencia declarada del repositorio es MIT.
- Riesgo de alucinación estructural: en superficies sin textura o reflectantes la profundidad puede ser inconsistente.
- No hay información sobre sesgos demográficos o de escena; al ser un modelo de visión, los sesgos provienen del dataset de entrenamiento (habitaciones de NYU).
- No se documentan métodos de cuantización ni formatos alternativos a safetensors, lo que limita el despliegue en runtimes que no sean PyTorch.
- El proyecto es académico (CS466, otoño de 2026) y no se indica soporte de mantenimiento a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/oguzkagangocmez/kd-depth-students
- Repositorio del proyecto (código, logs e informe): https://github.com/oguz-kagan-gocmez-edu/knowledge-distillation-depth
- Depth Anything V2 (Yang et al., CVPR 2024), referencia del profesor: arXiv:2406.09414
- Depth Anything (Yang et al., 2024): arXiv:2401.10891
- MiDaS (Ranftl et al., 2022), pérdidas de destilación: arXiv:1907.01341
- SILog (Eigen et al., 2014): arXiv:1406.2283
- NYU Depth V2 (Silberman et al.): arXiv:1406.2283 (referencia del dataset en la model card)
- FastDepth (referencia arquitectónica): arXiv:1903.03273
- MobileNetV3 (backbone `small-*`): arXiv:1905.02244
- EfficientNet (backbone `b3-*`): arXiv:1905.11946
- EfficientNetV2 (backbone `v2s-*`): arXiv:2104.00298
