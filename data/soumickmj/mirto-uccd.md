# soumickmj/MIRTO-UCCD

## Resumen

MIRTO-UCCD es un conjunto de pesos para deteccion de anomalias en resonancia magnetica cerebral (MRI) mediante segmentacion de imagenes. Lo publica el autor soumickmj dentro del proyecto MIRTO, y corresponde a una implementacion propia del metodo UCCD (Unsupervised Contrastive Conditional Diffusion), descrito por Patricio et al. El enfoque es generativo: un modelo de difusion condicionado por un codificador entrenado de forma contrastiva reconstruye una version "sana" de cada corte del cerebro y el mapa de anomalias se obtiene por la diferencia entre la reconstruccion y la imagen original.

El modelo opera sobre MRI cerebral ponderada en T2, sin craneo (skull-stripped) y en espacio SRI24, y se ha entrenado exclusivamente con datos del dataset IXI (1,5 T en Guys y 3 T en Hammersmith). Procesa los 100 cortes centrales de cada volumen y genera como salida un mapa de anomalias, una segmentacion y una etiqueta booleana (verdadero/falso) tanto por corte como por volumen. Es un modelo pequeno (unos 67,7 millones de parametros, 271 MB en safetensors) y de proposito muy especifico: investigacion en deteccion no supervisada de anomalias cerebrales, no un modelo de uso general ni de produccion clinica.

