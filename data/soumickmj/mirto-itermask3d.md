# soumickmj/MIRTO-IterMask3D

## Resumen

MIRTO-IterMask3D es un modelo de segmentacion de anomalias cerebrales en resonancia magnetica (RM) 3D, publicado por el usuario soumickmj dentro del proyecto MIRTO. Implementa el metodo IterMask3D, una red neuronal 3D que reconstruye el cerebro a partir de ruido de forma iterativa: en cada paso rellena lo que puede reconstruir y la diferencia acumulada entre la reconstruccion y la imagen original se interpreta como mapa de anomalia. El modelo esta entrenado especificamente para el pipeline MIRTO y no por los autores originales del metodo.

La entrada es una RM cerebral ponderada en T2, con el craneo eliminado (skull-stripped) y normalizada en el espacio SRI24; MIRTO se encarga de preparar las exploraciones en bruto. El entrenamiento se realizo sobre el dataset IXI (T2, resonancias de 1,5 T del centro Guys y de 3 T del centro Hammersmith). Los pesos ocupan aproximadamente 36 MB en un unico fichero `model.safetensors` y el modelo tiene alrededor de 8,9 millones de parametros.

Su relevancia radica en que ofrece una implementacion reproducible de deteccion no supervisada de anomalias en neuroimagen 3D, con inferencia determinista gracias al sembrado del ruido, y empaquetada junto a contenedores y utilidades de linea de comandos del proyecto MIRTO. Es un modelo estrictamente de investigacion, no un dispositivo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal 3D de reconstruccion iterativa con refinamiento de mascara en tiempo de inferencia (IterMask3D) |
| Parametros totales | 8.906.050 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | cc-by-sa-4.0 (pesos); codigo del proyecto MIRTO bajo MIT |
| Formato de pesos | safetensors (`model.safetensors`, 36 MB) |

## Arquitectura y entrenamiento

El modelo sigue el metodo IterMask3D descrito en Liang et al. (Medical Image Analysis 2025, arXiv:2504.04911; y arXiv:2610.02136 para el trabajo MIRTO). Se trata de una red 3D que parte de ruido y reconstruye progresivamente el volumen cerebral mediante iteraciones sucesivas con refinamiento de mascara en tiempo de inferencia. El mapa de anomalia se obtiene a partir de lo que la red no consigue reconstruir correctamente, lo que permite detectar y segmentar anomalias sin necesidad de etiquetas supervisadas de lesion.

El entrenamiento se realizo sobre exploraciones T2 del dataset IXI, procedentes de dos centros con intensidades de campo distintas (1,5 T en Guys y 3 T en Hammersmith), lo que introduce variabilidad de dominio en los datos. El ruido de entrada esta sembrado, de modo que la misma exploracion produce el mismo mapa en el mismo tipo de dispositivo, aunque los resultados pueden diferir entre CPU y GPU. En el estudio original los mapas se normalizaban dividiendo por el valor maximo de toda la ejecucion de test; en esta version, al procesar una sola exploracion, se emplea ese valor como constante.

## Capacidades

- Segmentacion de anomalias cerebrales en RM 3D ponderada en T2, con el craneo eliminado y en espacio SRI24.
- Deteccion no supervisada de anomalias: no requiere etiquetas de lesion durante el entrenamiento.
- Reconstruccion iterativa 3D con refinamiento de mascara en tiempo de inferencia.
- Inferencia reproducible gracias al sembrado del ruido (con posibles diferencias entre CPU y GPU).
- Procesamiento de volumen cerebral completo ("looks at the whole brain").
- Integracion con el pipeline MIRTO mediante CLI (`mirto weights fetch`, `mirto infer`) y contenedores.
- No dispone de soporte de tool calling, agentes, generacion de texto ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Investigacion en deteccion no supervisada de anomalias en neuroimagen: el modelo permite generar mapas de anomalia sobre cohortes de RM T2 sin necesidad de anotaciones de lesion, facilitando estudios comparativos con otros metodos del estado del arte.
- Validacion de pipelines de preprocesado: al exigir entradas skull-stripped en espacio SRI24, sirve como prueba de extremo a extremo del pipeline MIRTO de preparacion de exploraciones en bruto.
- Reproducibilidad de experimentos: el sembrado del ruido permite repetir exactamente la misma inferencia sobre una exploracion, lo que resulta util para auditar resultados en estudios academicos.
- Evaluacion comparativa de metodos de anomaly segmentation: los mapas generados pueden compararse con los de otros metodos implementados en MIRTO bajo las mismas condiciones de entrada.
- Docencia y formacion en neuroimagen computacional: el modelo y su contenedor asociado permiten demostrar el funcionamiento de la reconstruccion iterativa 3D en entornos controlados.
- Prototipado de herramientas de apoyo a la investigacion clinica: puede integrarse en flujos exploratorios de analisis de cohortes, siempre con fines de investigacion y sin uso diagnostico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 8,9 millones de parametros y pesos de 36 MB, el modelo es muy ligero, pero el consumo depende del tamano del volumen 3D de entrada y de las iteraciones.
- GPU recomendadas: no disponible; al tratarse de un modelo de ~9 M de parametros, cualquier GPU con memoria suficiente para el volumen 3D deberia ser viable.
- Cabe en GPU de consumo: previsiblemente si, aunque no se especifican modelos concretos en la informacion disponible.
- Opciones de despliegue: CLI de MIRTO (`mirto infer --method itermask3d`) y contenedor publicado en `soumickmj/MIRTO-containers`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIRTO-IterMask3D | 8.906.050 | no aplica | no disponible | cc-by-sa-4.0 | Hugging Face |
| Alternativas de anomaly segmentation 3D | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo solo para investigacion: no es un dispositivo medico y no debe usarse para diagnostico ni para decisiones de tratamiento. Un mapa limpio no implica un cerebro sano.
- Entrada restringida: solo acepta RM T2 con el craneo eliminado y en espacio SRI24; las exploraciones en bruto deben pasar por el preprocesado de MIRTO.
- Dominio de entrenamiento limitado: entrenado unicamente con IXI T2 a 1,5 T y 3 T; el rendimiento fuera de esa distribucion (otras secuencias, campos o equipos) no esta caracterizado en la informacion disponible.
- Normalizacion dependiente del contexto: en el estudio los mapas se normalizaban por el maximo de toda la ejecucion de test; aqui se usa un valor constante, lo que puede afectar la comparabilidad con los resultados publicados.
- Reproducibilidad parcial: la misma exploracion da el mismo mapa en el mismo tipo de dispositivo, pero CPU y GPU pueden diferir.
- Licencia CC BY-SA 4.0 en los pesos: impone atribucion y compartir igual, lo que condiciona su uso en productos derivados.
- Riesgo de falsos negativos y positivos no cuantificado en la informacion disponible; no se publican metricas de sensibilidad o especificidad.
- Sin soporte multilingue ni de texto: no es aplicable a tareas de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/soumickmj/MIRTO-IterMask3D
- Contenedor MIRTO: https://huggingface.co/soumickmj/MIRTO-containers
- Codigo y documentacion de MIRTO: https://github.com/soumickmj/MIRTO
- Codigo de los autores de IterMask3D: https://github.com/ZiyunLiang/IterMask3D
- Paper MIRTO: https://arxiv.org/abs/2610.02136
- Paper IterMask3D: https://arxiv.org/abs/2504.04911
