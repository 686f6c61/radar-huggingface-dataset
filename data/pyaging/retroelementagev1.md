# pyaging/retroelementagev1

## Resumen

Retroelementagev1 es un reloj epigenético de envejecimiento entrenado para predecir la edad cronológica a partir de datos de metilación de ADN en sangre completa. Lo desarrolla el equipo de Lishomwa C. Ndhlovu y se distribuye empaquetado para la librería `pyaging`, que actúa como catálogo y motor de inferencia de relojes epigenéticos. El modelo se apoya en el artículo "Retro-age: A unique epigenetic biomarker of aging captured by DNA methylation states of retroelements" (Aging Cell, 2024).

Su particularidad frente a otros relojes epigenéticos es que no utiliza el conjunto habitual de CpGs asociados a envejecimiento, sino únicamente sitios CpG anotados en elementos retrovirales endógenos humanos (HERV) y elementos LINE activos. Esta selección de características busca capturar el componente de desregulación de retroelementos que acompaña al envejecimiento y a ciertos procesos inflamatorios.

Técnicamente es un modelo de regresión elastic net, no una red neuronal ni un transformer: un modelo lineal regularizado de tamaño reducido (el repositorio ocupa 0,0 GB) que se aplica sobre matrices de metilación tipo EPIC v1.0. Su relevancia es de nicho: investigadores en epigenética del envejecimiento que quieran incorporar una firma basada en retroelementos a sus análisis, con una integración trivial mediante `pyaging`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión elastic net (modelo lineal regularizado) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible (no procede cuantización de pesos neuronales) |
| Idiomas soportados | no aplica (entrada numérica de metilación; especie: Homo sapiens) |
| Licencia | MIT para el empaquetado; los pesos retienen los términos de los autores originales |
| Formato de pesos | artefacto de `pyaging` (no disponible el detalle de serialización en la información proporcionada) |

## Arquitectura y entrenamiento

El modelo es una regresión elastic net entrenada con validación cruzada de 10 folds. La variable objetivo es la edad cronológica y la entrada son valores de metilación (beta values) de CpGs de la plataforma EPIC v1.0 anotados a elementos retrovirales endógenos humanos (HERV) y a elementos LINE activos. El tejido de entrenamiento es sangre completa y la especie es Homo sapiens; el año de publicación del trabajo asociado es 2024.

No se dispone en la información proporcionada de detalles sobre el número de muestras del conjunto de entrenamiento, la composición exacta del dataset, los hiperparámetros del elastic net (mezcla L1/L2, fuerza de regularización) ni el número final de CpGs seleccionados. Tampoco se documenta ningún proceso de ajuste tipo RLHF/DPO, lo cual es esperable en un modelo predictivo lineal de este tipo.

## Capacidades

