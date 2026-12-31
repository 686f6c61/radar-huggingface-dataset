# ProximaAI/roman-urdu-sentiment-mmbert-rusad

## Resumen

Roman Urdu sentiment es un clasificador binario de sentimiento (positivo/negativo) para roman urdu, es decir, urdu escrito con alfabeto latino. Lo desarrolla Proxima AI (Junaid Jameel) y esta publicado en Hugging Face como `ProximaAI/roman-urdu-sentiment-mmbert-rusad`. Resuelve un problema practico: el urdu romanizado es dominante en redes sociales y resenas de Pakistan, pero los modelos multilingues habituales lo tratan como texto ruidoso en latin, por lo que un ajuste fino especifico mejora el rendimiento.

La aproximacion no es un transformer puro, sino un ensamble: un `jhu-clsp/mmBERT-base` ajustado de extremo a extremo (307,5 millones de parametros), combinado con una regresion logistica sobre caracteristicas TF-IDF de n-gramas de caracteres y palabras mediante `joblib`. La probabilidad final se calcula como 0,3 x transformer + 0,7 x TF-IDF, con el peso elegido en un split de validacion del 10 %. El modelo esta entrenado sobre el conjunto RUSAD (11 000 resenas de la UCI Machine Learning Repository) y alcanza un macro F1 de 0,840 en el split de test reservado para la semilla 42.

