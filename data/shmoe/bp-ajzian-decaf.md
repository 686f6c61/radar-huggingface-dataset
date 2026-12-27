# Shmoe/BP-AJZian-Decaf

## Resumen

BP-AJZian-Decaf es un modelo de conduccion autonoma para openpilot, desarrollado por el usuario Shmoe, que fusiona en una unica red neuronal los dos modelos de los que parte: Flip Flop (antes Mountain Dew v3) para control longitudinal (gas y freno) y Fairy Tale v2 para control lateral (direccion), ambos originales de comma.ai y combinados previamente por AJZRide en ajzride/openpilot-mixed-models.

El problema que resuelve es de eficiencia: la mezcla original de AJZRide ejecutaba dos redes de vision completas por cada fotograma de camara. Decaf elimina la segunda red de vision de Fairy Tale v2 y traduce sus caracteristicas visuales mediante una capa lineal ajustada (rango 2048), de modo que ambos controladores trabajan sobre la salida de una sola red de vision. El resultado es un grafo ONNX unico de 1.064 nodos y 922 MB frente a los 1.754 nodos y 1,52 GB de la mezcla original.

Es relevante porque reduce la latencia por fotograma aproximadamente un tercio y baja la carga de GPU en el Jetson, con un comportamiento de conduccion que el autor describe como muy similar al de la mezcla de dos redes. Se trata de un modelo experimental con licencia MIT y no dispone de datos de idioma ni de parametros declarados en su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de conduccion (vision + politica de control) exportada a ONNX; una unica red de vision (Flip Flop) y politica de direccion de Fairy Tale v2 traducida mediante capa lineal de rango 2048 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (`BP_Ajzian_Decaf.onnx`, 922 MB, SHA-256 `dc38737c788273f033f699b7981eedff3c963bb6bf0a869b903b1172a89a452f`) |

## Arquitectura y entrenamiento

