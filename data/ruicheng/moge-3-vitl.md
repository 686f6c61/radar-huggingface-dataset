# Ruicheng/moge-3-vitl

## Resumen

MoGe-3-vitl es un modelo de estimación de profundidad y geometría monocular desarrollado originalmente por Ruicheng y migrado oficialmente a la organización de Microsoft en Hugging Face. El repositorio original `Ruicheng/moge-3-vitl` ha sido vaciado de pesos y redirige a `microsoft/moge-3-vitl`, donde se alojan los ficheros actuales. El pipeline declarado en Hugging Face es `depth-estimation`, lo que lo sitúa en la categoría de modelos de visión por computador para reconstrucción 3D a partir de una sola imagen.

La variante `vitl` corresponde al tamaño "large" de la familia MoGe (Monocular Geometry), construida sobre un backbone ViT (Vision Transformer) de tipo DINOv2, según se desprende de las notas de licencia de la model card, que mencionan módulos DINOv2 bajo Apache 2.0. El modelo genera mapas de profundidad, normales de superficie y campos de puntos 3D métricos a partir de una imagen RGB, una tarea relevante para robótica, realidad aumentada, generación 3D y pipelines de visión en producción.

La relevancia actual radica en que la familia MoGe se ha consolidado como referencia open source para geometría monocular con predicción métrica de escala, y su migración a Microsoft garantiza mantenimiento institucional. Sin embargo, la licencia de los pesos es CC BY-NC-SA 4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) tipo DINOv2 con cabecera de geometría monocular |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | CC BY-NC-SA 4.0 (pesos); código MIT, módulos DINOv2 Apache 2.0 |
| Formato de pesos | no disponible (tamaño del repo original: 1,5 GB) |

## Arquitectura y entrenamiento

MoGe-3-vitl emplea un backbone ViT de tipo DINOv2 (variante "large" según el sufijo `vitl`) sobre el que se añade una cabecera de predicción de geometría monocular. El modelo predice, a partir de una única imagen RGB, un mapa de profundidad métrica, normales de superficie y una nube de puntos 3D en el espacio de cámara. La model card disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables en un modelo de visión).

La innovación destacable de la familia MoGe es la predicción de geometría monocular con escala métrica y manejo de campos de puntos no restringidos, lo que permite reconstrucciones 3D coherentes sin necesidad de calibración de cámara. No se dispone de información detallada sobre la función de pérdida, el esquema de aumento de datos ni la estrategia de entrenamiento en la información proporcionada.

## Capacidades

- Estimación de profundidad monocular a partir de una imagen RGB.
- Predicción de normales de superficie.
- Reconstrucción de nube de puntos 3D en espacio de cámara con escala métrica.
- Generación de mapas de geometría coherentes para escenas individuales.
- Integración como pipeline `depth-estimation` en Hugging Face.
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo, al ser un modelo exclusivamente visual.
- No se documentan modos especiales como thinking mode, visión multi-imagen o audio.

## Casos de uso

- Reconstrucción 3D para realidad aumentada: el modelo genera nubes de puntos métricas a partir de una sola foto, lo que permite anclar objetos virtuales en escenas reales sin sensores de profundidad dedicados.
- Robótica móvil y navegación: estimación de profundidad por fotograma para planificación de trayectorias y evitación de obstáculos en robots con una única cámara monocular.
- Pipelines de generación 3D: extracción de geometría inicial (profundidad y normales) que alimenta modelos de reconstrucción de malla o de generación de activos 3D.
- Escaneo de interiores y documentación arquitectónica: generación de mapas de profundidad y nubes de puntos para inventario de espacios a partir de fotografías.
- Efectos visuales y postproducción: generación de mapas de profundidad para desenfoque de fondo, relighting o composición de capas en vídeo y cine.
- Automoción y conducción asistida: estimación de distancia a obstáculos mediante cámara monocular como complemento a sensores LiDAR en vehículos.
- E-commerce y prueba virtual: reconstrucción de geometría de productos y escenas para probadores virtuales y visualización interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio original es de 1,5 GB, lo que sugiere que los pesos en precisión de 16 bits rondan ese orden y caben en GPUs consumer de gama media-alta.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del backbone ViT-L, se espera que funcione en RTX 3090, RTX 4090, A100 y H100, aunque no hay confirmación oficial en la model card.
- Compatibilidad con GPU consumer: probable en tarjetas con al menos 8-12 GB de VRAM, no confirmado oficialmente.
- Opciones de despliegue: el código oficial está en `github.com/microsoft/MoGe` y se carga mediante `MoGeModel.from_pretrained("microsoft/moge-3-vitl")`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoGe-3-vitl | ViT + cabecera de geometría monocular | no disponible | no aplica | CC BY-NC-SA 4.0 (pesos) | Hugging Face (org. Microsoft) |
| Depth Anything V2 | ViT de profundidad monocular | no disponible | no aplica | según variante (algunas Apache 2.0, otras no comercial) | Hugging Face |
| ZoeDepth | MiDaS + ZoeDepth | no disponible | no aplica | MIT (código) / según pesos | GitHub / Hugging Face |
| Metric3D v2 | ViT de profundidad métrica | no disponible | no aplica | según variante | GitHub / Hugging Face |

La información proporcionada no incluye datos de rendimiento comparativo entre estos modelos; la comparativa se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0 en los pesos: prohibido el uso comercial sin licencia adicional de Microsoft.
- El repositorio original `Ruicheng/moge-3-vitl` ha sido vaciado de pesos; cualquier script que apunte a ese ID fallará y debe migrarse a `microsoft/moge-3-vitl`.
- El código base es MIT, pero los módulos DINOv2 están bajo Apache 2.0, lo que introduce obligaciones de atribución adicionales.
- Al ser un modelo de visión monocular, la precisión de la profundidad métrica depende de la escena y puede degradarse en superficies reflectantes, transparentes, texturas repetitivas o iluminación extrema.
- No se documentan sesgos específicos ni evaluación de robustez en dominios fuera de distribución.
- No apto para tareas de texto, razonamiento lingüístico ni agentes; su uso está restringido a visión por computador.
- Riesgo de alucinación geométrica: en oclusiones y regiones ambiguas el modelo puede predecir profundidades plausibles pero incorrectas.
- No se dispone de información sobre cuantizaciones oficiales ni sobre latencia en producción.

## Enlaces

- Hugging Face (repositorio original, redirigido): https://huggingface.co/Ruicheng/moge-3-vitl
- Hugging Face (ubicación oficial actual): https://huggingface.co/microsoft/moge-3-vitl
- Repositorio de código oficial: https://github.com/microsoft/MoGe
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
