# zeynepbkn01/berturk-absa-tr

## Resumen

berturk-absa-tr es un checkpoint publicado por zeynepbkn01 que contiene dos modelos BERTurk ajustados (fine-tuned) para formar un pipeline de analisis de sentimiento basado en aspectos (ABSA) en turco. El modelo base es dbmdz/bert-base-turkish-cased, un encoder BERT en version cased entrenado especificamente para turco, y el ajuste se ha realizado sobre el dataset ytu-ce-cosmos/absa-tr.

El repositorio incluye dos cabezales: uno de extraccion de terminos de aspecto (ATE, token classification con etiquetas BIO) y otro de clasificacion de sentimiento del aspecto (ASC, clasificacion de pares de frases con etiquetas negative, neutral y positive). El pipeline completo permite, dada una resena, identificar los aspectos mencionados y asignarles una polaridad.

Su relevancia radica en que ofrece una alternativa compacta (2,5 veces mas pequena que XLM-RoBERTa-base) con rendimiento estadisticamente equivalente en la metrica principal del benchmark ABSA-TR, y con el mejor F1 en la clase neutral entre los encoders comparados. El contexto maximo de entrenamiento es de 256 tokens y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, cased) |
| Parametros totales | no disponible (modelo base dbmdz/bert-base-turkish-cased, aproximadamente 110M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de dbmdz/bert-base-turkish-cased, un encoder BERT con atencion bidireccional completa y tokenizacion WordPiece adaptada al turco. Sobre esa base se han ajustado dos cabezales independientes: uno de token classification para ATE (etiquetas O, B-ASP, I-ASP, prediciendo solo el primer sub-token de cada palabra) y otro de sequence classification para ASC, que recibe el par (resena, texto del objetivo) y devuelve una de tres polaridades.

El ajuste fue completo (full fine-tuning) con AdamW (weight decay 0.01), scheduler lineal con 10% de warm-up, batch de 16, longitud maxima de 256, autocast en BF16 con pesos en float32, hasta 10 epocas y early stopping con paciencia 2 sobre dev. El learning rate se selecciono en dev entre {1e-5, 2e-5, 4e-5}: 1e-5 para ATE y 2e-5 para ASC. No se usaron pesos de clase porque la ponderacion sqrt-inverse empeoro en dev. Solo se emplean aspectos explicitos. El checkpoint publicado corresponde a la semilla 42.

## Capacidades

- Extraccion de terminos de aspecto (aspect term extraction) en resenas en turco mediante etiquetado BIO.
- Clasificacion de polaridad por aspecto (negative, neutral, positive) mediante clasificacion de pares de frases.
- Pipeline end-to-end de dos etapas que combina ATE y ASC para producir tuplas (target, start, end, polarity, score).
- Procesamiento de texto en turco con tokenizacion cased (sensible a mayusculas).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- No cubre aspectos implicitos: solo aspectos mencionados de forma explicita.

## Casos de uso

- Analisis de resenas de comercio electronico: el pipeline extrae los aspectos mencionados (por ejemplo, "kargo" o "kumasi") y asigna polaridad a cada uno, permitiendo agregar opiniones por atributo de producto en lugar de una unica puntuacion global.
- Monitorizacion de opiniones sobre productos en catalogos: al procesar resenas por lotes con el pipeline de dos etapas, se obtienen metricas por aspecto (calidad del envio, material, precio) utiles para paneles de calidad.
- Analisis de resenas de peliculas: el modelo esta entrenado en dominios de e-commerce, suplementos y peliculas, por lo que puede clasificar opiniones sobre guion, actuacion o ritmo cuando el aspecto aparece de forma explicita.
- Investigacion academica en ABSA para turco: el checkpoint y el protocolo reproducible (semilla fija, resultados por semilla) sirven como linea base para comparar encoders en el dataset ABSA-TR.
- Deteccion de quejas por atributo en soporte postventa: al separar aspectos positivos y negativos de una misma resena, se pueden enrutar automaticamente los comentarios negativos sobre un aspecto concreto (por ejemplo, "kumas") a un equipo especifico.
- Clasificacion de sentimiento sobre objetivos concretos: usando solo el submodelo ASC con transformers, se puede consultar la polaridad de un termino dado dentro de una frase sin ejecutar el pipeline completo.
- Filtrado de resenas para curación de datasets: el pipeline puede etiquetar grandes volumenes de resenas turcas y generar candidatos para revision humana, dado que el F1 end-to-end ronda 0,59.

## Benchmarks y rendimiento

Resultados en el conjunto de test de ABSA-TR (3.350 frases). El checkpoint publicado es la semilla 42; entre parentesis, media ± desviacion estandar sobre tres semillas.

| Metrica | Seed 42 | 3 seeds |
|---|---:|---:|
| End-to-end (target span + polarity) micro-F1 | 0.585 | 0.590 ± 0.004 |
| Aspect extraction exact-span F1 | 0.660 | 0.659 ± 0.001 |
| Sentiment macro-F1 on gold targets | 0.726 | 0.724 ± 0.005 |
| Neutral F1 | 0.366 | 0.355 ± 0.014 |

En la comparacion controlada con XLM-RoBERTa-base y mmBERT-base, BERTurk y XLM-RoBERTa quedaron estadisticamente empatados en la metrica principal y ambos superaron a mmBERT. BERTurk se recomienda por ser 2,5 veces mas pequeno y por tener el mejor F1 en la clase neutral. Las etiquetas gold de ABSA-TR son generadas por LLM (DeepSeek-V4-Pro en train y consenso de tres LLM en dev y test); en 40 resenas de test, un anotador humano coincidio con ellas con un F1 end-to-end de 0,59, por lo que las puntuaciones cercanas a 0,6 se aproximan al nivel de acuerdo de las propias etiquetas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con un encoder BERT-base de aproximadamente 110M de parametros, la inferencia en float32 requiere del orden de 0,5 GB de pesos, y en BF16/FP16 alrededor de 0,25 GB, mas el overhead de activaciones (batch 16 y longitud 256 durante entrenamiento).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente para inferencia; para entrenamiento con batch 16 y longitud 256 en BF16 se recomienda al menos una GPU con 8-12 GB de VRAM (por ejemplo, RTX 3080/4070 o superior). No se proporcionan datos especificos para A100 o H100.
- Cabe en GPU consumer: si, dado el tamano del encoder.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification / AutoModelForTokenClassification con subcarpetas asc y ate), y el pipeline propio del proyecto (absa.pipeline.Pipeline). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un encoder de clasificacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ABSA-TR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| berturk-absa-tr (este) | ~110M (base BERTurk) | 256 tokens | End-to-end micro-F1 0.590 ± 0.004; neutral F1 0.355 ± 0.014 | MIT | Hugging Face (zeynepbkn01/berturk-absa-tr) |
| XLM-RoBERTa-base ajustado en ABSA-TR | no disponible (aprox. 278M, 2,5x mayor segun la model card) | no disponible | Estadisticamente empatado con BERTurk en la metrica principal | no disponible | no disponible (solo citado en la comparacion del autor) |
| mmBERT-base ajustado en ABSA-TR | no disponible | no disponible | Inferior a BERTurk y XLM-RoBERTa en la metrica principal | no disponible | no disponible (solo citado en la comparacion del autor) |

