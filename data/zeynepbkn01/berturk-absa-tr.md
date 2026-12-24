# zeynepbkn01/berturk-absa-tr

## Resumen

BERTurk-ABSA-TR es un paquete de dos modelos de clasificación de tokens y secuencias, derivados ambos del checkpoint base `dbmdz/bert-base-turkish-cased`, publicados por la autora zeynepbkn01 bajo el identificador `zeynepbkn01/berturk-absa-tr`. El repositorio implementa un pipeline ABSA (aspect-based sentiment analysis) en dos etapas para resenas en turco: la carpeta `ate/` realiza extraccion de terminos de aspecto (aspect term extraction) con etiquetas BIO (`O`, `B-ASP`, `I-ASP`), y la carpeta `asc/` clasifica la polaridad hacia cada aspecto identificado (`negative`, `neutral`, `positive`) mediante clasificacion de pares de frases.

El modelo resuelve la tarea de analisis de sentimiento a nivel de aspecto, que permite distinguir opiniones contrapuestas dentro de una misma resena (por ejemplo, valorar positivamente el envio y negativamente la calidad del tejido). Es relevante porque ofrece una alternativa compacta y rapida frente a encoders multilingues mas grandes: en la comparacion controlada publicada en la model card, BERTurk empata estadisticamente con XLM-RoBERTa-base y supera a mmBERT-base, con un tamano 2,5 veces menor y el mejor F1 en la clase neutral. La arquitectura es BERT base en version cased (12 capas, 768 dimensiones ocultas, 110 millones de parametros), con contexto maximo de 256 tokens durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base cased (transformer encoder, 12 capas, 768 dimensiones ocultas) |
| Parametros totales | Aproximadamente 110 millones por modelo (BERT base); el repositorio contiene dos modelos independientes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cada uno de los dos modelos es un ajuste fino completo (full fine-tuning) del checkpoint `dbmdz/bert-base-turkish-cased`, con cabezas distintas segun la tarea. La etapa `ate/` usa una cabeza de clasificacion de tokens que predice etiquetas BIO solo en el primer subword de cada palabra; la etapa `asc/` usa una cabeza de clasificacion de secuencias que recibe el par (resena, texto del aspecto objetivo) y devuelve una de tres polaridades. El entrenamiento empleo AdamW con weight decay 0,01, scheduler lineal con 10 % de warm-up, batch de 16, longitud maxima de 256, autocast en BF16 con pesos en float32, hasta 10 epocas con early stopping (paciencia 2 sobre dev) y busqueda de learning rate en dev entre {1e-5, 2e-5, 4e-5}: 1e-5 para ATE y 2e-5 para ASC. No se usaron pesos de clase porque la ponderacion sqrt-inverse resulto peor en dev.

Los datos de entrenamiento provienen del dataset `ytu-ce-cosmos/absa-tr` (CC BY-SA 4.0, revision `530528c`), con 11.993 frases de entrenamiento, 688 de desarrollo y 3.350 de test, procedentes de resenas turcas de comercio electronico, suplementos y peliculas de las colecciones turkish-nlp-suite (Altinok, 2023). Solo se utilizan aspectos explicitos. Las etiquetas de aspecto fueron generadas por LLM: DeepSeek-V4-Pro etiqueto el conjunto de entrenamiento y un consenso de tres LLM etiqueto dev y test. El checkpoint publicado corresponde a la semilla 42.

## Capacidades

- Extraccion de terminos de aspecto (aspect term extraction) en resenas en turco con etiquetado BIO.
- Clasificacion de polaridad por aspecto en tres clases: negativa, neutral y positiva.
- Pipeline ABSA de dos etapas encadenadas (ATE + ASC) con decodificacion BIO y emparejamiento de aspectos.
- Procesamiento de pares de frases (resena, aspecto) para la etapa de clasificacion de sentimiento.
- Inferencia con la libreria `transformers` (subcarpetas `ate` y `asc`) y mediante el pipeline del proyecto `absa.pipeline`.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; es un modelo discriminativo de clasificacion, no generativo.
- Capacidad multilingue limitada al turco.

## Casos de uso

