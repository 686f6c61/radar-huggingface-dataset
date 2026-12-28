# Shmoe/BP-AJZian-Decaf-0-Blend

## Resumen
BP AJZian Decaf 0% Blend es un modelo de conduccion autonoma en formato ONNX desarrollado por el usuario Shmoe, derivado de BP AJZian Decaf, que combina dos redes de openpilot (comma.ai): Fairy Tale v2 para el control lateral (volante) y Flip Flop (Mountain Dew v3) para el control longitudinal (acelerador y freno). El modelo esta pensado para el modo de direccion por angulo (angle steering) de BluePilot en camiones Ford, donde la direccion se mezcla al 50/50 entre la salida de volante del modelo y el giro previsto por la trayectoria planificada 0,2 a 0,3 segundos hacia delante.

La modificacion respecto a Decaf es minima: solo se alteran siete de los 18.452 valores de salida, correspondientes a la velocidad de guinada planificada en los primeros siete puntos temporales (0 a 0,35 s). Cada uno pasa a ser la aceleracion lateral de Fairy Tale v2 dividida por la velocidad planificada (minimo 2,5 m/s), de modo que ambas mitades de la mezcla dicen lo mismo y se reduce el efecto ping-pong. No hay reentrenamiento: los pesos y el resto de salidas son identicos a Decaf.

Es relevante ahora porque muestra una practica de ajuste quirurgico de modelos de conduccion sobre hardware embarcado (Jetson Orin Nano Super) con latencias de 22,5 ms de mediana, aunque con validacion en carretera muy limitada (un solo trayecto de ~33 millas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de conduccion de openpilot (salida de 18.452 valores, con estado recurrente; incluye par recurrente adicional `state_ft2feat_q` a `next_state_ft2feat_q`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de percepcion/control por fotograma, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye un unico fichero ONNX de 922 MB) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`BP_Ajzian_Decaf_0_Blend.onnx`, 922 MB, SHA-256 `717da9ff8e9eaae0e4016d5309b315ef1ffa3235e1e822fab3199232bac54312`) |

## Arquitectura y entrenamiento
El modelo es una fusion de dos redes de comma.ai: Flip Flop (Mountain Dew v3), checkpoint `f22e06e5-3b3f-48d2-a6b9-2f32dc20e707/56320/1365126a-e71e-4778-be00-8ab92dc82c09/12864`, usada para el control longitudinal; y Fairy Tale v2, checkpoint `df14f53f-d5ef-4f25-9a4c-28bae25c1268/56320/2e54b310-8aec-4921-940d-050e97d73506/24576`, usada para el control lateral. La combinacion en una sola red la realizo AJZRide en `ajzride/openpilot-mixed-models` (MIT) y se documenta en la ficha de BP AJZian Decaf. El fichero registra ambos checkpoints en su metadato `source_checkpoints`.

No hubo entrenamiento ni ajuste por gradiente: sobre Decaf solo se reescriben siete de los 18.452 valores de salida (la velocidad de guinada planificada en los siete primeros instantes, 0 a 0,35 s), fijandolos a la aceleracion lateral de Fairy Tale v2 dividida por la velocidad planificada con un suelo de 2,5 m/s. Los pesos, las salidas de volante y de gas/freno y el estado recurrente entre fotogramas permanecen identicos. El modelo conserva el par recurrente extra `state_ft2feat_q` a `next_state_ft2feat_q`, que JetLink transporta automaticamente y que otros ejecutores deben gestionar igual.

## Capacidades
- Control lateral (volante) de un vehiculo real mediante la salida heredada de Fairy Tale v2.
- Control longitudinal (acelerador y freno) cuando esta activado el control longitudinal de openpilot, heredado de Flip Flop.
- Planificacion de trayectoria con prediccion de velocidad de guinada en los primeros 0 a 0,35 s, ahora alineada con la direccion real de Fairy Tale v2.
- Compatibilidad con el modo de direccion por angulo (angle steering) de BluePilot en camiones Ford, sin cambios en BluePilot.
- Ejecucion en NVIDIA Jetson mediante JetLink, con importacion como modelo ONNX.
- Inferencia en tiempo real: 22,5 ms de mediana por fotograma en Jetson Orin Nano Super.

## Casos de uso
- Reduccion del ping-pong en direccion por angulo en Ford F-150 Lightning con BluePilot 7.1: al alinear la velocidad de guinada planificada con la salida de volante, ambas mitades de la mezcla 50/50 coinciden; en el trayecto probado el balanceo lateral paso de 22 cm (Decaf) a 16 cm.
- Evaluacion experimental de modelos de conduccion en Jetson: importar el ONNX con `sudo jetlink models import` y ejecutar el benchmark de JetLink antes de conducir, verificando P99 <= 40 ms y ningun fotograma por encima de 50 ms.
- Reproduccion offline sobre grabaciones: 722 fotogramas de dos trayectos con cambio de carril confirmaron que las salidas de volante y gas/freno coinciden con Decaf y que los siete valores modificados siguen la formula indicada.
- Comparacion A/B de estrategias de mezcla: el modelo permite aislar el efecto de la prediccion de guinada tardia frente a Decaf sin tocar el resto de la red.
- Integracion en runners propios de openpilot: cualquier software que lea la velocidad de guinada planificada en los primeros 0,35 s vera los nuevos valores; el resto se comporta igual que con Decaf, lo que facilita pruebas controladas.
- Analisis de sensibilidad de la mezcla 50/50: util para estudiar cuanto aporta la prediccion de la trayectoria frente a la salida directa de volante en distintos tipos de curva y velocidades.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Si se proporcionan metricas de latencia y de conduccion del autor:

