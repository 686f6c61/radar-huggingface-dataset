# Travor278/ict-zn-agent

## Resumen

ict-zn-agent es un paquete de pesos y modelos auxiliares para la deteccion automatica de cortocircuitos de placas en cubas de electrolisis de zinc a partir de imagenes termicas infrarrojas en falso color. Lo publica el usuario Travor278 en Hugging Face y procede de un trabajo de investigacion con datos de una planta real: 16 cubas monitorizadas cada 30 minutos durante mayo de 2023, con 1193 fotogramas etiquetados en tres niveles de gravedad (leve, media y grave).

El nucleo del paquete es un detector YOLO11s entrenado a 1280 px, acompanado de un segundo detector YOLO11s con datos aumentados, una "contabilidad de evidencias" en cascada (pickle con modelos y umbrales de parada), un recalificador de gravedad termica y un modelo de prediccion de conversion a grave. Se incluyen ademas los pesos de comparacion (Faster R-CNN, DETR, RT-DETR-L, YOLO11m y una variante de clase unica) y parametros de reglas para una demostracion en electrolisis de cobre.

Su relevancia radica en dos puntos: la deteccion de cortocircuitos en cubas es una tarea industrial critica que tradicionalmente depende de inspeccion humana, y el trabajo documenta de forma explicita el fuerte sesgo de fuga temporal en las particiones aleatorias habituales en la literatura (el mAP@0.5:0.95 cae a un tercio al pasar de particion aleatoria a particion por fechas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deteccion de objetos: YOLO11s (principal y aumentado); comparativas con Faster R-CNN R50-FPN, DETR R50, RT-DETR-L y YOLO11m; modelos auxiliares scikit-learn en pickle |
| Parametros totales | No disponible (YOLO11s y YOLO11m no declaran recuento en la informacion; YOLO11s es la variante pequena) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen a 1280 px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch/Ultralytics), `.pkl` (pickle de Python con objetos scikit-learn y clases del proyecto), `.npy`, `.json` |

## Arquitectura y entrenamiento

El detector principal es un YOLO11s de Ultralytics con tres clases (`slight`, `middle`, `serious`) y entrada de 1280 px. Se entrena sobre 1193 fotogramas de 16 cubas con etiquetas de gravedad, con particion cronologica: 1-16 de mayo para entrenamiento, 17-19 para validacion y 20-31 para prueba. Todos los umbrales, modelos y reglas se seleccionan usando solo los primeros 19 dias, lo que evita fuga temporal. La variante aumentada anade 1316 imagenes sinteticas de interferencias generadas por un modulo propio denominado ElecAug. La potenciacion de color se desactiva durante el entrenamiento porque el tono codifica temperatura en la imagen en falso color.

Sobre los detectores se construye una cadena en cascada con tres componentes: una contabilidad de evidencias (`ledger.pkl`) que combina fases de peritaje y umbrales de parada con calibracion de la "probabilidad de cortocircuito"; un recalificador de gravedad (`grader.pkl`) que reinterpreta leve/media/grave a partir de la evidencia termica; y un modelo de prediccion de conversion a grave (`forecast.pkl`) que ordena candidatos y emite probabilidad de agravamiento. Se aportan tambien modelos comparativos entrenados con el protocolo de la tesis de referencia (Faster R-CNN, DETR, RT-DETR-L) bajo particion aleatoria y por fechas, ademas de validacion cruzada temporal en 4 pliegues (`y11s_cv1` a `cv4`) para obtener predicciones fuera de muestra en dias de entrenamiento.

## Capacidades

