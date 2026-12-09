# OpenRAL/rskill-rtdetr_v2_r50vd-any-coco-fp16

## Resumen

rskill-rtdetr_v2_r50vd-any-coco-fp16 es un detector de objetos RT-DETRv2 con backbone ResNet-50vd, empaquetado por OpenRAL como una "rSkill" (una habilidad de percepción con manifiesto propio) dentro de su ecosistema de robótica. El modelo subyacente es un espejo directo de los pesos de PekingU/rtdetr_v2_r50vd, entrenado sobre COCO 2017 con 80 categorías, y el repositorio añade el manifiesto `rskill.yaml` que lo integra en el pipeline de percepción de OpenRAL. La tarea que resuelve es la detección de objetos en tiempo real sobre fotogramas RGB de cámara, publicando eventos `ObjectsMetadata` con cajas delimitadoras, etiquetas y puntuaciones de confianza.

La relevancia de este artefacto no está en el modelo en sí (que es un RT-DETRv2 estándar y público), sino en su formato de distribución: se entrega como un contenedor autodescriptivo con contrato de sensores, presupuesto de latencia, requisitos de VRAM y un export ONNX listo para ejecutarse mediante onnxruntime en CPU o CUDA, o mediante un motor TensorRT en el tier Pro de OpenRAL. Es, por tanto, una pieza de infraestructura para pipelines robóticos más que un modelo de investigación.

