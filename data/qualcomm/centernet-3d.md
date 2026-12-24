# qualcomm/CenterNet-3D

## Resumen

CenterNet-3D es un modelo de visión por computador especializado en la generación de una representación en vista de pájaro (bird's eye view, BEV) a partir de las imágenes captadas por cámaras montadas en un vehículo. Detecta objetos en el espacio 3D y proyecta sus posiciones sobre un plano cenital, lo que resulta útil para tareas de percepción en conducción autónoma y sistemas avanzados de asistencia al conductor (ADAS).

El modelo se basa en la implementación original de CenterNet-3D de Xingyi Zhou (paper arXiv:1904.07850) y está empaquetado por Qualcomm para su despliegue en dispositivos con aceleración neuronal Qualcomm, incluyendo chipsets Snapdragon de la gama móvil (8 Gen 1, 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, etc.) y plataformas Dragonwing. Qualcomm proporciona artefactos ya exportados con precisión mixta w8a16 fp16, compilados mediante Qualcomm AI Hub Workbench y compatibles con los runtimes QNN y ONNX Runtime.

Es relevante ahora porque demuestra el flujo completo de exportación y optimización de un modelo de detección 3D para ejecución en el borde (edge), sin necesidad de GPU de datacenter, lo que habilita aplicaciones de percepción vehicular en tiempo real sobre hardware embebido de bajo consumo. Los datos de arquitectura, número de parámetros y longitud de contexto no están disponibles en la información proporcionada, ya que no se trata de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de detección de objetos basada en CenterNet-3D (detección por puntos clave, proyección a vista de pájaro) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | w8a16_mixed_fp16 (precisión mixta) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch; exportación a QNN ONNX precompilado y QNN context binary |

## Arquitectura y entrenamiento

CenterNet-3D sigue el paradigma de detección sin anclas (anchor-free) de CenterNet: localiza centros de objetos como puntos clave en el espacio 2D y regresiona atributos adicionales como profundidad, dimensiones 3D, orientación y desplazamiento lateral. A partir de esas estimaciones obtiene la ubicación de los objetos en el plano de vista aérea. La arquitectura concreta (backbone, número de capas, resolución de entrada) no está detallada en la información proporcionada.

El entrenamiento y los datos originales corresponden a la implementación de referencia de CenterNet-3D, que se entrenó sobre el conjunto de datos nuScenes (información de datacard no detallada en el repositorio). Las innovaciones destacables en el empaquetado de Qualcomm son la exportación a ONNX y la compilación con Qualcomm AI Hub Workbench para ejecutar en el Hexagon NPU de distintos chipsets Snapdragon, con cuantización mixta w8a16 y fp16 para reducir memoria y latencia.

## Capacidades

- Generación de una representación en vista de pájaro (BEV) a partir de cámaras montadas en un vehículo.
- Detección de objetos en 3D con estimación de centro, profundidad, dimensiones y orientación.
- Proyección de detecciones al plano cenital.
- Ejecución en dispositivos Qualcomm con NPU (Snapdragon, Dragonwing).
- Formato precompilado listo para despliegue en Android y sistemas embebidos.
- No implementa tool calling, agentes ni generación de texto: es un modelo de visión pura.

## Casos de uso

- Percepción en vehículos autónomos: el modelo genera una vista aérea de los objetos detectados por las cámaras para alimentar el módulo de planificación de trayectorias, permitiendo razonar en coordenadas del mundo en lugar de coordenadas de imagen.
- Sistemas ADAS de asistencia: detección de vehículos, peatones y obstáculos en el entorno del vehículo para avisos de colisión frontal, cambio de carril o aparcamiento asistido.
- Monitorización de flotas industriales: despliegue en dispositivos edge con chipset Snapdragon (cámaras IP montadas en vehículos o robots de almacén) para seguimiento de objetos en 3D sin servidor.
- Robótica móvil y AGV: reconstrucción de la escena en vista cenital para navegación reactiva en almacenes y fábricas con hardware de bajo consumo.
- Prototipado en Qualcomm AI Hub: uso de los artefactos precompilados para validar rendimiento y latencia en chipsets Snapdragon antes de decidir una arquitectura de producto.
- Investigación en conducción autónoma: línea base reproducible para comparar algoritmos de detección 3D y percepción BEV sobre nuScenes.
- Filtrado y anotación de datos de cámaras: generación automática de vistas aéreas para enriquecer datasets de entrenamiento con anotaciones 3D aproximadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una sección de resumen de rendimiento por dispositivo, pero los valores concretos de latencia y throughput no están presentes en los datos proporcionados.

## Requisitos de hardware

- Ejecución prevista en NPU Qualcomm: Hexagon NPU de Snapdragon 8 Gen 1, 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, X Elite, X2 Elite, X Plus 8-Core y plataformas Dragonwing IQ-8275, QCS8550 (proxy) e IQ-9075.
- VRAM estimada: no disponible. El artefacto precompilado (w8a16) está orientado a memoria compartida del sistema en SoC, no a GPU de datacenter.
- GPU recomendadas: no disponibles; los artefactos publicados son para NPU Qualcomm. Para ejecución en GPU sería necesario reexportar el modelo PyTorch original.
- Cabe en consumer GPU: no hay datos específicos; al tratarse de un modelo de detección convolucional, cabría esperar que quepa en GPUs de consumo, pero no se dispone de valores de memoria verificados.
- Opciones de despliegue: Qualcomm AI Hub Models (exportación y compilación), QNN context binary, ONNX Runtime 1.30.0 con QNN Execution Provider, Android.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CenterNet-3D (Qualcomm) | no disponible | no disponible | no disponible | MIT | Hugging Face + Qualcomm AI Hub |
| CenterNet-3D original (Xingyi Zhou) | no disponible | no disponible | no disponible | MIT (según repo original) | GitHub |
| Alternativas de percepción 3D (BEV) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de benchmarks para comparar con modelos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Alucinación y detección espuria: como cualquier detector visual, puede producir falsos positivos en condiciones de baja iluminación, oclusiones o láminas de agua.
- Rendimiento dependiente de la calibración: la proyección a vista de pájaro requiere parámetros extrínsecos e intrínsecos de las cámaras; sin calibración correcta, las detecciones 3D serán imprecisas.
- Limitación de despliegue: los artefactos entregados están compilados para chipsets Qualcomm concretos. No son portátiles a GPU NVIDIA, AMD ni Apple Silicon sin reexportación.
- Licencia MIT: permite uso comercial con atribución, pero el modelo base CenterNet y los datos nuScenes pueden tener sus propias condiciones que deben revisarse (nuScenes tiene restricciones de uso no comercial en algunos casos).
- Sin documentación de sesgos: no se reportan análisis de sesgo del dataset de entrenamiento ni del modelo.
- El tamaño del repositorio (2,2 GB) incluye múltiples artefactos precompilados por chipset; no implica un modelo de ese tamaño en parámetros.
- No es un modelo generativo: no se debe usar para tareas de lenguaje, razonamiento simbólico ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/CenterNet-3D
- Repositorio de Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/centernet_3d
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación original de CenterNet: https://github.com/xingyizhou/CenterNet
- Paper arXiv: https://arxiv.org/abs/1904.07850
- Web de Qualcomm: https://www.qualcomm.com/
