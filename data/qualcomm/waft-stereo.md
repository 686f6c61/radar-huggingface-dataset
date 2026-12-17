# qualcomm/WAFT-Stereo

## Resumen

WAFT-Stereo es un modelo de estimación de disparidad (depth estimation) para pares estéreo rectificados, desarrollado originalmente por el laboratorio Princeton Vision & Learning (princeton-vl) y empaquetado por Qualcomm dentro de su catálogo Qualcomm AI Hub Models. El modelo calcula un mapa de disparidad por píxel a partir de dos imágenes RGB (izquierda y derecha) mediante refinamiento iterativo basado en warping, en lugar de utilizar un volumen de coste 4D, lo que reduce de forma notable el coste computacional y de memoria en dispositivos móviles.

Esta ficha corresponde a la versión optimizada para dispositivos Qualcomm (Snapdragon y Dragonwing), con artefactos pre-exportados en ONNX y compilados con QAIRT para ejecución en NPU. El checkpoint de referencia es WAFT-Stereo SynLarge DAv2S-4 (DAv2S-4.pth), con resolución de entrada de 240x320 píxeles y salida en forma de mapa de disparidad. Es relevante para desarrolladores que necesitan visión estéreo en tiempo real en hardware de borde, donde la latencia y el consumo de memoria son críticos.

El repositorio se publica bajo licencia BSD-3-Clause y se distribuye como modelo PyTorch con artefactos ONNX; no es un modelo de lenguaje, sino un modelo de visión por computador especializado en profundidad estéreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de estimación de disparidad estéreo con refinamiento iterativo basado en warping (sin volumen de coste 4D); checkpoint SynLarge DAv2S-4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión; entrada de 240x320 píxeles) |
| Tipos de cuantizacion | float y mixed_with_float (artefactos ONNX); cuantización int8 no especificada en la información disponible |
| Idiomas soportados | no disponible (no aplica; modelo de visión) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (.pth) y ONNX (float); artefactos compilados con QAIRT para NPU |
| Tamaño del modelo | 98,2 MB (classification, float) / 27,6 MB (mixed_with_float); 177 MB (encoder, float) / 53,7 MB (mixed_with_float); 262 MB (regression, float y mixed_with_float) |
| Entrada | Par estéreo rectificado: imágenes RGB izquierda y derecha, 240x320 |
| Salida | Mapa de disparidad |
| Runtime | ONNX Runtime 1.30.0, QAIRT 2.51 |
| Unidad de cómputo principal | NPU |

## Arquitectura y entrenamiento

WAFT-Stereo (Warping-based Attention for Stereo) sustituye el volumen de coste 4D típico de las redes estéreo clásicas por un mecanismo de refinamiento iterativo basado en warping, que reduce la huella de memoria y permite ejecutar la inferencia en NPU con latencias de pocos milisegundos. El checkpoint incluido en este repositorio es "SynLarge DAv2S-4" (DAv2S-4.pth), que combina un encoder tipo Depth Anything V2 Small con un módulo de refinamiento iterativo de 4 iteraciones; no se dispone de más detalle sobre la composición exacta del dataset de entrenamiento en la información proporcionada.

El modelo se distribuye en tres variantes de exportación (classification, encoder y regression) con tamaños distintos (98,2 MB, 177 MB y 262 MB en float), lo que permite elegir el compromiso entre latencia y precisión según el caso de uso. No se han publicado en la información disponible datos sobre el número de tokens, composición del dataset ni si se aplicó RLHF/DPO (no aplica a un modelo de visión).

## Capacidades

- Estimación de disparidad por píxel a partir de un par estéreo rectificado (imágenes RGB izquierda y derecha).
- Generación de mapas de profundidad derivados de la disparidad, aptos para reconstrucción 3D, navegación y evitación de obstáculos.
- Ejecución en NPU de Qualcomm con latencias de 4,7 ms a 84,6 ms según chipset y variante del modelo.
- Exportación a ONNX y compilación con QAIRT para distintos chipsets Snapdragon y Dragonwing.
- Soporte de configuraciones personalizadas: pesos fine-tuned, formas de entrada personalizadas y configuraciones de dispositivo/runtime mediante la librería Qualcomm AI Hub Models.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Robótica móvil y AGV: el modelo calcula disparidad a 240x320 en pocos milisegundos sobre NPU, lo que permite generar mapas de profundidad para evitación de obstáculos y navegación en tiempo real en robots con SoC Snapdragon o Dragonwing.
- Realidad aumentada en móvil: integrado en el pipeline de cámara estéreo de un smartphone, el modelo produce mapas de disparidad para oclusión y anclaje de objetos virtuales con latencias inferiores a 10 ms en chipsets Snapdragon 8 Elite.
- Drones y vehículos aéreos no tripulados: la variante encoder (53,7 MB en mixed_with_float) permite estimar profundidad a bordo con consumo de memoria reducido (34-53 MB en Snapdragon X Elite/X2 Elite), adecuado para plataformas con presupuesto energético limitado.
- Escaneo 3D y fotogrametría de corto alcance: a partir del mapa de disparidad se puede reconstruir una nube de puntos para inspección industrial o digitalización de objetos, usando la variante regression (262 MB) cuando se prioriza precisión sobre latencia.
- Automoción y sistemas de asistencia (ADAS): la variante classification (27,6 MB en mixed_with_float) ofrece latencias de 4,7-8,2 ms en Snapdragon 8 Elite Gen 5/Gen 6, adecuada para detección de obstáculos en sistemas embebidos con NPU.
- Cámaras de seguridad y análisis de escenas: el modelo permite segmentar primer plano y fondo en pares estéreo para aplicaciones de conteo de personas, control de aforo o detección de intrusiones en dispositivos de borde.
- Prototipado e investigación: la exportación a ONNX y la disponibilidad de la librería Qualcomm AI Hub Models permiten evaluar el modelo en distintos chipsets y comparar latencias antes de comprometerse con un hardware concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (por ejemplo, EPE o D1 en KITTI o Middlebury) en la información disponible. Sí se publican métricas de latencia y memoria de inferencia por chipset y variante:

