# VedaVachan/kcat-km-20

## Resumen

kcat-km-20 es un modelo de prediccion de parametros de cinetica enzimatica desarrollado por VedaVachan Reddy (IIT Madras) para estimar el numero de recambio (kcat) y la constante de Michaelis (Km) a partir de la secuencia aminoacidica de una enzima y la representacion SMILES de su sustrato. No es un modelo de lenguaje generativo, sino un ensemble de aprendizaje automatico supervisado que combina caracteristicas extraidas de un codificador proteico congelado (ESM2-35M) y descriptores quimicos calculados con RDKit.

El modelo resuelve un problema clasico de biologia computacional: predecir cuantitativamente la eficiencia catalitica de una enzima sin realizar ensayos experimentales, lo que resulta relevante para ingenieria de proteinas, diseno de vias metabolicas y cribado de sustratos a escala. Se ha entrenado exclusivamente con los 42.524 registros oficiales de una competicion, sin datos externos, y se ejecuta en CPU dentro de un contenedor Docker.

La relevancia actual radica en su enfoque pragmatico: usar un codificador proteico pequeno truncado a 6 capas, caracteristicas auxiliares con validacion cruzada para evitar fuga de etiquetas y un ensemble de arboles con un pequeno MLP, todo ello con una guarda de tiempo de ejecucion que degrada a un codificador aun mas pequeno (ESM2-8M) si la entrada es demasiado costosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble: 4 miembros de arboles (50% LightGBM + 50% ExtraTrees) promediados, combinados con 0.8 x arboles + 0.2 x MLP; caracteristicas de ESM2-35M (6 capas, pooling media + desviacion tipica) y RDKit |
| Parametros totales | no disponible (el ensemble de arboles no se describe en parametros; el codificador ESM2-35M tiene ~35M parametros congelados y se usa parcialmente) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (la secuencia se divide en ventanas de 1.022 residuos) |
| Tipos de cuantizacion | no disponible (artefactos joblib y safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo linguistico; entrada de secuencias y SMILES) |
| Licencia | no disponible |
| Formato de pesos | safetensors y joblib; repo de 1,1 GB |

## Arquitectura y entrenamiento

El modelo no es una red transformer entrenada de extremo a extremo, sino un pipeline de caracteristicas y un ensemble. Para la proteina se usa ESM2-35M congelado, del que solo se emplean las 6 primeras capas; cada secuencia se corta en ventanas de 1.022 residuos y se agregan las representaciones con media y desviacion tipica. Para el sustrato se calculan descriptores RDKit, huellas Morgan y claves MACCS. Ademas, se construyen caracteristicas auxiliares a partir de las etiquetas de entrenamiento mediante validacion cruzada (cross-fitting), de modo que cada fila nunca ve su propia etiqueta: describen las enzimas mas similares, los sustratos mas similares y un prior por sustrato.

El ensemble final consta de cuatro miembros que difieren en sus caracteristicas; cada uno promedia LightGBM y ExtraTrees al 50%. La prediccion final es 0,8 x media de los cuatro miembros de arboles + 0,2 x una pequena red MLP. Existe una guarda de tiempo de ejecucion que, si la entrada resultaria demasiado lenta, conmuta toda la entrada a un ensemble de arboles con el codificador ESM2-8M, sin mezclar ambas rutas en una misma ejecucion. El entrenamiento usa exclusivamente los 42.524 registros oficiales, sin datos externos, y el codificador ESM2 no se reentrena. No se documenta uso de RLHF ni DPO (no aplica a este tipo de modelo).

## Capacidades

- Prediccion de log10_kcat y log10_km para pares enzima-sustrato a partir de secuencia aminoacidica y SMILES.
- Extraccion de representaciones proteicas con ESM2-35M truncado a 6 capas y pooling de media y desviacion tipica.
- Calculo de descriptores quimicos del sustrato con RDKit (descriptores, Morgan, MACCS).
- Generacion de caracteristicas auxiliares por similitud de enzimas y sustratos mediante cross-fitting.
- Ejecucion offline en CPU dentro de un contenedor Docker.
- Guarda de tiempo de ejecucion con conmutacion automatica a un ensemble con ESM2-8M.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues; no es un modelo generativo.

## Casos de uso