- Predicción de edad cronológica a partir de perfiles de metilación de ADN de sangre completa.
- Selección de características restringida a CpGs de retroelementos (HERV y LINE activos), lo que permite estudiar la señal de envejecimiento asociada a desregulación de retrotransposones.
- Integración directa con el ecosistema `pyaging` mediante `pya.pred.predict_age(adata, ["retroelementagev1"])`.
- Entrada compatible con datos tipo EPIC v1.0 (matrices de metilación en formato AnnData dentro de `pyaging`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: no es un modelo de lenguaje.
- No tiene capacidades multilingües ni modo de razonamiento extendido.

## Casos de uso

- Estudios de envejecimiento epigenético en cohortes de sangre completa: aplicar el reloj a matrices EPIC v1.0 para obtener una estimación de edad cronológica y compararla con la edad real, calculando aceleración de edad.
- Investigación en retrotransposones: cuantificar cuánto de la señal de envejecimiento es atribuible a estados de metilación de HERV y LINE, un eje poco cubierto por relojes clásicos como Horvath o Hannum.
- Análisis de inflamación y senescencia: usar la firma de retroelementos como biomarcador complementario en estudios que relacionan desregulación de retrotransposones con inflamación crónica.
- Reproducibilidad de resultados publicados: reejecutar el reloj del artículo de Aging Cell (2024) sobre nuevos datos sin reimplementar el pipeline de entrenamiento.
- Comparación de relojes en un mismo pipeline: al vivir en `pyaging`, permite evaluar varios relojes sobre el mismo AnnData y hacer análisis de sensibilidad entre firmas.
- Cribado exploratorio en biobancos: aplicar el modelo a subconjuntos de datos de metilación ya procesados para priorizar hipótesis antes de análisis más costosos.
- Docencia y formación en bioinformática epigenética: ejemplo compacto de reloj lineal regularizado con integración en una librería estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de error (MAE, correlación de Pearson/Spearman) ni comparaciones cuantitativas con otros relojes; para esos datos debe consultarse el artículo citado (doi:10.1111/acel.14288).

## Requisitos de hardware

- No requiere GPU: es un modelo lineal de inferencia sobre un vector de beta values; la carga computacional es despreciable frente a un modelo neuronal.
- VRAM estimada: prácticamente nula; cabe en cualquier GPU consumer e incluso en CPU.
- CPU: suficiente para aplicar el modelo a cohortes de tamaño moderado; el cuello de botella será el preprocesado de metilación, no la inferencia.
- Despliegue: mediante la librería `pyaging` en Python. No aplican vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo, se espera del orden de microsegundos a milisegundos por muestra una vez cargados los pesos.

## Comparativa con modelos similares

| Modelo | Tipo | Tejido / datos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| retroelementagev1 | Elastic net sobre CpGs de retroelementos | Sangre completa, EPIC v1.0 | no aplica | MIT (empaquetado); pesos con términos de los autores | Hugging Face vía `pyaging` |
| Relojes epigenéticos clásicos (p. ej. Horvath, Hannum) | Regresión regularizada sobre CpGs de envejecimiento | Múltiples tejidos / sangre | no aplica | Variables según implementación | Implementaciones en `pyaging` y otras librerías |
| Relojes basados en redes neuronales | Modelos no lineales sobre metilación | Variable | no aplica | Variable | Variable |

No se dispone en la información proporcionada de métricas comparativas de rendimiento entre retroelementagev1 y estos relojes; la comparación anterior es estructural, no de precisión.

## Limitaciones y advertencias

- Sesgo de tejido: entrenado exclusivamente en sangre completa; su aplicación a otros tejidos no está validada y probablemente degrade la precisión.
- Sesgo de plataforma: las features están anotadas para EPIC v1.0; usar arrays 450K u otras plataformas requiere imputación o mapeo y puede introducir error.
- Sesgo poblacional: no se documenta en la información disponible la composición demográfica del conjunto de entrenamiento, por lo que se desconoce su calibración en poblaciones no representadas.
- Licencia: el empaquetado es MIT, pero los pesos retienen los términos de los autores originales; para uso comercial debe verificarse la licencia del trabajo original, que no se detalla aquí.
- No es un modelo generativo: no admite prompting, tool calling ni razonamiento; cualquier expectativa en ese sentido es un error de categoría.
- Riesgo de mala interpretación: la predicción es de edad cronológica, no de edad biológica per se; la "aceleración de edad" es una derivación analítica, no una salida directa del modelo.
- Repositorio con pocas descargas (70) y sin likes: ecosistema pequeño, menor probabilidad de validación independiente y de reporte de erratas.
- No se documentan métricas de incertidumbre ni intervalos de confianza en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/retroelementagev1
- Catálogo de relojes de pyaging: https://pyaging.readthedocs.io
- Artículo: Ndhlovu, L. C., et al. "Retro-age: A unique epigenetic biomarker of aging captured by DNA methylation states of retroelements." Aging Cell 23 (2024): e14288. https://doi.org/10.1111/acel.14288
