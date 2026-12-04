# Tonic/detectonic-0.1.2-KTA-w4-squeezenet1_1-s7-i128

## Resumen

detectonic-0.1.2-KTA-w4-squeezenet1_1-s7-i128 es un modelo de clasificacion de audio orientado a la deteccion acustica de drones y a la activacion de sistemas de alerta (wake detection) en entornos de defensa antiaerea de bajo coste (C-UAS, counter-unmanned aircraft systems). Lo desarrolla el usuario Tonic y se distribuye bajo licencia Apache 2.0 con acceso restringido (gated) en Hugging Face. Es la version cuantizada a 4 bits del modelo detectonic-0.1.1-KTA-w3-squeezenet1_1-s7, que a su vez es una variante de la familia detectonic centrada en despliegue en dispositivos de borde.

La relevancia del modelo radica en su orientacion a hardware de muy bajas prestaciones: la model card declara una latencia de 703,7 ms en un ESP32-S3, lo que lo situa en la categoria de modelos de deteccion acustica embebida. Emplea una arquitectura CNN tipo SqueezeNet 1.1 adaptada a espectrogramas de audio, con ventanas de 5 segundos y una frecuencia de muestreo implicita de 128 (campo `i128` del identificador, presumiblemente relacionado con el tamano de entrada o la tasa de muestreo de las caracteristicas).

