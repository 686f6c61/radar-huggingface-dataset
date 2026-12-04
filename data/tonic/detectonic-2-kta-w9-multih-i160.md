# Tonic/detectonic-2-KTA-w9-multih-i160

## Resumen

Detectonic-2-KTA-w9-multih-i160 es un clasificador de audio de muy baja complejidad orientado a la deteccion acustica de drones en el contexto de sistemas anti-UAS (c-UAS). Lo desarrolla el usuario Tonic y se publica como un modelo derivado (fine-tune cuantizado) del checkpoint Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7, que a su vez parte de una arquitectura tipo SqueezeNet 1.1 adaptada a audio. El modelo se distribuye en formato ONNX y TFLite, lo que indica que su destino son dispositivos de borde (edge AI), incluidos microcontroladores de la familia ESP32, y no la inferencia en servidores con GPU.

La tarea declarada combina dos funciones: deteccion de activacion (wake) para el sonido de dron y clasificacion de la senal acustica una vez activada. El identificador "w9" sugiere una ventana de analisis de 9 unidades (probablemente ventanas de audio de corta duracion) e "i160" un tamano de entrada de 160, aunque la model card no explicita estas convenciones. El modelo esta entrenado sobre los datasets Tonic/unified-drone-acoustic-cuas-v2 y Tonic/unified-drone-acoustic-cuas-v2p1.

