# Polifemus/prefix-next-activity

## Resumen

Prefix-next-activity es un repositorio de modelos para la prediccion de la siguiente actividad (next-activity prediction) en el ambito del process mining, publicado por el autor Polifemus en Hugging Face. No es un modelo de lenguaje generativo, sino un conjunto de checkpoints especializados en monitorizacion predictiva de procesos sobre registros de eventos (event logs) del BPI Challenge. El repositorio alberga dos familias de modelos: PrefixGNN, una red neuronal de grafos entrenada desde cero sobre el grafo de sucesion directa de cada prefijo de caso, y EventTransformer, un transformer de aproximadamente 27 millones de parametros preentrenado con modelado enmascarado de eventos y ajustado por registro.

El interes del trabajo reside en su protocolo experimental: divisiones temporales a nivel de caso (70/15/15), seleccion de modelos y pesos de ensamblado exclusivamente sobre validacion, y comparacion contra lineas base solidas como la clase mayoritaria, un MLP sobre las ultimas diez actividades y el argmax de primer orden. El hallazgo principal es que el transformer ajustado supera a la GNN en los registros medianos y grandes, y que un ensamblado seleccionado en validacion nunca es peor que la GNN sola.

La relevancia actual viene de su enfoque de modelo fundacional para eventos: un transformer preentrenado sobre un corpus multi-registro (de 12 a 18 logs) que luego se ajusta por log, con transferencia pura demostrada en un registro no visto (BPIC 2015, municipio 1). El repositorio ocupa 0,4 GB y esta licenciado bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PrefixGNN: GINEConv x3 sobre grafo de sucesion directa. EventTransformer: encoder transformer (d_model 512, 8 capas, 8 cabezas, longitud 256) |
| Parametros totales | PrefixGNN: ~160k. EventTransformer: ~27M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 100 eventos por prefijo (truncado a los mas recientes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo sobre eventos estructurados, no texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoints en carpetas por modelo) |

## Arquitectura y entrenamiento

PrefixGNN opera sobre el grafo de sucesion directa bidireccional del prefijo de caso mediante tres capas GINEConv de paso de mensajes. Cada evento se representa con embedding de actividad de 32 dimensiones, embedding de recurso de 16 dimensiones y siete caracteristicas numericas (tiempo transcurrido desde el evento anterior y desde el inicio del caso, hora en sin/cos, dia de la semana, importe del log y posicion). La lectura combina mean-pool, max-pool y el embedding del ultimo evento mediante un MLP, totalizando unos 160k parametros entrenados desde cero por registro.

EventTransformer es un encoder transformer con d_model 512, 8 capas y 8 cabezas, con tokens formados por embedding de actividad (64d), recurso (32d), identificador de log (16d) y seis caracteristicas numericas. El preentrenamiento emplea modelado enmascarado del siguiente evento sobre ventanas de 256 con paso 64, muestreadas de un corpus de 12 a 18 registros, durante 40 epocas (unos 20 millones de eventos entrenables). El ajuste fino por registro usa una nueva cabeza de clasificacion local inicializada desde la global, atencion completamente bidireccional, 30 epocas, parada temprana por exactitud de validacion (paciencia 5) y tasa de aprendizaje 3e-4 con decaimiento coseno.

## Capacidades

- Prediccion de la siguiente actividad en un caso en curso, devolviendo las top-k clases mas probables.
- Modelado de prefijos de hasta 100 eventos, con truncado a los mas recientes.
- Manejo de atributos de evento: actividad, recurso, marca temporal y caracteristicas derivadas (tiempos, hora, dia de la semana, posicion).
- Uso opcional del importe solicitado a nivel de caso como caracteristica.
- Mapeo de actividades y recursos desconocidos a un token UNK.
- Ensamblado de probabilidades entre modelos con pesos seleccionados en validacion.
- Transferencia a registros no vistos mediante el transformer preentrenado y ajustado.
- No soporta tool calling, agentes, vision, audio ni generacion de texto libre.

## Casos de uso

- Monitorizacion predictiva de procesos de negocio: dado el prefijo de un caso en un sistema de tramitacion, el modelo predice la siguiente actividad para detectar desviaciones del flujo esperado y alertar a los gestores.
- Priorizacion de colas de trabajo: en un registro de solicitudes (por ejemplo, BPIC 2012 de tramitacion de prestamos), la prediccion de la siguiente actividad permite anticipar la carga por tipo de tarea y reasignar recursos.
- Deteccion temprana de casos anomalos: comparar la actividad predicha con la observada en produccion para marcar casos con comportamiento atipico que requieran revision manual.
- Estimacion de tiempos restantes y planificacion: combinando la secuencia predicha con las marcas temporales del prefijo, se pueden construir estimaciones de progreso del caso.
- Transferencia a nuevos dominios de proceso: el transformer preentrenado multi-log permite ajustar rapidamente un modelo a un registro nuevo con pocos datos, como demuestra el caso de BPIC 2015 municipio 1.
- Investigacion en process mining: servir como referencia reproducible con protocolo temporal a nivel de caso y lineas base incluidas para comparar nuevos metodos de prediccion de siguiente actividad.
- Integracion en pipelines de analitica de eventos: los scripts de inferencia (inference.py para GNN con torch-geometric y fm_inference.py solo con torch y numpy) permiten desplegar el modelo como componente de un sistema de monitorizacion.

