# zhangdav/address-matching-by-pair-type

## Resumen

El repositorio `zhangdav/address-matching-by-pair-type` no contiene un unico modelo generativo, sino un conjunto de pesos entrenados para una tarea concreta de resolucion de entidades: determinar si dos cadenas de direccion postal corresponden a la misma ubicacion fisica. Lo publica David Zhang como material reproducible del articulo *Address Matching by Pair Type: Segmented Classical Models versus Raw-String Neural Matchers*, e incluye cuatro familias de arquitecturas neuronales (siames BiLSTM a nivel de caracter, ESIM con vectores de palabra congelados, y dos variantes de DistilBERT, bi-encoder y cross-encoder) entrenadas con tres semillas cada una.

El modelo base de las variantes transformer es `distilbert-base-uncased`, un transformer encoder de 6 capas y 66 millones de parametros. Cada pareja de direcciones se procesa como una tarea de clasificacion binaria: la salida es un logit que, tras aplicar sigmoide, se interpreta como probabilidad de que ambas direcciones apunten al mismo edificio. El entrenamiento se realizo exclusivamente sobre direcciones de Connecticut (EE. UU.), a nivel de edificio y con etiquetas derivadas del emparejamiento entre Overture Maps Places y Foursquare Open Source Places.

Su relevancia es metodologica mas que de producto: el articulo compara modelos clasicos segmentados (XGBoost sobre campos normalizados) con matchers neuronales que consumen la cadena cruda, y desglosa el rendimiento por tipo de pareja (identicas, no identicas, numero de portal distinto, calle parecida, ruido aleatorio). El repositorio ocupa 3,6 GB porque acumula todos los runs, historiales, probabilidades de validacion y test, y los pesos de una version anterior corregida en el apendice B del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro familias: siames BiLSTM a nivel de caracter; ESIM (BiLSTM + soft alignment); DistilBERT bi-encoder; DistilBERT cross-encoder |
| Parametros totales | DistilBERT: 66 M (encoder) mas cabeza MLP; BiLSTM siames y ESIM: no disponible con precision en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; los modelos transformer heredan el limite posicional de `distilbert-base-uncased` (512 tokens), suficiente para pares de direcciones |
| Tipos de cuantizacion | No disponible; pesos publicados en safetensors en precision de entrenamiento |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (un `model.safetensors` y un `config.json` por run) |

## Arquitectura y entrenamiento

El repositorio agrupa doce runs principales, tres semillas por cada una de las cuatro familias. El siames BiLSTM usa embeddings de caracter de dimension 32, una BiLSTM de 128 unidades, pooling mean o max (se conserva mean) y una cabeza sobre la concatenacion `[|u−v|; u⊙v]`. El ESIM parte de vectores de palabra congelados, pasa por una BiLSTM de 200, alineamiento suave, otra BiLSTM de 200, pooling mean+max y un MLP de 200; la tabla de embeddings congelada forma parte del state dict, de modo que no se necesitan ficheros de word2vec o fastText externos. La variante bi-encoder de DistilBERT codifica cada direccion por separado con masked mean pooling y aplica la misma cabeza `[|u−v|; u⊙v]`; la cross-encoder concatena `[CLS] A [SEP] B [SEP]` y usa masked mean+max pooling con un MLP de 200.

El protocolo de entrenamiento es unico para todos los runs: entropia cruzada binaria, seleccion de la mejor epoca maximizando los matches no identicos encontrados en validacion entre aquellas epocas que rechazan al menos el 98 % de las parejas con numero de portal distinto, parada temprana y umbral de decision 0,5. Los datos proceden de Overture Maps Places (release 2026-09-23.1) y Foursquare Open Source Places (release 2026-09-15), con etiquetas de coincidencia derivadas del propio emparejamiento de Overture. La version publicada es la corregida: en la version anterior cerca del 2 % de los no-matches con numero distinto tenian portal en un solo lado, y se reconstruyeron las parejas y se reentrenaron todos los modelos (apendice B del paper).

## Capacidades