- Analisis de resenas de comercio electronico: el pipeline extrae los aspectos mencionados (kargo, kumas, fiyat) y asigna polaridad a cada uno, permitiendo agregar opiniones por atributo de producto en lugar de una unica puntuacion global.
- Monitorizacion de reputacion de marca en turco: procesar resenas de peliculas, suplementos y productos para detectar que aspectos concentran quejas negativas y priorizar acciones de mejora.
- Enrutamiento de tickets de atencion al cliente: clasificar el sentimiento hacia aspectos concretos (envio, embalaje, atencion) para dirigir cada reclamacion al equipo correspondiente.
- Extraccion de senales para analitica de producto: generar variables estructuradas (aspecto, polaridad, confianza) que alimenten dashboards o modelos de recomendacion.
- Filtrado de resenas en pipelines de datos: descartar o marcar resenas con polaridad negativa hacia aspectos criticos antes de publicarlas o agregarlas.
- Investigacion en PLN turco: servir como linea base reproducible y ligera (110 millones de parametros) para comparar encoders en tareas ABSA, con codigo y protocolo publicados.
- Clasificacion de sentimiento hacia un aspecto concreto cuando el aspecto ya viene dado: usar solo la etapa `asc/` con `AutoModelForSequenceClassification` y el par (resena, objetivo).

## Benchmarks y rendimiento

Resultados sobre el test de ABSA-TR (3.350 frases). El checkpoint publicado es la semilla 42; entre parentesis, media ± desviacion estandar sobre tres semillas.

| Metrica | Semilla 42 | 3 semillas |
|---|---:|---:|
| F1 micro end-to-end (span del objetivo + polaridad) | 0,585 | 0,590 ± 0,004 |
| F1 exact-span de extraccion de aspectos | 0,660 | 0,659 ± 0,001 |
| F1 macro de sentimiento sobre objetivos gold | 0,726 | 0,724 ± 0,005 |
| F1 de la clase neutral | 0,366 | 0,355 ± 0,014 |

En la comparacion controlada de la model card, BERTurk y XLM-RoBERTa-base empatan estadisticamente en la metrica principal y ambos superan a mmBERT-base. ModernBERT-TR-base, entrenado en un experimento posterior solo con ABSA-TR, obtiene un F1 end-to-end de 0,605 frente a 0,590, con aproximadamente el doble de latencia. Como referencia de techo, un anotador humano acordo con las etiquetas gold en 40 resenas de test con un F1 end-to-end de 0,59, por lo que puntuaciones cercanas a 0,6 estan cerca del nivel de acuerdo de las propias etiquetas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB por modelo en float32 (110 millones de parametros); el repositorio completo ocupa 0,9 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para cargas por lotes pequenas.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650, RTX 3060, RTX 4090 o superiores, y tambien en CPU.
- Opciones de despliegue: `transformers` (soporte nativo de las subcarpetas `ate` y `asc`), pipeline propio `absa.pipeline` del repositorio GitHub; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card solo indica que ModernBERT-TR-base tiene aproximadamente el doble de latencia que BERTurk, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 end-to-end (ABSA-TR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BERTurk-ABSA-TR (este) | ~110 M | 256 | 0,590 ± 0,004 | MIT | Hugging Face |
| XLM-RoBERTa-base (comparado en la model card) | ~278 M | 512 (estandar) | Empatado estadisticamente con BERTurk | No disponible en la informacion | No disponible en la informacion |
| mmBERT-base (comparado en la model card) | No disponible | No disponible | Inferior a BERTurk y XLM-RoBERTa | No disponible en la informacion | No disponible en la informacion |
| ModernBERT-TR-base | No disponible | No disponible | 0,605 | No disponible en la informacion | Hugging Face (`ytu-ce-cosmos/modernbert-tr-base`) |

## Limitaciones y advertencias

- Las etiquetas gold de ABSA-TR son generadas por LLM y presentan inconsistencias en objetivos genericos frecuentes ("urun", "film"); en ocasiones se etiquetan adjetivos como objetivos.
- Los aspectos implicitos no estan cubiertos: solo se detectan aspectos explicitos.
- La clase neutral es debil: aproximadamente un tercio de los neutros gold se predicen como neutral (F1 de 0,366 en la semilla 42).
- Los objetivos no vistos en entrenamiento son mas dificiles: recall de 0,47 frente a 0,79 para objetivos vistos.
- Dominios limitados a comercio electronico, suplementos y peliculas; el rendimiento fuera de estos dominios no esta evaluado.
- El modelo solo procesa turco; no hay capacidades multilingues.
- Longitud maxima de 256 tokens: resenas mas largas requieren truncado o segmentacion.
- Licencia MIT para el modelo, pero el dataset de entrenamiento es CC BY-SA 4.0; conviene revisar obligaciones de atribucion si se redistribuyen derivados.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zeynepbkn01/berturk-absa-tr
- Modelo base BERTurk: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Dataset ABSA-TR: https://huggingface.co/datasets/ytu-ce-cosmos/absa-tr
- ModernBERT-TR-base: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base
- Codigo, protocolo y resultados completos: https://github.com/Zeynepbkn/turkish-absa-encoder-comparison