- Cribado de sustratos para enzimas caracterizadas: dado un panel de moleculas candidatas y la secuencia de una enzima, el modelo estima kcat y Km para priorizar que sustratos merecen ensayo experimental, reduciendo coste de laboratorio.
- Ingenieria de proteinas: al evaluar variantes de secuencia de una enzima, el modelo permite clasificar mutantes por su impacto estimado en kcat y Km antes de sintetizarlos.
- Diseno de vias metabolicas: estimar la eficiencia catalitica de enzimas candidatas frente a sus sustratos naturales para descartar pasos limitantes en una ruta disenada.
- Anotacion funcional de genomas: para enzimas putativas sin caracterizar, predecir parametros cineticos aproximados frente a sustratos plausibles y orientar la validacion experimental.
- Modelado cinetico a escala de sistema: alimentar modelos de redes metabolicas con valores estimados de kcat y Km cuando faltan mediciones experimentales, con la incertidumbre asociada.
- Docencia y prototipado en bioinformatica: al ejecutarse en CPU y en Docker, sirve para demostrar pipelines de features proteicas y quimicas sin infraestructura GPU.
- Filtrado previo en pipelines de descubrimiento: descartar combinaciones enzima-sustrato con baja probabilidad de actividad antes de pasar a metodos mas costosos (docking, dinamica molecular).

## Benchmarks y rendimiento

La metrica es la correlacion de Spearman por objetivo, promediada entre kcat y Km.

| Test | Mean Spearman |
|---|---|
| Validation leaderboard (solo datos oficiales) | 0,5255 |
| Local development test | 0,5576 |
| Local inner test | 0,5473 |
| Local confirmation test | 0,6242 |

Desglose en el test de desarrollo local: Spearman 0,4524 para kcat y 0,6628 para Km. Los tests locales dividen por familia enzimatica, de modo que enzimas similares no aparecen a ambos lados del split. El autor indica que las puntuaciones del leaderboard pueden variar en torno a ±0,02 entre ejecuciones. No se proporcionan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse offline en CPU dentro de la imagen Docker del repositorio; no requiere GPU.
- VRAM estimada: no aplica (ejecucion en CPU); el repositorio ocupa 1,1 GB, lo que da una idea del espacio en disco necesario.
- GPU recomendadas: no aplica; no se documenta soporte GPU.
- Cabe en consumer GPU: no aplica en el diseno actual; podria ejecutarse en CPU de un equipo de consumo.
- Opciones de despliegue: Docker con `python /app/predict.py --input INPUT --output OUTPUT`; entrada en parquet con columnas `id`, `smiles`, `sequence`; salida CSV con `id`, `log10_kcat`, `log10_km`.
- Latencia y throughput: no disponibles; existe una guarda de tiempo de ejecucion que conmuta a ESM2-8M si la entrada es demasiado lenta, lo que sugiere que el coste depende del numero y longitud de las secuencias.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia cualitativa, el modelo se apoya en ESM2 (Meta, licencia MIT) como codificador, pero no se ofrecen metricas frente a otros predictores de kcat/Km.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kcat-km-20 | no disponible | no disponible | Spearman medio 0,5255 (leaderboard) | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Enzimas muy diferentes a las del entrenamiento son dificiles de predecir; la generalizacion fuera de las familias vistas es limitada.
- kcat es mas dificil de predecir que Km: Spearman 0,4524 frente a 0,6628 en el test de desarrollo local.
- La temperatura y el pH no forman parte de las entradas, por lo que el modelo no puede tenerlos en cuenta; las predicciones corresponden a condiciones no especificadas.
- Entrenado solo con datos oficiales, sin datos externos; no puede aprender de mediciones ajenas al conjunto.
- Las puntuaciones del leaderboard pueden variar ±0,02 entre ejecuciones, lo que indica cierta inestabilidad.
- Licencia no disponible: verificar condiciones antes de cualquier uso comercial.
- No es un modelo generativo: no admite tool calling, agentes ni conversacion; su uso esta acotado a la prediccion de kcat y Km.
- Riesgo de sesgo derivado de la composicion del conjunto oficial de 42.524 filas, no documentada en detalle.
- La guarda de tiempo de ejecucion puede conmutar a un codificador menor (ESM2-8M), lo que previsiblemente reduce la calidad de las predicciones en entradas costosas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VedaVachan/kcat-km-20
- ESM2 (Meta): no se proporciona enlace en la informacion disponible
- RDKit: no se proporciona enlace en la informacion disponible
- LightGBM: no se proporciona enlace en la informacion disponible
- scikit-learn: no se proporciona enlace en la informacion disponible
