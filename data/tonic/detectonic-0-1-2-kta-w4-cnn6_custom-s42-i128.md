# Tonic/detectonic-0.1.2-KTA-w4-cnn6_custom-s42-i128

## Resumen

Detectonic 0.1.2 es un clasificador de audio de muy baja complejidad diseñado para la deteccion de drones y la activacion de sistemas de alerta acustica en dispositivos de borde. Lo publica el usuario Tonic bajo licencia Apache 2.0 y se distribuye en formatos ONNX y TFLite, pensados para ejecutarse en microcontroladores como el ESP32. El modelo deriva de la familia detectonic, concretamente del checkpoint 0.1.1-KTA-w3-squeezenet1_1-s7, del que hereda la arquitectura de destilacion y el pipeline de cuantizacion.

El modelo resuelve un problema concreto de seguridad: la deteccion temprana de drones no autorizados (C-UAS, counter-unmanned aircraft systems) mediante senales acusticas. En lugar de procesar audio continuamente, implementa un mecanismo de "wake" o activacion que solo despierta el clasificador completo cuando detecta patrones acusticos compatibles con un dron, reduciendo el consumo energetico. El sufijo del nombre indica la configuracion: cuantizacion de 4 bits (w4), backbone CNN de 6 capas personalizado, semilla 42 y entrada de 128 dimensiones.

La relevancia de este modelo radica en su orientacion a edge AI: con un duty cycle de activacion del 65% y una latencia declarada de 2407 ms en ESP32 S3, propone un compromiso entre deteccion acustica y eficiencia energetica que no es habitual en modelos de clasificacion de audio de tamano convencional. No obstante, los resultados declarados no estan verificados y el rendimiento en datos held-out de wake es nulo, lo que limita seriamente su uso en produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN personalizada de 6 capas (cnn6_custom) con mecanismo de activacion (wake) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, ventanas de 5 s) |
| Tipos de cuantizacion | w4 (4 bits), cuantizacion heredada del modelo base w3 |
| Idiomas soportados | no disponible (clasificacion acustica, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, TFLite (runtime onnxruntime) |

## Arquitectura y entrenamiento

El modelo es una red neuronal convolucional de 6 capas con un diseno personalizado, derivada del checkpoint 0.1.1-KTA-w3-squeezenet1_1-s7. La nomenclatura sugiere una destilacion desde SqueezeNet 1.1 (arquitectura ligera de 1.24M parametros en su version original) hacia una CNN mas pequena y cuantizada a 4 bits. Incluye un modulo de "wake" que actua como etapa de activacion previa a la clasificacion completa, de modo que el sistema solo ejecuta la inferencia completa cuando se detecta un patron acustico candidato. El dataset de entrenamiento es Tonic/unified-drone-acoustic-cuas, un corpus unificado de audio para sistemas C-UAS, con ventanas de validacion de 5 segundos.

No se dispone de informacion sobre el numero de tokens o muestras de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un clasificador acustico). La innovacion tecnica principal es la combinacion de cuantizacion agresiva (w4) con un mecanismo de activacion condicional que reduce el consumo energetico en reposo, orientado a despliegue en ESP32. La semilla 42 y la dimension de entrada 128 indican una configuracion reproducible, pero no se documentan detalles sobre el preprocesado de audio (tipo de espectrograma, ventana, hop length).

## Capacidades

