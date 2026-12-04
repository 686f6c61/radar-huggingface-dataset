# Tonic/detectonic-2-KTA-w9-prune-i224

## Resumen

Detectonic-2-KTA-w9-prune-i224 es un modelo de clasificación de audio especializado en la detección de drones y la activación acústica (acoustic wake) en escenarios de sistemas anti-UAS (counter-UAS, c-UAS). Lo desarrolla el autor identificado como Tonic y se distribuye a través de Hugging Face con licencia Apache 2.0, aunque el acceso está restringido (gated): es necesario aceptar las condiciones en la plataforma para descargarlo. El modelo se presenta como una variante podada (prune) y de novena iteración (w9) dentro de la familia Detectonic, construida sobre el modelo base Tonic/detectonic-0.2.0-KTA-w8-multih-i224.

La relevancia del modelo radica en su orientación a edge AI: los tags incluyen onnxruntime, tflite, onnx, esp32 y edge-ai, lo que indica que está pensado para desplegarse en dispositivos de recursos limitados mediante formatos ONNX y TensorFlow Lite. La tarea declarada combina detección de activación (wake) con clasificación de sonido, usando el dataset Tonic/unified-drone-acoustic-cuas-v2p1 para validación.

No se dispone de información sobre arquitectura interna, número de parámetros, longitud de contexto (concepto poco aplicable a un clasificador de audio) ni idiomas soportados. El repositorio figura con 0.0 GB de tamaño en la información disponible, lo que puede indicar que los pesos no están publicados o que el dato no está actualizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de audio; tags de ONNX Runtime y TFLite) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (tarea de clasificación de audio por ventanas) |
| Tipos de cuantizacion | no disponible (el nombre sugiere variante podada w9; el modelo base es w8) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX, TFLite (tags onnxruntime, onnx, tflite) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la información proporcionada. Los tags y el nombre indican que se trata de un clasificador de audio orientado a edge, con exportación a ONNX y TFLite, y que deriva de un modelo base de la familia Detectonic (Tonic/detectonic-0.2.0-KTA-w8-multih-i224). El sufijo "prune" sugiere una poda de la red respecto al modelo base, y "w9" indica una iteración posterior a la "w8" del modelo base.

El entrenamiento se asocia a los datasets Tonic/unified-drone-acoustic-cuas-v2 y Tonic/unified-drone-acoustic-cuas-v2p1, orientados a detección acústica de drones en contextos c-UAS. No se especifican el número de tokens, la composición exacta del dataset, ni si hubo RLHF/DPO (conceptos propios de modelos de lenguaje y no directamente aplicables a este clasificador). Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de audio para detección de drones (drone detection) en escenarios acústicos.
- Detección de activación acústica (acoustic wake), es decir, identificación de eventos sonoros que activan el sistema.
- Clasificación de sonido combinada con la detección de wake, según la tarea declarada "Drone wake detection + sound classification".
- Despliegue en edge: exportación a ONNX y TFLite, con tags explícitos para ESP32 y edge-ai.
- Inferencia mediante ONNX Runtime (librería declarada en Hugging Face).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; no es un modelo de lenguaje.

## Casos de uso

- Vigilancia anti-dron en perímetros críticos: el modelo se usaría como clasificador acústico en sensores distribuidos para detectar la presencia de drones por su firma sonora, aprovechando su orientación a edge para desplegarse en nodos de bajo consumo.
- Activación por wake acústico en dispositivos empotrados: gracias a la detección de wake, el modelo puede mantener un modo de bajo consumo y activar el sistema completo solo cuando detecta un evento sonoro relevante, reduciendo el gasto energético.
- Despliegue en microcontroladores tipo ESP32: los tags esp32 y tflite indican que puede integrarse en firmware de dispositivos con recursos muy limitados para monitorización acústica continua.
- Monitorización de seguridad en infraestructuras (aeropuertos, plantas industriales): clasificación de sonidos ambientales para distinguir drones de otras fuentes acústicas y generar alertas.
- Integración en pipelines de ONNX Runtime: uso en servidores o gateways que ya emplean ONNX Runtime para inferencia de audio en tiempo real.
- Investigación en c-UAS: el modelo sirve como componente de referencia para experimentos de detección acústica de drones con datasets unificados, permitiendo comparar variantes podadas frente al modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| unified_val_F1 | Tonic/unified-drone-acoustic-cuas-v2p1 (windows_5s validation) | 0.9957 |
| wake_duty_cycle | Tonic/unified-drone-acoustic-cuas-v2p1 (windows_5s validation) | 0.698 |
| heldout_wake_F1 | Tonic/unified-drone-acoustic-cuas-v2p1 (windows_5s validation) | 0.5 |

No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros no aplican a esta tarea).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parámetros ni tamaño de pesos).
- GPU recomendadas: no disponible; por su orientación edge, probablemente no requiere GPU dedicada, pero no se confirma en la información.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime y TFLite; posible despliegue en ESP32 según los tags.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base declarado es Tonic/detectonic-0.2.0-KTA-w8-multih-i224, que podría servir como referencia interna de la familia, pero no se ofrecen sus métricas ni especificaciones para una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| detectonic-2-KTA-w9-prune-i224 | no disponible | no aplica | F1 0.9957 (val unificada) | apache-2.0 | gated |
| Tonic/detectonic-0.2.0-KTA-w8-multih-i224 (base) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Métricas no verificadas: los resultados del model-index están marcados como verified: false y provienen del propio autor.
- El F1 en wake held-out es de 0.5, notablemente inferior al F1 de validación unificada (0.9957), lo que sugiere posible sobreajuste o baja generalización en escenarios de wake no vistos.
- No se documentan sesgos conocidos, pero al ser un clasificador acústico puede verse afectado por condiciones de ruido, tipo de dron y entorno no representados en el dataset de entrenamiento.
- Riesgo de falsos positivos/negativos en entornos acústicos complejos; no se aportan datos de robustez.
- No se especifican limitaciones de idioma (no aplica directamente) ni de contexto.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse.
- No se dispone de información sobre parámetros, arquitectura ni requisitos de hardware, lo que dificulta evaluar su idoneidad para producción.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-2-KTA-w9-prune-i224
- Modelo base: https://huggingface.co/Tonic/detectonic-0.2.0-KTA-w8-multih-i224
- Dataset de validación: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas-v2p1
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas-v2
- No se han encontrado papers, blogs, repositorios o demos adicionales en la búsqueda web proporcionada.
