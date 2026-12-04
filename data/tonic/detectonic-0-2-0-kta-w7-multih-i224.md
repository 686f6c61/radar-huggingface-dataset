# Tonic/detectonic-0.2.0-KTA-w7-multih-i224

## Resumen

Detectonic 0.2.0 (variante KTA-w7-multih-i224) es un modelo de clasificación de audio orientado a la detección acústica de drones en el contexto de sistemas C-UAS (counter-unmanned aircraft systems). Lo desarrolla Tonic y se publica bajo licencia Apache 2.0 con acceso restringido (gated) en Hugging Face. El modelo parte del checkpoint Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7, lo que sugiere una arquitectura derivada de SqueezeNet 1.1 adaptada a la clasificación de audio, y se distribuye en formatos ONNX y TFLite para despliegue en dispositivos de borde.

La propuesta del modelo es doble: por un lado, actúa como clasificador de sonido (pipeline audio-classification) y, por otro, incorpora un mecanismo de "wake" acústico, es decir, una etapa ligera que decide cuándo activar el clasificador completo. La variante w7 hace referencia a una ventana de análisis de 7 (probablemente segundos, dado que el dataset de validación se denomina windows_5s) y multih a un esquema multi-cabecera o multi-horizonte. El sufijo i224 apunta a una entrada de 224, típica de los modelos de visión reutilizados para espectrogramas.

Es relevante ahora porque los sistemas anti-drone de bajo coste necesitan inferencia en el propio dispositivo (edge-ai, ESP32, onnxruntime, tflite) con consumo energético mínimo. El modelo declara un F1 de 0,9977 en validación unificada, aunque el propio autor no lo verifica y el F1 en el conjunto held-out de wake es 0, lo que exige cautela antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de SqueezeNet 1.1 (base_model: detectonic-0.1.1-KTA-w3-squeezenet1_1-s7); clasificador de audio con etapa de wake |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio w7, dataset de validacion windows_5s) |
| Tipos de cuantizacion | no disponible (el nombre indica w7; el modelo base es una version cuantizada) |
| Idiomas soportados | no disponible (modelo de audio, no linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX, TFLite (libreria onnxruntime) |

## Arquitectura y entrenamiento

La arquitectura se apoya en SqueezeNet 1.1, una CNN compacta disenada originalmente para vision y reutilizada aqui sobre representaciones tiempo-frecuencia del audio. El nombre del checkpoint base (squeezenet1_1-s7) confirma esa procedencia, y el sufijo i224 sugiere entradas de 224x224, coherentes con espectrogramas tipo imagen. La variante multih apunta a multiples cabeceras de salida, probablemente una para la tarea de wake y otra para la clasificacion de clases de sonido, mientras que w7 define el tamano de la ventana de analisis.

El entrenamiento se realizo sobre el dataset Tonic/unified-drone-acoustic-cuas-v2, un corpus unificado de audio acustico para C-UAS. No se dispone de informacion sobre el numero de tokens o muestras, la composicion exacta del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o aumento de datos especifico. La model card no detalla el procedimiento de destilacion o cuantizacion que lleva del base_model al checkpoint actual, aunque la etiqueta base_model:quantized indica que se partio de una version cuantizada.

## Capacidades

- Clasificacion de audio para deteccion de drones (pipeline audio-classification).
- Etapa de wake acustico: decide cuando activar el clasificador completo, reduciendo consumo.
- Salida multi-cabecera (multih): wake y clasificacion en un mismo modelo.
- Despliegue en dispositivos de borde: exportacion a ONNX y TFLite, con runtime onnxruntime.
- Orientado a microcontroladores y SoCs de bajo consumo (tag esp32).
- No dispone de generacion de texto, razonamiento, codigo ni vision en el sentido de los LLM.
- No se documenta soporte de tool calling ni de agentes multi-paso.
- Capacidades multilingues: no aplica (modelo acustico, no linguistico).

## Casos de uso

- Vigilancia perimetral anti-drone en infraestructuras criticas: el modelo se ejecuta en un nodo de borde con microfono y clasifica ventanas de audio para alertar de la presencia de drones, gracias a su formato TFLite y su bajo coste computacional.
- Deteccion en interiores con ESP32: la etapa de wake permite mantener el microcontrolador en modo de bajo consumo y solo activar el clasificador cuando se detecta un patron acustico candidato.
- Sensores distribuidos en red: al ser un modelo compacto derivado de SqueezeNet, puede replicarse en decenas de nodos con presupuesto energetico limitado y agregar alertas en un servidor central.
- Filtrado previo en pipelines de seguridad: se usa como primera etapa para descartar audio irrelevante antes de enviar fragmentos a un modelo mas pesado en la nube.
- Monitorizacion de zonas aeroportuarias o industriales: clasificacion continua de audio ambiente para distinguir drones de ruido de fondo (trafico, maquinaria, viento).
- Investigacion en C-UAS: punto de partida reproducible (ONNX/TFLite, dataset publico) para comparar tecnicas de deteccion acustica en entornos de borde.
- Prototipado rapido en wearables o dispositivos IoT: la exportacion a TFLite permite integrar el modelo en aplicaciones moviles o firmware sin infraestructura GPU.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| unified_val_F1 | windows_5s validation (Tonic/unified-drone-acoustic-cuas-v2) | 0,9977 |
| wake_duty_cycle | windows_5s validation | 0,6917 |
| heldout_wake_F1 | windows_5s validation | 0 |

El contraste entre un F1 unificado de 0,9977 y un F1 held-out de wake de 0 es el dato mas relevante: sugiere que el rendimiento en el conjunto de validacion no se generaliza al conjunto reservado para la tarea de wake. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el origen SqueezeNet y los formatos ONNX/TFLite, se espera un modelo de pocos MB apto para CPU.
- GPU recomendadas: no disponible; el modelo esta pensado para edge, no para GPU de datacenter.
- Cabe en GPU de consumo: previsiblemente si, aunque no se documenta; el objetivo declarado es ESP32 y dispositivos de borde.
- Opciones de despliegue: onnxruntime (libreria declarada), TFLite (formato disponible), y potencialmente runtimes de microcontrolador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion acustica de drones ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El F1 held-out de wake es 0 segun el propio model-index, lo que indica una posible falta de generalizacion de la etapa de wake a datos no vistos.
- El F1 unificado de 0,9977 no esta verificado por un tercero y procede del mismo autor.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Modelo acustico: no procesa texto ni lenguaje, por lo que no debe evaluarse con metricas de LLM.
- No se documentan sesgos, composicion del dataset ni condiciones acusticas de entrenamiento (ruido, distancia, tipo de dron), lo que limita evaluar su robustez en campo.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validacion independiente desaconseja producción sin una evaluacion propia en el entorno objetivo.
- El repositorio figura con 0.0 GB, lo que puede indicar que los pesos no estan publicados o que el tamano no se ha indexado correctamente; conviene verificar antes de integrarlo.
- Riesgo de falsos positivos y negativos en entornos con ruido acustico intenso no cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.2.0-KTA-w7-multih-i224
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas-v2
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo (los resultados devueltos corresponden a entidades no relacionadas).
