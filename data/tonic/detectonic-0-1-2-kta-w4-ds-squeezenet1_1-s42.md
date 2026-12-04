# Tonic/detectonic-0.1.2-KTA-w4-ds-squeezenet1_1-s42

## Resumen

Detectonic 0.1.2 (KTA-w4-ds-squeezenet1_1-s42) es un clasificador de audio basado en la arquitectura SqueezeNet 1.1, publicado por el usuario Tonic en Hugging Face. El modelo está especializado en la detección de drones y en la clasificación de sonidos asociados a sistemas aéreos no tripulados (C-UAS, *counter-unmanned aerial systems*), con un enfoque de "wake" acústico: una etapa ligera que decide cuándo activar el clasificador principal para ahorrar energía en dispositivos de borde. Se distribuye en formato ONNX para su ejecución con onnxruntime.

La relevancia del modelo radica en su orientación a *edge AI*: pesos cuantizados a 4 bits (w4), arquitectura compacta y un pipeline de dos etapas (wake + clasificación). Está pensado para integrarse en sistemas de vigilancia acústica de bajo consumo, donde la latencia y el coste energético son críticos. El repositorio es de acceso restringido (gated) y requiere aceptar condiciones en Hugging Face.

El modelo se presenta como una iteración sobre la versión 0.1.1, con un cambio de cuantización (de w3 a w4) y una semilla distinta (s42 frente a s7). No se dispone de información pública sobre el desarrollador más allá del identificador "Tonic", ni sobre la composición detallada del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SqueezeNet 1.1 (CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de audio, ventanas de 5 s según el dataset de validación) |
| Tipos de cuantizacion | 4 bits (w4) |
| Idiomas soportados | no disponible (clasificación de audio, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo se basa en SqueezeNet 1.1, una red neuronal convolucional compacta diseñada originalmente para clasificación de imágenes y adaptada aquí a espectrogramas o características acústicas. La variante "KTA" y el sufijo "ds" (probablemente *downsample* o *dataset*) indican modificaciones específicas del autor que no están documentadas públicamente. La cuantización a 4 bits (w4) reduce el tamaño y el coste computacional, lo que encaja con el despliegue en dispositivos de borde.

El modelo base es `Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7`, del que esta versión es una cuantización y reentrenamiento. No se dispone de información sobre el número de tokens o muestras de audio de entrenamiento, la composición del dataset (`Tonic/unified-drone-acoustic-cuas`), ni sobre el uso de técnicas de aumento de datos o ajuste fino. Tampoco se documenta si hubo entrenamiento con refuerzo o preferencias, algo poco habitual en clasificación de audio.

## Capacidades

- Clasificación de audio para detección de drones y sonidos asociados a sistemas aéreos no tripulados.
- Etapa de "wake" acústico: detección de activación para despertar el clasificador principal con bajo consumo.
- Inferencia optimizada para *edge* mediante ONNX Runtime.
- Cuantización a 4 bits para reducir huella de memoria y latencia.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo generativo).
- No dispone de capacidades multilingües ni de visión.
- No se documentan capacidades de audio general (habla, música) más allá del dominio de drones.

## Casos de uso

- Vigilancia acústica perimetral: el modelo puede desplegarse en sensores de bajo consumo para detectar la aproximación de drones en infraestructuras críticas, activando alertas solo cuando la etapa de wake lo confirma.
- Detección en dispositivos de borde sin GPU: gracias a la cuantización w4 y al formato ONNX, puede ejecutarse en Raspberry Pi o microcontroladores con aceleración NPU, reduciendo el ancho de banda al no enviar audio continuo a la nube.
- Monitorización de espacios protegidos: integración en estaciones de escucha para fauna o reservas, donde la detección temprana de drones no autorizados es relevante.
- Sistemas C-UAS portátiles: el clasificador puede formar parte de un kit de contramedidas que identifique la presencia de drones por su firma acústica antes de activar otros sensores (RF, radar).
- Filtrado de falsos positivos en pipelines de audio: la etapa de wake reduce el número de ventanas que llegan al clasificador principal, ahorrando cómputo en sistemas embebidos.
- Investigación en acústica de drones: el modelo sirve como referencia para experimentos de clasificación con datasets etiquetados, aunque su acceso restringido limita la reproducibilidad.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| unified_val_F1 | windows_5s validation (Tonic/unified-drone-acoustic-cuas) | 0.9859 |
| wake_duty_cycle | windows_5s validation | 0.6615 |
| heldout_wake_F1 | windows_5s validation | 0 |

El valor de `heldout_wake_F1` igual a 0 es especialmente llamativo y sugiere que la etapa de wake no generaliza a datos no vistos, o que la métrica se calculó de forma incorrecta. No se dispone de comparaciones con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamaño de SqueezeNet 1.1 y la cuantización w4, la huella debería ser de pocos megabytes, pero no se confirma.
- GPU recomendadas: no disponible; el modelo está orientado a CPU y NPU de borde.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño reducido de SqueezeNet, aunque no se especifica.
- Opciones de despliegue: ONNX Runtime (librería declarada); compatible potencialmente con TensorRT, OpenVINO o ejecución en CPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de detección acústica de drones con cuantización w4 y licencia Apache 2.0.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y el uso inmediato.
- El valor `heldout_wake_F1 = 0` indica un fallo grave de generalización de la etapa de wake en datos no vistos; no debe asumirse un rendimiento robusto en producción.
- Los benchmarks son declarados por el autor y no están verificados (`verified: false`).
- No se documentan sesgos, pero al ser un clasificador acústico depende de la distribución del dataset de entrenamiento; puede fallar ante ruidos de fondo, condiciones meteorológicas o tipos de dron no representados.
- Riesgo de falsos positivos y negativos en entornos con ruido acústico intenso.
- La licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse.
- No es un modelo generativo: no admite instrucciones en lenguaje natural ni razonamiento.
- El tamaño del repo es 0.0 GB, lo que sugiere que los pesos podrían no estar disponibles o que el repositorio está vacío o mal indexado.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.2-KTA-w4-ds-squeezenet1_1-s42
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web.
