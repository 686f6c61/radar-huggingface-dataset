# TristanWong/lwc-physionet2012

## Resumen

`TristanWong/lwc-physionet2012` es una coleccion de checkpoints de investigacion para prediccion de mortalidad intrahospitalaria sobre el benchmark PhysioNet Challenge 2012. Forma parte del trabajo "Learning Without Clocks: Tie Invariance and the State Cost of Event Order" (arXiv:2610.37823), firmado por Han Wang, Yiling Ma, Jingyuan Bao, Wanjia Huang, Juntao Wu, Saiao Zhou y Yuman Nie, y publicado por el usuario TristanWong.

El repositorio no contiene un modelo de lenguaje, sino pesos de redes neuronales recurrentes y de eventos para series temporales clinicas irregulares. Incluye tres semillas de cada una de seis variantes: ADD, CFE dirigido, GRU, Decay-GRU, Grouped-GRU y GRU-D. La propuesta tecnica central es el aprendizaje sin reloj ("learning without clocks"): modelos que procesan eventos sin depender de marcas temporales explicitas, junto con el analisis de invariancia ante empates y del coste de estado del orden de eventos.

Su relevancia es acotada pero clara para la comunidad de series temporales clinicas: ofrece pesos reproducibles, verificables por SHA-256 mediante un loader propio, para comparar baselines recurrentes clasicos frente a formulaciones libres de reloj en un benchmark estandar. No es un modelo de proposito general ni esta validado para atencion al paciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales para eventos y series temporales irregulares: ADD, CFE dirigido y baselines recurrentes (GRU, Decay-GRU, Grouped-GRU, GRU-D) |
| Parametros totales | No disponible (no se especifica el recuento por checkpoint) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (entrada por vector de caracteristicas o secuencia de minutos agrupados, segun variante) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en precision de entrenamiento (PyTorch `.pt`) |
| Idiomas soportados | Ingles (etiqueta `en`); la tarea es numerica, no linguistica |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pt`), con manifiesto `CHECKPOINT_MANIFEST.json` e indice `INDEX.csv` |

## Arquitectura y entrenamiento

El repositorio agrupa seis familias de modelos evaluadas sobre PhysioNet Challenge 2012. ADD y CFE dirigido reciben vectores de caracteristicas ya preparados; la primera capa lineal del checkpoint define la anchura de entrada requerida. Los baselines recurrentes (GRU, Decay-GRU, Grouped-GRU y GRU-D) usan sus propios formatos de entrada, ya sea secuencia o minutos agrupados. La salida en todos los casos es un unico logit de mortalidad por muestra.

El entrenamiento se realizo sobre el benchmark PhysioNet 2012 con tres semillas por variante, lo que permite medir varianza entre ejecuciones. La contribucion metodologica del paper es el estudio de la invariancia ante empates y del coste de estado asociado al orden de los eventos, motivando formulaciones que no requieren reloj explicito. No se detallan en la informacion disponible el numero de tokens, la composicion exacta del dataset ni el uso de tecnicas de ajuste como RLHF o DPO, que no aplican a este tipo de tarea.

## Capacidades

- Prediccion de mortalidad intrahospitalaria a partir de series temporales clinicas irregulares (PhysioNet Challenge 2012).
- Procesamiento de eventos sin marcas temporales explicitas en las variantes ADD y CFE.
- Soporte de baselines recurrentes con distintos mecanismos de decaimiento y agrupacion temporal (Decay-GRU, Grouped-GRU, GRU-D).
- Salida de un logit de mortalidad por muestra, apta para clasificacion binaria tras aplicar sigmoide.
- Verificacion de integridad de pesos mediante SHA-256 a traves del loader del proyecto.
- No dispone de generacion de texto, codigo, matematicas, vision, audio, tool calling ni capacidades de agente.

## Casos de uso

- Investigacion reproducible en series temporales clinicas: los checkpoints con tres semillas permiten replicar comparativas entre ADD, CFE y baselines recurrentes bajo el mismo protocolo de evaluacion.
- Estudio de invariancia temporal: usar las variantes libres de reloj para analizar como cambia el rendimiento cuando se altera el orden o los empates de eventos.
- Benchmarking de modelos de eventos: emplear los pesos como referencia fija al evaluar nuevas arquitecturas sobre PhysioNet 2012.
- Docencia y formacion: ilustrar el efecto del decaimiento y la agrupacion temporal comparando Decay-GRU, Grouped-GRU y GRU-D con la misma preparacion de datos.
- Validacion de pipelines de datos clinicos: comprobar que la preparacion de entradas (vectores para ADD/CFE, secuencias o minutos agrupados para los baselines) produce formas y salidas coherentes.
- Analisis de sensibilidad a semilla: cuantificar la variabilidad entre las tres semillas de cada variante antes de fijar conclusiones.
- Pruebas de integracion en infraestructura de ML: verificar descarga, checksum y carga en CPU mediante el ejemplo sintetico del repositorio.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre los conjuntos B y C (4.000 estancias cada uno), evaluados con los mismos modelos ajustados:

| Modelo | AUROC set B | AUROC set C |
|---|---|---|
| ADD | 82,67 % | 84,29 % |
| CFE | 81,40 % | 81,79 % |

No se han publicado en la informacion disponible resultados para las variantes GRU, Decay-GRU, Grouped-GRU ni GRU-D, ni metricas adicionales como AUPRC o calibracion.

## Requisitos de hardware

- VRAM estimada: no disponible; los modelos son pequenos (repo de 0,0 GB) y el ejemplo de la model card se ejecuta en CPU con una entrada sintetica.
- GPU recomendadas: no se especifican; por el tamano del repositorio, cualquier GPU consumer es suficiente y la CPU es viable para inferencia.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: carga directa con PyTorch mediante `lwc.pretrained.loader`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lwc-physionet2012 (ADD/CFE) | No disponible | No disponible | Mortalidad PhysioNet 2012 | No disponible | Hugging Face |
| lwc-physionet2012 (GRU, Decay-GRU, Grouped-GRU, GRU-D) | No disponible | No disponible | Mortalidad PhysioNet 2012 | No disponible | Hugging Face |
| Otros modelos de series temporales clinicas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas externas.

## Limitaciones y advertencias

- Los modelos no han sido validados para atencion al paciente; su uso clinico esta explicitamente desaconsejado por el autor.
- Solo se distribuyen parametros: no se incluyen grabaciones crudas ni etiquetas individuales de evaluacion, por lo que reproducir los resultados exige el dataset original y el protocolo de evaluacion.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial.
- El rendimiento reportado se limita a AUROC en los conjuntos B y C; no hay datos de calibracion, sesgo ni subgrupos.
- Al ser un modelo de investigacion con 0 descargas y 0 likes, no existe evidencia de uso en produccion ni soporte de la comunidad.
- La entrada debe prepararse segun la variante (vectores para ADD/CFE, secuencias o minutos agrupados para los baselines); un formato incorrecto invalida la inferencia.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de extrapolacion incorrecta fuera de la distribucion de PhysioNet 2012.

## Enlaces

- Hugging Face: https://huggingface.co/TristanWong/lwc-physionet2012
- Paper: https://arxiv.org/abs/2610.37823
- Repositorio GitHub: https://github.com/TristanWH/learning-without-clocks
- Definiciones de modelo (loader): https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/lwc/pretrained/loader.py
- Preparacion de datos: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/benchmarks/DATA_PREPARATION.md
- Ejemplos de entrada: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/scripts/smoke_pretrained.py
- Manifiesto de checkpoints: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/checkpoints/CHECKPOINT_MANIFEST.json