| Metrica | Decaf | 0% Blend |
|---|---|---|
| Fuerza del comando al ritmo de ping-pong (0,1 a 0,25 Hz) | 80% | 94% |
| Sincronia del comando | 0,20 s tarde | 0,05 s temprano |
| Curvas por encima de 1,5 m/s2 | referencia | 1,1% mas debil de media |
| Balanceo lateral en el carril a velocidades equivalentes | 22 cm (6 trayectos, 16 a 27 cm) | 16 cm (1 trayecto) |
| Latencia mediana (benchmark JetLink de 30 s, Jetson Orin Nano Super) | 22,5 ms | 22,5 ms |
| Latencia P99 | 22,8 ms | 22,9 ms |
| Peor fotograma | 22,9 ms | 23,0 ms |

En conduccion real, ida y vuelta entre el comma y el Jetson: 27,0 ms de mediana, 29,7 ms de P99 y ningun fotograma por encima de 36 ms. El mayor cambio puntual observado en las grabaciones fue de 0,66 m/s2 en una curva a 16 mph, y una curva a 59 mph recibio brevemente un 20% menos.

## Requisitos de hardware
- VRAM: no disponible de forma explicita; el fichero ONNX ocupa 922 MB.
- GPU recomendada: NVIDIA Jetson (probado en Jetson Orin Nano Super con JetLink).
- Compatibilidad con GPU de consumo: no disponible; un dispositivo comma no puede cargar el ONNX directamente ni recibirlo por USB, ya que no esta en la lista de modelos de comma.
- Despliegue: JetLink en Jetson (`sudo jetlink models import BP_Ajzian_Decaf_0_Blend.onnx --name "..."`, reiniciar el servidor JetLink y usar "Prepare it"); otros runners deben soportar el par recurrente `state_ft2feat_q` a `next_state_ft2feat_q`.
- Latencia: 22,5 ms de mediana y 22,9 ms de P99 en el benchmark de 30 s en Jetson Orin Nano Super; 27,0 ms de mediana y 29,7 ms de P99 en el bucle completo con el comma. Criterio de seguridad recomendado: P99 de unos 40 ms o menos y ningun fotograma por encima de 50 ms.

## Comparativa con modelos similares

| Modelo | Control lateral | Control longitudinal | Red | Cambio en guinada planificada | Licencia |
|---|---|---|---|---|---|
| BP AJZian Decaf 0% Blend | Fairy Tale v2 | Flip Flop | Single network | Si (0% de la prediccion de Flip Flop) | MIT |
| BP AJZian Decaf | Fairy Tale v2 (via Flip Flop en la prediccion de trayectoria) | Flip Flop | Single network | No (prediccion de Flip Flop) | MIT |
| Fairy Tale v2 (comma.ai) | Si | No | Red original | No disponible | MIT |
| Flip Flop / Mountain Dew v3 (comma.ai) | No | Si | Red original | No disponible | MIT |

## Limitaciones y advertencias
- Modelo experimental que controla la direccion de un coche real y, si el control longitudinal de openpilot esta activo, tambien el acelerador y el freno. Uso bajo responsabilidad propia y con capacidad de tomar el control en cualquier momento.
- La mitad longitudinal (gas/freno) no se ha probado en carretera: en el unico trayecto validado (~33 millas, un Ford F-150 Lightning) openpilot no tuvo control de gas ni de freno.
- Evidencia en carretera minima: un solo trayecto frente a seis de Decaf, ademas en carreteras distintas. Los resultados en otros coches, condiciones o versiones de openpilot son desconocidos.
- Momentos puntuales pueden diferir mas que las metricas agregadas: maximo observado de 0,66 m/s2 en una curva a 16 mph y un 20% menos de comando en una curva a 59 mph.
- Cualquier software que lea la velocidad de guinada planificada en los primeros 0,35 s vera valores distintos a Decaf; el resto se comporta igual.
- No es cargable directamente en un dispositivo comma ni distribuible por su lista de modelos; requiere un Jetson con JetLink u otro runner compatible con el estado recurrente extra.
- La velocidad planificada se satura con un minimo de 2,5 m/s, por lo que a velocidades muy bajas el calculo queda acotado.
- No hay datos de sesgos ni de alucinacion al no tratarse de un modelo de lenguaje; no se dispone de informacion sobre comportamiento fuera del caso de uso descrito.
- Verificar siempre el benchmark de JetLink antes de conducir (P99 <= 40 ms, ningun fotograma > 50 ms).

## Enlaces
- Hugging Face: https://huggingface.co/Shmoe/BP-AJZian-Decaf-0-Blend
- Modelo base: https://huggingface.co/Shmoe/BP-AJZian-Decaf
- Repositorio de mezclas de AJZRide: https://huggingface.co/ajzride/openpilot-mixed-models
- Modelos de conduccion de comma.ai: https://huggingface.co/commaai/openpilot_driving_models
- Repositorio de openpilot: https://github.com/commaai/openpilot
- PR de Fairy Tale v2: https://github.com/commaai/openpilot/pull/39490