- Clasificacion binaria de pares de direcciones: devuelve P(misma ubicacion) a partir de dos cadenas.
- Tolerancia a variaciones de formato: abreviaturas de via (`ST` frente a `STREET`), errores tipograficos leves y diferencias de escritura superficial.
- Deteccion de calles parecidas: distingue `HALLETT ST` de `HARRIET ST` en el cross-encoder con alta especificidad.
- Rechazo de numeros de portal distintos: las cuatro familias rechazan entre el 98,1 % y el 100 % de las parejas con numero diferente.
- Procesamiento de cadenas crudas sin normalizacion previa en las variantes neuronales (frente al enfoque segmentado de los modelos clasicos).
- No soporta tool calling, function calling, agentes, vision, audio ni generacion de texto libre; es un clasificador de pares.
- Multilingue: no; solo ingles y, en la practica, direcciones estadounidenses.

## Casos de uso

- Deduplicacion de registros de clientes: dado un CRM con direcciones introducidas manualmente, emparejar variantes (`12 ELM ST` / `12 ELM STREET`) con el cross-encoder de DistilBERT, que obtiene el mejor rechazo de calles parecidas (86,1–88,8 %).
- Enriquecimiento de bases de datos geoespaciales: cruzar un catalogo propio con Overture Maps Places o Foursquare Places para asignar coordenadas, usando el bi-encoder si se quiere precalcular embeddings por direccion y comparar por similitud.
- Validacion de direcciones en checkout: rechazar direcciones invalidas o inexistentes comparandolas contra un catalogo de referencia; el umbral 0,5 y el protocolo de seleccion de epoca estan calibrados para no aceptar portales erroneos.
- Limpieza de datos previa a geocodificacion: reducir el numero de consultas a APIs de geocodificacion agrupando primero las direcciones que el modelo considera identicas.
- Investigacion en entity resolution: el repositorio incluye probabilidades de validacion y test de todos los runs, historiales de entrenamiento y las mascaras de grupos de numeros raros, lo que permite reproducir las tablas del paper con `results/paper_tables.ipynb`.
- Auditoria de calidad de un pipeline de matching: comparar el comportamiento de un matcher neuronal contra un baseline XGBoost segmentado por tipo de pareja, usando la desagregacion del paper (identicas, no identicas, numero distinto, calle parecida, aleatorio).
- Seleccion de arquitectura en produccion: elegir entre bi-encoder (permite indexar y hacer retrieval aproximado) y cross-encoder (mayor precision en calles parecidas) segun el coste computacional asumible.

## Benchmarks y rendimiento

Resultados en test a umbral 0,5, en porcentaje de acierto por tipo de pareja; rango min–max sobre tres semillas (tabla 15 del paper). XGBoost se incluye como referencia y no forma parte de este repositorio.

| Modelo | Identicas encontradas | No identicas encontradas | Numero distinto rechazado | Calle parecida rechazada | Aleatorio rechazado | AUC no identicas vs calle parecida |
|---|---|---|---|---|---|---|
| *n (pares)* | *3.543* | *843* | *14.379* | *1.053* | *24.019* | |
| XGBoost (referencia) | 100 | 83,6 | 100,0 | 87,0 | 99,9 | 0,920 |
| Siames BiLSTM, mean pooling | 100 | 87,0–89,3 | 99,9–100,0 | 69,8–73,1 | 99,5–99,8 | 0,878–0,893 |
| ESIM, fastText | 100 | 87,3–90,3 | 98,1–99,0 | 73,5–80,4 | 99,8–99,9 | 0,861–0,890 |
| DistilBERT bi-encoder | 100 | 89,0–90,9 | 99,8–99,9 | 57,6–68,8 | 99,8–99,9 | 0,883–0,893 |
| DistilBERT cross-encoder | 100 | 80,3–83,0 | 99,9–100,0 | 86,1–88,8 | 99,9 | 0,888–0,904 |

Lectura: el cross-encoder es el que mejor rechaza calles parecidas (86,1–88,8 %) pero el que peor encuentra matches no identicos (80,3–83,0 %). El bi-encoder maximiza los no identicos encontrados (89,0–90,9 %) a costa de un rechazo de calles parecidas notablemente inferior (57,6–68,8 %). Ninguno supera al XGBoost segmentado en AUC global (0,920).

