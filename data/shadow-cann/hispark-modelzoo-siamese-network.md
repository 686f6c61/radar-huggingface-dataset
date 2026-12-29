# shadow-cann/hispark-modelzoo-siamese-network

## Resumen

Siamese Network es un modelo de red siamesa (孪生神经网络) para medida de similitud entre pares de imagenes, orientado a tareas de reconocimiento facial y verificacion. Lo publica el usuario shadow-cann dentro del repositorio Hispark-modelzoo de HiSilicon, como espejo de la model card del portal de desarrolladores de HiSilicon. El modelo esta pensado para ejecutarse en las NPU de HiSilicon (Hi3403V100 SVP_NNN, Hi3403V100 NNN y Hi3516CV610) sobre OpenHarmony y Linux.

Tecnicamente se trata de una red siamesa con dos subredes identicas que comparten pesos, con una entrada de 100x100 y 40,25 millones de parametros (40.254505M), lo que se traduce en 0,223 GFLOPs por inferencia. Se distribuye exclusivamente en formato compilado `.om` (Offline Model de HiSilicon) cuantizado a A8W8, no en pesos PyTorch originales, por lo que su uso esta restringido al runtime de HiSilicon y no a frameworks genericos.

Su relevancia es limitada fuera del ecosistema HiSilicon: el propio autor indica en la model card que el modelo es "solo para aprendizaje" (仅供学习) y no se proporciona informacion sobre licencia, conjunto de datos de entrenamiento ni metricas de evaluacion. Es un artefacto de referencia de modelzoo para ilustrar el despliegue de redes siamesas en NPU, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red siamesa (dos subredes convolucionales identicas con pesos compartidos); backbone concreto no disponible |
| Parametros totales | 40.254505M (40,25 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de imagen 100x100 |
| Tipos de cuantizacion | A8W8 (activaciones 8 bits, pesos 8 bits) en los `.om` publicados |
| Idiomas soportados | zh (etiqueta del repositorio); el modelo en si no procesa texto |
| Licencia | no disponible en el repositorio; se referencia una licencia MIT del repositorio upstream de referencia (Facial-Similarity-with-Siamese-Networks-in-Pytorch) |
| Formato de pesos | `.om` (Offline Model de HiSilicon, compilado para NPU); no se publican safetensors, GGUF ni checkpoints PyTorch |
| Entrada | Imagen 100x100 |
| Coste computacional | 0,223 GFLOPs |
| Plataforma de destino | Hi3403V100 SVP_NNN, Hi3403V100 NNN, Hi3516CV610 |
| Sistemas operativos | OpenHarmony, Linux |
| Framework de origen | PyTorch |
| Categoria | Vision por computador (reconocimiento facial) |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

La arquitectura es una red siamesa clasica: dos ramas identicas con pesos compartidos procesan dos entradas de imagen de 100x100 y producen dos representaciones (embeddings) cuya distancia se emplea para medir similitud. El modelo tiene 40.254505M de parametros y un coste de 0,223 GFLOPs por par de entradas. La model card no especifica el backbone convolucional exacto, la dimension del embedding ni la funcion de perdida empleada (por ejemplo, contrastive loss o triplet loss).

No hay informacion disponible sobre el dataset de entrenamiento, el numero de pares de imagenes, el regimen de aumento de datos ni si se aplico alguna fase de ajuste fino o validacion cruzada. Tampoco se documentan innovaciones tecnicas adicionales mas alla del esquema siames de pesos compartidos. Los artefactos publicados estan compilados con el compilador de HiSilicon (formato `.om`) y cuantizados a A8W8 para inferencia en NPU.

## Capacidades

- Extraccion de embeddings de imagen faciales a partir de entradas de 100x100.
- Comparacion de similitud entre dos imagenes (verificacion 1:1) mediante distancia entre embeddings.
- Reconocimiento facial y verificacion de rostros, segun las etiquetas de la model card.
- Verificacion de firmas y otras tareas genericas de comparacion de pares, segun la descripcion del autor.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling ni function calling.
- No dispone de modo de razonamiento explicitado ni etiquetas think.
- Ejecucion en NPU de HiSilicon en OpenHarmony y Linux, mediante los binarios `.om` proporcionados.

## Casos de uso

- Verificacion facial 1:1 en dispositivos empotrados: el modelo compara dos imagenes de 100x100 y devuelve una medida de similitud, adecuado para control de acceso o desbloqueo en placas Hi3516CV610 con OpenHarmony.
- Deteccion de duplicados en un sistema de registro de personas: ejecutando el modelo sobre pares candidatos generados por un detector facial previo, se filtra la identidad ya existente antes de dar de alta.
- Verificacion de firmas en flujos documentales digitalizados: la red siamesa compara la firma de referencia con la capturada en el documento, siempre que se disponga de un pipeline de recorte y normalizacion a 100x100.
- Autenticacion en terminales de control horario o tornos: con 0,223 GFLOPs y cuantizacion A8W8, la inferencia en NPU Hi3403V100 es apta para latencia baja en dispositivo sin depender de la nube.
- Filtro de similitud en galerias de imagenes de pequeno tamano: para conjuntos de miles de imagenes, extraer embeddings con el `.om` y comparar por distancia coseno o euclidea.
- Prototipo y aprendizaje del flujo de despliegue en NPU: el propio autor indica que el modelo es solo para aprendizaje, por lo que es util como ejemplo de compilacion a `.om`, cuantizacion A8W8 y ejecucion en el runtime de HiSilicon.
- Validacion de pipelines de reconocimiento facial end-to-end en entornos OpenHarmony: integrar el modelo como etapa de scoring dentro de una aplicacion de camara que use el SDK de HiSilicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de accuracy, precision, recall ni tasas de verificacion (FAR/FRR) sobre conjuntos como LFW o similares, ni datos de latencia o throughput medidos en las NPU indicadas.

## Requisitos de hardware

- VRAM estimada: no aplica estrictamente (se ejecuta en NPU, no en GPU); con 40,25 M de parametros y cuantizacion A8W8, el peso ocuparia aproximadamente 40 MB mas los buffers de activacion, aunque no se publican cifras de memoria del runtime HiSilicon.
- Plataformas soportadas: Hi3403V100 SVP_NNN, Hi3403V100 NNN y Hi3516CV610.
- No esta pensado para GPU consumer (RTX 4090 y similares): no se publican pesos en safetensors ni GGUF que permitan ejecutarlo en CUDA, llama.cpp, vLLM, TGI u Ollama.
- Despliegue: mediante el runtime de HiSilicon con los ficheros `.om` del repositorio (siamese_network_3403_svp_nnn, siamese_network_3403_nnn y SiameseNetwork_610_SVPNNN).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo que permitan una comparacion cuantitativa. La siguiente tabla resume la comparativa a nivel de especificacion con redes siamesas de referencia.

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Siamese Network (shadow-cann, HiSpark modelzoo) | 40,254505M | Imagen 100x100 | `.om` (A8W8) | no disponible | Hugging Face y GitCode HiSpark/modelzoo |
| Facial-Similarity-with-Siamese-Networks-in-Pytorch (harveyslash) | no disponible en la informacion | no disponible en la informacion | PyTorch | MIT (referenciada en la model card) | GitHub |
| Otras redes siamesas de modelzoo | no disponible | no disponible | `.om` | no disponible | Portal HiSilicon |

## Limitaciones y advertencias

- La model card indica explicitamente que el modelo es solo para aprendizaje (仅供学习) y que los `.om` se distribuyen "solo para aprendizaje y evaluacion"; no esta destinado a uso comercial sin consultar la licencia.
- La licencia no esta declarada en el repositorio de Hugging Face; la unica referencia es la licencia MIT del proyecto upstream de GitHub, cuya aplicabilidad al artefacto compilado no esta confirmada.
- Solo se publican pesos compilados `.om`, no checkpoints PyTorch, safetensors ni GGUF, por lo que no es posible reentrenar, ajustar ni ejecutar en GPU o CPU genericas.
- La entrada esta fijada a 100x100, lo que limita la calidad de reconocimiento en escenas con rostros pequenos o con degradacion de imagen.
- No hay datos de entrenamiento, sesgos ni evaluacion; se desconoce el comportamiento en condiciones de iluminacion adversa, cambios de pose o grupos demograficos distintos de los del dataset de entrenamiento.
- Riesgo de falsos positivos en verificacion si no se fija un umbral de distancia calibrado sobre un conjunto de validacion propio.
- Sin soporte de texto ni multilingue: la etiqueta de idioma `zh` se refiere a la documentacion, no a capacidad linguistica.
- Descargas y likes a cero en Hugging Face y repositorio con actualizacion reciente del espejo; el mantenimiento de los enlaces upstream no esta garantizado.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-siamese-network
- Model card del portal HiSilicon (espejo): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lojurpd0v000
- Repositorio upstream en GitCode (HiSpark modelzoo, seccion SiameseNetwork): https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/recognition/SiameseNetwork/doc/快速开始.md/
- Licencia de referencia del proyecto siames en PyTorch: https://github.com/harveyslash/Facial-Similarity-with-Siamese-Networks-in-Pytorch/blob/master/LICENSE
