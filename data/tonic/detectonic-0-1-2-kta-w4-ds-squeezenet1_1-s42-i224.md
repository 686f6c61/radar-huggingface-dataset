# Tonic/detectonic-0.1.2-KTA-w4-ds-squeezenet1_1-s42-i224

## Resumen

Detectonic 0.1.2 es un modelo de clasificación de audio orientado a la detección acústica de drones en entornos de defensa antiaérea de bajo coste (C-UAS, *counter-unmanned aerial systems*). Lo desarrolla el usuario Tonic y se distribuye bajo licencia Apache 2.0 con acceso restringido (gated) en Hugging Face. No es un modelo de lenguaje: es un clasificador convolucional derivado de SqueezeNet 1.1, adaptado a espectrogramas de audio y cuantizado a 4 bits para su despliegue en microcontroladores como el ESP32.

La relevancia del modelo reside en su enfoque *edge-first*: busca ejecutar la detección de drones en hardware de muy bajo consumo, con un ciclo de trabajo de activación (*wake duty cycle*) reducido y una latencia declarada de unos 2 segundos en ESP32-S3. Se presenta como una iteración cuantizada del modelo base `detectonic-0.1.1-KTA-w3-squeezenet1_1-s7`, del que hereda la arquitectura y el pipeline de entrenamiento.

El identificador del modelo codifica sus características: pesos de 4 bits (`w4`), *dataset* unificado (`ds`), SqueezeNet 1.1 como *backbone*, semilla 42 (`s42`) y entrada de 224 píxeles (`i224`). El repositorio tiene un tamaño declarado de 0.0 GB, lo que sugiere pesos muy ligeros o un empaquetado mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN SqueezeNet 1.1 adaptada a clasificación de audio (espectrogramas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de ventanas de audio de 5 s) |
| Tipos de cuantizacion | Pesos de 4 bits (w4) |
| Idiomas soportados | no disponible (modelo de audio, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, TFLite (runtime onnxruntime) |

## Arquitectura y entrenamiento

El modelo se basa en SqueezeNet 1.1, una CNN compacta con módulos *fire* (convoluciones 1x1 seguidas de expansión 1x1 y 3x3) diseñada originalmente para clasificación de imágenes con muy pocos parámetros. En esta variante, la entrada se ha adaptado a representaciones acústicas (probablemente espectrogramas de 224x224) para clasificar ventanas de audio de 5 segundos en la tarea combinada de detección de activación (*wake*) y clasificación de sonido de drones.

El modelo base es `Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7`, sobre el que se aplica una cuantización a 4 bits. El dataset de entrenamiento y validación es `Tonic/unified-drone-acoustic-cuas`. No se dispone de información sobre el número de tokens, composición exacta del dataset, ni sobre si se aplicaron técnicas de RLHF/DPO (poco probables en un clasificador de audio). La innovación principal es la cuantización agresiva a 4 bits con despliegue en ESP32, lo que implica un trabajo de optimización para microcontroladores.

## Capacidades

- Clasificación de audio para detección de presencia de drones (*drone detection*).
- Detección de activación acústica (*acoustic wake*) con ciclo de trabajo reducido.
- Clasificación de sonidos en categorías relacionadas con C-UAS.
- Inferencia en *edge*: exportación a ONNX y TFLite para ejecución en microcontroladores.
- Ejecución en ESP32 (latencia declarada de ~2 s en ESP32-S3).
- No soporta *tool calling*, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo generativo).

## Casos de uso

- Vigilancia perimetral de bajo coste: desplegar el modelo en nodos ESP32 distribuidos alrededor de una instalación para detectar aproximaciones de drones mediante micrófonos, activando alertas solo cuando se supera el umbral de *wake*.
- Sensores acústicos autónomos alimentados por batería: el ciclo de trabajo del 66 % y la cuantización a 4 bits permiten largos periodos de escucha en dispositivos con recursos energéticos limitados.
- Filtrado previo en pipelines C-UAS: usar el modelo como primera etapa de detección acústica que despierte sistemas más costosos (radar, RF, visión) solo ante indicios.
- Monitorización de espacios protegidos (aeropuertos, prisiones, infraestructuras críticas) donde no es viable instalar cámaras o radares por coste o privacidad.
- Investigación en *edge AI* acústica: servir de base para experimentos de cuantización y despliegue en microcontroladores con TFLite Micro.
- Prototipado rápido de sistemas de alerta temprana en entornos rurales o remotos sin conectividad, gracias a la inferencia local en el dispositivo.

## Benchmarks y rendimiento

Datos declarados por el autor en el *model-index* (no verificados):

| Metrica | Valor |
|---|---|
| unified_val_F1 | 0.9859 |
| wake_duty_cycle | 0.6615 |
| heldout_wake_F1 | 0 |
| latency_ms_esp32_s31 | 2063.1 |

El valor `heldout_wake_F1 = 0` es especialmente llamativo y sugiere que el modelo no generaliza la detección de activación a datos no vistos, a pesar del alto F1 en validación unificada. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el modelo está pensado para ejecución en CPU y microcontroladores, no en GPU.
- GPU recomendadas: no aplica para el caso de uso principal; cualquier GPU moderna puede ejecutar la versión ONNX sin problema.
- Cabe en GPU de consumo: sí, con enorme holgura (SqueezeNet es un modelo de pocos MB).
- Opciones de despliegue: ONNX Runtime, TFLite (incluido TFLite Micro para ESP32), potencialmente llama.cpp no aplica.
- Latencia declarada: ~2063 ms en ESP32-S3; el *throughput* en CPU/GPU no está documentado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede señalar que SqueezeNet 1.1 original (ImageNet) tiene ~1.24 M de parámetros y ~5 MB en FP32, pero no hay datos de otros clasificadores acústicos C-UAS en la información disponible para establecer una comparación rigurosa.

## Limitaciones y advertencias

- El valor `heldout_wake_F1 = 0` indica un fallo grave de generalización en la detección de activación sobre datos no vistos; no debe desplegarse en producción sin validación adicional.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso directo.
- Modelo de nicho con 0 descargas y 0 likes en el momento de la ficha; sin comunidad ni soporte documentado.
- Es un clasificador de audio, no un modelo generativo: no admite prompts, razonamiento ni tool calling.
- Riesgo de falsos positivos/negativos en entornos con ruido acústico similar al de drones (helicópteros, motosierras, etc.); no hay datos sobre robustez frente a ruido.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales del autor.
- No hay información sobre sesgos del dataset ni sobre la composición demográfica/geográfica de las grabaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.2-KTA-w4-ds-squeezenet1_1-s42-i224
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- Los resultados de búsqueda web proporcionados no contienen enlaces relevantes al modelo (corresponden a entidades no relacionadas denominadas "Tonic").