## Limitaciones y advertencias

- Las etiquetas gold de ABSA-TR son generadas por LLM y son inconsistentes para objetivos genericos frecuentes ("urun", "film"); en ocasiones se etiquetan adjetivos como objetivos.
- No cubre aspectos implicitos: solo detecta aspectos mencionados de forma explicita.
- La clase neutral es debil: aproximadamente un tercio de los neutrales gold se predicen como neutral.
- Los objetivos no vistos en entrenamiento son mas dificiles: el recall es 0,47 para objetivos nunca vistos frente a 0,79 para los vistos.
- Los dominios cubiertos son unicamente comercio electronico, suplementos y peliculas.
- El modelo solo soporta turco y tokenizacion cased; el rendimiento fuera de esos dominios o idiomas no esta garantizado.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del dataset ABSA-TR y del modelo base dbmdz/bert-base-turkish-cased antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el enlace a GitHub de la model card contiene un marcador de usuario sin sustituir, por lo que la reproducibilidad del pipeline depende de localizar el repositorio correcto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zeynepbkn01/berturk-absa-tr
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Dataset: https://huggingface.co/datasets/ytu-ce-cosmos/absa-tr
- Codigo y protocolo (enlace con marcador sin sustituir en la model card): https://github.com/<GITHUB_USER>/turkish-absa-encoder-comparison
