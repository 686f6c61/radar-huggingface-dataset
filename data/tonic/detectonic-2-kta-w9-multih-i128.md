# Tonic/detectonic-2-KTA-w9-multih-i128

## Resumen

detectonic-2-KTA-w9-multih-i128 es un clasificador de audio orientado a la deteccion acustica de drones y a la deteccion de palabras de activacion (wake words) en el contexto de sistemas C-UAS (counter-unmanned aerial systems). Lo desarrolla el autor Tonic y se distribuye como modelo cuantizado en formato ONNX y TFLite, pensado para ejecucion en dispositivos de borde, incluyendo microcontroladores de la familia ESP32. Deriva del modelo base `Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7`, sobre el que se ha aplicado una fase de entrenamiento adicional (etiqueta "w9") y una variante multihorizonte ("multih").

El modelo resuelve un problema muy concreto: decidir, a partir de una ventana de audio corta, si hay presencia de dron o de una senal de activacion, con un consumo computacional compatible con hardware embebido. La relevancia actual esta en la deteccion temprana de UAV en entornos con recursos limitados, donde no es viable ejecutar un modelo grande en la nube por latencia o privacidad.

No se dispone de informacion sobre el tamano de parametros, la longitud de contexto ni los idiomas soportados en la informacion proporcionada. El repositorio figura con 0 GB, lo que sugiere pesos de muy baja huella o un estado de publicacion incompleto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de SqueezeNet 1.1 segun el nombre del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificacion por ventanas de audio de 5 s en validacion) |
| Tipos de cuantizacion | no disponible (el nombre indica "i128"; el modelo se publica en ONNX y TFLite) |
| Idiomas soportados | no disponible (modelo acustico, no linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX, TFLite (runtime: onnxruntime) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna. El identificador del modelo base (`squeezenet1_1`) apunta a una red convolucional ligera tipo SqueezeNet 1.1, habitual en clasificacion de audio por su bajo coste computacional. El sufijo `w9` indica una etapa o version de entrenamiento posterior a la `w3` del modelo base, y `multih` sugiere una variante multihorizonte, es decir, entrenada para reconocer patrones acusticos en varias escalas temporales.

El entrenamiento se realizo sobre los datasets `Tonic/unified-drone-acoustic-cuas-v2` y `Tonic/unified-drone-acoustic-cuas-v2p1`. La validacion reportada usa ventanas de 5 segundos del conjunto `windows_5s validation`. No se especifica el numero de tokens o muestras, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un clasificador acustico). Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de audio binaria o multiclase para deteccion de drones a partir de senales acusticas.
- Deteccion de palabras de activacion (acoustic wake) para activar el pipeline de escucha.
- Funcionamiento en modo "gated": el wake word activa la clasificacion completa, reduciendo el consumo energetico (duty cycle reportado del 69,7 %).
- Ejecucion en dispositivos de borde mediante ONNX Runtime y TFLite, incluido ESP32.
- Procesamiento por ventanas de audio de 5 segundos en la validacion reportada.
- No se documentan capacidades de generacion de texto, codigo, vision ni tool calling; es un modelo puramente discriminativo de audio.

## Casos de uso

- Vigilancia perimetral de bajo consumo: el modelo se ejecuta en un nodo ESP32 con microfono y clasifica continuamente el audio ambiente, activando una alerta cuando detecta firma acustica de dron.
- Deteccion temprana en infraestructuras criticas (aeropuertos, subestaciones, plantas industriales): despliegue en sensores distribuidos que reportan eventos sin enviar audio a la nube, reduciendo ancho de banda y preservando privacidad.
- Sistemas C-UAS embebidos: integracion en estaciones de contramedidas que necesitan un disparador acustico de baja latencia antes de activar sensores mas costosos (radar, RF).
- Wearables y dispositivos portatiles: el wake word acustico permite activar el resto del sistema solo cuando hay una senal relevante, alargando la bateria.
- Monitorizacion de fauna y ruido ambiental: reutilizacion del clasificador para detectar patrones acusticos especificos en grabaciones de campo con hardware de bajo coste.
- Prototipado rapido en investigacion acustica: al estar en ONNX y TFLite, se integra en pipelines de Python, C++ o microcontroladores para experimentos de clasificacion de audio sin infraestructura GPU.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| unified_val_F1 | Tonic/unified-drone-acoustic-cuas-v2p1 (windows_5s validation) | 0,9942 |
| wake_duty_cycle | Tonic/unified-drone-acoustic-cuas-v2p1 (windows_5s validation) | 0,697 |
| heldout_wake_F1 | Tonic/unified-drone-acoustic-cuas-v2p1 (windows_5s validation) | 0 |

El valor 0 en `heldout_wake_F1` es un dato relevante: indica que el modelo no generaliza la deteccion de wake word a un conjunto retenido, pese al alto F1 global. Conviene interpretarlo con cautela antes de usarlo en produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el formato (ONNX/TFLite) y el modelo base SqueezeNet, se espera un consumo de memoria muy bajo, compatible con CPU y microcontroladores.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU y edge. Cualquier GPU moderna puede ejecutarlo, pero no es su objetivo.
- Compatibilidad con GPU de consumo: si, aunque el despliegue previsto es en CPU o microcontrolador.
- Opciones de despliegue: ONNX Runtime, TensorFlow Lite, y potencialmente conversiones a otros runtimes embebidos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion acustica de drones con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El `heldout_wake_F1` reportado es 0, lo que sugiere una generalizacion nula de la deteccion de wake word fuera del conjunto de validacion; no debe asumirse robustez en dominios nuevos.
- El F1 global de 0,9942 no esta verificado por un tercero y procede del propio autor.
- Modelo de acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargarlo.
- No se documentan sesgos, pero al ser un clasificador acustico puede presentar falsos positivos ante sonidos con firma espectral similar (helicopteros, ventiladores, motores).
- Riesgo de degradacion en entornos con ruido alto o condiciones acusticas distintas a las del dataset de entrenamiento.
- No hay informacion sobre idiomas ni sobre el rango de frecuencias o tipos de microfono soportados.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de acceso del repositorio gated antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/detectonic-2-KTA-w9-multih-i128
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas-v2
- Dataset de entrenamiento (v2p1): https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas-v2p1
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web proporcionada.