- Clasificacion de audio binaria o multiclase para deteccion de drones en entornos acusticos.
- Mecanismo de wake o activacion: detecta la presencia de un patron acustico candidato antes de ejecutar la clasificacion completa, reduciendo el consumo.
- Inferencia en dispositivos de borde: formatos ONNX y TFLite compatibles con microcontroladores y SoCs de baja potencia.
- Procesamiento de ventanas de audio de 5 segundos.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Vigilancia perimetral con sensores acusticos de bajo coste: el modelo puede desplegarse en nodos ESP32 distribuidos que monitorizan el espacio aereo y activan una alerta cuando detectan un dron, gracias a su formato TFLite y a su mecanismo de wake de bajo consumo.
- Deteccion temprana en infraestructuras criticas (aeropuertos, plantas industriales, prisiones): el clasificador se integraria en una red de microfonos que filtran ruido ambiental y solo elevan la alerta al sistema central cuando la confianza supera un umbral, reduciendo falsos positivos mediante la etapa de wake.
- Monitorizacion de espacios protegidos y reservas naturales: dispositivos autonomos alimentados por bateria o panel solar podrian ejecutar el modelo de forma continua con un duty cycle del 65%, minimizando el impacto energetico.
- Complemento a sistemas C-UAS multi-sensor: el modelo actua como primera etapa de deteccion acustica que dispara la activacion de sensores mas costosos (radar, camaras PTZ, RF), optimizando el uso de recursos.
- Investigacion en eficiencia energetica para edge AI: sirve como referencia para estudiar el compromiso entre cuantizacion w4, latencia y precision en microcontroladores, comparando con variantes w3 o modelos base.
- Prototipado rapido de aplicaciones de audio-classification en entornos embebidos: al estar disponible en ONNX y TFLite, permite integrarse en pipelines de experimentacion con onnxruntime o TensorFlow Lite sin necesidad de reentrenamiento.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Metrica | Valor | Verificado |
|---|---|---|
| unified_val_F1 (windows_5s validation) | 0.9969 | No |
| wake_duty_cycle | 0.65 | No |
| heldout_wake_F1 | 0 | No |
| latency_ms_esp32_s31 | 2407 | No |

El valor de F1 unificado de 0.9969 en validacion contrasta con un F1 de 0 en datos held-out de wake, lo que sugiere un posible sobreajuste al conjunto de validacion o una discrepancia entre la distribucion de entrenamiento y la de evaluacion held-out. La latencia de 2407 ms en ESP32 S3 es elevada para un sistema de alerta en tiempo real y debe interpretarse en el contexto de un dispositivo de muy baja potencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo cuantizado a 4 bits y orientado a microcontroladores, su huella de memoria es muy reducida (tipicamente inferior a 1 MB en TFLite, aunque no se confirma).
- GPU recomendadas: no aplica para el caso de uso principal; el modelo esta disenado para CPU y microcontroladores. Para experimentacion en servidor, cualquier GPU consumer es suficiente.
- Compatibilidad con GPU consumer: si, aunque no es su objetivo; puede ejecutarse en cualquier GPU via onnxruntime.
- Opciones de despliegue: onnxruntime (formato ONNX), TensorFlow Lite (formato TFLite), integracion en firmware ESP32.
- Latencia y throughput estimados: latencia declarada de 2407 ms en ESP32 S3; throughput no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La busqueda web no devolvio resultados relacionados con clasificadores acusticos de drones ni con la familia detectonic. Se indica "no disponible".

## Limitaciones y advertencias

- El F1 en datos held-out de wake es 0, lo que indica que el modelo no generaliza a la tarea de activacion en datos no vistos; no es apto para produccion sin reentrenamiento o validacion adicional.
- Los benchmarks declarados no estan verificados por un tercero y presentan una discrepancia significativa entre validacion (0.9969) y held-out (0).
- La latencia de 2407 ms en ESP32 S3 puede ser excesiva para aplicaciones de alerta en tiempo real.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- No se documentan sesgos conocidos, pero al ser un clasificador acustico entrenado sobre un dataset especifico, puede tener un rendimiento deficiente en entornos con ruido no representado en el corpus.
- Riesgo de alucinacion no aplica (no es un modelo generativo), pero si de falsos positivos y falsos negativos en la deteccion.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated anade una capa de condiciones que deben revisarse.
- El modelo base es un checkpoint anterior (0.1.1) con cuantizacion w3; la variante w4 puede degradar la precision respecto a la original.
- No se especifican los idiomas ni la composicion del dataset de entrenamiento, lo que dificulta evaluar su robustez en distintos entornos acusticos.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.2-KTA-w4-cnn6_custom-s42-i128
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado papers, blogs, repositorios o demos adicionales en la busqueda web proporcionada.
