# Tonic/detectonic-0.1.2-KTA-w4-mobilenet_v2_x0_5-s7-i224

## Resumen

Detectonic 0.1.2 (variante KTA-w4) es un clasificador de audio de muy baja complejidad diseñado para la detección de drones y la activación de sistemas de alerta acústica en dispositivos de borde. Lo publica el usuario Tonic en Hugging Face bajo licencia Apache 2.0, y deriva del modelo base `Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7` mediante un proceso de cuantización y sustitución de la red troncal por una MobileNetV2 con factor de anchura 0,5. El resultado es un modelo de huella mínima orientado a su ejecución en microcontroladores como el ESP32, con formatos ONNX y TFLite.

El modelo aborda un problema concreto: la detección temprana de drones (C-UAS, counter-unmanned aerial systems) a partir de señales acústicas, combinando una etapa de "wake" de bajo consumo con una clasificación posterior de sonido. La nomenclatura del identificador indica la configuración: ventana de 7 segundos, entrada de 224 muestras o píxeles de espectrograma, y cuantización de pesos a 4 bits (w4). El repositorio es de acceso restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de descargar los pesos.

Su relevancia radica en la combinación de latencia declarada baja en hardware muy limitado y un F1 agregado muy alto en validación, aunque con un caveat importante: el F1 en el conjunto de wake mantenido aparte es 0, lo que sugiere un fallo de generalización en esa etapa concreta. Es, por tanto, un modelo de interés para investigación en edge AI y vigilancia acústica, no un componente listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (MobileNetV2 con factor de anchura 0,5) sobre representación acústica; pipeline de dos etapas wake + clasificación |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 7 s (s7) con entrada de 224 |
| Tipos de cuantizacion | Pesos a 4 bits (w4); exportación a ONNX y TFLite |
| Idiomas soportados | no disponible (modelo de audio, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime), TFLite |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional ligera basada en MobileNetV2 con factor de anchura 0,5, sustituyendo a la SqueezeNet 1.1 del modelo base 0.1.1. El pipeline se organiza en dos etapas: una primera de activación (wake) de muy bajo consumo, pensada para permanecer a la escucha en el dispositivo, y una segunda de clasificación de sonido que se ejecuta solo cuando la etapa de wake dispara. La entrada se procesa en ventanas de 7 segundos con resolución 224, y los pesos se cuantizan a 4 bits para reducir el espacio y el coste computacional en el ESP32.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición exacta del dataset `Tonic/unified-drone-acoustic-cuas`, ni sobre si se aplicaron técnicas de aumento de datos, destilación o ajuste fino con refuerzo. La model card no documenta el proceso de entrenamiento más allá de la referencia al modelo base y al dataset unificado. La innovación principal declarada es la combinación de cuantización agresiva a 4 bits con una red troncal moderna y ligera, manteniendo un pipeline de dos etapas optimizado para microcontroladores.

## Capacidades

- Clasificación de audio orientada a la detección de drones (drone detection) en entornos acústicos.
- Etapa de activación (wake) de bajo consumo para despertar el sistema ante sonidos de interés.
- Clasificación de sonido posterior una vez activada la etapa de wake.
- Ejecución en dispositivos de borde: exportación a ONNX y TFLite, compatible con onnxruntime.
- Orientado a microcontroladores (ESP32) y sistemas C-UAS de bajo coste.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de capacidades multilingües ni de visión; el dominio es exclusivamente acústico.
- No se documenta modo thinking ni otras capacidades especiales.

## Casos de uso

- Vigilancia acústica perimetral de bajo coste: desplegar el modelo en nodos ESP32 distribuidos alrededor de una instalación para detectar la aproximación de drones y disparar alertas, aprovechando la etapa de wake de bajo consumo y la latencia declarada de 4,8 s en ESP32 S3.
- Sistemas C-UAS en infraestructuras críticas: integrar el clasificador como primera línea de detección en aeropuertos, plantas industriales o recintos penitenciarios, filtrando falsos positivos antes de activar contramedidas más costosas.
- Investigación en edge AI: usar el modelo como referencia para estudiar el impacto de la cuantización a 4 bits y la sustitución de red troncal en tareas de clasificación acústica sobre microcontroladores.
- Prototipado rápido de sensores acústicos: al estar en ONNX y TFLite, permite iterar sobre hardware de consumo y placas de desarrollo sin reentrenar desde cero.
- Monitorización de fauna y ruido ambiental: adaptar el pipeline de dos etapas a la detección de eventos sonoros concretos en despliegues de campo con energía limitada.
- Educación y demostraciones de C-UAS: servir como ejemplo didáctico de un pipeline completo de detección acústica con restricciones reales de memoria y cómputo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Verificado |
|---|---|---|
| unified_val_F1 | 0,9983 | No |
| wake_duty_cycle | 0,6488 | No |
| heldout_wake_F1 | 0 | No |
| latency_ms_esp32_s31 | 4800,1 | No |

El F1 agregado en validación es muy alto, pero el F1 en el conjunto de wake mantenido aparte es 0, lo que indica que la etapa de activación no generaliza fuera de los datos de validación estándar. El ciclo de trabajo de wake es del 64,88 %, y la latencia medida en ESP32 S3 es de aproximadamente 4,8 segundos por inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecución en CPU y microcontroladores, no en GPU.
- GPU recomendadas: no aplica para el caso de uso objetivo; para entrenamiento o evaluación en lote podría usarse cualquier GPU consumer, pero no se documenta.
- Cabe en GPU de consumo: sí, con holgura, dado el tamaño reducido del repositorio (0,0 GB) y la cuantización a 4 bits.
- Opciones de despliegue: onnxruntime, TFLite, y entornos de microcontrolador compatibles con TFLite Micro (ESP32).
- Latencia y throughput: latencia declarada de 4800,1 ms en ESP32 S3; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| detectonic-0.1.2-KTA-w4 (este) | no disponible | 7 s, entrada 224 | F1 val 0,9983; F1 wake heldout 0 | Apache 2.0 | Gated en HF |
| detectonic-0.1.1-KTA-w3 (base) | no disponible | 7 s | no disponible | Apache 2.0 | HF |
| SqueezeNet 1.1 (referencia genérica) | ~1,24 M | no aplica | no disponible para esta tarea | BSD | Público |

No se dispone de información sobre otros clasificadores acústicos de detección de drones comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El F1 en el conjunto de wake mantenido aparte es 0, lo que indica un fallo grave de generalización en la etapa de activación; no debe desplegarse en producción sin revalidar con datos propios.
- Los resultados de benchmarks no están verificados por un tercero y proceden del propio autor.
- El acceso al modelo es restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso automatizado en pipelines.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución.
- Modelo de dominio muy específico (detección acústica de drones); no es un modelo generativo ni sirve para tareas de texto, código o visión.
- Riesgo de falsos positivos y negativos en entornos con ruido acústico variable; no se documentan sesgos ni condiciones de entrenamiento.
- La latencia de 4,8 s en ESP32 S3 puede ser excesiva para aplicaciones de reacción rápida.
- No se documentan idiomas ni capacidades multilingües; el modelo no procesa lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.2-KTA-w4-mobilenet_v2_x0_5-s7-i224
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado papers, blogs o repositorios adicionales en la búsqueda web proporcionada.
