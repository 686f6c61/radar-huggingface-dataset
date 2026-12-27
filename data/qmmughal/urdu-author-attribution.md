# qmmughal/urdu-author-attribution

## Resumen

`urdu-author-attribution` (ID `qmmughal/urdu-author-attribution`) es un clasificador de atribucion de autoria para literatura clasica en urdu, desarrollado por el usuario qmmughal. Clasifica fragmentos de poesia (gazales, naats) o prosa en una de 151 clases de autores clasicos, entre ellos Mir Taqi Mir, Mirza Ghalib, Allama Muhammad Iqbal, Imam Ahmed Raza Khan Barelvi, Saadat Hasan Manto o Nazeer Akbarabadi.

El modelo resuelve un problema de estilometria en un idioma con pocos recursos y ningun modelo publico equivalente. A diferencia de los clasificadores basados en transformers, su relevancia practica esta en que pesa 23,2 MB en formato NumPy comprimido con JSON, elimina los riesgos de pickle (carga segura de vocabulario y etiquetas) y no depende de versiones concretas de scikit-learn. Su huella de memoria y CPU lo hacen desplegable en entornos sin GPU.

No es un modelo generativo: es un pipeline `text-classification` de TF-IDF + LinearSVC entrenado sobre `qmmughal/urdu-open-literature` (config `author_attribution`, v1.1) con 7.596 ejemplos de entrenamiento, 992 de validacion y 958 de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal SVM (`LinearSVC`, C=1.5) sobre TF-IDF sublineal (char_wb 2-5 y word n-grams 1-2); no es un transformer |
| Parametros totales | No disponible (120.000 caracteristicas TF-IDF y 151 clases; tamano de repositorio 23,2 MB en `weights.npz`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; vectorizacion de n-gramas sobre el fragmento de texto completo ingresado |
| Tipos de cuantizacion | float16 en coeficientes (`coef`) y float32 en intercepto e IDF; almacenamiento comprimido `.npz` |
| Idiomas soportados | Urdu (`ur`) |
| Licencia | CC BY-SA 4.0 (el codigo de `train.py` e `inference.py` tambien bajo MIT) |
| Formato de pesos | NumPy comprimido (`weights.npz`) + `vocab.json`, `labels.json`, `config.json`; sin pickle |

## Arquitectura y entrenamiento

El modelo se construye con `scikit-learn` y procesa el texto con dos bloques de caracteristicas concatenados: n-gramas de caracteres `char_wb` (rango 2-5, TF-IDF sublineal, 80.000 features) que capturan sufijos de rima y metro (radeef/qafiya), morfologia y ortografia urdu; y n-gramas de palabras (rango 1-2, TF-IDF sublineal, 40.000 features) que capturan firmas lexicas e imagenes. En total, 120.000 caracteristicas. La cabeza clasificadora es un `LinearSVC` con C=1.5 y ponderacion de clase equilibrada, sobre el que se aplica un softmax calibrado por temperatura (T=12.0, ajustado minimizando la NLL de validacion, que alcanza 0.5220).

El entrenamiento usa los conjuntos deterministas y sin solapamiento de `qmmughal/urdu-open-literature` (`author_attribution`, 151 clases; 7.596/992/958 instancias de train/validation/test). La v1.1 incorpora 103 obras deduplicadas de *Hadaiq-e-Bakhshish* de Imam Ahmed Raza Khan Barelvi, el decimosexto autor mas representado del corpus. La seleccion del modelo se hizo sin usar el split de test; solo la temperatura del softmax se ajusto sobre validacion. No se documenta uso de RLHF, DPO ni otros metodos de alineamiento; no corresponde a un modelo generativo.

## Capacidades

- Clasificacion en 151 clases de autores clasicos de la literatura en urdu, tanto poesia (gazal, naat) como prosa.
- Prediccion con probabilidades calibradas, retorno de `top_k` candidatos y sus puntuaciones.
- Captura de estilo estilometrico: rima, metro, ortografia y firmas lexicas.
- Reconocimiento implicito de seudonimos (takhallus) cuando aparecen en el ultimo pareado (maqta).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- Capacidades multilingues: exclusivamente urdu; no cubre otros idiomas.
- Carga segura sin pickle ni inversion de objetos arbitrarios, lo que reduce la superficie de ataque en despliegue.

## Casos de uso

- Atribucion de poemas anonimos en corpus historicos digitalizados: dado un texto en urdu sin autoria declarada, el modelo devuelve el autor mas probable entre los 151 cubiertos, con Top-3 y Top-5 utiles cuando hay ambiguedad por ausencia de takhallus.
- Curación de antologias literarias: los editores pueden revisar diwanes digitalizados y verificar la consistencia de la autoria asignada, ya que el modelo conoce los rasgos de estilo de cada autor.
- Investigacion en humanidades digitales: cuantificar la influencia estilistica de poetas clasicos sobre otros autores mediante el ranking Top-k, o filtrar atribuciones dudosas antes de un analisis manual.
- Deteccion de plagio y atribuciones erroneas en publicaciones digitales: al comparar la prediccion con la autoria declarada se identifican textos mal etiquetados o fragmentos atribuidos sin fundamento.
- Clasificacion por lotes en pipelines de procesado de texto: al ejecutarse en CPU y pesar poco, permite atribuir miles de fragmentos sin recursos de GPU y sin instalar dependencias pesadas.
- Sistemas y demos academicas sin GPU: por su formato NumPy+JSON, puede desplegarse dentro de contenedores ligeros, notebooks o servicios web modestos, sirviendo como pieza de un sistema de recuperacion de poesia clasica en urdu.
- Clasificacion previa para modelos de lenguaje: usar el modelo como filtro con poca latencia antes de invocar un LLM que explique o contextualice el texto en urdu.

## Benchmarks y rendimiento

Resultados declarados por el autor (el campo `verified` del model-index es `false`). Tarea: atribucion de autoria de urdu clasico con 151 clases, sobre `qmmughal/urdu-open-literature` (config `author_attribution`).

| Split | Muestras | Top-1 | Top-3 | Top-5 | Macro F1 | Weighted F1 |
|---|---:|---:|---:|---:|---:|---:|
| Validacion | 992 | 89,62 % | 93,95 % | 95,26 % | 0,8348 | 0,8908 |
| Test (congelado) | 958 | 87,68 % | 93,53 % | 94,89 % | 0,8269 | 0,8742 |

Resultado especifico para Imam Ahmed Raza Khan Barelvi en test (support=8): precision 88,89 %, recall 100 % (8/8), F1 = 0,9412. La NLL de validacion del softmax calibrado es 0,5220. No hay otros benchmarks publicados en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el paquete ocupa 23,2 MB y el modelo no requiere GPU; el vectorizador TF-IDF y un `LinearSVC` de 151 clases y 120.000 features se ajustan holgadamente en pocos cientos de MB de RAM.
- VRAM: no aplica; el modelo no ejecuta operaciones en GPU por defecto. Si se usa en GPU el coste es despreciable y no aporta ventaja.
- GPU recomendadas: ninguna; cualquier CPU moderna es suficiente.
- Despliegue: Python con `scikit-learn` para el vectorizador (o bien una implementacion propia sobre `vocab.json` e IDF), `huggingface_hub` para descargar el repositorio, y el modulo `inference.py` del repositorio (`UrduAuthorAttributor`). No hay integracion publicada con vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano y tipo de modelo se esperan latencias de milisegundos por prediccion en CPU, sin que el autor publique medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Clases/idioma | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| `qmmughal/urdu-author-attribution` | TF-IDF + LinearSVC | 151 clases, urdu | CC BY-SA 4.0 | Hugging Face | Top-1 87,68 % (test) |
| Otros clasificadores de autoria en urdu | No disponible | No disponible | No disponible | No disponible | No disponible |
| Modelos multilingues de autoria en textos poeticos | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

No se han identificado alternativas comparables publicadas en la informacion disponible; la ficha no inventa valores para esas filas.

## Limitaciones y advertencias

- El alcance esta limitado a los 151 autores clasicos representados con 20 o mas obras en `qmmughal/urdu-open-literature`; autores modernos u obras fuera de ese conjunto no pueden predecirse correctamente.
- La precision cae en pareados o fragmentos cortos de 1-2 lineas sin takhallus; en esos casos conviene interpretar el resultado como una lista Top-3/Top-5 y no como una atribucion cerrada.
- La presencia de takhallus en el maqta puede influir en la clasificacion: la precision puede estar parcialmente inflada en poemas completos que incluyen el seudonimo del autor.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el clasificador siempre devuelve un autor de las 151 clases aunque el texto sea de otra autoria o de otro idioma; no existe clase de rechazo.
- Sesgos de datos: los resultados reflejan la distribucion y la calidad del corpus de entrenamiento; autores con pocas muestras (como Imam Ahmed Raza Khan Barelvi, con support=8 en test) tienen metricas menos estables. El macro F1 (0,8269) es notablemente inferior al weighted F1 (0,8742), lo que indica comportamiento desigual entre clases.
- Restricciones de licencia: el modelo se distribuye bajo CC BY-SA 4.0, por lo que los productos derivados deben mantener la misma licencia y atribuir la autoria; para uso comercial es obligatorio cumplir la clausula share-alike. El codigo de `train.py` e `inference.py` esta disponible tambien bajo MIT.
- Dependencia de `scikit-learn`: el formato de pesos evita el pickle y el bloqueo a una version concreta de sklearn, pero el vectorizador TF-IDF debe reproducirse exactamente (vocabulario, IDF, configuracion `char_wb` y n-gramas) para obtener los resultados publicados.
- Solo idioma urdu; no hay garantia de comportamiento con texto en arabe, persa o hindi.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qmmughal/urdu-author-attribution
- Dataset de entrenamiento: https://huggingface.co/datasets/qmmughal/urdu-open-literature
- Corpus de Ahmed Raza Khan en urdu: https://huggingface.co/datasets/qmmughal/ahmed-raza-khan-urdu-corpus
- Coleccion Urdu Open NLP Suite: https://huggingface.co/collections/qmmughal/urdu-open-nlp-suite-6b29fd1ddb19b86952673e0f
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/qmmughal/urdu-open-suite
