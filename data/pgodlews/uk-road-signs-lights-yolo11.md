# pgodlews/uk-road-signs-lights-yolo11

## Resumen

`uk-road-signs-lights-yolo11` es un detector de objetos basado en YOLO11, afinado por el usuario pgodlews, especializado en senalizacion vial y semaforos del Reino Unido captados desde camara frontal de salpicadero (dashcam). Su aportacion principal es unificar en una sola pasada de inferencia lo que antes requería dos detectores separados: uno para senales de trafico y otro para semaforos. El modelo devuelve ocho grupos de senales y tres tipos de cabeza de semaforo en una única pasada hacia adelante de la red.

El modelo parte de los pesos preentrenados de Ultralytics YOLO11 y se ofrece en tres variantes: `unified11-v2-m` (YOLO11m, 20,1 M de parametros, la recomendada por el autor), `unified11-v2-s` (YOLO11s, 9,4 M de parametros, aproximadamente el doble de rapida) y `unified11-v3-m` (reentrenada con un conjunto con mas senales raras y etiquetas corregidas). Se distribuye en formato PyTorch (`.pt`) y como exportaciones ONNX con entrada fija de 1x3x960x1280, pensadas para construir motores TensorRT, por ejemplo en plataformas Jetson.

Es relevante ahora porque aborda un problema practico de percepcion para conduccion asistida y analisis de video de trafico en el contexto britanico, donde la senalizacion difiere de la europea continental y continental-americana. El autor publica pesos y mediciones, pero no los datos de entrenamiento ni el codigo que los genero, lo que condiciona su reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (Ultralytics), detector de objetos de una etapa |
| Parametros totales | 20,1 M (`unified11-v2-m`, `unified11-v3-m`); 9,4 M (`unified11-v2-s`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de imagen 960x1280 |
| Tipos de cuantizacion | no disponible (se distribuyen pesos `.pt` y ONNX para construir TensorRT; el autor no detalla cuantizaciones) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`) y ONNX (opset 17, entrada 1x3x960x1280, batch 1) |

## Arquitectura y entrenamiento

Se trata de un detector YOLO11 de la familia Ultralytics, afinado sobre los pesos base `Ultralytics/YOLO11`. La red opera sobre fotogramas de 1280x960 procedentes de la camara frontal de un Tesla HW3 a 36 fps, y en produccion se infiere a `imgsz=1280`. El modelo detecta 11 clases en una sola pasada: ocho grupos de senales (`speed_limit`, `national_speed_limit`, `red_circle_other`, `red_triangle`, `blue_circle`, `give_way_stop` y otras) y tres tipos de cabeza de semaforo (incluida `signal_head`). La salida de cajas se disena para alimentar clasificadores de segunda etapa ya publicados en los repositorios `uk-traffic-signs-yolo11` y `uk-traffic-lights-yolo11`, que nombran la senal concreta (54 clases, recortes de 96x96) y leen la lampara encendida.

Los datos de entrenamiento proceden de la grabacion de un unico vehiculo en carreteras del Reino Unido, en condiciones de dia, crepusculo y noche. El autor no publica ni el conjunto de datos ni el codigo que lo construyo. Las tres variantes se entrenaron con conjuntos distintos: `v2` sobre un conjunto base, y `v3` sobre un conjunto posterior con mas senales raras y huecos de etiquetado rellenados. No se documentan en la informacion disponible detalles sobre numero de tokens (no aplica), composicion exacta del dataset, ni si hubo etapas de RLHF/DPO (no aplica a deteccion). Las exportaciones ONNX se validaron contra los `.pt` en seis fotogramas de prueba, con una diferencia maxima de 1,1e-5 respecto al mayor valor de salida.

## Capacidades

- Deteccion de senales de trafico del Reino Unido agrupadas en ocho clases en una sola pasada.
- Deteccion de tres tipos de cabeza de semaforo, incluida la clase `signal_head`.
- Deteccion conjunta de senales y semaforos en el mismo fotograma, sustituyendo a dos detectores separados.
- Salida de cajas delimitadoras con clase y confianza, compatible con los clasificadores de segunda etapa de los repositorios hermanos para nombrar senales y leer lamparas.
- Inferencia sobre video de dashcam frontal a 1280x960 y 36 fps de captura.
- Exportacion a ONNX para despliegue con TensorRT (orientado a Jetson).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un detector de vision puro.

## Casos de uso

- Analisis de video de flota: procesar grabaciones de dashcam de vehiculos de empresa para inventariar senales y semaforos encontrados en ruta, usando `unified11-v2-m` a 1280 px por su mejor equilibrio en las pruebas del autor.
- Sistemas de asistencia a la conduccion (ADAS) en prototipos: alimentar un modulo de percepcion que detecte limites de velocidad y senales de ceda el paso en tiempo real, con la variante `unified11-v2-s` si se prioriza velocidad de inferencia.
- Despliegue en dispositivos embebidos: exportar el ONNX a TensorRT para ejecutarlo en una Jetson dentro de un vehiculo, aprovechando que el autor incluye las exportaciones de las tres variantes.
- Auditoria de infraestructura viaria: revisar recorridos grabados para localizar semaforos y senales y detectar ausencias o deterioros, con la etapa de clasificacion para identificar la senal concreta.
- Etiquetado asistido de nuevos conjuntos: usar el detector como preetiquetador de fotogramas de dashcam y revisar manualmente las cajas, dado que el autor entreno con etiquetado automatico.
- Investigacion en percepcion vial britanica: emplear los pesos como linea base para comparar detectores en el dominio de senalizacion del Reino Unido, teniendo en cuenta que los conjuntos de prueba no estan publicados.
- Analisis de semaforos en intersecciones: combinar la deteccion de `signal_head` con el clasificador de lampara encendida del repositorio `uk-traffic-lights-yolo11` para determinar el estado del semaforo en cada fotograma.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). Los conjuntos de prueba estan etiquetados de forma automatica y no se han publicado.

Conjunto de prueba de senales UK front-dashcam (742 fotogramas, 1.406 cajas, 8 clases de senal):

| Variante | mAP50 | mAP50-95 |
|---|---:|---:|
| unified11-v2-m | 0,860 | 0,678 |
| unified11-v2-s | 0,852 | 0,668 |
| unified11-v3-m | 0,853 | 0,673 |

Conjunto de prueba de semaforos UK front-dashcam (570 fotogramas, 1.990 cajas, 3 clases de semaforo):

| Variante | mAP50 | mAP50-95 |
|---|---:|---:|
| unified11-v2-m | 0,730 | 0,579 |
| unified11-v2-s | 0,680 | 0,529 |
| unified11-v3-m | 0,671 | 0,534 |

Recortes de semaforo revisados manualmente (143 cabezas frontales):

| Variante | Recall (cabezas encontradas con la clase correcta) |
|---|---:|
| unified11-v2-m | 0,944 (135 de 143) |
| unified11-v3-m | 0,944 (135 de 143) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano (20,1 M de parametros en `-m` y 9,4 M en `-s`) el modelo es muy ligero y cabe con holgura en cualquier GPU consumer moderna.
- GPU recomendadas: no especificadas por el autor; por el perfil del modelo, tarjetas como RTX 3060 o superiores son suficientes. El autor orienta el despliegue a TensorRT en Jetson.
- Cabe en GPU consumer: si, dado el reducido numero de parametros y la entrada de 960x1280.
- Opciones de despliegue: Ultralytics (Python, `.pt`), ONNX Runtime y TensorRT a partir de los archivos ONNX incluidos (opset 17, batch 1).
- Latencia y throughput estimados: no disponibles. El autor indica que `unified11-v2-s` es aproximadamente el doble de rapida que `-m`, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uk-road-signs-lights-yolo11 (este) | 20,1 M (`-m`) / 9,4 M (`-s`) | Imagen 960x1280 | mAP50 0,860 en senales y 0,730 en semaforos (prueba propia del autor) | AGPL-3.0 | Pesos `.pt` y ONNX en Hugging Face |
| uk-traffic-signs-yolo11 (mismo autor) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| uk-traffic-lights-yolo11 (mismo autor) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| YOLO11 base (Ultralytics) | 20,1 M (`-m`) / 9,4 M (`-s`) | Imagen variable | no disponible en la informacion | AGPL-3.0 | Pesos oficiales de Ultralytics |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada. Los dos primeros son los detectores especializados que este modelo sustituye al unificar ambas tareas.

## Limitaciones y advertencias

- Entrenado con grabaciones de un unico vehiculo (Tesla HW3, camara frontal), lo que limita la generalizacion a otras camaras, alturas de montaje o vehiculos.
- Los conjuntos de prueba estan etiquetados de forma automatica y no se han publicado, por lo que las metricas no son verificables de forma independiente.
- La clase de cabezas de semaforo para peatones es la mas debil; el autor muestra en sus ejemplos que algunas cabezas peatonales se clasifican erroneamente como `signal_head` de vehiculo.
- `unified11-v3-m` mejora en algunas senales y en los recortes revisados manualmente, pero empeora en el conjunto de prueba de semaforos etiquetado automaticamente; el autor recomienda revisar los resultados antes de elegirla.
- No se publican los datos de entrenamiento ni el codigo que los genero, lo que impide reproducir el entrenamiento.
- Licencia AGPL-3.0: el uso comercial en servicios en red puede obligar a liberar el codigo derivado; conviene revisar las implicaciones antes de integrarlo en produccion.
- No procesa texto ni soporta tool calling, agentes ni capacidades multilingues; es exclusivamente un detector de vision.
- El modelo solo cubre senalizacion del Reino Unido; su uso en otros paises no esta validado.
- No se detallan sesgos demograficos ni de condiciones de iluminacion mas alla de la cobertura de dia, crepusculo y noche.

## Enlaces

- Hugging Face: https://huggingface.co/pgodlews/uk-road-signs-lights-yolo11
- Detector de senales hermano: https://huggingface.co/pgodlews/uk-traffic-signs-yolo11
- Detector de semaforos hermano: https://huggingface.co/pgodlews/uk-traffic-lights-yolo11
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- Ultralytics (libreria): https://github.com/ultralytics/ultralytics