- Deteccion de cortocircuitos de placas en imagenes termicas infrarrojas en falso color, con clasificacion en tres niveles de gravedad y variante de clase unica (`short`).
- Combinacion multi-experto en cascada para filtrar falsos positivos y reordenar candidatos mediante contabilidad de evidencias.
- Recalificacion de gravedad a partir de la evidencia termica y prediccion de conversion a grave con probabilidad calibrada.
- Estimacion de indice de calor relativo mediante tabla de consulta (`palette_lut.npy`) y calculo de distancia entre placas tras rectificacion (`pitch.json`).
- Deteccion de patrones de calentamiento en cobre electrolitico mediante reglas sin entrenamiento (no hay modelo entrenado para cobre).
- Sin capacidad de texto, razonamiento simbolico, tool calling ni agentes conversacionales; el termino "agent" del identificador alude a la cadena de peritaje, no a un agente LLM.
- No dispone de modo de reflexion ni de etiquetas think.

## Casos de uso

- Monitorizacion continua de cubas de zinc: el paquete procesa fotogramas cada 30 minutos y emite detecciones con clase y caja, integrables en un sistema de alarma de planta.
- Priorizacion de inspeccion humana: la salida de deteccion ordenada por probabilidad permite dirigir al operario hacia las placas con mayor riesgo de cortocircuito grave.
- Prediccion de agravamiento: `forecast.pkl` ordena las placas candidatas de las siguientes horas y ofrece una probabilidad de conversion a grave, util para planificar intervenciones antes del fallo.
- Auditoria y trazabilidad de falsos positivos: la contabilidad de evidencias expone el peritaje por fases, lo que facilita revisiones post-mortem de alarmas (reduccion de 1227 a 988 falsos positivos por placa en el conjunto de prueba).
- Evaluacion comparativa de detectores: el paquete incluye pesos de Faster R-CNN, DETR, RT-DETR-L y YOLO11m para analisis metodologicos sobre fuga temporal, reproducible con los scripts de carga documentados.
- Extension a electrolisis de cobre en modo demostracion: reglas sin entrenamiento basadas en calentamiento relativo entre placas de la misma cuba, utiles como plantilla para nuevas lineas de produccion.
- Investigacion academica: la separacion por fechas y la validacion cruzada temporal permiten estudiar la generalizacion fuera de distribucion en datos industriales de series temporales con muestreo periodico.

## Benchmarks y rendimiento

Resultados en dias de prueba (20-31 de mayo, 419 fotogramas):

| Metrica | Solo deteccion | Cadena de peritaje |
|---|---|---|
| Falsos positivos por placa | 1227 | 988 |
| Recall de placas | 0.823 | 0.824 |
| Recall de placas graves | 0.4 % | 33.5 % |
| Cobertura de prediccion de grave (top 3 por fotograma) | 22 % (aleatorio) | 69 % |

La documentacion advierte que la columna de la cadena de peritaje se recalculo el 2026-12-27 con datos disponibles en linea, y que los ficheros `ledger.pkl` del repositorio estan ajustados antes de esa correccion; los valores de la tabla no se obtienen con ellos.

Comparativa de detectores con el protocolo de la tesis de referencia (mAP@0.5:0.95 / @0.75 / @0.5):

| Modelo | Particion aleatoria | Particion por fechas |
|---|---|---|
| Faster R-CNN | 74.2 / 78.5 / 90.8 | 19.3 / 13.1 / 40.7 |
| DETR | 48.8 / 51.9 / 80.9 | 8.2 / 4.0 / 21.3 |
| RT-DETR-L | 75.9 / 80.3 / 89.4 | 21.6 / 16.4 / 44.1 |
| YOLO11s | 77.1 / 83.4 / 92.5 | 23.3 / 18.2 / 47.6 |

