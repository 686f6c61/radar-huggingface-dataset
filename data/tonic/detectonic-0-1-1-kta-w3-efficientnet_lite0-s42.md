# Tonic/detectonic-0.1.1-KTA-w3-efficientnet_lite0-s42

## Resumen

Detectonic 0.1.1 KTA w3 efficientnet_lite0 s42 es un clasificador de audio de tipo edge orientado a la deteccion acustica de drones en escenarios de defensa antidron (C-UAS, counter-unmanned aircraft systems). Lo publica el usuario Tonic en Hugging Face y se distribuye como modelo ONNX para su ejecucion con onnxruntime, lo que lo hace apto para despliegues de baja latencia en dispositivos con recursos limitados. Se trata de una variante afinada del modelo base Tonic/detectonic-0.1.0-KTA, con backbone EfficientNet-Lite0 y una ventana de analisis de 5 segundos (sufijo w3), entrenada sobre el dataset Tonic/unified-drone-acoustic-cuas.

El modelo resuelve dos tareas combinadas: por un lado, una funcion de "wake" o activacion que decide si en una ventana de audio hay presencia de dron y, por otro, una clasificacion de sonido dentro de esa ventana. El resultado declarado por el autor es un F1 unificado de 0,9976 en validacion, aunque con un duty cycle de wake del 77,62 % y un F1 en el conjunto heldout de wake de 0, lo que sugiere una brecha importante entre validacion y generalizacion que conviene tener en cuenta.

Es relevante ahora porque la deteccion acustica de drones es una capa barata y complementaria a la deteccion radar o visual en sistemas C-UAS, y porque el modelo esta empaquetado en ONNX con licencia Apache 2.0, lo que facilita su integracion en pipelines de borde. No obstante, el acceso es restringido (gated) y el repositorio no incluye informacion sobre idiomas ni sobre el proceso de entrenamiento mas alla de lo declarado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN EfficientNet-Lite0 sobre espectrogramas de audio (clasificador de audio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 5 s (w3) |
| Tipos de cuantizacion | no disponible (el repo se distribuye en ONNX; el modelo base figura como quantized) |
| Idiomas soportados | no disponible (modelo de audio, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecutable con onnxruntime) |

## Arquitectura y entrenamiento

La arquitectura se apoya en un backbone EfficientNet-Lite0, una CNN ligera disenada para inferencia en dispositivos de borde, aplicada a la clasificacion de ventanas de audio de 5 segundos. El nombre del checkpoint indica una variante "w3" y una semilla de entrenamiento "s42". El modelo base es Tonic/detectonic-0.1.0-KTA, que a su vez aparece etiquetado como cuantizado, y esta version 0.1.1 se presenta como un afinamiento sobre ese punto de partida.

El entrenamiento se realizo sobre el dataset Tonic/unified-drone-acoustic-cuas, orientado a escenarios C-UAS. No se dispone de informacion sobre el numero de horas de audio, la composicion exacta del dataset, el uso de tecnicas de aumento de datos, ni sobre si se aplicaron etapas de RLHF, DPO u otras tecnicas de alineacion (no aplicables en un clasificador de audio). Tampoco se detalla la innovacion tecnica mas alla de la combinacion de deteccion de wake y clasificacion en una sola cabeza de salida.

## Capacidades

- Deteccion de presencia de dron ("wake") en ventanas de audio de 5 segundos.
- Clasificacion de sonido dentro de la ventana, con una etiqueta asociada al evento detectado.
- Inferencia en borde mediante ONNX Runtime, sin dependencia de GPU dedicada.
- Disenada para integrarse en pipelines de vigilancia acustica y sistemas C-UAS.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de capacidades multilingues, de vision ni de audio generativo.
- No incorpora modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Vigilancia perimetral antidron: el modelo se ejecuta sobre microfonos distribuidos en el perimetro de una instalacion critica y activa una alerta cuando detecta la firma acustica de un dron, gracias a su ventana de 5 s y a su formato ONNX de baja latencia.
- Complemento a sensores radar y opticos: al ser un clasificador ligero, puede fusionarse con las detecciones de radar para reducir falsos positivos en entornos urbanos donde el radar tiene mucho ruido.
- Despliegue en dispositivos de borde con recursos limitados: al usar EfficientNet-Lite0 y ONNX Runtime, cabe en placas tipo Raspberry Pi o Jetson Nano para nodos de escucha autonoma.
- Monitorizacion de espacios protegidos (aeropuertos, prisiones, plantas industriales): el duty cycle de wake permite mantener el detector activo de forma continua y solo elevar la senal cuando se supera el umbral.
- Investigacion en acustica C-UAS: sirve como linea base reproducible para comparar tecnicas de deteccion de drones con el dataset unified-drone-acoustic-cuas.
- Prototipado rapido de sistemas de alerta temprana: la licencia Apache 2.0 y el formato ONNX permiten integrarlo en demos y pruebas de concepto sin friccion legal.
- Filtrado previo en pipelines de analisis de audio: puede usarse como primera etapa para descartar ventanas sin dron antes de pasar a modelos mas costosos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Verificado |
|---|---|---|
| unified_val_F1 | 0,9976 | No |
| wake_duty_cycle | 0,7762 | No |
| heldout_wake_F1 | 0 | No |

No se han publicado otros resultados de benchmarks en la informacion disponible. La diferencia entre el F1 de validacion (0,9976) y el F1 en heldout de wake (0) es una senal de alarma que debe considerarse antes de cualquier uso en produccion.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo ONNX de tipo EfficientNet-Lite0, la inferencia puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; por el perfil del modelo, es viable en CPU y en GPUs de consumo como RTX 3060 o superiores si se desea acelerar.
- Cabe en GPU de consumo: si, previsiblemente, dado el tamano reducido del backbone, aunque no se han publicado cifras oficiales.
- Opciones de despliegue: ONNX Runtime (libreria declarada), con posibilidad de exportar a otros runtimes ONNX compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- El F1 en heldout de wake es 0, lo que indica una generalizacion muy pobre a datos no vistos; no debe asumirse que el rendimiento en validacion se traslade a entornos reales.
- El duty cycle de wake del 77,62 % implica que el detector se activa en una proporcion elevada de ventanas, lo que puede generar falsos positivos frecuentes.
- No hay informacion sobre sesgos acusticos: el dataset puede estar sesgado hacia ciertos tipos de dron, entornos o condiciones de ruido.
- Riesgo de confusion con otros sonidos de fondo (trafico, helicopteros, aspas) no documentado.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No apto para decisiones criticas de seguridad sin validacion adicional en el entorno de despliegue.
- No se especifican los idiomas ni la composicion del dataset de entrenamiento, lo que dificulta evaluar su cobertura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-efficientnet_lite0-s42
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.0-KTA
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- Los resultados de busqueda web no contienen enlaces relevantes al modelo (corresponden a entidades no relacionadas).