Su relevancia radica en que demuestra un pipeline reproducible y de codigo abierto para deteccion de anomalias sin anotaciones, un caso de uso creciente en imagen medica donde las etiquetas son caras y escasas. No obstante, la model card indica explicitamente "research use only" y el repositorio no tiene descargas ni likes en el momento de redactar esta ficha (creado el 23 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion condicionado por un codificador entrenado de forma contrastiva (UCCD) |
| Parametros totales | 67.691.025 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; opera sobre los 100 cortes centrales del volumen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | cc-by-sa-4.0 (pesos); el codigo original del metodo no tiene licencia declarada por sus autores |
| Formato de pesos | safetensors (`model.safetensors`, 271 MB) |
| Entrada | MRI cerebral ponderada en T2, skull-stripped, espacio SRI24 |
| Salida | Mapa de anomalias, segmentacion y booleano por corte y por volumen |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

UCCD combina dos componentes: (1) un codificador entrenado con aprendizaje contrastivo, que produce representaciones de las imagenes, y (2) un modelo de difusion condicionado por esas representaciones. En inferencia, el modelo de difusion reconstruye una version "sana" de cada corte; la diferencia entre la reconstruccion y la imagen original se interpreta como un mapa de anomalias, que luego se umbraliza o post-procesa para obtener una segmentacion y una decision booleana por corte y agregada por volumen.

Segun la model card, el modelo se ha entrenado con el dataset IXI, modalidad T2, combinando escaneres de 1,5 T (Guys) y 3 T (Hammersmith). El modelo solo observa los 100 cortes centrales de cada volumen. La inferencia es determinista en el sentido de que el ruido de la difusion se siembra (seeded), de modo que la misma imagen produce el mismo mapa en el mismo tipo de dispositivo, aunque los resultados pueden diferir entre CPU y GPU. La model card no detalla el numero de pasos de difusion, la composicion exacta del conjunto de entrenamiento (salvo IXI) ni si hubo fases de ajuste adicionales como RLHF/DPO (en cualquier caso, no aplicables a este tipo de modelo).

Es relevante que estos pesos han sido entrenados por el autor del repositorio (soumickmj) y no por los autores originales del metodo (Patricio et al.); el codigo original del metodo esta en el repositorio `CristianoPatricio/unsupervised-contrastive-cond-diff`, y la implementacion del pipeline en `github.com/soumickmj/MIRTO`. No se proporcionan datos sobre la funcion de perdida concreta, el scheduler de ruido ni la arquitectura del codificador contrastivo.

## Capacidades

- Deteccion no supervisada de anomalias en MRI cerebral ponderada en T2 (skull-stripped, espacio SRI24).
- Generacion de un mapa de anomalias por corte a partir de la diferencia entre la imagen y una reconstruccion "sana" producida por difusion.
- Segmentacion binaria o por regiones derivada del mapa de anomalias.
- Clasificacion booleana (verdadero/falso) por corte y por volumen completo.
- Inferencia reproducible con ruido sembrado (mismo resultado en el mismo tipo de dispositivo; puede variar entre CPU y GPU).
- Integracion con el pipeline MIRTO (`mirto weights fetch`, `mirto upstream fetch`, `mirto infer`) y con el contenedor `soumickmj/MIRTO-containers`.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multimodales fuera de la imagen MRI.
- No se declaran capacidades multilingues; el modelo es puramente de imagen.

## Casos de uso

- Investigacion en deteccion de anomalias cerebrales sin anotaciones: el modelo permite obtener mapas de anomalias y segmentaciones sobre nuevos escaneres T2 sin necesidad de conjuntos etiquetados, lo que es adecuado para estudios exploratorios con cohortes pequenas o heterogeneas.
- Seleccion de casos (triaje) en estudios de imagen: la salida booleana por volumen permite ordenar o priorizar escaneres con probable anomalia antes de la revision por un radiologo, reduciendo el tiempo de lectura en estudios retrospectivos.
- Validacion de pipelines de preprocesado: al exigir MRI T2 skull-stripped en espacio SRI24, el modelo sirve como verificacion de que el pipeline de normalizacion produce volumenes compatibles y coherentes.
- Reproduccion de resultados y benchmarking metodologico: al ser un peso concreto de una implementacion propia de UCCD, permite reproducir los resultados publicados en `docs/results.md` del repositorio MIRTO en el mismo hardware y configuracion.
- Control de calidad de datos: la diferencia entre la imagen y la reconstruccion "sana" puede emplearse para detectar artefactos, movimientos o escaneres atipicos, no solo patologia.
- Docencia y formacion en modelos generativos aplicados a imagen medica: el pipeline MIRTO y el contenedor simplifican la ejecucion end-to-end para investigadores que quieran estudiar el enfoque de difusion condicionada contrastiva en deteccion de anomalias.
- Investigacion comparativa entre metodos: dentro de MIRTO se pueden comparar los mapas de anomalias y decisiones de UCCD con otros metodos disponibles en el mismo repositorio sobre las mismas imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a `docs/results.md` en el repositorio de GitHub, pero los valores concretos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion. Con 67,7 millones de parametros y pesos de 271 MB en safetensors, la huella de memoria del modelo es pequena; el codigo de inferencia de difusion (pases iterativos por corte y por volumen) domina el coste, pero no se proporcionan cifras de memoria pico.
- GPU recomendadas: no disponible. El proyecto menciona diferencias entre CPU y GPU en los resultados (debidas al sembrado de ruido), pero no enumera modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada en la informacion; por tamano de pesos el modelo cabe con holgura en cualquier GPU moderna, pero no se detalla si la implementacion upstream requiere CUDA especifica u otras dependencias.
- Opciones de despliegue: pipeline MIRTO (`mirto infer --method uccd --input t2.nii.gz --output results`) y contenedor `soumickmj/MIRTO-containers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de imagen).
- Latencia y throughput: no disponibles. La model card solo indica que los resultados son reproducibles por sembrado de ruido en el mismo tipo de dispositivo, no cifras de tiempo.

## Comparativa con modelos similares

No se proporcionan en la informacion modelos directamente comparables del mismo metodo o tamano. A modo de referencia del enfoque, el codigo original del metodo (Patricio et al.) esta disponible en `github.com/CristianoPatricio/unsupervised-contrastive-cond-diff`, pero esta ficha no dispone de sus pesos, parametros, licencia ni resultados numericos para construir una tabla comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MIRTO-UCCD (soumickmj) | 67.691.025 | no aplica (imagen; 100 cortes centrales) | CC BY-SA 4.0 (pesos); codigo sin licencia declarada | Hugging Face y repo MIRTO |
| UCCD original (Patricio et al.) | no disponible | no disponible | no disponible | Codigo en GitHub; pesos no enlazados en la informacion |
| Otros metodos de anomalia en MIRTO | no disponible | no disponible | no disponible | Repositorio MIRTO (sin detalle en la informacion) |

## Limitaciones y advertencias

- Uso exclusivamente de investigacion ("Research use only"): no esta validado para diagnostico clinico ni para toma de decisiones medicas.
- Entrada muy restringida: solo MRI cerebral ponderada en T2, skull-stripped y en espacio SRI24; imagenes en otras modalidades (T1, FLAIR, etc.), con craneo o sin normalizar no son compatibles con el entrenamiento.
- Cobertura limitada del volumen: solo mira los 100 cortes centrales, por lo que anomalias fuera de ese rango no seran detectadas.
- Datos de entrenamiento limitados: solo IXI (1,5 T y 3 T); puede haber menor generalizacion a otros escaneres, poblaciones o protocolos.
- Reproducibilidad condicionada: el ruido sembrado garantiza repetibilidad en el mismo tipo de dispositivo, pero CPU y GPU pueden producir mapas distintos; para resultados comparables hay que fijar el dispositivo.
- Posible confusion entre artefactos y anomalias: al basarse en la diferencia con una reconstruccion "sana", artefactos de movimiento, ruido o diferencias de intensidad pueden generar falsos positivos.
- Licencia CC BY-SA 4.0 en los pesos, con obligacion de atribucion y de compartir derivados bajo la misma licencia; el codigo original del metodo no tiene licencia declarada por sus autores, lo que genera incertidumbre sobre el uso y la redistribucion del codigo.
- Sin documentacion en esta ficha sobre sesgos, poblacion de entrenamiento (demografia de IXI) ni evaluacion estadistica de sensibilidad y especificidad; deben consultarse en `docs/results.md` del repositorio antes de cualquier uso serio.
- Sin cuantizaciones ni formatos alternativos documentados; el unico artefacto es `model.safetensors` con su SHA-256 indicado.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: sin senales de adopcion ni validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumickmj/MIRTO-UCCD
- Repositorio MIRTO (codigo y documentacion): https://github.com/soumickmj/MIRTO
- Resultados del proyecto MIRTO: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/results.md
- Contenedor MIRTO: https://huggingface.co/soumickmj/MIRTO-containers
- Paper MIRTO: https://arxiv.org/abs/2610.02136
- Paper UCCD (Patricio et al.): https://arxiv.org/abs/2406.00772
- Codigo original del metodo UCCD: https://github.com/CristianoPatricio/unsupervised-contrastive-cond-diff