Es relevante porque demuestra un patron muy replicable para idiomas de bajos recursos: combinar un modelo base moderno con un baseline clasico de bolsa de palabras y calibrar el ensamble con validacion honesta. La licencia es MIT y el repositorio ocupa 0,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT, base_model `jhu-clsp/mmBERT-base`) + ensamble con regresion logistica TF-IDF (char + word n-grams) |
| Parametros totales | 307.531.778 (solo el transformer; el componente TF-IDF se distribuye como `tfidf.joblib`) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card; entrenamiento con max 128 tokens |
| Tipos de cuantizacion | No disponible (pesos almacenados en fp16; no se publican variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Urdu (romanizado, alfabeto latino); el texto en ingles o en alfabeto urdu no fue evaluado |
| Licencia | MIT |
| Formato de pesos | `safetensors` (transformer), `tfidf.joblib` (vectorizador + logistica), `ensemble.json` (pesos), `predict.py` |

## Arquitectura y entrenamiento

El componente neuronal es un `mmBERT-base` de 307,5 millones de parametros ajustado de extremo a extremo, con los embeddings de tokens congelados para caber en 8 GB de VRAM. Se entreno en fp32 con autocast bf16 y se almacena en fp16, semilla 42. La configuracion de entrenamiento fue de 4 epocas, batch 32, longitud maxima de 128 tokens, optimizador AdamW y un calentamiento lineal del 10 % de los pasos. Todo el ajuste fino se ejecuto en una RTX 3060 Ti de 8 GB en 3 a 5 minutos por ejecucion.

El segundo componente es una regresion logistica sobre TF-IDF de n-gramas de caracteres y palabras, ajustada sobre el mismo 90 % de filas de entrenamiento. La probabilidad final del ensamble es 0,3 x transformer + 0,7 x TF-IDF; el peso se selecciono en un 10 % de validacion extraido de las filas de entrenamiento, no en test. El repositorio incluye `predict.py` para ejecutar el ensamble sobre un texto. Los datos provienen del conjunto Roman Urdu Data Set (RUSAD) de la UCI Machine Learning Repository (11 000 resenas, licencia CC BY 4.0); el repositorio de GitHub documenta la limpieza, con eliminacion de duplicados y etiquetas contradictorias.

La evaluacion se hizo sobre un 20 % de test estratificado con `random_state=42`, con tres semillas para medir varianza y un bootstrap emparejado de 1000 remuestreos que confirma que el intervalo de confianza al 95 % de la diferencia de macro F1 entre ensamble y TF-IDF queda por encima de cero en las tres semillas.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre texto en roman urdu.
- Funcionamiento como ensamble calibrado: transformer mas regresion logistica TF-IDF, util para textos cortos de redes sociales y resenas.
- Inferencia rapida en CPU para el componente TF-IDF (aproximadamente 0,7 ms por texto con 4 hilos).
- Inferencia con el transformer en CPU de aproximadamente 37,5 ms por texto con 4 hilos.
- No soporta tool calling, function calling ni agentes.
- No es un modelo generativo: no produce texto, solo etiquetas y probabilidades.
- No incluye modo de razonamiento extendido ni capacidad multimodal.
- No se ha evaluado el rendimiento en ingles ni en urdu en alfabeto arabe.

## Casos de uso

- Monitorizacion de marca en redes sociales: el clasificador procesa comentarios en roman urdu con el componente TF-IDF (0,7 ms por texto en CPU) para derivar primero los negativos y reservar el transformer para los casos ambiguos o de baja confianza.
- Analisis de resenas de comercio electronico: agregar polaridad por producto y detectar caidas de satisfaccion en plataformas pakistanies donde las resenas se escriben en urdu romanizado.
- Enrutado de tickets de soporte: clasificar mensajes entrantes de clientes y enviar los negativos a un equipo humano, usando la probabilidad del ensamble como umbral de escalado.
- Investigacion en procesamiento de lenguaje natural para idiomas de bajos recursos: el checkpoint sirve como baseline reproducible con licencia MIT y codigo de limpieza y particion publico.
- Deteccion de crisis reputacionales: procesar en lote los comentarios de un periodo y alertar cuando la proporcion de negativos supere un umbral.
- Clasificacion por lotes en entornos sin GPU: el ensamble TF-IDF mas transformer en CPU permite procesar colecciones historicas de resenas a coste bajo.
- Filtrado de datasets para anotacion humana: priorizar las muestras de mayor incertidumbre para revision manual y reducir el volumen de etiquetado.

## Benchmarks y rendimiento

Macro F1 sobre el 20 % de test estratificado, `random_state=42`:

| Modelo | 3 semillas (media ± desviacion tipica) | Este checkpoint (semilla 42) |
|---|---|---|
| TF-IDF, entrenamiento completo (baseline del repo) | 0,821 | 0,821 |
| mmBERT ajustado | 0,834 ± 0,005 | 0,827 |
| Ensamble mmBERT + TF-IDF | 0,843 ± 0,003 | 0,840 |

El intervalo de confianza al 95 % del bootstrap emparejado (1000 remuestreos) de la diferencia de macro F1 entre ensamble y TF-IDF en test queda por encima de cero en las tres semillas.

## Requisitos de hardware

- VRAM estimada para el transformer: en fp16, aproximadamente 615 MB para los pesos de 307,5 millones de parametros, mas el estado de activaciones para secuencias de hasta 128 tokens; cabe holgadamente en 8 GB.
- Hardware usado por los autores: RTX 3060 Ti de 8 GB para entrenamiento (3 a 5 minutos por ejecucion de 4 epocas); CPUs de 4 hilos para inferencia.
- Tambien es viable en GPUs de consumo de 8 GB o superiores (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4090) y en Apple Silicon via PyTorch MPS.
- Despliegue: `predict.py` del propio repositorio ejecuta el ensamble; `transformers` soporta el componente torch de forma directa; `joblib` carga el vectorizador y la regresion logistica. No se publican variantes GGUF ni integracion con llama.cpp, Ollama, vLLM o TGI.
- Latencia medida en CPU con 4 hilos: TF-IDF aproximadamente 0,7 ms por texto y mmBERT aproximadamente 37,5 ms por texto. El throughput en GPU no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (macro F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Roman Urdu sentiment (este modelo) | 307,5 M (transformer) + TF-IDF | No disponible (entreno a 128 tokens) | 0,840 en test; 0,843 ± 0,003 en 3 semillas | MIT | Hugging Face, codigo en GitHub |
| TF-IDF + regresion logistica (baseline del repo) | No aplica | No disponible | 0,821 | MIT | Mismo repositorio |
| AFINN / lexicones multilingues para roman urdu | No aplica | No disponible | No disponible | Variable | No disponible |
| muril-base / xlm-roberta-base ajustados a sentimiento en roman urdu | No disponible | No disponible | No disponible | Apache 2.0 / MIT | Modelos base en Hugging Face |

No se han publicado resultados de benchmarks de referencia como MMLU o HumanEval en la informacion disponible; al ser un clasificador de texto, la metrica relevante es el macro F1 en la tarea, reportado en la tabla.

## Limitaciones y advertencias

- Dominio unico: entrenado con conjuntos publicos de redes sociales y resenas (RUSAD); el comportamiento fuera de ese registro puede degradarse.
- Etiquetas ruidosas en el corpus original, pese a la eliminacion de duplicados y etiquetas contradictorias documentada en el repositorio.
- Las frases con sentimiento mixto siguen siendo dificiles de clasificar.
- No se ha evaluado el texto en ingles ni el urdu en alfabeto arabe; el modelo puede dar salidas sin sentido fuera del dominio roman urdu.
- Clasificacion binaria: no distingue neutralidad ni intensidad emocional.
- El ensamble depende de dos artefactos (`safetensors` y `tfidf.joblib`) mas la configuracion `ensemble.json`; usar solo el transformer reduce el macro F1 de 0,840 a 0,827 en la semilla 42.
- El checkpoint publicado corresponde a una unica semilla (42); la varianza observada entre semillas es de ± 0,003 en el ensamble.
- Riesgo de alucinacion no aplica como tal al ser un clasificador, pero existe riesgo de falsos positivos y falsos negativos en frases ironicas o sarcasticas.
- Licencia MIT: uso comercial permitido; el conjunto de datos de origen es CC BY 4.0, por lo que se deben respetar los terminos de atribucion de la UCI.
- No se publican cuantizaciones ni formatos optimizados para despliegue en produccion con llama.cpp o vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/ProximaAI/roman-urdu-sentiment-mmbert-rusad
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Codigo, limpieza de datos y split: https://github.com/Junaidjameel773/roman-urdu-sentiment
- Conjunto de datos (UCI Machine Learning Repository, Roman Urdu Data Set): no disponible en la informacion proporcionada
