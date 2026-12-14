# Walusimbi/edgeml-bench-appliance-classifier

## Resumen

El modelo `Walusimbi/edgeml-bench-appliance-classifier` es un clasificador tabular de appliances (electrodomesticos de corriente continua) desarrollado en la Universidad de Soroti (Uganda). Su funcion es identificar un aparato electrico (motor, bomba de agua o television) a partir del primer segundo de su corriente de arranque, como paso previo a un controlador predictivo de admision de carga en sistemas solares con bateria. El modelo recibe una senal de corriente y tension muestreada a 2000 Hz durante la conexion de un rele y devuelve una probabilidad para cada una de las tres clases.

Tecnicamente no es un modelo de lenguaje ni una red neuronal: es un conjunto de cinco random forests de 120 arboles cada uno, con calibracion sigmoidea (Platt) por clase, empaquetado como arrays de numpy en un fichero `.npz` legible con `allow_pickle=False`. El autor lo presenta explicitamente como un prototipo de investigacion entrenado sobre una unica maqueta de laboratorio en un solo dia, con 104 grabaciones de arranque.

Su relevancia es metodologica mas que de rendimiento: demuestra un pipeline completo de edge ML (extraccion de features, calibracion, exportacion segura de pesos, inferencia en microcontrolador ESP32) para load admission en redes de sensores inalambricos con energia limitada. No es un modelo de proposito general ni un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 5 random forests (120 arboles cada uno) con calibracion sigmoidea Platt por clase, promediados |
| Parametros totales | no disponible (modelo basado en arboles de decision, no en pesos neuronales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada fija: 1 segundo de senal a 2000 Hz, reducida a 10 features) |
| Tipos de cuantizacion | no disponible (formato de arrays numpy, sin cuantizacion) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `model.npz` (arrays numpy, sin pickle) |

## Arquitectura y entrenamiento

El modelo no es un transformer ni una red neuronal. El pipeline convierte cada grabacion de un segundo (2000 muestras de corriente y tension) en diez caracteristicas numericas tras aplicar un filtro de mediana de 5 muestras para eliminar picos de ADC: corriente en regimen permanente, pico de la media de 10 ms, ratio de inrush, tiempo de asentamiento, rizado relativo y absoluto, frecuencia de rizado, potencia en regimen permanente, caida de tension y sobrecorriente sobre el valor estable. Sobre esas features se entrena un random forest de 120 arboles con tamano minimo de hoja 2 y semilla 0, calibrado con validacion cruzada de 5 pliegues mediante `CalibratedClassifierCV`.

El entrenamiento usa 104 grabaciones de arranque (30 de motor, 44 de television, 30 de bomba) capturadas el 2026-11-20 en una maqueta con bateria de plomo-acido de 12 V y 10 Ah, sensor de corriente ACS712-05B leido por un ESP32 y reles conmutando cada aparato. La alimentacion de 12 V se vario ligeramente conectando y desconectando una bombilla. El dataset completo (140 grabaciones, incluyendo un piloto con bomba y motor simultaneos y 5 eventos excluidos) esta publicado en Zenodo. El entrenamiento tarda segundos y `train.py` reproduce un fichero byte a byte identico con scikit-learn 1.5.0.

La innovacion destacable no esta en el algoritmo sino en el empaquetado: los pesos se exportan como arrays numpy en `.npz` en lugar de pickle o joblib, de modo que cargarlos no puede ejecutar codigo arbitrario. `predict.py` reimplementa la aritmetica de scikit-learn con numpy y se verifico contra el modelo original con una diferencia maxima de probabilidad de 2e-16 sobre 104 eventos de entrenamiento y 3000 vectores aleatorios, incluidos fuera del rango de entrenamiento. El mismo modelo se reescribio en C para ejecutarse en un nodo de decision ESP32 que recibe cada sonda por Wi-Fi (MQTT).

## Capacidades