El modelo se presenta como un componente de una pipeline de dos etapas: una etapa de "wake" que decide si merece la pena procesar el audio y una etapa de clasificacion fina del sonido. Esta estructura esta pensada para minimizar el consumo energetico en dispositivos alimentados por bateria, activando el clasificador completo solo cuando se detecta un evento acustico potencialmente relevante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN SqueezeNet 1.1 adaptada a clasificacion de audio (espectrogramas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (ventana de audio de 5 s) |
| Tipos de cuantizacion | w4 (4 bits), hereda de la variante w3 (3 bits) del modelo base |
| Idiomas soportados | no disponible (modelo de audio, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, TFLite (runtime onnxruntime) |

## Arquitectura y entrenamiento

La arquitectura se basa en SqueezeNet 1.1, una CNN compacta disenada originalmente para vision y reutilizada aqui sobre representaciones tiempo-frecuencia del audio. El sufijo `s7` del identificador sugiere una configuracion especifica de stride o de capas de muestreo, y `i128` apunta a un tamano de entrada de 128 en alguna dimension (probablemente bins de frecuencia o frames). El modelo se distribuye en formato ONNX y TFLite, lo que confirma su orientacion a inferencia en dispositivos de borde mediante onnxruntime y TFLite Micro.

El entrenamiento se realizo sobre el dataset Tonic/unified-drone-acoustic-cuas, segun declara la model card, con validacion sobre la particion `windows_5s`. No se especifican en la informacion disponible el numero de tokens (no aplica), horas de audio, composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos, destilacion o ajuste fino con RLHF/DPO (no procede en un modelo de clasificacion). La cuantizacion a 4 bits del modelo base w3 sugiere un pipeline de compresion progresiva orientado a reducir el coste computacional y de memoria en microcontroladores.

## Capacidades

- Deteccion acustica de drones (clasificacion binaria o multiclase de eventos acusticos).
- Wake detection: decision temprana de activacion para ahorrar energia en dispositivos embebidos.
- Clasificacion de sonido en ventanas de 5 segundos sobre espectrogramas.
- Inferencia en microcontroladores (ESP32-S3 declarado) y dispositivos de borde.
- Exportacion a ONNX y TFLite para despliegue en runtimes ligeros.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de generacion de texto.
- No incluye modo thinking, vision ni audio generativo.

## Casos de uso

- Vigilancia perimetral antiaerea de bajo coste: el modelo se ejecuta en nodos ESP32-S3 distribuidos por el perimetro y clasifica eventos acusticos en ventanas de 5 s, enviando alertas a un servidor central solo cuando la etapa de wake se activa.
- Deteccion de drones en infraestructuras criticas: aeropuertos, subestaciones electricas o plantas industriales pueden desplegar matrices de sensores con este modelo para detectar aproximaciones de UAV sin necesidad de camaras ni radar.
- Activacion de contramedidas: la etapa de wake con duty cycle declarado del 64,9 % permite disparar inhibidores o sistemas de intercepcion solo ante detecciones confirmadas, reduciendo falsos positivos.
- Monitorizacion de fauna y ruido ambiental: la clasificacion acustica generica puede reutilizarse para inventariar fuentes sonoras en estudios ecologicos, aunque el modelo esta afinado para drones.
- Dispositivos portatiles de seguridad: integracion en wearables o unidades autonomias alimentadas por bateria que requieran meses de autonomia gracias a la cuantizacion a 4 bits.
- Prototipado rapido en investigacion C-UAS: al estar disponible en ONNX y TFLite, sirve como baseline reproducible para comparar tecnicas de deteccion acustica en publicaciones.
- Educacion y demostraciones: su tamano reducido y su licencia Apache 2.0 lo hacen adecuado para talleres de TinyML y despliegue en placas de bajo coste.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| unified_val_F1 | windows_5s validation | 0,9961 |
| wake_duty_cycle | windows_5s validation | 0,649 |
| heldout_wake_F1 | windows_5s validation | 0 |
| latency_ms_esp32_s31 | ESP32-S3 | 703,7 ms |

El valor de `heldout_wake_F1` igual a 0 es especialmente llamativo y debe interpretarse con cautela: sugiere que la etapa de wake no generaliza a la particion held-out, lo que constituye una limitacion critica para uso en produccion. El F1 de validacion unificada (0,9961) contrasta con este resultado y podria reflejar sobreajuste o una fuga de datos entre particiones.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para inferencia en CPU y microcontroladores, no en GPU.
- GPU recomendadas: no aplica; cualquier GPU moderna puede ejecutarlo, pero no es su objetivo.
- Cabe en GPU consumer: si, con margen amplio, aunque el despliegue tipico es en CPU o MCU.
- Despliegue: onnxruntime, TFLite (incluido TFLite Micro), potencialmente conversion a otros runtimes ligeros.
- Latencia declarada: 703,7 ms en ESP32-S3 para una ventana de 5 s, lo que implica un procesamiento aproximadamente en tiempo real pero no de baja latencia.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | F1 declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| detectonic-0.1.2-KTA-w4-squeezenet1_1-s7-i128 | no disponible | 5 s | 0,9961 (val) / 0 (heldout wake) | Apache 2.0 | Gated en HF |
| detectonic-0.1.1-KTA-w3-squeezenet1_1-s7 | no disponible | 5 s | no disponible | Apache 2.0 | HF (base) |
| SqueezeNet 1.1 original (vision) | ~1,24 M | imagen 224x224 | no aplica (ImageNet) | BSD | Amplia |

No se dispone de informacion sobre otros modelos acusticos C-UAS comparables en la busqueda realizada; los resultados web obtenidos no son relevantes (hacen referencia a una aplicacion medica y a una bebida, no al modelo).

## Limitaciones y advertencias

- El F1 en la particion held-out de wake es 0, lo que indica una generalizacion practicamente nula de la etapa de activacion; no debe usarse en produccion sin reentrenamiento y validacion independiente.
- El F1 de validacion unificada (0,9961) no esta verificado de forma independiente y podria estar inflado por sobreajuste o fuga de datos.
- La latencia de 703,7 ms en ESP32-S3 limita la respuesta en tiempo real estricto; para ventanas de 5 s implica un solapamiento y un retardo acumulado relevante.
- Modelo especializado en audio de drones; su rendimiento fuera de ese dominio (voces, ruido urbano, fauna) no esta documentado.
- No dispone de capacidades linguisticas, de razonamiento ni de generacion; no debe evaluarse con benchmarks de texto.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que anade friccion a la reproducibilidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad legal del despliegue en sistemas de defensa recae en el integrador.
- Riesgo de falsos positivos y negativos en entornos con ruido acustico intenso no caracterizado en el dataset de entrenamiento.
- No se documentan sesgos demograficos ni geograficos, pero al ser un modelo acustico podria verse afectado por condiciones ambientales (viento, lluvia, temperatura) no cubiertas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.2-KTA-w4-squeezenet1_1-s7-i128
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo; los resultados devueltos corresponden a entidades no relacionadas (Tonic App, agua tonica, boutique Tonic, receta de gin tonic).
