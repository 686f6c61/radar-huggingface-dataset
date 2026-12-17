# ruisv/rcdl-depth-anything-v2-small

## Resumen

`ruisv/rcdl-depth-anything-v2-small` es una compilación del modelo Depth-Anything-V2-Small (encoder ViT-S con cabeza DPT) preparada para ejecutarse en la NPU del SoC Rockchip RK3588 y RK3588S. El modelo original, desarrollado por el proyecto Depth Anything, estima profundidad monocular relativa a partir de una imagen RGB; esta versión elimina la necesidad de exportar a ONNX, calibrar o usar rknn-toolkit2, ofreciendo ficheros listos para cargar.

Se publican dos formatos: `.rknn`, compilado con rknn-toolkit2 2.3.2 para el runtime oficial `librknnrt`, y `.rnpu`, generado con el compilador propio de RCDL para el runtime de NPU de RCDL (sin dependencia de `librknnrt`). Cada formato incluye dos resoluciones de entrada: 308×308 (por defecto) y 518×518 (tamaño nativo de la red). La salida es un mapa de disparidad `[1, H, W]` en profundidad inversa relativa, con la normalización ImageNet plegada en el modelo.

Su relevancia radica en que permite desplegar estimación de profundidad en hardware edge con NPU de bajo consumo, y en que el checkpoint Small es Apache-2.0 tanto en código como en pesos, a diferencia de los checkpoints Base y Large, que son CC-BY-NC-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S (encoder) + cabeza DPT, red de estimación de profundidad monocular |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | int8 (`.rknn`); int8 en capas lineales con LayerNorms, atención y residual en fp16 (`.rnpu` con `--int8-linear`) |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | Apache-2.0 (código y pesos Small) |
| Formato de pesos | `.rknn` (28,3 MB a 308×308; 31,9 MB a 518×518) y `.rnpu` (37,4 MB a 308×308; 58,4 MB a 518×518) |
| Entrada | uint8 RGB, 308×308 o 518×518 |
| Salida | `[1, H, W]` de disparidad (profundidad inversa relativa) |

## Arquitectura y entrenamiento

El modelo subyacente es Depth-Anything-V2-Small, que combina un encoder Vision Transformer Small (ViT-S) con una cabeza DPT para regresión densa de profundidad. La entrada se procesa con letterbox y la salida es un mapa de disparidad donde un valor mayor indica mayor cercanía. La normalización con media y desviación típica de ImageNet está integrada en el grafo, de modo que la NPU recibe bytes crudos.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con RLHF/DPO (no aplica en un modelo de visión). La innovación destacable de esta publicación es la compilación para NPU Rockchip: el build `.rknn` usa rknn-toolkit2 2.3.2 y el build `.rnpu` usa el compilador de RCDL, que ejecuta las capas lineales en int8 y el resto del transformer en fp16. Según el changelog de RCDL, el build `.rnpu` a 308×308 alcanza una similitud coseno de 0,9998 frente al modelo en coma flotante.

## Capacidades

- Estimación de profundidad monocular relativa a partir de una única imagen RGB.
- Salida en disparidad (profundidad inversa); opción `inverse=True` para convertir a profundidad relativa.
- Normalización por fotograma para visualización (`normalize`, activada por defecto en `depth_estimator()`).
- Mapeo de la salida de vuelta a los píxeles de la imagen original (`rcdl.estimate_depth`).
- Colorización del mapa de profundidad (`rcdl.depth_colorize`).
- Ejecución en NPU RK3588/RK3588S con dos runtimes intercambiables (`.rknn` con `librknnrt` o `.rnpu` con el runtime de RCDL).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Robótica móvil en edge: integración en un robot con RK3588 para estimar obstáculos cercanos a partir de la cámara RGB, usando el build 308×308 con ~103 ms por fotograma en RK3588S, suficiente para navegación reactiva a baja frecuencia.
- Realidad aumentada en dispositivos embebidos: superposición de elementos virtuales usando el mapa de disparidad normalizado por fotograma para ordenar capas por cercanía.
- Segmentación asistida por profundidad: uso del mapa como entrada auxiliar para separar primer plano y fondo en pipelines de visión clásica (OpenCV) sobre placas Rockchip.
- Control de drones de bajo coste: estimación de distancia relativa a obstáculos con latencia de ~116 ms en RK3588, adecuada para evitación a velocidad moderada.
- Análisis de escenas industriales: detección de presencia y orden de piezas en cintas transportadoras mediante umbrales sobre la disparidad normalizada.
- Prototipado de percepción 3D sin LiDAR: generación de nubes de puntos aproximadas a partir de la disparidad para validación temprana de algoritmos antes de incorporar sensores de profundidad.
- Documentación y accesibilidad: generación de mapas de profundidad para descripción automática de escenas en aplicaciones de asistencia visual.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en RK3588S frente al ONNX fp32 original sobre la misma entrada con letterbox:

