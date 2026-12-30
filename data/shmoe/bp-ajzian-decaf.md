# Shmoe/BP-AJZian-Decaf

## Resumen

BP AJZian Decaf es un modelo de conduccion autonoma para el sistema openpilot de comma.ai, desarrollado por el usuario Shmoe en diciembre de 2026 y distribuido como archivo ONNX bajo licencia MIT. Deriva del trabajo de AJZRide, que fusiono dos redes de conduccion de openpilot (Flip Flop, antes Mountain Dew v3, para control longitudinal; y Fairy Tale v2 para control lateral) en un unico paquete de dos redes de vision. Decaf elimina la segunda red de vision y opera con una sola, manteniendo el control de direccion (policy lateral de Fairy Tale v2) y el de acelerador y freno (policy longitudinal de Flip Flop).

La relevancia del modelo es puramente de eficiencia: al reducir de dos a una red de vision, el grafo pasa de 1.754 a 1.064 nodos y el archivo de 1,52 GB a 922 MB. En pruebas reales sobre un Ford con BluePilot y un Jetson Orin Nano Super, la latencia mediana por fotograma baja de 43,4-43,7 ms a 26,7-28,7 ms, y la carga de GPU del Jetson cae del 77-79 % al 42-50 %, con consumo medio de 13,0-13,4 W frente a 18,3-18,4 W.

El modelo es experimental y controla direccion, gas y freno de un coche real. La adaptacion de caracteristicas entre las dos redes se realiza mediante una capa lineal ajustada de rango 2048, que aproxima las caracteristicas de Fairy Tale v2 a partir de las de Flip Flop, por lo que la direccion resultante es parecida pero no identica a la del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de conduccion para openpilot: una red de vision (Flip Flop) compartida por las cabezas de policy lateral (Fairy Tale v2) y longitudinal (Flip Flop), con capa lineal de traduccion de rango 2048 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por fotograma, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX, probablemente FP16 segun el tamano del archivo, pero no se especifica) |
| Idiomas soportados | no disponible (modelo de conduccion, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`BP_Ajzian_Decaf.onnx`, 922 MB, SHA-256 `dc38737c788273f033f699b7981eedff3c963bb6bf0a869b903b1172a89a452f`) |

## Arquitectura y entrenamiento

Decaf parte de la fusion de AJZRide de dos modelos de openpilot: Flip Flop (antes Mountain Dew v3) para control longitudinal (gas y freno) y Fairy Tale v2 para control lateral (direccion). El mix original de AJZRide ejecutaba ambos modelos completos, con dos redes de vision, pero descartaba las salidas longitudinales de uno y las laterales del otro. Decaf elimina la red de vision de Fairy Tale v2 y mantiene unicamente su policy de direccion, que sigue esperando las caracteristicas de vision de Fairy Tale v2. Para ello se anade una capa lineal ajustada de rango 2048 que traduce las caracteristicas de vision de Flip Flop a las de Fairy Tale v2.

Cada fotograma de camara pasa por una sola red de vision (la de Flip Flop) y ambas mitades trabajan sobre su salida. Los pesos de la red Flip Flop y de la policy Fairy Tale v2 se heredan del mix original; la capa lineal es la unica parte nueva. La unica salida modificada es la de accion: la aceleracion lateral procede de la policy de Fairy Tale v2 y la longitudinal de Flip Flop. El resto de salidas (plan, carriles, leads, desire, estado oculto) son de Flip Flop. El grafo tiene 1.064 nodos (frente a 1.754 del mix) y conserva el par extra de estado recurrente (`state_ft2feat_q` a `next_state_ft2feat_q`) que JetLink gestiona automaticamente. No hay informacion sobre el dataset de entrenamiento ni sobre el proceso de ajuste de la capa lineal.

## Capacidades

- Conduccion autonoma lateral: la policy de Fairy Tale v2 controla la direccion del vehiculo.
- Conduccion autonoma longitudinal: la policy de Flip Flop controla gas y freno.
- Salidas adicionales de openpilot: plan, carriles, leads, desire y estado oculto provenientes de Flip Flop.
- Inferencia sobre imagen de camara en un unico paso de vision por fotograma (una red de vision).
- Gestion de estado recurrente adicional (`state_ft2feat_q` a `next_state_ft2feat_q`) para la capa de traduccion de caracteristicas.
- Ejecucion en NVIDIA Jetson mediante JetLink; no es compatible con dispositivos comma directamente.
- No dispone de procesamiento de lenguaje, tool calling ni generacion de texto; no es un modelo conversacional.

## Casos de uso

- Control lateral en vehiculos con openpilot (BluePilot): el modelo sustituye la policy de direccion por la de Fairy Tale v2 con un coste computacional menor al del mix de dos redes, lo que reduce la carga GPU del Jetson y facilita margen de latencia.
- Control lateral en conduccion asistida con presupuesto de computo limitado: al eliminar una red de vision, la inferencia mediana baja a 26,7-28,7 ms en Jetson Orin Nano Super, lo que hace viable ejecutar openpilot con mayor holgura en hardware embebido.
- Integracion en flujos JetLink en Jetson: se importa con `jetlink models import BP_Ajzian_Decaf.onnx` y se selecciona desde la pagina de modelos, lo que sirve para prototipos y pruebas sobre vehicales con BluePilot.
- Validacion y benchmarking de latencia en conduccion real: el modelo permite medir P99 y latencia maxima por fotograma contra la guia de AJZRide (P99 <= 40 ms, ningun fotograma > 50 ms) antes de ponerlo en carretera.
- Control longitudinal experimental (gas y freno), aun no probado en carretera: su policy hereda la de Flip Flop, por lo que puede usarse en pruebas controladas para evaluar el comportamiento longitudinal, aunque el autor advierte que esa mitad no ha sido validada en carretera.
- Investigacion sobre destilacion de caracteristicas entre redes de openpilot: la capa lineal de rango 2048 es un ejemplo reproducible de reduccion de un pack de dos redes a una sola red con perdida de rendimiento pequena.