- Clasificacion de appliances en tres clases (`dc_motor`, `dc_tv`, `water_pump`) a partir de la corriente de arranque.
- Salida de probabilidad calibrada por clase, con umbral de 0.6 para etiquetar como "aparato desconocido".
- Extraccion de features de senales de corriente y tension (inrush, rizado, caida de tension, potencia estable).
- Inferencia en microcontrolador (ESP32) con implementacion en C.
- Integracion en un controlador de admision de carga que responde ALLOW, DELAY o REJECT segun el estado de la bateria.
- Funcionamiento con tan solo numpy en el lado Python.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Control de admision de carga en sistemas solares de pequena escala: el modelo identifica el aparato que se acaba de conectar y el controlador decide si la bateria puede admitirlo, retrasarlo o rechazarlo; encaja porque la decision debe tomarse en el primer segundo de arranque.
- Prototipado de non-intrusive load monitoring en redes de sensores inalambricos: sirve como bloque de reconocimiento de eventos de conexion sobre una unica toma de corriente.
- Investigacion en edge ML para entornos con recursos limitados: el pipeline de features, calibracion y exportacion `.npz` es replicable y el modelo corre en un ESP32, lo que permite estudiar compromisos entre latencia y consumo energetico.
- Docencia y reproduccion de experimentos: `train.py` reconstruye el modelo de forma determinista desde el dataset de Zenodo, util para cursos de machine learning aplicado a IoT.
- Validacion de esquemas de calibracion: el modelo documenta ECE de 0.15 calibrado frente a 0.02 sin calibrar, lo que lo hace util como caso de estudio de calibracion en clasificadores con separacion perfecta.
- Base para un sistema de gestion energetica domestica en corriente continua: el mismo esquema (features de arranque + clasificador ligero) puede extenderse a otros aparatos DC en instalaciones off-grid.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Validacion cruzada de 5 pliegues | accuracy 1.000, macro-F1 1.000 |
| Entrenar con nivel de alimentacion bajo y probar con el alto (y viceversa) | accuracy 1.000 en ambos sentidos |
| Entrenar con eventos tempranos y probar con los tardios (y viceversa) | accuracy 1.000 en ambos sentidos |
| Precision y recall por clase en validacion cruzada | 1.000 en las tres clases |
| Prueba en vivo (2026-11-21, misma maqueta) | 80/80 peticiones nombradas correctamente (23 television, 32 bomba, 25 motor); confianza 0.64-0.89, mediana 0.86 |
| Error de calibracion esperado (ECE) en validacion cruzada | 0.15 calibrado frente a 0.02 sin calibrar |

El autor advierte que se trata de un problema facil: los tres aparatos difieren fuertemente en su corriente de arranque, por lo que una puntuacion perfecta dice poco sobre aparatos similares, otros sensores u otros hogares.

## Requisitos de hardware

- Inferencia en CPU: el modelo corre con numpy y ocupa un fichero `.npz` de tamano despreciable (el repo completo mide 0.0 GB).
- No requiere GPU; no aplica VRAM estimada.
- Cabe en cualquier consumer GPU o CPU, y tambien en un microcontrolador ESP32 mediante la implementacion en C.
- Despliegue: script Python con numpy (`predict.py`) o firmware C en el nodo de decision ESP32 que recibe sondas por MQTT.
- Latencia: no se publican cifras de latencia ni throughput; el entrenamiento tarda segundos y la inferencia es una pasada por cinco bosques de 120 arboles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de clasificacion de appliances por corriente de arranque con los que establecer una comparativa de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Prototipo de investigacion entrenado con 104 grabaciones de una unica maqueta y un unico dia; no hay evidencia de generalizacion a otros hogares, sensores o instalaciones.
- La television se grabo en standby (sin pulsar su boton de encendido), lo que puede no representar el arranque real del aparato.
- La calibracion es deliberadamente conservadora: la confianza se situa entre 0.80 y 0.89 incluso cuando la clase es segura, y el ECE calibrado (0.15) es peor que el no calibrado (0.02); debe tratarse como ordenacion, no como probabilidad de acierto.
- El umbral de 0.6 para "aparato desconocido" no se ha validado fuera del conjunto de entrenamiento.
- Riesgo de confusion con aparatos de corriente de arranque similar; el propio autor senala que el problema es facil y que el resultado perfecto no es extrapolable.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no se ofrece ninguna garantia ni soporte.
- No procesa texto, imagen ni audio; no dispone de soporte multilingue ni de tool calling.
- El formato `.npz` evita ejecucion de codigo al cargar, pero el modelo depende de que las features se calculen exactamente igual que en `features.py`.

## Enlaces

- Hugging Face: https://huggingface.co/Walusimbi/edgeml-bench-appliance-classifier
- Dataset version 2 (Zenodo): https://doi.org/10.5281/zenodo.24414257
- Dataset version 1 (Zenodo): https://doi.org/10.5281/zenodo.24401724