| Variante | Chipset | Runtime | Precisión | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|---|
| classification | Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 4,728 | 7 - 263 | NPU |
| classification | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 5,678 | 0 - 260 | NPU |
| classification | Snapdragon X2 Elite | ONNX | float | 6,152 | 7 - 7 | NPU |
| classification | Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 7,341 | 2 - 246 | NPU |
| classification | Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 8,237 | 0 - 255 | NPU |
| classification | Snapdragon X Elite | ONNX | float | 14,742 | 46 - 46 | NPU |
| classification | Snapdragon 8 Gen 1 Mobile | ONNX | float | 26,504 | 3 - 341 | NPU |
| encoder | Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 7,762 | 7 - 325 | NPU |
| encoder | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 9,774 | 24 - 345 | NPU |
| encoder | Snapdragon X2 Elite | ONNX | float | 10,643 | 34 - 34 | NPU |
| encoder | Snapdragon X Elite | ONNX | float | 24,354 | 53 - 53 | NPU |
| encoder | Snapdragon 8 Gen 1 Mobile | ONNX | float | 36,697 | 2 - 411 | NPU |
| regression | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 23,208 | 11 - 441 | NPU |
| regression | Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 31,716 | 15 - 428 | NPU |
| regression | Snapdragon X2 Elite | ONNX | float | 22,951 | 23 - 23 | NPU |
| regression | Snapdragon X Elite | ONNX | float | 52,174 | 45 - 45 | NPU |
| regression | Snapdragon 8 Gen 1 Mobile | ONNX | float | 84,593 | 24 - 677 | NPU |

## Requisitos de hardware

- VRAM/memoria: no es un modelo de lenguaje; la memoria pico de inferencia en NPU oscila entre 7 MB y 677 MB según chipset y variante (ver tabla de rendimiento).
- GPU recomendadas: no aplica; el modelo está optimizado para NPU de Qualcomm. Para ejecución en GPU convencional se puede usar el artefacto ONNX con ONNX Runtime, aunque no se publican métricas para GPU.
- Cabe en dispositivos de consumo: sí, en smartphones y portátiles con Snapdragon 8 Gen 1 o superior, Snapdragon X Elite/X2 Elite y plataformas Dragonwing (IQ-8275, IQ-9075, IQ-X7181, QCS8550, QCS8450, Q-8750).
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51, Qualcomm AI Hub Workbench y la librería Qualcomm AI Hub Models para exportación personalizada.
- Latencia y throughput: 4,7-84,6 ms por inferencia según chipset y variante; no se publica throughput en frames por segundo de forma explícita, aunque las latencias permiten inferir decenas de FPS en los chipsets más recientes.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (por ejemplo, RAFT-Stereo, IGEV-Stereo o CREStereo) para establecer una comparativa cuantitativa. La comparativa cualitativa se limita a señalar que WAFT-Stereo se distingue por sustituir el volumen de coste 4D por refinamiento iterativo basado en warping, lo que reduce memoria y permite despliegue en NPU móvil; el resto de alternativas no están documentadas en esta ficha.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| WAFT-Stereo (Qualcomm) | no disponible | 240x320 (par estéreo) | BSD-3-Clause | Hugging Face + Qualcomm AI Hub |
| RAFT-Stereo | no disponible | no disponible | no disponible | no disponible |
| IGEV-Stereo | no disponible | no disponible | no disponible | no disponible |
| CREStereo | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere pares estéreo rectificados; no funciona con imágenes monóculares ni con pares sin rectificar.
- Resolución de entrada fija de 240x320 píxeles; para resoluciones mayores es necesario reescalar o reexportar con formas personalizadas.
- No se han publicado métricas de precisión (EPE, D1) en la información disponible, por lo que no se puede evaluar su exactitud frente a alternativas.
- El modelo está optimizado para NPU de Qualcomm; el rendimiento en GPU o CPU no está documentado.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; revisar los términos exactos antes de distribuir.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni capacidades multilingües.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de disparidad errónea en regiones sin textura, oclusiones o superficies reflectantes.
- La información de la model card está parcialmente truncada en la tabla de rendimiento (fila de regression para Dragonwing IQ-8275 incompleta).

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/WAFT-Stereo
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/waft_stereo
- Repositorio Qualcomm AI Hub Models (WAFT-Stereo): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/waft_stereo
- Implementación original WAFT-Stereo (Princeton VL): https://github.com/princeton-vl/WAFT-Stereo
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Artículo arXiv referenciado en tags: arxiv:2603.24836 (no verificable en la información disponible)
- Descarga de artefacto ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/waft_stereo/releases/v0.69.0/waft_stereo-onnx-float.zip