## Requisitos de hardware

- DistilBERT (66 M de parametros): inferencia en CPU viable; en GPU, menos de 1 GB de VRAM en fp32 para el encoder y la cabeza.
- BiLSTM siames y ESIM: modelos pequenos; el ESIM incluye la tabla de embeddings congelada en el state dict, lo que aumenta el peso del fichero pero no el coste de computo por par.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4090) es sobredimensionada para estos modelos; una T4 o incluso CPU es suficiente para lotes moderados.
- Despliegue: al no ser un modelo generativo, no aplican vLLM, TGI ni Ollama; se sirve con PyTorch puro, TorchScript o exportacion a ONNX Runtime. El repositorio proporciona `helpers.released.load_released` para cargar cada run desde el hub.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, el cross-encoder procesa pares completos mientras el bi-encoder permite precalcular un embedding por direccion y reducir el coste a una comparacion vectorial.
- Almacenamiento: el repo completo ocupa 3,6 GB por acumular todos los runs y artefactos; para produccion basta descargar la carpeta del run concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (DistilBERT cross-encoder) | 66 M + MLP | 512 tokens (heredado) | Clasificacion de pares con cadena cruda | MIT | Hugging Face, pesos por run |
| Este repositorio (DistilBERT bi-encoder) | 66 M + MLP | 512 tokens (heredado) | Embeddings por direccion + comparacion | MIT | Hugging Face, pesos por run |
| XGBoost segmentado (referencia del paper) | No disponible | No aplica | Campos normalizados + arboles | No disponible en este repo | Solo resultados en el paper |
| ESIM (variante del repo) | No disponible | No aplica | BiLSTM + alineamiento suave | MIT | Hugging Face |
| Siames BiLSTM a nivel de caracter | No disponible | No aplica | Embeddings de caracter + pooling | MIT | Hugging Face |

No se dispone de comparacion con librerias comerciales de validacion de direcciones (Smarty, Loqate, Google Address Validation) en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: solo direcciones de Connecticut (EE. UU.) a nivel de edificio, con unidades ignoradas; no hay evidencia de generalizacion a otros estados ni paises.
- Etiquetas derivadas del emparejamiento Overture ↔ Foursquare: los errores de esa fuente se propagan al modelo.
- Punto debil documentado: los modelos neuronales encuentran solo el 63–76 % de los matches cuando un lado carece de numero de portal, frente al 94–96 % de los modelos de arboles.
- No probado en un escenario de candidate retrieval; el uso previsto es la clasificacion de pares ya emparejados.
- El bi-encoder rechaza mal las calles parecidas (57,6–68,8 %), por lo que no es adecuado como unico filtro en produccion sin una etapa de verificacion.
- El cross-encoder es el mas conservador con los no identicos (80,3–83,0 %), lo que puede generar falsos negativos en variantes de escritura.
- Licencia MIT para los pesos, pero los datos de entrenamiento tienen atribucion propia (Overture Maps Places bajo CDLA Permissive 2.0 / Apache 2.0; Foursquare Open Source Places bajo Apache 2.0 con copyright de Foursquare Labs); conviene revisar las obligaciones de atribucion si se redistribuye el modelo.
- Solo ingles; no hay soporte multilingue ni de direcciones con formatos no estadounidenses.
- Riesgo de sobreajuste al protocolo de seleccion de epoca (rechazo ≥ 98 % en validacion): el rendimiento en test esta condicionado a ese criterio y al umbral 0,5.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhangdav/address-matching-by-pair-type
- Dataset: https://huggingface.co/datasets/zhangdav/address-matching-by-pair-type (config `case2s`)
- Codigo, definiciones de modelo y tablas del paper: https://github.com/DZhang3210/address-matching-by-pair-type
- PDF del paper: https://github.com/DZhang3210/address-matching-by-pair-type/blob/main/paper/address-matching-by-pair-type.pdf
- Notebook de reproduccion de tablas: `results/paper_tables.ipynb` en el repositorio de GitHub
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Atribucion de Overture Maps: https://docs.overturemaps.org/attribution
- Repositorio de Foursquare Open Source Places: no disponible como enlace directo en la informacion proporcionada
