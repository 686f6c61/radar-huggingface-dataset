# Tonic/detectonic-0.2.0-KTA-w6-AIMD-i224

## Resumen

Detectonic 0.2.0 es un modelo de clasificación de audio orientado a la detección acústica de drones y a la activación de wake words, desarrollado por el autor Tonic y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo derivado de la familia Detectonic, concretamente de la versión 0.1.1-KTA-w3-squeezenet1_1-s7, sobre la que se ha aplicado un proceso de cuantización y una arquitectura de detección con activación selectiva (AIMD, *additive increase multiplicative decrease*) pensada para ejecución en dispositivos de borde como ESP32.

El modelo resuelve el problema de la detección temprana de drones en entornos de seguridad (C-UAS, *counter-unmanned aircraft systems*) mediante clasificación de audio en ventanas de 5 segundos. Su diseño prioriza la eficiencia energética: incorpora un mecanismo de *wake* que reduce el ciclo de trabajo de inferencia al 63,28 % en validación, lo que permite desplegarlo en hardware de muy bajas prestaciones. La etiqueta `w6` indica la configuración de ventana y la `i224` hace referencia al tamaño de entrada de 224, coherente con la arquitectura base SqueezeNet 1.1.

La relevancia actual del modelo reside en su enfoque *edge-first*: exportación a ONNX y TFLite, ejecución vía onnxruntime y compatibilidad con microcontroladores, algo poco habitual en modelos de clasificación de audio. El acceso está restringido (gated) y requiere aceptar las condiciones en Hugging Face. No se dispone de información sobre idiomas soportados ni de resultados verificados por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo SqueezeNet 1.1 (heredada del modelo base) con cabecera de detección/wake; no disponible el detalle exacto de la capa AIMD |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de audio; ventanas de 5 s) |
| Tipos de cuantizacion | cuantización aplicada respecto al modelo base (etiqueta `quantized`); no se detalla el esquema exacto (probablemente int8 para TFLite/ONNX) |
| Idiomas soportados | no disponible (modelo de audio, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y TFLite (librería onnxruntime) |

## Arquitectura y entrenamiento

El modelo parte de `Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7`, una red convolucional SqueezeNet 1.1 adaptada a clasificación de audio. La versión 0.2.0 incorpora una capa de decisión basada en AIMD (incremento aditivo y decremento multiplicativo), un esquema de control de congestión clásico en redes que aquí se reutiliza como política de activación: el modelo decide cuándo "despertar" y ejecutar la clasificación completa, reduciendo el consumo medio. El sufijo `w6` probablemente identifica la configuración de ventana o del umbral de wake, e `i224` el tamaño de entrada de 224.

El entrenamiento se realizó sobre el dataset `Tonic/unified-drone-acoustic-cuas`, un corpus unificado de audio para sistemas C-UAS. No se especifican en la información disponible el número de horas de audio, la composición exacta del dataset, ni si se aplicaron técnicas de aumento de datos o ajuste fino con RLHF (no aplicable en clasificación de audio). La innovación técnica destacable es la combinación de cuantización para despliegue en microcontroladores (ESP32) con un mecanismo de activación selectiva que reduce el ciclo de trabajo de inferencia.

## Capacidades

- Clasificación de audio en ventanas de 5 segundos para detección de drones.
- Detección de *wake* (activación) previa a la clasificación completa, con ciclo de trabajo reducido.
- Clasificación de sonidos asociados a drones en entornos C-UAS.
- Ejecución en dispositivos de borde: exportación a ONNX y TFLite, compatible con onnxruntime.
- Orientado a microcontroladores y hardware de bajas prestaciones (etiqueta `esp32`).
- No se documentan capacidades de tool calling, agentes, generación de texto, visión ni multilingüismo (no aplicables a este tipo de modelo).

## Casos de uso

- Vigilancia perimetral antirrobótica: el modelo se ejecuta en un nodo ESP32 con micrófono y clasifica audio en ventanas de 5 s para alertar de la presencia de drones cerca de infraestructuras críticas, aprovechando el bajo ciclo de trabajo para operar con batería.
- Detección de drones en aeropuertos y zonas restringidas: integrado en sensores acústicos distribuidos que envían únicamente alertas cuando el *wake* se activa, reduciendo el ancho de banda y el consumo frente a un análisis continuo.
- Monitorización de perímetros industriales: despliegue en pasarelas edge con onnxruntime para clasificar sonidos y discriminar drones de ruido ambiental, con umbral de activación ajustable.
- Seguridad en eventos multitudinarios: sensores acústicos de bajo coste que alertan de vuelos no autorizados en tiempo real sin necesidad de infraestructura de GPU.
- Investigación en C-UAS: modelo de referencia ligero para experimentar con datasets acústicos y comparar estrategias de activación selectiva frente a clasificación continua.
- Sistemas embebidos de bajo consumo: prototipos con TFLite en microcontroladores para demostrar pipelines de detección acústica con cuantización y wake-on-sound.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por terceros):

| Metrica | Valor |
|---|---|
| unified_val_F1 (windows_5s validation) | 0,9717 |
| wake_duty_cycle | 0,6328 |
| heldout_wake_F1 | 0 |

El valor `heldout_wake_F1 = 0` indica que el modelo no generaliza la detección de wake a datos no vistos en esa partición, lo que supone una limitación importante a tener en cuenta antes de desplegarlo en producción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repo (0,0 GB) y la arquitectura SqueezeNet cuantizada, la huella es muy reducida, del orden de pocos MB.
- GPU recomendadas: no necesarias; el modelo está pensado para CPU y microcontroladores.
- Cabe en GPU de consumo: sí, aunque su objetivo es ejecución en CPU/edge.
- Opciones de despliegue: onnxruntime, TFLite, y potencialmente llama.cpp/Ollama no aplican (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles; el ciclo de trabajo de wake del 63,28 % sugiere una reducción del cómputo medio respecto a clasificación continua.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los resultados de búsqueda web no contienen referencias a modelos de detección acústica de drones ni a alternativas de la familia Detectonic. Por tanto: no disponible.

## Limitaciones y advertencias

- El F1 de wake en datos held-out es 0, lo que sugiere que el mecanismo de activación no generaliza fuera de la partición de validación; riesgo alto de falsos negativos en producción.
- Los resultados de benchmarks no están verificados por terceros (`verified: false`).
- El acceso al modelo está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones adicionales del acceso gated.
- Modelo especializado en audio de drones; no debe emplearse para otras tareas de clasificación de audio sin validación previa.
- No se documentan sesgos específicos, pero al entrenarse sobre un dataset acústico concreto puede degradarse ante condiciones de ruido, entornos o tipos de dron no representados.
- No aplica riesgo de alucinación en el sentido de modelos generativos, pero sí riesgo de falsos positivos/negativos en la clasificación.
- No se especifican idiomas ni limitaciones de contexto (no aplicables).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/detectonic-0.2.0-KTA-w6-AIMD-i224
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- Los resultados de búsqueda web no contienen enlaces relevantes al modelo (solo referencias no relacionadas a "Tonic" como marca de ropa, bebida o app médica).