| Build | Fotograma → mapa | NPU / CPU | Coseno vs fp32 | Spearman | MAE normalizado |
|---|---|---|---|---|---|
| 518×518 | 963 ms | 681 / 252 ms | 0,9839 | 0,9717 | 0,080 |
| 308×308 | 330 ms | 142 / 108 ms | 0,9894 | 0,9951 | 0,059 |

Entorno: `librknnrt` 2.3.2, driver NPU 0.9.8, un núcleo NPU.

Rendimiento del build `.rnpu` (runtime de RCDL):

| Build | Inferencia RK3588S | Fotograma → mapa RK3588S | Inferencia RK3588 | Fotograma → mapa RK3588 |
|---|---|---|---|---|
| 308×308 | 100,11 ms | 103,5 ms | 113,34 ms | 116,6 ms |

Medido con un núcleo NPU, gobernador de CPU `performance`, proceso fijado a los cuatro núcleos A76, mediana de nueve ejecuciones tras un calentamiento de al menos un segundo. El build 518×518 en `.rnpu` no tiene fila en esa tabla; el changelog de RCDL registra 515 ms por ejecución frente a 102,9 ms del 308×308 con gobernador `schedutil`.

El autor señala que el build 308×308 supera al 518×518 tanto en velocidad como en precisión: la atención del ViT es cuadrática en el número de tokens (22² parches frente a 37²) y los parches más grandes cuantizan mejor.

## Requisitos de hardware

- Hardware objetivo: NPU de Rockchip RK3588 o RK3588S (driver NPU 0.9.8 en las mediciones).
- Memoria: los ficheros ocupan entre 28,3 MB y 58,4 MB; el repo completo pesa 0,2 GB.
- No está pensado para GPU de escritorio ni para ejecución en CUDA; no se han publicado requisitos de VRAM para ese escenario.
- Despliegue con `.rknn`: requiere `librknnrt` 2.3.2 y la librería RCDL (paquetes conda para linux-aarch64).
- Despliegue con `.rnpu`: requiere RCDL 0.3.0 o superior y el driver de kernel rknpu de la imagen de la placa; no necesita `librknnrt`.
- Cambio entre runtimes sin modificar el código: mantener ambos builds junto al mismo nombre y definir `RCDL_OPEN_NPU=1`.
- Latencia: ~103 ms por fotograma en RK3588S y ~117 ms en RK3588 con el build `.rnpu` 308×308 (un núcleo NPU).
- Throughput: no disponible de forma explícita; implicaría del orden de 8-10 fotogramas por segundo en RK3588S con el build 308×308.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth-Anything-V2-Small (original) | no disponible | imagen RGB, 518×518 nativo | referencia fp32 | Apache-2.0 | Hugging Face, PyTorch |
| `ruisv/rcdl-depth-anything-v2-small` | no disponible | 308×308 o 518×518 uint8 | coseno 0,9894 vs fp32 (308×308, `.rknn`) | Apache-2.0 | Hugging Face, `.rknn` / `.rnpu` |
| Depth-Anything-V2-Base / Large | no disponible | imagen RGB | superior al Small según el proyecto original | CC-BY-NC-4.0 | Hugging Face, no redistribuible comercialmente |

No se dispone de datos de benchmarks comparativos con otros modelos de profundidad monocular (MiDaS, ZoeDepth, etc.) en la información proporcionada.

## Limitaciones y advertencias

- La salida es profundidad inversa relativa (disparidad), no distancia métrica; no existe build métrico de este modelo.
- La cuantización int8 conserva el orden de las profundidades pero no sus valores absolutos; hay que normalizar por fotograma para visualización.
- El modelo solo está compilado para NPU Rockchip RK3588/RK3588S; no es ejecutable en GPU NVIDIA ni en CPU genérica sin recompilar.
- El build 518×518 es más lento y menos preciso que el 308×308 en esta plataforma, según las mediciones del autor.
- Los checkpoints Base y Large de Depth-Anything-V2 son CC-BY-NC-4.0 y no se incluyen; solo el Small es Apache-2.0 y redistribuible comercialmente.
- No hay información sobre sesgos del modelo original ni sobre su comportamiento en escenas con iluminación extrema, superficies reflectantes o texturas repetitivas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- La licencia Apache-2.0 de RCDL es independiente de la del modelo; el uso del runtime no impone condiciones adicionales sobre los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/ruisv/rcdl-depth-anything-v2-small
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentación del runtime NPU de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Benchmarks de RCDL: https://github.com/ruisv/rcdl/blob/main/benchmarks/RESULTS.md
- Proyecto Depth-Anything-V2: https://github.com/DepthAnything/Depth-Anything-V2
- Modelo base en Hugging Face: https://huggingface.co/depth-anything/Depth-Anything-V2-Small