El detector principal obtiene un mAP50 de 0.48 en tres clases y 0.85 en clase unica en el conjunto de prueba (cifra agregada por Ultralytics; la diferencia frente al 47.6 de la tabla se atribuye al metodo de interpolacion de AP). Los resultados no son comparables directamente con la tabla 5-5 de la tesis porque esta emplea otro conjunto de 1000 imagenes y aplica correccion de distorsion previa.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la informacion publicada. Por el tamano de la familia YOLO11s y la resolucion de 1280 px, se espera ejecucion en GPU de gama media, pero no hay medicion oficial.
- GPU recomendadas: no disponible. La documentacion indica compatibilidad con torch 2.8, torchvision 0.22, transformers 5.24 y ultralytics 8.4.
- Ejecucion en GPU de consumo: no confirmado por el autor; el tamano del paquete completo (1.0 GB) incluye multiples detectores y modelos comparativos, pero la inferencia con un unico YOLO11s seria ligera.
- Opciones de despliegue: Ultralytics `YOLO` para el detector principal; `RTDETR` para la comparativa; carga directa de Faster R-CNN y DETR con torchvision y transformers; los ficheros `.pkl` requieren el codigo del proyecto (no publicado) por depender de clases propias.
- Latencia y rendimiento: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Particion por fechas (mAP@0.5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11s (principios) | YOLO11s | 3 (leve/media/grave) | 47.6 | AGPL-3.0 | Pesos incluidos |
| YOLO11m (principios) | YOLO11m | 3 | No disponible en el texto | AGPL-3.0 | Pesos incluidos |
| RT-DETR-L | RT-DETR-L | 3 | 44.1 | AGPL-3.0 | Pesos incluidos |
| Faster R-CNN | R50-FPN torchvision | 4 (fondo + 3) | 40.7 | BSD-3-Clause (backbone COCO) | Pesos incluidos |
| DETR | R50 transformers | 3 | 21.3 | No disponible en el texto | Pesos incluidos |

No se ofrecen alternativas publicas equivalentes para deteccion de cortocircuitos en electrolisis con datos comparables; el propio paquete incluye los comparativos de referencia.

## Limitaciones y advertencias

- La entrada debe ser la imagen en falso color original de la camara empleada en el entrenamiento. Cambiar de camara o de paleta de color exige reentrenar el detector.
- La particion aleatoria infla los resultados por fuga entre fotogramas vecinos separados 30 minutos; el mAP@0.5:0.95 cae a aproximadamente un tercio con particion por fechas. No utilice metricas de particion aleatoria para estimar rendimiento real.
- El recall de placas graves con la cadena de peritaje es 33.5 %, bajo para produccion sin supervision humana.
- La calibracion de gravedad es debil: el mAP50 de tres clases (0.48) es muy inferior al de clase unica (0.85).
- Los ficheros `ledger.pkl` del repositorio no corresponden a los resultados corregidos del 2026-12-27; los ficheros `.pkl` contienen objetos scikit-learn y clases propias, y el codigo del proyecto no es publico, por lo que solo deben cargarse desde fuentes fiables.
- La parte de cobre electrolitico es solo una demostracion sin modelo entrenado: los dos parametros de regla se ajustaron y verificaron sobre las mismas 100 secciones, lo que sesga los resultados al alza, y no hay confirmacion en planta; debe interpretarse como "posible cortocircuito".
- Los datos de entrenamiento son de una planta concreta (mayo de 2023) y no son publicos; la transferencia a otras plantas, condiciones o composiciones de electrolito no esta validada.
- La licencia AGPL-3.0 impone obligaciones de copyleft sobre paquetes derivados de Ultralytics; las condiciones de uso comercial deben revisarse antes de integrar en producto.
- Riesgo de alucinacion aplicable a modelos de vision: no detecta placas sin evidencia visual y puede producir cajas espurias, motivo por el que parte del diseno se dedica a filtrar falsos positivos.

## Enlaces

- [Hugging Face: Travor278/ict-zn-agent](https://huggingface.co/Travor278/ict-zn-agent)
- No se han encontrado articulos, repositorios, demos ni papers adicionales en la informacion proporcionada.
- Referencia externa mencionada en la model card: tesis de Chouin Zhancong (zhuan canzong) sobre deteccion de cortocircuitos en electrolisis de zinc; el documento no incluye enlace directo.