## Benchmarks y rendimiento

El autor publica mediciones de latencia por fotograma en un Ford con BluePilot y Jetson Orin Nano Super con JetLink (ida y vuelta entre el comma y el Jetson):

| Metrica | Mix de dos redes | Decaf |
|---|---|---|
| Ventana temporal (mediana) | 43,4-43,7 ms | 26,7-28,7 ms |
| P99 | 46,4-46,5 ms | 28,2-31,3 ms |
| Carga media de GPU Jetson | 77-79 % | 42-50 % |
| Consumo medio Jetson | 18,3-18,4 W | 13,0-13,4 W |
| Nodos del grafo | 1.754 | 1.064 |
| Tamano del archivo | 1,52 GB | 922 MB |
| Redes de vision | 2 | 1 |

En las 6 unidades (102 millas) de Decaf se registraron 2 fotogramas por encima de 50 ms, ambos en una misma unidad, con peor caso de 80,5 ms; en las otras 5 unidades ningun fotograma supero 35,0 ms. El mix de dos redes nunca supero 47,4 ms. No se publican resultados de benchmarks de precision (MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- Plataforma objetivo: NVIDIA Jetson con JetLink (medido sobre Jetson Orin Nano Super).
- VRAM: no disponible. El archivo ONNX ocupa 922 MB; el consumo exacto de memoria no se especifica.
- Carga y consumo medidos en Jetson Orin Nano Super: 42-50 % de GPU y 13,0-13,4 W de media.
- Cabe en GPU de consumo: no hay datos de ejecucion en GPU consumer (RTX 4090, etc.); el unico hardware documentado es el Jetson.
- Despliegue: JetLink en Jetson. No es posible cargarlo directamente en un dispositivo comma ni enviarlo por USB desde la lista de modelos de comma.
- Latencia medida: mediana de 26,7-28,7 ms y P99 de 28,2-31,3 ms en conduccion real.
- Guia de referencia del autor: P99 de unos 40 ms o menos y ningun fotograma por encima de 50 ms antes de conducir.

## Comparativa con modelos similares

| Modelo | Redes de vision | Nodos del grafo | Tamano del archivo | Latencia mediana (Jetson) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mix de dos redes (AJZRide, Fusion Flip Flop + Fairy Tale v2) | 2 | 1.754 | 1,52 GB | 43,4-43,7 ms | MIT | Hugging Face: ajzride/openpilot-mixed-models |
| BP AJZian Decaf (este modelo) | 1 | 1.064 | 922 MB | 26,7-28,7 ms | MIT | Hugging Face: Shmoe/BP-AJZian-Decaf |
| Flip Flop (Mountain Dew v3) | 1 | no disponible | no disponible | no disponible | MIT | Hugging Face: commaai/openpilot_driving_models |
| Fairy Tale v2 | 1 | no disponible | no disponible | no disponible | MIT | openpilot PR #39490 |

## Limitaciones y advertencias

- Modelo experimental: controla direccion, gas y freno de un coche real; el usuario debe estar preparado para tomar el control en cualquier momento y asume el riesgo.
- La direccion es una aproximacion de la de Fairy Tale v2, porque las caracteristicas traducidas por la capa lineal son una aproximacion; no es identica al modelo original.
- La mitad longitudinal (gas y freno) no se ha probado en carretera: en las 6 unidades registradas (102 millas, 160 minutos), openpilot controlo la direccion pero no los pedales, que los gestiono el control de crucero adaptativo del vehiculo durante unos 38 minutos.
- Los resultados en otros coches, condiciones de conduccion u otras versiones de openpilot son desconocidos.
- Dos fotogramas superaron 50 ms en una de las unidades (peor caso 80,5 ms); conviene ejecutar el benchmark de JetLink antes de conducir y respetar la guia de P99 <= 40 ms y ningun fotograma > 50 ms.
- Requiere un runner que gestione el par extra de estado recurrente (`state_ft2feat_q` a `next_state_ft2feat_q`); JetLink lo hace automaticamente, pero otros runners deben implementarlo.
- No es cargable en dispositivos comma: es un ONNX que solo se ejecuta en Jetson con JetLink.
- No se documentan sesgos ni idiomas: es un modelo de conduccion y no un modelo de lenguaje, por lo que no aplican evaluaciones de sesgo textual.
- Licencia MIT: permite uso comercial con atribucion y conservacion del aviso de licencia; los modelos de origen de comma.ai tambien son MIT.

## Enlaces

- Hugging Face: https://huggingface.co/Shmoe/BP-AJZian-Decaf
- Modelo origen del mix de dos redes (AJZRide): https://huggingface.co/ajzride/openpilot-mixed-models
- Modelos de conduccion de comma.ai: https://huggingface.co/commaai/openpilot_driving_models
- Repositorio openpilot: https://github.com/commaai/openpilot
- PR de openpilot con Fairy Tale v2: https://github.com/commaai/openpilot/pull/39490
