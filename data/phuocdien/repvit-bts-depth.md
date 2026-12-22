# PhuocDien/repvit-bts-depth

## Resumen

RepViT-BTS es un modelo de estimación de profundidad monocular (depth estimation) que predice mapas de profundidad métricos a partir de una única imagen RGB. Lo desarrolla el autor PhuocDien y combina un codificador RepViT-M1.5 (una arquitectura CNN/transformer híbrida orientada a eficiencia móvil) con un decodificador BTS (Depth from a Single Image) al que se le ha añadido un bloque de denominador en la capa LPG. El modelo está entrenado en dos fases: preentrenamiento con etiquetas pseudo-generadas por Depth Anything V2-L sobre 158.908 imágenes y ajuste fino posterior sobre NYU Depth V2 (20.411 imágenes) con aumento CutDepth y drop path.

El resultado es un checkpoint ligero (repo de 1,8 GB, con pesos PyTorch y exportaciones ONNX) que supera al clásico BTS con DenseNet-161 en el conjunto de test de NYU Depth V2: δ1 de 0,9252 frente a 0,8855, AbsRel de 0,0936 frente a 0,1095 y RMSE de 0,3366 m frente a 0,3918 m. Se publica bajo licencia MIT con pesos en PyTorch y ONNX, lo que facilita su despliegue en entornos de producción sin GPU de gran tamaño.

Es relevante ahora porque demuestra que un backbone compacto tipo RepViT puede igualar o superar a arquitecturas más pesadas en profundidad métrica interior, con exportación ONNX lista para inferencia en CPU o dispositivos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador RepViT-M1.5 + decodificador BTS con bloque de denominador en capa LPG |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 480×640 o 640×480) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch y ONNX en precisión original) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pth) y ONNX (.onnx) |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder para profundidad monocular. El encoder es RepViT-M1.5, un backbone que combina bloques convolucionales y de atención inspirados en ViT pero optimizados para eficiencia (reparametrización estructural, similar a RepVGG). El decoder es BTS (Bidirectional Feature Pyramid Network con Local Planar Guidance), al que se ha añadido un bloque de denominador en la capa LPG para estabilizar la predicción de profundidad métrica.

El entrenamiento se realizó en dos etapas: primero, preentrenamiento con etiquetas pseudo-generadas por Depth Anything V2-L sobre 158.908 imágenes; después, ajuste fino sobre NYU Depth V2 (20.411 imágenes) con aumento de datos CutDepth y regularización drop path. El checkpoint publicado corresponde a la semilla 20261121. Los pesos ONNX tienen las ramas de RepViT fusionadas (reparametrizadas) para inferencia más rápida, con entrada `image` (1×3×H×W, normalización ImageNet) y salida `depth` en metros en el rango 0–10.

## Capacidades

- Estimación de profundidad monocular métrica a partir de una sola imagen RGB.
- Predicción de mapas de profundidad en metros (rango 0–10 m según la salida ONNX).
- Exportación ONNX con ramas fusionadas para despliegue en CPU, GPU o dispositivos de borde.
- Variantes para orientación horizontal (480×640) y vertical (640×480).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión.
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Robótica móvil interior: el modelo estima distancias métricas en escenas de interior (oficinas, pasillos, habitaciones) para planificación de trayectorias y evitación de obstáculos, gracias a su salida en metros y a la ventana de inferencia de 480×640.
- Realidad aumentada en dispositivos móviles: al ser un backbone RepViT-M1.5 compacto y exportable a ONNX, puede ejecutarse en el propio dispositivo para insertar objetos virtuales con oclusión coherente.
- Escaneo 3D de interiores: a partir de secuencias de vídeo, se generan mapas de profundidad por fotograma que se fusionan en una nube de puntos para reconstrucción de habitaciones.
- Automatización de inventario y logística: estimación de distancias a estanterías y cajas en almacenes para robots de picking, usando la variante ONNX en un sistema embebido.
- Asistencia a personas con discapacidad visual: conversión de la escena en avisos de distancia (por ejemplo, "obstáculo a 1,2 m") en tiempo real en un dispositivo portátil.
- Control de calidad en fabricación: medición de profundidad de cavidades o piezas en líneas de inspección con cámara fija, aprovechando la salida métrica calibrada para cámaras similares a NYU Depth V2.
- Generación de datos sintéticos y aumento: uso del modelo como etiquetador de profundidad para preentrenar otros modelos de visión en dominios interiores.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de NYU Depth V2 (654 imágenes, una pasada, resolución 480×640):

| Modelo | δ1 ↑ | AbsRel ↓ | RMSE (m) ↓ |
|---|---|---|---|
| RepViT-BTS (checkpoint, seed 20261121) | 0,9252 | 0,0936 | 0,3366 |
| RepViT-BTS (media seeds 21 y 22) | 0,9247 | 0,0934 | 0,3366 |
| BTS con DenseNet-161 (pesos publicados) | 0,8855 | 0,1095 | 0,3918 |

No se han publicado otros resultados de benchmarks (por ejemplo, KITTI, DIODE o ETH3D) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repo (1,8 GB, que incluye pesos PyTorch y ONNX) y el backbone RepViT-M1.5, la inferencia en FP32 debería requerir del orden de 1–2 GB de VRAM, aunque el dato no está confirmado en la documentación.
- GPU recomendadas: no disponible; al ser un modelo compacto, es razonable esperar que funcione en GPU consumer (RTX 3060, RTX 4090) y en CPU, pero no hay cifras publicadas.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2–4 GB de VRAM, aunque no se especifica.
- Opciones de despliegue: ONNX Runtime (formatos `repvit_bts_480x640.onnx` y `repvit_bts_640x480.onnx`), PyTorch con el código del repositorio de GitHub del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento NYU Depth V2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RepViT-BTS (este modelo) | no disponible | 480×640 o 640×480 | δ1 0,9252; AbsRel 0,0936; RMSE 0,3366 m | MIT | Hugging Face (PyTorch + ONNX) |
| BTS con DenseNet-161 | no disponible | 480×640 | δ1 0,8855; AbsRel 0,1095; RMSE 0,3918 m | no disponible | Pesos publicados por los autores originales |
| Depth Anything V2-L | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Usado aquí solo como generador de etiquetas pseudo |

No se dispone de datos suficientes para comparar con otros modelos de profundidad monocular como MiDaS o ZoeDepth.

## Limitaciones y advertencias

- El modelo está entrenado sobre escenas de interior (NYU Depth V2); su precisión métrica en exteriores no está garantizada.
- La profundidad en metros solo es fiable con cámaras con características similares a las de NYU Depth V2; con otras cámaras o calibraciones puede haber sesgo sistemático.
- Riesgo de alucinación en regiones sin textura, superficies reflectantes o zonas ocluidas, como es habitual en estimación monocular.
- El rango de salida ONNX está limitado a 0–10 m, por lo que escenas con objetos más lejanos quedarán saturadas.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero no se ofrece garantía ni soporte.
- No se documentan sesgos demográficos ni de otro tipo, ni el número exacto de parámetros del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PhuocDien/repvit-bts-depth
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/PhuocDien/repvit-bts-depth-demo
- Repositorio de código: https://github.com/NguyenPhuocDien/repvit-bts-depth