## Benchmarks y rendimiento

Resultados sobre conjuntos de prueba con el protocolo descrito (exactitud y macro-F1 entre parentesis):

| Log | Casos / eventos / clases | Mayoritaria | Argmax-1 | MLP-last10 | GNN | Transformer ajustado | Mejor ensamblado |
|---|---|---|---|---|---|---|---|
| BPIC 2012 | 13,1k / 164k / 23 | 0,1303 | 0,5726 | 0,7636 | 0,7742 (0,637) | 0,7619 (0,611) | 0,7768 (gnn+distill+argmax) |
| BPIC 2014 | 46,6k / 467k / 39 | 0,1839 | 0,3637 | 0,4728 | 0,5368 (0,351) | 0,5272 (0,356) | no disponible (truncado en la informacion) |
| BPIC 2017 | no disponible | no disponible | no disponible | no disponible | 0,8151 (0,6365) | 0,8210 (0,6632) | no disponible |
| BPIC 2018 | no disponible | no disponible | no disponible | no disponible | no disponible | 0,8718 (0,5347) | no disponible |
| BPIC 2015 (mun. 1) | no disponible | no disponible | no disponible | no disponible | no disponible | 0,4277 (0,1863) | no disponible |

El transformer ajustado supera a la GNN en BPIC 2017 (+0,6 pp de exactitud, +2,7 pp de F1) y en BPIC 2018 (+0,6 pp de exactitud, +3,3 pp de F1), y en transferencia pura sobre BPIC 2015 municipio 1 (+1,1 pp de exactitud). En BPIC 2012 la GNN es el mejor modelo individual.

## Requisitos de hardware

- PrefixGNN (~160k parametros): inferencia en CPU sin problema; VRAM despreciable.
- EventTransformer (~27M parametros): cabe holgadamente en cualquier GPU de consumo; se estima menos de 1 GB de VRAM en precision FP32 para el modelo y los tensores de entrada.
- GPU recomendadas: no se especifican en la informacion; por tamano, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente. Para el preentrenamiento multi-log se requeriria una GPU de mayor capacidad, no detallada.
- Opciones de despliegue: los scripts oficiales usan PyTorch; la GNN requiere torch-geometric y el transformer solo torch y numpy. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrefixGNN (este repo) | ~160k | 100 eventos | GNN sobre grafo de sucesion directa | MIT | Hugging Face |
| EventTransformer (este repo) | ~27M | 100 eventos | Transformer preentrenado y ajustado | MIT | Hugging Face |
| Linea base argmax-1 | 0 (conteo) | ultimo evento | Estadistico de primer orden | no aplica | incluida en el estudio |
| MLP-last10 | no disponible | 10 eventos | MLP sobre ultimas actividades | no aplica | incluida en el estudio |

No se dispone de comparacion con modelos externos de prediccion de siguiente actividad en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en prediccion de siguiente actividad sobre registros de eventos; no es un modelo de lenguaje y no genera texto.
- La longitud de contexto efectiva es de 100 eventos; prefijos mas largos se truncan, lo que puede perder informacion en casos extensos.
- Actividades y recursos no vistos se mapean a UNK, lo que degrada la prediccion en dominios con vocabularios distintos a los del entrenamiento.
- El rendimiento en BPIC 2015 municipio 1 es bajo en terminos absolutos (exactitud 0,4277, macro-F1 0,1863), lo que refleja la dificultad de la transferencia a registros con distribuciones distintas.
- Los resultados dependen del protocolo de division temporal a nivel de caso; otras particiones pueden arrojar cifras distintas.
- No se documentan sesgos especificos ni evaluaciones de robustez mas alla de los registros BPI.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El repositorio mezcla dos familias de modelos bajo la etiqueta de pipeline graph-ml; es necesario comprobar que checkpoint se descarga y usar el script de inferencia correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Polifemus/prefix-next-activity
- Paper citado (arXiv:2503.03197): https://arxiv.org/abs/2503.03197
- Paper citado (arXiv:2607.27797): https://arxiv.org/abs/2607.27797
- Paper citado (arXiv:2606.15868): https://arxiv.org/abs/2606.15868