El modelo no es un transformer de lenguaje: es una red de conduccion basada en vision para openpilot. Hereda los pesos de la red Flip Flop (checkpoint `f22e06e5-3b3f-48d2-a6b9-2f32dc20e707/56320/1365126a-e71e-4778-be00-8ab92dc82c09/12864` de commaai/openpilot_driving_models) y de la politica de direccion de Fairy Tale v2 (checkpoint `df14f53f-d5ef-4f25-9a4c-28bae25c1268/56320/2e54b310-8aec-4921-940d-050e97d73506/24576`, del PR #39490 de openpilot). La unica parte nueva es una capa lineal ajustada de rango 2048 que traduce las caracteristicas visuales de Flip Flop al espacio que espera la politica de Fairy Tale v2.

Todos los fotogramas pasan por una sola red de vision (la de Flip Flop) y ambas mitades del control trabajan sobre su salida. Solo se modifica la salida de accion: la aceleracion lateral procede de la politica de Fairy Tale v2 y la aceleracion longitudinal de Flip Flop; el resto de salidas (plan, carriles, vehiculos lider, deseo, estado oculto) son las de Flip Flop. Como en la mezcla original, mantiene un par adicional de estado recurrente (`state_ft2feat_q` a `next_state_ft2feat_q`) que JetLink transporta automaticamente y que cualquier otro ejecutor debe gestionar. No hay informacion disponible sobre datos de entrenamiento, numero de tokens ni uso de RLHF.

## Capacidades

- Control lateral (direccion) del vehiculo mediante la politica de Fairy Tale v2.
- Control longitudinal (gas y freno) mediante la red Flip Flop.
- Salidas adicionales de planificacion: plan, carriles, vehiculos lider y deseo, heredadas de Flip Flop.
- Inferencia sobre fotogramas de camara con una unica red de vision, sin doble pasada.
- Gestion de estado recurrente adicional (`state_ft2feat_q`) necesario para la politica de direccion traducida.
- Ejecucion en NVIDIA Jetson mediante JetLink; no es cargable directamente en un dispositivo comma.

## Casos de uso

- Conduccion asistida en vehiculo propio con openpilot y un Jetson: el modelo se importa en JetLink y sustituye a la mezcla de dos redes, manteniendo el control de direccion y de gas/freno con menor latencia y carga de GPU.
- Despliegue en hardware con margen termico o de potencia limitado: al reducir la carga media de GPU del 77-79 % al 42-50 % y la potencia media de 18,3-18,4 W a 13,0-13,4 W, es adecuado para Jetson Orin Nano Super en condiciones de consumo ajustado.
- Estudios de latencia en tiempo real: su grafo de 1.064 nodos y 922 MB permite validar presupuestos de latencia con P99 en torno a 28-31 ms, frente a 46 ms de la mezcla de dos redes.
- Investigacion sobre destilacion de caracteristicas: la capa lineal de rango 2048 que traduce caracteristicas de Flip Flop a las de Fairy Tale v2 sirve como caso practico de reemplazo de una red de vision completa por una proyeccion ajustada.
- Evaluacion de politicas modulares: al separar la fuente de la aceleracion lateral y de la longitudinal, permite experimentar con politicas de direccion distintas sin duplicar la red de vision.
- Pruebas comparativas con openpilot: sirve como referencia para medir diferencias de comportamiento frente a la mezcla original de AJZRide en las mismas rutas y condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

| Metrica | Mezcla de dos redes | Decaf |
|---|---|---|
| Latencia mediana (ida y vuelta comma-Jetson) | 43,4 a 43,7 ms | 26,7 a 28,7 ms |
| Latencia P99 | 46,4 a 46,5 ms | 28,2 a 31,3 ms |
| Carga media de GPU en Jetson | 77 a 79 % | 42 a 50 % |
| Potencia media en Jetson | 18,3 a 18,4 W | 13,0 a 13,4 W |
| Redes de vision | 2 | 1 |
| Nodos del grafo | 1.754 | 1.064 |
| Tamano de fichero | 1,52 GB | 922 MB |
| Tramos de prueba | 3 (90 millas) | 6 (102 millas) |

Los rangos corresponden a los valores minimo y maximo por tramo. Decaf registro 2 fotogramas por encima de 50 ms, ambos en un mismo tramo, con un peor caso de 80,5 ms; en los otros cinco tramos ningun fotograma supero los 35,0 ms. La mezcla de dos redes nunca supero los 47,4 ms.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendada: NVIDIA Jetson (probado en Jetson Orin Nano Super) ejecutando JetLink.
- Compatibilidad con GPU de consumo: no disponible; el modelo esta pensado para Jetson en lugar de tarjetas convencionales.
- Dispositivos comma: no puede cargar el ONNX directamente y no aparece en la lista de modelos de comma, por lo que no puede enviarse al Jetson por USB.
- Despliegue: JetLink en Jetson (importacion mediante `sudo jetlink models import BP_Ajzian_Decaf.onnx --name "..."`, reinicio del servidor, seleccion del modelo y "Prepare it"). Otros ejecutores deben soportar el estado recurrente adicional `state_ft2feat_q`.
- Latencia medida: mediana de 26,7 a 28,7 ms, P99 de 28,2 a 31,3 ms y peor caso de 80,5 ms. El autor recomienda ejecutar el benchmark de JetLink antes de conducir y exigir P99 de 40 ms o menos y ningun fotograma por encima de 50 ms.

## Comparativa con modelos similares

| Modelo | Redes de vision | Tamano | Latencia P99 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BP-AJZian-Decaf | 1 | 922 MB | 28,2 a 31,3 ms | MIT | Hugging Face (Shmoe/BP-AJZian-Decaf) |
| Mezcla de AJZRide (Flip Flop + Fairy Tale v2) | 2 | 1,52 GB | 46,4 a 46,5 ms | MIT | Hugging Face (ajzride/openpilot-mixed-models) |
| Flip Flop (Mountain Dew v3) | no disponible | no disponible | no disponible | MIT | Hugging Face (commaai/openpilot_driving_models) |
| Fairy Tale v2 | no disponible | no disponible | no disponible | MIT | openpilot PR #39490 |

## Limitaciones y advertencias

- Modelo experimental que controla direccion, gas y freno de un coche real; el autor advierte de que hay que estar preparado para tomar el control en cualquier momento y usarlo bajo propia responsabilidad.
- La traduccion de caracteristicas es una aproximacion, por lo que la direccion es cercana a la de Fairy Tale v2 pero no identica.
- Los resultados se basan en un unico Ford truck con BluePilot, 6 tramos y 102 millas (unos 160 minutos conduciendo, 38 de ellos con control de gas y freno); el comportamiento en otros coches, condiciones o versiones de openpilot es desconocido.
- Un tramo registro dos fotogramas por encima de 50 ms, con peor caso de 80,5 ms, por encima del limite de 50 ms que recomienda AJZRide.
- Solo es compatible con JetLink en Jetson; no se puede cargar en un dispositivo comma ni enviar por USB.
- Cualquier ejecutor distinto de JetLink debe gestionar manualmente el par de estado recurrente `state_ft2feat_q`.
- Licencia MIT, con la obligacion de conservar el aviso de copyright; los modelos de origen de comma.ai tambien son MIT.
- No hay informacion sobre sesgos, idiomas soportados, cuantizaciones ni numero de parametros.

## Enlaces

- Hugging Face: https://huggingface.co/Shmoe/BP-AJZian-Decaf
- Mezcla original de AJZRide: https://huggingface.co/ajzride/openpilot-mixed-models
- Modelos de conduccion de comma.ai: https://huggingface.co/commaai/openpilot_driving_models
- Repositorio de openpilot: https://github.com/commaai/openpilot
- PR de Fairy Tale v2: https://github.com/commaai/openpilot/pull/39490
- Fichero ONNX: https://huggingface.co/Shmoe/BP-AJZian-Decaf/blob/main/BP_Ajzian_Decaf.onnx
