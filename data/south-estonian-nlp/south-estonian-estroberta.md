# south-estonian-nlp/south-estonian-estroberta

## Resumen

South Estonian EstRoBERTa es un modelo de lenguaje encoder-only derivado de EstRoBERTa (TartuNLP) y, en ultima instancia, de XLM-RoBERTa, especializado en el analisis linguistico de las variedades del estonio meridional: voro, seto y mulgi. Lo publica la organizacion south-estonian-nlp y no es un modelo generativo: su funcion es etiquetar texto (tipos de palabra, rasgos morfologicos, lemas, sintaxis y entidades nombradas), desambiguar sentidos y detectar y corregir errores ortograficos.

El modelo tiene 120.627.004 parametros almacenados en safetensors a media precision (el repositorio ocupa unos 0,3 GB) y conserva un vocabulario de 35.343 piezas de palabra adaptado al estonio meridional y a las definiciones del diccionario. No se publica una longitud de contexto propia; la model card indica que las frases largas se trocean en segmentos de unos 500 tokens y cada segmento recibe su propio arbol sintactico.

Su relevancia ahora es practica: cubre una familia de lenguas de bajos recursos con tareas de nivel UD (POS, lematizacion, dependencias, NER) mas dos tareas adicionales poco frecuentes en este tipo de checkpoints, como la desambiguacion de sentido con definiciones en estonio y la clasificacion de grafias erroneas, y lo hace bajo licencia Apache-2.0 sin restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (XLM-RoBERTa-base, ajustado a partir de EstRoBERTa) |
| Parametros totales | 120.627.004 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | No declarada; la model card indica segmentacion en trozos de unos 500 tokens |
| Tipos de cuantizacion | Pesos en safetensors a media precision (bf16/fp16); no se publican cuantizaciones GGUF ni ONNX |
| Idiomas soportados | Voro (`vro`) y estonio (`et`); en la practica cubre tambien seto y mulgi, etiquetados con el parametro `lang` |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` (unico archivo, no carga con `AutoModel`; usa el loader `encoder.py` del repo) |

## Arquitectura y entrenamiento

El modelo parte de EstRoBERTa (TartuNLP), que a su vez deriva de XLM-RoBERTa-base. El entrenamiento se realizo en cuatro fases descritas en la model card: (1) continuacion del entrenamiento con objetivo de rellenar palabras ocultas durante 8 horas en una sola GPU T4 sobre texto en voro, seto, mulgi y algo de tartu; (2) entrenamiento conjunto de cabeceras de tipos de palabra, rasgos, lemas, sintaxis y entidades, aprovechando tambien etiquetas humanas del corpus dialectal; (3) reentrenamiento de la parte de lematizacion introduciendo el idioma como entrada y las dos ortografias del seto; y (4) adicion de adaptadores LoRA para desambiguacion de sentidos y correccion ortografica sobre la misma red.

Los datos proceden de periodicos, Wikipedia, la Biblia, ficcion, poesia popular, paginas web, redes sociales y colecciones dialectales y de diccionarios, sin que se publique la composicion exacta ni el numero de tokens. No se menciona RLHF ni DPO (no es un modelo de lenguaje generativo). Si se menciona el vocabulario: se conservan 35.343 piezas de palabra necesarias para el estonio meridional y para las definiciones de LE-WordNet.

## Capacidades

- Etiquetado morfosintactico universal: tipos de palabra y rasgos en formato Universal Dependencies (`NOUN`, `Case=Par`, etc.).
- Lematizacion: devuelve la forma base por palabra (`suurõ` → `suur`).
- Analisis sintactico de dependencias: cabeza (`head`) y relacion (`deprel`) para cada palabra.
- Reconocimiento de entidades nombradas con cuatro clases: `PER`, `LOC`, `ORG` y `MISC`.
- Desambiguacion de sentido de palabra (`sense_scores`): puntua, entre definiciones dadas en estonio, la que mejor encaja con la palabra en su frase.
- Deteccion de grafias erroneas (`misspelt`) y ordenacion de correcciones candidatas (`rank_spellings`).
- El parametro `lang` (`vro`, `seto`, `mulgi`) debe pasarse siempre al etiquetar: sin el, la exactitud de lema baja de 83,5% a 79,0% en seto y de 87,8% a 85,3% en voro.
- No traduce ni genera texto: es exclusivamente un modelo de analisis.

## Casos de uso

- **Normalizacion y enriquecimiento de corpus dialectales**: procesar colecciones de textos en voro, seto o mulgi para obtener POS, rasgos, lemas y dependencias al estilo UD, lo que permite construir corpus anotados reutilizables en investigacion linguistica con un solo modelo.
- **Buscadores y concordancias con lematizacion**: indexar prensa y literatura en estonio meridional permitiendo buscar por lema (`suur`) en lugar de por forma superficial (`suurõ`), algo critico dado el alto grado de flexion de estas variedades.
- **Extraccion de entidades para archivos y registros**: deteccion de personas, lugares y organizaciones en textos historicos o dialectales (por ejemplo, periodicos regionales o testimonios orales), util para crear grafos de conocimiento o catalogos de archivo.
- **Analisis sintactico para estudios gramaticales comparativos**: obtener arboles de dependencias y relaciones para comparar estructuras entre voro, seto y mulgi con metricas LAS/UAS consistentes.
- **Corrector ortografico asistido para editores y voluntarios**: usar `misspelt` para marcar palabras sospechosas y `rank_spellings` para ordenar las propuestas de GiellaLT antes de mostrarlas a un revisor humano; encaja en una interfaz de edicion donde el modelo solo sugiere y nunca sobrescribe texto.
- **Desambiguacion de sentido para diccionarios y didactica**: dado un lemma y definiciones de LE-WordNet, asignar el sentido mas probable en textos corrientes; util para construir ejemplos etiquetados o ejercicios de lengua con definiciones en estonio.
- **Preprocesado de pipelines de TTS/ASR o de traduccion dialectal**: generar entradas anotadas (forma, lema, POS, sintaxis) para entrenar o evaluar sistemas posteriores que operan sobre estonio meridional.

## Benchmarks y rendimiento

Porcentajes sobre frases de test retenidas fuera de todo entrenamiento. La model card advierte que solo las dos primeras filas estan comparadas con etiquetas humanas; el resto compara con etiquetas generadas por un modelo de lenguaje y corregidas con GiellaLT y diccionarios.

| Metrica | Voro | Seto | Mulgi | Referencia |
|---|---:|---:|---:|---|
| Tipo de palabra | 96,8 | 96,0 | 96,4 | etiquetas humanas |
| Caso | 93,3 | 94,6 | 93,7 | etiquetas humanas |
| Todos los rasgos correctos | 84,8 | 83,8 | 86,7 | etiquetas automaticas |
| Lema | 87,8 | 83,5 | 88,0 | etiquetas automaticas |
| Cabeza (UAS) | 83,9 | 83,4 | 85,9 | etiquetas automaticas |
| Cabeza y relacion (LAS) | 75,4 | 73,7 | 78,0 | etiquetas automaticas |
| Nombres (F1) | 87,2 | 87,2 | 71,0 | etiquetas automaticas |

Correccion ortografica:

| Metrica | Voro | Seto | Mulgi |
|---|---:|---:|---:|
| Palabras marcadas que son erroneas | 83,7 | 74,6 | 75,2 |
| Palabras erroneas detectadas | 68,7 | 68,7 | 63,2 |
| Correccion correcta en primera posicion (palabra sabida erronea) | 68,8 | 60,0 | 65,6 |
| Primera sugerencia de GiellaLT correcta (linea base) | 48,3 | 45,3 | 37,6 |

Desambiguacion de sentido (se proporciona el lema; definiciones de LE-WordNet en estonio):

| Test | Modelo | Sentido mas comun | Azar |
|---|---:|---:|---:|
| Modelo de lenguaje, texto corrido (2.790 casos) | 79,3 | 75,2 | 33,5 |
| Ejemplos de diccionario, sentidos mas raros (441 casos) | 42,2 | 25,1 | 33,2 |

## Requisitos de hardware

- **Inferencia en precision completa (fp16/bf16)**: 120,6 M de parametros, unos 0,25 GB de pesos, mas activaciones; con un lote por inferencia cabe holgadamente en GPUs de 4 GB y tambien en CPU.
- **GPU recomendadas**: cualquier GPU moderna es sobrada; la model card cita una T4 para el ajuste inicial, y para inferencia son suficientes T4, L4, A10, RTX 3060/4060 o superiores. En A100 o H100 el cuello de botella sera el preprocesado, no el modelo.
- **Consumer GPU**: si, cabe en practicamente cualquier GPU consumer, incluidas integradas con unos pocos GB de memoria compartida; el modelo completo ocupa del orden de 0,3 GB en disco.
- **Despliegue**: el propio repo incluye `encoder.py` (no compatible con `AutoModel`); dependencias `torch`, `transformers`, `safetensors` y `huggingface_hub`. Puede servirse detras de FastAPI/uvicorn o dentro de un pipeline de tokenizacion; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y los pesos publicados no estan en formatos pensados para ellos.
- **Latencia y throughput**: no se han publicado mediciones. Por tamano (encoder de 120 M, secuencias troceadas a ~500 tokens) se espera baja latencia en GPU, pero es una estimacion, no un dato del autor.

## Comparativa con modelos similares

No se han publicado datos comparativos propios frente a otros modelos en la informacion disponible. Como referencias del mismo linaje o categoria, solo se puede indicar lo que consta en la model card:

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| South Estonian EstRoBERTa | 120,6 M | No declarada (troceo a ~500 tokens) | POS, rasgos, lema, dependencias, NER, sentidos, ortografia | Apache-2.0 | Hugging Face (south-estonian-nlp) |
| EstRoBERTa | no disponible en la informacion | no disponible | Representaciones y tareas estandar de encoder (pipeline de `token-classification`) | CC BY 4.0 (segun la model card) | Hugging Face (tartuNLP) |
| XLM-RoBERTa-base | no disponible en la informacion | no disponible | Representaciones multilingues genericas | MIT | Hugging Face (FacebookAI) |

No hay datos de rendimiento de estas alternativas sobre voro, seto o mulgi en la informacion proporcionada, por lo que no se puede construir una comparativa numerica.

## Limitaciones y advertencias

- Los sentidos raros de palabra se fallan mas a menudo que se aciertan: exactitud de 42,2% sobre ejemplos de diccionario frente a 79,3% en texto corrido.
- El texto seto escrito con `q` y `y` obtiene peores resultados de lema (80,4%) que la ortografia de periodico (91,7%).
- Tartu, Lutsi, Leivu, Kraasna y el estonio meridional antiguo no recibieron entrenamiento como variedades propias.
- Las frases largas se cortan en segmentos de unos 500 tokens y cada segmento recibe su propio arbol sintactico; las dependencias que cruzan el corte son incorrectas o ausentes.
- Solo las metricas de tipo de palabra y caso estan validadas contra anotacion humana; el resto compara contra etiquetas generadas por un modelo de lenguaje, que tambien tienen errores. El test de NER en mulgi es muy pequeno (F1 71,0), por lo que su valor es poco fiable.
- Las metricas de correccion ortografica se obtuvieron con errores generados por programa, no con erratas reales; ademas, las correcciones se ordenan solo entre las sugerencias de GiellaLT (que contienen la palabra correcta el 74-79% de las veces). Debe usarse para sugerir, nunca para modificar texto de forma automatica.
- El modelo no carga con `AutoModel`: requiere el loader `encoder.py` incluido en el repositorio, lo que complica su integracion en orquestadores estandar.
- Debe pasarse siempre `lang`; sin el, la calidad de lema cae de forma notable.
- No es un modelo generativo: no traduce, no redacta y no responde instrucciones.
- Licencia Apache-2.0 con atribuciones encadenadas: EstRoBERTa es CC BY 4.0 y XLM-RoBERTa es MIT; conviene conservar esas menciones al redistribuir.
- No se documentan sesgos de genero, etnia o registro; al tratarse de un modelo de analisis, el riesgo principal es de exactitud por variedad, no de contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/south-estonian-nlp/south-estonian-estroberta
- Modelo base EstRoBERTa: https://huggingface.co/tartuNLP/EstRoBERTa
- Modelo original XLM-RoBERTa: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset de WordNet usado para las definiciones: https://huggingface.co/datasets/south-estonian-nlp/south-estonian-wordnet
- Herramientas GiellaLT (mencionadas para correccion y etiquetas): https://github.com/giellalt
- No se encontraron otros enlaces relevantes (papers, blogs, demos) en los resultados de busqueda web disponibles; los resultados obtenidos no guardaban relacion con el modelo.