Es relevante ahora porque propone un enfoque de deteccion acustica de bajo coste computacional y desplegable en hardware embebido, un nicho donde los modelos de audio de gran tamano no son viables. El acceso esta restringido (gated) y requiere aceptar las condiciones en Hugging Face. El repositorio ocupa 0.0 GB, lo que confirma un modelo de muy pocos parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SqueezeNet 1.1 adaptada a clasificacion de audio (derivada de detectonic-0.1.1-KTA-w3-squeezenet1_1-s7) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio por ventanas, no de texto) |
| Tipos de cuantizacion | pesos cuantizados (el modelo base lleva la etiqueta "quantized"); precision exacta no disponible |
| Idiomas soportados | no disponible (clasificacion acustica, no linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX y TFLite (libreria onnxruntime) |
| Ventana de audio | "w9" en el nombre; duracion exacta no disponible |
| Tamano de entrada | "i160" en el nombre; interpretacion no confirmada |
| Dataset de entrenamiento | Tonic/unified-drone-acoustic-cuas-v2, Tonic/unified-drone-acoustic-cuas-v2p1 |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura de partida es SqueezeNet 1.1, una CNN compacta disenada originalmente para vision y aqui reaprovechada para clasificacion de audio, presumiblemente sobre representaciones tiempo-frecuencia (espectrogramas o mel-espectrogramas). El modelo es un fine-tune cuantizado del checkpoint detectonic-0.1.1-KTA-w3-squeezenet1_1-s7, y su nombre incorpora la variante "w9" y "multih", lo que apunta a una configuracion de ventana y a un esquema multi-cabecera (deteccion de activacion y clasificacion simultaneas).

No se dispone de informacion sobre el numero de tokens o muestras de audio de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de aumento de datos, destilacion o ajuste fino con refuerzo. La model card no detalla el proceso de cuantizacion (post-entrenamiento o aware de cuantizacion) ni la precision resultante (int8, int16, etc.). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, que no aplican a este tipo de modelo.

## Capacidades

- Clasificacion de audio binaria/multiclase orientada a la deteccion de drones (presencia/ausencia y categoria de sonido).
- Deteccion de activacion (wake) para disparar el procesamiento de clasificacion solo cuando se detecta un evento acustico relevante.
- Funcionamiento en dispositivos de borde: exportacion a ONNX y TFLite, compatible con microcontroladores ESP32 segun las etiquetas del repositorio.
- Inferencia de baja latencia sobre ventanas cortas de audio (configuracion "w9").
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de capacidades multilingues, vision, audio generativo ni modo de razonamiento extendido.
- Capacidad multietiqueta/multi-cabecera segun el sufijo "multih" del nombre.

## Casos de uso

- Vigilancia perimetral anti-dron en infraestructuras criticas: el modelo se ejecutaria en nodos acusticos distribuidos para detectar la aproximacion de UAV y activar protocolos de respuesta, gracias a su bajo consumo y despliegue en ESP32.
- Deteccion de activacion en sistemas de bajo consumo: la cabeza de wake permite mantener el dispositivo en modo dormido y despertar solo ante sonidos candidatos, reduciendo el consumo energetico en despliegues con bateria.
- Monitorizacion de ruido en aeropuertos y zonas urbanas: clasificacion continua de eventos acusticos para distinguir drones de otras fuentes sonoras y generar alertas.
- Seguridad en eventos multitudinarios: despliegue de sensores acusticos de bajo coste en recintos para detectar UAV no autorizados sin depender de radar o vision.
- Investigacion en c-UAS: modelo de referencia ligero para comparar tecnicas de deteccion acustica y servir de baseline en experimentos con datasets unificados.
- Prototipado rapido en hardware embebido: al estar en ONNX y TFLite, se integra en pipelines de microcontroladores y placas de bajo consumo para validar ideas antes de invertir en modelos mayores.
- Filtrado previo en sistemas multimodales: usar la salida de wake como disparador de un clasificador o modelo de vision mas costoso en un pipeline en cascada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| unified_val_F1 | Tonic/unified-drone-acoustic-cuas-v2p1 (windows_5s validation) | 0.9957 |
| wake_duty_cycle | Tonic/unified-drone-acoustic-cuas-v2p1 (windows_5s validation) | 0.6885 |
| heldout_wake_F1 | Tonic/unified-drone-acoustic-cuas-v2p1 (windows_5s validation) | 0 |

El F1 de validacion unificado es muy alto (0.9957), pero el F1 en el conjunto de activacion reservado (heldout_wake_F1) es 0, lo que indica una generalizacion nula en esa subtarea y debe interpretarse con cautela. El wake_duty_cycle de 0.6885 refleja la proporcion de tiempo en que la cabeza de activacion permanece activa.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamano del repositorio (0.0 GB) y la arquitectura SqueezeNet, el modelo es de muy pocos parametros y no requiere GPU dedicada.
- GPU recomendadas: ninguna imprescindible; puede ejecutarse en CPU, microcontroladores y aceleradores de borde.
- Cabe en GPU de consumo: si, en cualquier GPU moderna e incluso en CPU; el objetivo real es hardware embebido (ESP32, placas ARM Cortex-M).
- Opciones de despliegue: ONNX Runtime, TFLite (TensorFlow Lite Micro para microcontroladores), y conversiones a otros runtimes de borde.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran de la plataforma y de la ventana de audio.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La comparativa con alternativas de deteccion acustica de drones (por ejemplo, clasificadores CNN sobre mel-espectrogramas o modelos de audio preentrenados como YAMNet o PANNs) no puede establecerse con rigor sin resultados publicados del autor en las mismas condiciones.

| Modelo | Parametros | Contexto/ventana | F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| detectonic-2-KTA-w9-multih-i160 | no disponible (muy bajo) | ventana "w9" | 0.9957 (val unificado) | apache-2.0 | gated en HF |
| Alternativas acusticas c-UAS | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El heldout_wake_F1 es 0, lo que sugiere que la cabeza de activacion no generaliza a datos no vistos; no debe asumirse un rendimiento robusto en produccion sin validacion propia.
- Los resultados del model-index estan marcados como no verificados y proceden del propio autor.
- No hay informacion sobre sesgos acusticos: el modelo puede comportarse mal ante ruidos de fondo, condiciones meteorologicas o tipos de dron no representados en el dataset.
- Riesgo de falsos positivos y negativos en entornos con sonidos similares (helicopteros, motos, cortacéspedes); requiere calibracion por umbral.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural ni tool calling.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia apache-2.0 permite uso comercial, pero el uso en sistemas de seguridad y vigilancia puede estar sujeto a normativa local sobre privacidad y escucha ambiental.
- El repositorio no incluye documentacion sobre cuantizacion, precision ni proceso de entrenamiento, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-2-KTA-w9-multih-i160
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas-v2
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas-v2p1
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web realizada.
