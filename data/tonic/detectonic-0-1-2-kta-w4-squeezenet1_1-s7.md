# Tonic/detectonic-0.1.2-KTA-w4-squeezenet1_1-s7

## Resumen

Detectonic 0.1.2 KTA w4 squeezenet1_1 s7 es un modelo de clasificacion de audio especializado en la deteccion de drones y en la clasificacion de sonidos asociados a sistemas aereos no tripulados (C-UAS, counter-UAS). Lo desarrolla el usuario Tonic y se distribuye como un artefacto ONNX pensado para inferencia en el borde (edge AI), no como un modelo generativo de lenguaje. Su tarea principal es la deteccion de "wake" acustico, es decir, identificar de forma temprana la presencia de un dron a partir de ventanas de audio de 5 segundos.

El modelo se construye sobre una arquitectura de tipo CNN ligera basada en SqueezeNet 1.1, adaptada a clasificacion de audio, y se publica en formato ONNX para su ejecucion con onnxruntime. La version 0.1.2 parte del modelo 0.1.1 (KTA w3) y aplica una cuantizacion de pesos de 4 bits (w4) con un esquema "gated" de acceso restringido en Hugging Face. El sufijo s7 corresponde a una variante de semilla o configuracion interna del autor.

Es relevante ahora porque aborda un caso de uso concreto y de creciente demanda: la vigilancia acustica pasiva de bajo consumo para deteccion de drones en entornos civiles y de defensa. Su diseno prioriza el ciclo de trabajo (duty cycle) y la eficiencia energetica sobre la precision bruta en clasificacion, lo que encaja con despliegues en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ligera basada en SqueezeNet 1.1, adaptada a clasificacion de audio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (ventanas de audio de 5 s) |
| Tipos de cuantizacion | pesos de 4 bits (w4), esquema "gated" |
| Idiomas soportados | no disponible (modelo acustico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecucion con onnxruntime) |

## Arquitectura y entrenamiento

La arquitectura se apoya en SqueezeNet 1.1, una red convolucional compacta disenada para minimizar el numero de parametros mediante modulos fire (convoluciones 1x1 seguidas de convoluciones 1x1 y 3x3 expandidas). En esta variante se emplea como extractor sobre representaciones de audio y se entrena para dos tareas acopladas: deteccion de wake (presencia temprana de dron) y clasificacion de sonidos. El modelo base declarado es Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7, sobre el que se aplica la cuantizacion w4.

El entrenamiento utiliza el dataset Tonic/unified-drone-acoustic-cuas, con validacion sobre la particion "windows_5s". No se dispone de informacion publica sobre el numero de tokens o muestras, la composicion exacta del dataset, ni sobre el uso de tecnicas de refuerzo o ajuste fino especificas. La innovacion destacable es la combinacion de un backbone CNN de bajo coste con cuantizacion agresiva a 4 bits y un esquema de acceso "gated", orientado a despliegues de inferencia en el borde con requisitos estrictos de energia.

## Capacidades

- Clasificacion de audio binaria y multiclase orientada a deteccion de drones.
- Deteccion de "wake" acustico sobre ventanas de audio de 5 segundos.
- Clasificacion de sonidos asociados a sistemas aereos no tripulados (C-UAS).
- Inferencia en el borde mediante onnxruntime, con pesos cuantizados a 4 bits.
- Operacion de bajo consumo, optimizada para el ciclo de trabajo (duty cycle) del detector.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No dispone de tool calling ni de capacidades de agente.
- No es un modelo multilingue; procesa senal acustica, no lenguaje.

## Casos de uso

- Vigilancia acustica perimetral: el modelo se ejecuta en nodos de sensores con microfonos para detectar la aproximacion de drones en tiempo real, aprovechando su bajo coste computacional y su cuantizacion a 4 bits para operar en dispositivos alimentados por bateria.
- Deteccion temprana en infraestructuras criticas: despliegue en aeropuertos, plantas industriales o instalaciones energeticas para activar alertas cuando se detecta un patron acustico de dron, reduciendo falsos positivos mediante la clasificacion de sonidos.
- Sistemas C-UAS de bajo consumo: integracion como primera etapa de un pipeline de contramedidas, donde el modelo actua como filtro de "wake" que activa sensores mas costosos (radar, vision) solo cuando hay indicios acusticos.
- Monitorizacion de espacios urbanos: instalacion en farolas o mobiliario urbano con microfonos para recoger estadisticas de trafico de drones y apoyar la gestion del espacio aereo.
- Investigacion en bioacustica y ruido ambiental: uso del clasificador para etiquetar grabaciones de campo y separar eventos de dron de otras fuentes sonoras, con la ventaja de un modelo ONNX ligero que se ejecuta en portatiles sin GPU.
- Prototipado rapido en entornos embebidos: al estar en ONNX y cuantizado a 4 bits, permite validar pipelines de deteccion acustica en Raspberry Pi, Jetson Nano o microcontroladores con acelerador, antes de invertir en hardware especializado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Verificado |
|---|---|---|
| unified_val_F1 | 0.9948 | No |
| wake_duty_cycle | 0.6508 | No |
| heldout_wake_F1 | 0 | No |

El valor de heldout_wake_F1 igual a 0 indica que el modelo no generaliza la deteccion de wake en el conjunto de validacion reservado, un caveat importante que debe contrastarse con el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un modelo SqueezeNet 1.1 cuantizado a 4 bits ocupa del orden de pocos megabytes, por lo que puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU con onnxruntime. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) acelera la inferencia pero no es necesaria.
- Cabe en GPU consumer: si, y tambien en dispositivos de borde sin GPU dedicada.
- Opciones de despliegue: onnxruntime (CPU o GPU), integracion en pipelines de audio en Python, C++ o Rust mediante la API de ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware y del tamano de las ventanas de audio.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La comparativa con alternativas de deteccion acustica de drones (por ejemplo, clasificadores basados en YAMNet, PANNs o CNN personalizadas) no puede elaborarse con datos verificables en esta ficha.

## Limitaciones y advertencias

- El acceso al modelo es restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- El valor heldout_wake_F1 es 0, lo que sugiere una ausencia total de generalizacion en el conjunto de validacion reservado; debe validarse antes de cualquier uso en produccion.
- La cuantizacion a 4 bits puede degradar la precision respecto al modelo base de 3 bits; no se han publicado comparativas directas.
- No se dispone de informacion sobre sesgos acusticos, condiciones de ruido, ni diversidad de entornos en el dataset de entrenamiento.
- Riesgo de falsos positivos y negativos en entornos con ruido urbano, viento o fuentes sonoras similares a un dron.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales definidas por el autor.
- No es un modelo de lenguaje: no debe emplearse para tareas de texto, codigo o razonamiento.
- El repositorio tiene un tamano de 0.0 GB y 0 descargas, lo que indica que es un artefacto reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.2-KTA-w4-squeezenet1_1-s7
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- ONNX Runtime: https://onnxruntime.ai/
- SqueezeNet (referencia): https://arxiv.org/abs/1602.07360
