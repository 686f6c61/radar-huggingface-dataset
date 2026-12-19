# Ruicheng/moge-3-vitg

## Resumen

MoGe-3-ViT-G es un modelo de estimación de profundidad y geometría monocular desarrollado por Microsoft (originalmente publicado bajo la cuenta de Hugging Face de Ruicheng). El repositorio `Ruicheng/moge-3-vitg` ha sido migrado oficialmente a la organización de Microsoft en Hugging Face y los pesos de este repositorio han sido eliminados, por lo que las referencias deben actualizarse a `microsoft/moge-3-vitg`. El modelo resuelve el problema de reconstruir geometría 3D (mapas de profundidad, normales de superficie y máscaras de validez) a partir de una única imagen RGB.

La arquitectura se basa en un backbone de visión ViT-G (Vision Transformer de gran tamaño, presumiblemente DINOv2 ViT-G, dado que el código incluye módulos DINOv2 bajo licencia Apache 2.0) combinado con cabezales de predicción geométrica. El tamaño del repositorio es de 5,0 GB, lo que es consistente con un backbone ViT-G de aproximadamente 1.100 millones de parámetros en precisión de 32 bits. La tarea declarada en el pipeline de Hugging Face es `depth-estimation`.

La relevancia actual del modelo radica en su uso para reconstrucción 3D monocular de alta calidad, aplicable a robótica, realidad aumentada, generación de contenido 3D y percepción visual. La licencia de los pesos es CC BY-NC-SA 4.0 (solo uso no comercial), mientras que el código es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-G) con cabezales de estimación geométrica; módulos DINOv2 |
| Parámetros totales | no disponible (estimado ~1.100 M por el tamaño de 5,0 GB del repositorio) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma) |
| Licencia | CC BY-NC-SA 4.0 (pesos); MIT (código); Apache 2.0 (módulos DINOv2) |
| Formato de pesos | no disponible (repositorio original vaciado; pesos migrados a `microsoft/moge-3-vitg`) |

## Arquitectura y entrenamiento

MoGe-3-ViT-G emplea un backbone de Vision Transformer de escala grande (ViT-G), presumiblemente basado en DINOv2 (el aviso de licencia menciona módulos DINOv2 bajo Apache 2.0), sobre el que se añaden cabezales que predicen mapas de profundidad, normales de superficie y máscaras de validez a partir de una sola imagen. El pipeline declarado en Hugging Face es `depth-estimation`.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, ni sobre el uso de técnicas de ajuste como RLHF o DPO (no aplicables a un modelo de visión). Tampoco se documentan innovaciones técnicas específicas más allá de la combinación backbone-cabezales. Toda esta información debe consultarse en el repositorio oficial de código en GitHub (`microsoft/MoGe`) y en la nueva ubicación del modelo.

## Capacidades

- Estimación de profundidad monocular a partir de una única imagen RGB.
- Predicción de normales de superficie y mapas de validez geométrica (según el pipeline de depth-estimation y la naturaleza del proyecto MoGe).
- Reconstrucción de geometría 3D de escenas a partir de una imagen.
- Procesamiento de imágenes independiente del idioma (modelo de visión).
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código ni matemáticas.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento multi-paso.
- Capacidades multilingües: no aplica (modelo de visión).

## Casos de uso

- Reconstrucción 3D para realidad aumentada: el modelo genera mapas de profundidad y normales a partir de una sola imagen, lo que permite insertar objetos virtuales con oclusión coherente en aplicaciones móviles de AR sin necesidad de hardware de profundidad dedicado.
- Robótica y navegación: un robot equipado con una cámara monocular puede estimar la geometría del entorno en tiempo real para planificación de trayectorias y evitación de obstáculos, reduciendo el coste frente a sensores LiDAR.
- Generación de contenido 3D: pipelines de creación de assets pueden usar los mapas de profundidad y normales como entrada para técnicas de reconstrucción (por ejemplo, texturizado o mallado) a partir de fotografías individuales.
- Digitalización de patrimonio: la reconstrucción monocular permite capturar geometría de objetos o espacios con una sola fotografía, útil cuando no es posible realizar escaneo multi-vista.
- Edición fotográfica y efectos: la profundidad estimada habilita desenfoque de fondo sintético (bokeh), reiluminación y composición de capas en herramientas de edición.
- Percepción en vehículos y drones: estimación de distancia a obstáculos y estructura de la escena con una cámara monocular como complemento a otros sensores.
- Investigación en visión por computador: el modelo sirve como baseline o componente para tareas downstream como segmentación guiada por profundidad o síntesis de vistas noveles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un backbone ViT-G de ~1.100 M de parámetros en FP32 requiere del orden de 4-5 GB solo para pesos, más memoria para activaciones; en FP16/BF16 se reduciría aproximadamente a la mitad.
- GPU recomendadas: no disponible. Por el tamaño del modelo, se esperaría que requiera GPU con al menos 8-16 GB de VRAM (por ejemplo, RTX 3090/4090, A100, H100) para inferencia cómoda, aunque no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada; probablemente viable en GPUs de gama alta con cuantización o precisión reducida, pero no disponible como dato verificado.
- Opciones de despliegue: el código oficial está en `github.com/microsoft/MoGe`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables directamente a un modelo de visión).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, existen otros modelos de estimación de profundidad monocular (como Depth Anything, MiDaS o ZoeDepth), pero no se han proporcionado datos que permitan una comparación rigurosa de parámetros, contexto, rendimiento o licencia.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoGe-3-ViT-G | no disponible (~1.100 M estimado) | no aplica | no disponible | CC BY-NC-SA 4.0 | migrado a `microsoft/moge-3-vitg` |
| Alternativas (Depth Anything, MiDaS, ZoeDepth) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0 en los pesos: prohíbe el uso comercial. Cualquier despliegue en producto o servicio comercial requiere autorización expresa o una licencia alternativa.
- El repositorio original `Ruicheng/moge-3-vitg` ha sido vaciado; los pesos deben descargarse de `microsoft/moge-3-vitg`. Scripts y referencias antiguas fallarán.
- Riesgo de alucinación geométrica: como todo modelo de profundidad monocular, puede producir estimaciones plausibles pero incorrectas en escenas ambiguas, con reflexiones, superficies transparentes o iluminación atípica.
- Sesgos conocidos: no documentados en la información disponible; los modelos de visión heredan sesgos de sus datasets de entrenamiento (no especificados).
- Limitaciones de contexto o idioma: no aplica como modelo de texto; las limitaciones son de resolución de imagen y dominio visual, no documentadas.
- Caveat para producción: la licencia no comercial y la falta de benchmarks publicados en esta ficha hacen recomendable validar el rendimiento en el dominio concreto antes de integrarlo.
- El tamaño de 5,0 GB del repositorio original sugiere pesos en precisión alta; verificar formatos y requisitos de memoria en el repositorio migrado.

## Enlaces

- Repositorio original (migrado): https://huggingface.co/Ruicheng/moge-3-vitg
- Nueva ubicación oficial: https://huggingface.co/microsoft/moge-3-vitg
- Código oficial: https://github.com/microsoft/MoGe
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