Arquitectónicamente es un transformer de detección end-to-end sin componentes NMS (non-maximum suppression), con extracción selectiva de características multi-escala heredada de RT-DETRv2. El repositorio ocupa 0,4 GB y declara fp16 en el nombre, aunque la model card describe los pesos como fp32 y el manifiesto como `dtype: fp32`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv2 (Real-Time DEtection TRansformer v2), transformer de detección end-to-end con backbone ResNet-50vd |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640×640) |
| Tipos de cuantizacion | fp32 (pesos entregados); export ONNX; motor TensorRT generado por el host; no se documentan otras cuantizaciones |
| Idiomas soportados | en (etiquetas COCO en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`), checkpoint PyTorch en `weights/`, safetensors en el repo |
| Entrada | imagen RGB, mínimo 640×480, redimensionada a 640×640, normalizada `/255` a float32 [0,1], NCHW |
| Salida | detecciones COCO-80: `label`, `confidence`, `bbox` por objeto |
| Runtime declarado | onnxruntime (CPU o CUDA EP); TensorRT en tier OpenRAL Pro |
| VRAM estimada | ~700 MB en fp32 |
| Latencia declarada | 50 ms (presupuesto GPU en manifiesto); 372 ms medidos en CPU (Intel Core Ultra 7 255HX) |
| Modelo base | PekingU/rtdetr_v2_r50vd |

## Arquitectura y entrenamiento

RT-DETRv2 es una evolución del RT-DETR original que introduce extracción selectiva de características multi-escala, un operador de muestreo discreto y estrategias de entrenamiento refinadas (el llamado "bag of freebies"). A diferencia de los detectores clásicos basados en anchors y NMS, formula la detección como un problema de predicción de conjuntos: el transformer decodifica directamente un conjunto de cajas y etiquetas, eliminando el post-procesado NMS y simplificando el despliegue en producción. El backbone es una ResNet-50vd, variante de ResNet-50 con el diseño de "deep stem" y bloque básico modificado que popularizó la familia YOLO.

El entrenamiento se realizó sobre COCO 2017 con las 80 categorías estándar. No se dispone en la información proporcionada del número exacto de tokens de imagen, la composición detallada del dataset ni si hubo fases de ajuste fino adicionales más allá del entrenamiento supervisado estándar de detección. OpenRAL no reentrena el modelo: mirrora los pesos de PekingU y añade únicamente el manifiesto de integración y el export ONNX generado con `tools/export_rtdetr_onnx.py`.

La innovación práctica del empaquetado es el contrato de percepción: el detector declara `embodiment_tags: ["any"]` y acepta cualquier cámara RGB sin exigir un nombre de clave concreto (`vla_feature_key` sin definir), lo que lo hace agnóstico al robot. El tier de ejecución lo elige el host: onnxruntime en CPU o CUDA, o un motor TensorRT construido y cacheado a partir del mismo `model.onnx` en la primera carga.

## Capacidades

- Detección de objetos en tiempo real sobre las 80 categorías de COCO 2017 (persona, vehículos, utensilios de cocina, animales, mobiliario, etc.).
- Salida estructurada por fotograma: cajas delimitadoras, etiqueta de clase y puntuación de confianza, publicadas como `ObjectsMetadata` en `/openral/perception/objects`.
- Ejecución agnóstica al embodiment: funciona con cualquier cámara RGB de al menos 640×480, sin acoplamiento a un robot concreto.
- Despliegue multiplataforma vía ONNX: onnxruntime en CPU, onnxruntime con CUDA EP en GPU, o motor TensorRT en el tier Pro.
- Inferencia standalone con `transformers` usando el checkpoint PyTorch incluido en `weights/`.
- No emite acciones ni chunks de `Action`: es un productor de percepción puro, sin contrato de propiocepción (`observation.state`).
- No soporta tool calling, razonamiento multi-paso, agentes ni generación de texto: es exclusivamente un detector visual.
- Capacidad multilingüe: no aplica; las etiquetas de clase están en inglés.

## Casos de uso

- Manipulación robótica con realimentación visual: el detector publica la posición de objetos (tazas, utensilios, alimentos) en cada fotograma, y el planificador de agarre consume esas cajas para ajustar la trayectoria. La latencia de 50 ms en GPU encaja con bucles de control a 20 Hz.
- Navegación asistida en interiores: detección de personas, sillas y obstáculos domésticos a partir del stream de una cámara RGB, con el detector como productor en segundo plano que no bloquea el lazo de acción aunque el tier sea lento.
- Automatización de cocina y RoboCasa: la model card muestra detecciones reales sobre un fotograma de simulación de cocina RoboCasa GR1, lo que lo hace adecuado para localizar recipientes y electrodomésticos en entornos simulados antes de transferir a hardware.
- Etiquetado y pre-anotación de datasets: usar las detecciones COCO como propuesta inicial para acelerar el etiquetado humano en proyectos de visión, filtrando por confianza y corrigiendo cajas.
- Monitorización de aforo y presencia: conteo de personas y vehículos en imágenes de vigilancia o cámaras de tráfico, aprovechando las 80 clases de COCO y la ausencia de NMS que simplifica el post-procesado.
- Prototipado rápido de pipelines de percepción: al ser ONNX y Apache-2.0, se puede integrar en un servicio Python con onnxruntime en CPU (372 ms medidos, suficiente para aplicaciones de baja frecuencia) sin necesidad de GPU.
- Verificación de seguridad en robots colaborativos: detección de personas y objetos en el espacio de trabajo como capa de percepción independiente del controlador de movimiento.

## Benchmarks y rendimiento

Precisión sobre COCO val2017 según la model card:

| Metrica | Valor |
|---|---|
| AP@0.5:0.95 | 54,3 % |
| AP@0.5 | 71,2 % |
| AP@0.75 | 59,1 % |

Latencia medida:

| Host | Runtime | Latencia mediana |
|---|---|---|
| Intel Core Ultra 7 255HX (20 hilos, máquina compartida bajo carga) | onnxruntime CPU, fp32 | 372 ms (R18 en la misma ejecución: 146 ms) |
| GPU (presupuesto del manifiesto) | CUDA / TensorRT | 50 ms (objetivo, no medido) |

Medición realizada el 2026-11-19 con entrada 640×640, 30 ejecuciones tras 5 de calentamiento. No hay medición en GPU publicada. No se han publicado comparativas directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: aproximadamente 700 MB en fp32, según la model card. Cabe holgadamente en cualquier GPU consumer con 2 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA para el EP de onnxruntime o para TensorRT; para cumplir el presupuesto de 50 ms se recomienda una GPU de gama media o superior (RTX 3060 en adelante, A100/H100 para despliegues de alta concurrencia).
- CPU: viable en CPU con onnxruntime (372 ms medidos en un Intel Core Ultra 7 255HX), adecuado para frecuencias de publicación bajas.
- Despliegue: onnxruntime (CPU o CUDA EP), motor TensorRT generado por el host en el tier OpenRAL Pro, y checkpoint PyTorch para inferencia standalone con `transformers`.
- Throughput: no disponible; solo se documenta latencia mediana por inferencia.
- Almacenamiento: repositorio de 0,4 GB; el export ONNX no está commiteado a git y debe regenerarse con `tools/export_rtdetr_onnx.py`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | AP COCO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rskill-rtdetr_v2_r50vd-any-coco-fp16 | no disponible | imagen 640×640 | 54,3 AP | Apache-2.0 | Hugging Face (OpenRAL) |
| PekingU/rtdetr_v2_r50vd | no disponible | imagen 640×640 | 54,3 AP (mismos pesos) | Apache-2.0 | Hugging Face |
| rtdetr-coco-r18 (mencionado en la model card) | no disponible | imagen 640×640 | no disponible | no disponible | OpenRAL |
| Alternativas de la familia YOLO (p. ej. YOLOv8/YOLO11) | no disponible | imagen variable | no disponible en esta información | varía según versión | múltiples |

La comparativa cuantitativa con YOLO u otros detectores en tiempo real no está disponible en la información proporcionada. La única referencia interna es el detector R18 de OpenRAL, del que la model card cita una latencia de 146 ms en el mismo host CPU frente a los 372 ms del R50vd, sin datos de precisión comparables.

## Limitaciones y advertencias

- Solo detecta las 80 categorías de COCO; cualquier objeto fuera de ese vocabulario no será reconocido, y las clases visualmente próximas pueden confundirse (la propia model card documenta que los dedos de un robot se clasificaron como "knife" y "scissors").
- Riesgo de falsos positivos y de cajas imprecisas en escenas con oclusión, objetos pequeños o condiciones de iluminación adversas; no se documentan métricas por clase ni por rango de tamaño.
- El modelo está entrenado sobre imágenes naturales de COCO; su transferencia a dominios muy distintos (simulación fotorrealista, imágenes térmicas, cámaras de profundidad) no está validada en la información disponible.
- La latencia de 50 ms es un presupuesto de GPU no verificado; en CPU se midieron 372 ms, muy por encima del objetivo, lo que limita su uso en bucles de control ajustados sin GPU.
- El nombre del repositorio indica fp16, pero la model card y el manifiesto declaran fp32; conviene verificar el dtype real de los artefactos antes de desplegar.
- El export ONNX no está incluido en git y debe regenerarse; el procedimiento documentado depende de una invocación `uv run --isolated --no-project` con versiones concretas de `transformers`, `torch` y `torchvision`, y falla si se usa el entorno del proyecto.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución, pero el usuario debe conservar el aviso de licencia y no se ofrece garantía alguna.
- El modelo no emite acciones ni tiene contrato de propiocepción; no debe usarse como sustituto de un controlador y requiere un consumidor externo que interprete los `ObjectsMetadata`.
- Solo se declara el idioma inglés para las etiquetas; no hay soporte multilingüe en las salidas.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-rtdetr_v2_r50vd-any-coco-fp16
- Modelo base: https://huggingface.co/PekingU/rtdetr_v2_r50vd
- Paper RT-DETRv2: https://arxiv.org/abs/2407.17140
- Referencia interna citada en la model card: rskill `rtdetr-coco-r18` (mismo pipeline OpenRAL, sin URL pública en la información disponible)
