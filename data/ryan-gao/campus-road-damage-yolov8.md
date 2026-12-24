# Ryan-Gao/campus-road-damage-yolov8

## Resumen

Campus road damage YOLOv8 es un proyecto personal de deteccion de danos en pavimentos desarrollado por el autor Ryan-Gao en el contexto de la Universidad de Tongji. Consiste en un modelo YOLOv8 entrenado sobre el conjunto de datos publico RDD2022 para detectar tres tipos de danos viales (fisuras, piel de cocodrilo y baches) y, mediante calibracion con cinta metrica, convertir la longitud en pixeles de las cajas detectadas a centimetros.

El modelo se presenta como un ejercicio formativo de portfolio que cubre todo el flujo de trabajo: anotacion de datos, evaluacion del modelo, conversion de tamaños y analisis de errores. No esta pensado para inspeccion real de carreteras ni para mediciones de obra. Su principal limitacion, reconocida por el autor, es una fuerte brecha de dominio entre el entrenamiento (imagenes lejanas de RDD2022) y el test (fotografias cenitales a unos 50 cm), lo que hunde la tasa de acierto en el conjunto de prueba independiente.

La arquitectura es YOLOv8, un detector de objetos single-stage del ecosistema Ultralytics. No se especifican parametros totales, longitud de contexto ni licencia en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 (detector de objetos single-stage, familia Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo visual) |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El modelo es un detector de objetos YOLOv8, la arquitectura de red neuronal convolucional de una sola etapa de Ultralytics. No se proporcionan detalles concretos del backbone, del cuello o de la cabeza en la model card, ni la variante exacta de escala (n, s, m, l, x).

El entrenamiento y la validacion se realizaron con el conjunto de datos publico RDD2022, utilizando la mayor parte de sus imagenes para entrenar y una pequena parte para validar; las anotaciones de RDD2022 corresponden a los creadores del conjunto. Para el test independiente se anotaron a mano 13 fotos de campus (9 fisuras, 3 pieles de cocodrilo y 1 bache) que no participaron en el entrenamiento. El modelo solo produce cajas en pixeles: la longitud en centimetros se obtiene multiplicando la longitud en pixeles de la caja por un factor de calibracion derivado de una cinta metrica, nunca directamente por el modelo.

## Capacidades

- Deteccion de danos viales en imagen: fisuras, piel de cocodrilo y baches.
- Salida exclusivamente en pixeles (cajas delimitadoras); la conversion a centimetros requiere calibracion externa con cinta metrica.
- Conversion de longitud de caja a centimetros mediante factor de escala calibrado.
- Tareas de evaluacion: calculo de mAP50, precision, recall y error de longitud frente a mediciones manuales.
- No se documentan capacidades de lenguaje, generacion de texto, tool calling, agentes, vision generalista ni audio.
- Idiomas y soporte multilingue: no disponible (modelo de deteccion visual, sin texto).

## Casos de uso

- Portfolio educativo de vision por computador: mostrar de forma completa un ciclo de anotacion, entrenamiento, evaluacion y analisis de errores con un caso real, util como pieza de candidatura.
- Practica de reentrenamiento y ajuste fino: servir de base para experimentos con muestras cenitales y de corta distancia, o con tecnicas de slicing inference para reducir la brecha de dominio.
- Deteccion de baches y fisuras en entornos controlados: en campus o piloto academico, donde la captura a 50 cm y la iluminacion constante permiten acotar el error.
- Estudio de conversion de medidas: ejemplo documentado de calibracion cinta metrica-a-pixeles con error absoluto medio del 12,6 % en las detecciones acertadas.
- Benchmark de dominio: evaluar el efecto de la distribucion de entrenamiento (RDD2022 lejano) frente a imagenes cercanas, cuantificando la caida de mAP50 del 72,58 % al 18,7 %.
- Aprendizaje de evaluacion estricta: usar el conjunto de 13 imagenes etiquetadas manualmente como caso de prueba para entrenar habilidades de analisis de falsos negativos (8 de 13) y falsos positivos (1 de 13).
- No se recomienda como base operativa para inspeccion vial real ni para mediciones de obra.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| RDD2022 (validacion) mAP50 | 72,58 % |
| Campus 13 imagenes (test independiente), detecciones correctas | 4 de 13 |
| Campus 13 imagenes, falsos negativos | 8 de 13 |
| Campus 13 imagenes, falsos positivos | 1 de 13 |
| Campus 13 imagenes, recall | 22,2 % |
| Campus 13 imagenes, mAP50 | 18,7 % |
| Error absoluto medio de longitud (en las 4 detecciones acertadas) | 12,6 % |

La model card advierte explicitamente que la anchura de la caja no sirve para estimar el ancho de la fisura y que el error de estimacion de anchura es grande; el proyecto no defiende que la anchura sea estimable.

## Requisitos de hardware

- No se proporcionan requisitos de VRAM ni de GPU en la informacion disponible.
- Al ser un detector YOLOv8 de tipo convolucional, es esperable que quepa en GPU de consumo, pero no hay datos concretos de escala, pesos ni VRAM en la model card.
- GPU recomendadas: no disponible.
- Opciones de despliegue: no disponible (el ecosistema Ultralytics suele soportar ONNX, TensorRT y llama.cpp no aplica aqui por ser vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Campus road damage YOLOv8 | no disponible | no disponible | mAP50 72,58 % en RDD2022; 18,7 % en campus | no disponible | Hugging Face |
| Otros detectores de danos viales basados en YOLO sobre RDD2022 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Detectores de la familia YOLOv8 estandar (Ultralytics) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Gran brecha de dominio: el entrenamiento usa imagenes lejanas de RDD2022 y el test imagenes cenitales a unos 50 cm; la mAP50 cae de 72,58 % a 18,7 % y el recall al 22,2 %.
- No apto para inspeccion vial real ni para mediciones de ingenieria; la model card lo declara explicitamente como proyecto de aprendizaje sin uso operativo.
- La anchura de la caja no sustituye a la anchura de la fisura; el proyecto no defiende que la anchura sea estimable.
- La longitud en centimetros no la produce el modelo: depende de una calibracion manual con cinta metrica cuya precision no se especifica.
- No hay datos de licencia, idiomas, peso de parametros, ni cuantizaciones en la informacion disponible, lo que impide evaluar su uso comercial.
- El conjunto de test independiente es muy pequeno (13 imagenes), por lo que las metricas tienen alta varianza.
- El uso comercial no puede determinarse con la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ryan-Gao/campus-road-damage-yolov8
- Conjunto de datos RDD2022: no disponible en la informacion proporcionada.
