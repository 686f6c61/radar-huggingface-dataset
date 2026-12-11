# victoria-lpt/pubmed-outcome-match-thresholds

## Resumen

`victoria-lpt/pubmed-outcome-match-thresholds` no es un modelo neuronal con pesos, sino un pequeño fichero de calibración (`outcome_thresholds.json`) que define dos umbrales de similitud coseno para decidir si el desenlace primario que un ensayo clínico reporta en su publicación significa lo mismo que el desenlace primario que registró en ClinicalTrials.gov. Forma parte del proyecto `pubmed-appraiser`, una herramienta que evalúa si un estudio de PubMed tiene evidencia suficiente para respaldar su propia conclusión.

El fichero está pensado para usarse junto al modelo de embeddings congelado `NeuML/pubmedbert-base-embeddings-8M`, una destilación de PubMedBERT en un modelo estático Model2Vec de unos 30 MB que funciona solo en CPU. Los umbrales se obtuvieron a partir de 242 ensayos controlados aleatorizados recientes (2015-2025) que declaran un desenlace primario en el resumen y enlazan un registro de ClinicalTrials.gov.

Su relevancia es metodológica: ofrece una línea base reproducible y ligera para el emparejamiento de textos biomédicos cortos y para flujos de integridad científica, sin necesidad de GPU ni de etiquetado manual. La licencia es MIT y el idioma soportado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fichero de calibración JSON sobre embeddings estáticos Model2Vec (destilación de PubMedBERT) |
| Parametros totales | No aplica (el repositorio no contiene pesos); el modelo de embeddings base tiene 8M de parámetros según su nombre |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (el modelo de embeddings base es estático) |
| Tipos de cuantizacion | No aplica (embeddings estáticos de aproximadamente 30 MB, ejecución en CPU) |
| Idiomas soportados | Inglés |
| Licencia | MIT |
| Formato de pesos | JSON (`outcome_thresholds.json`); el modelo base se distribuye vía Model2Vec |

## Arquitectura y entrenamiento

El repositorio no entrena una red neuronal: contiene dos umbrales de similitud coseno (`match` = 0.247 y `switch` = 0.058) calculados sobre las similitudes entre pares de desenlaces. El flujo de emparejamiento expande acrónimos con el algoritmo de Schwartz-Hearst usando las definiciones del propio artículo, elimina palabras genéricas ("change from baseline", "score", "week 12") y después embebe ambos textos con PubMedBERT-8M para calcular la similitud coseno.

Las etiquetas no son manuales: se derivan de los propios ensayos. Se usaron 242 ensayos controlados aleatorizados de PubMed con enlace a ClinicalTrials.gov (2015-2025) que declaran desenlace primario en el resumen y lo listan en el registro. Los pares verdaderos enfrentan el desenlace reportado con el registrado por el mismo ensayo; los pares aleatorios enfrentan el desenlace reportado con el desenlace registrado de otro ensayo elegido al azar. Los umbrales son cuantiles de las similitudes de pares aleatorios: `match` corresponde al percentil 95 y `switch` a la mediana.

## Capacidades

- Emparejamiento semántico de desenlaces primarios entre publicación y registro de ensayo clínico.
- Expansión de acrónimos biomédicos mediante el algoritmo de Schwartz-Hearst a partir de las definiciones del texto.
- Normalización de texto clínico eliminando términos genéricos y referencias temporales.
- Similitud coseno sobre embeddings biomédicos estáticos, ejecutable en CPU.
- Clasificación en tres estados implícitos según los umbrales: coincidencia (`match`), parcial y no relacionado (`switch`).
- Integración como señal dentro de flujos de evaluación de evidencia e integridad científica.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Auditoría de integridad en ensayos clínicos: comparar el desenlace primario declarado en el resumen con el registrado en ClinicalTrials.gov y marcar los casos por debajo del umbral `match` para revisión humana, dado que la similitud baja por sí sola no detecta cambios reales de desenlace.
- Triaje previo a revisión experta: usar la similitud como primera señal para priorizar qué ensayos revisar manualmente, combinándola con la comprobación estructural del proyecto (desenlace reportado frente a desenlaces secundarios registrados).
- Línea base para investigación en NLP biomédico: servir de referencia reproducible para tareas de emparejamiento de textos cortos con un modelo de 30 MB y ejecución en CPU.
- Construcción de pipelines de revisión sistemática: filtrar y agrupar desenlaces entre estudios antes de la extracción manual, reduciendo el volumen de lectura.
- Docencia y formación en metodología: ilustrar con un caso real cómo se calibran umbrales a partir de cuantiles de pares negativos y qué implican las métricas in-sample.
- Validación de registros en revistas y comités de ética: comprobar de forma automática la coherencia entre el protocolo registrado y el desenlace publicado como paso previo a la decisión editorial.
- Reutilización como componente en herramientas de evaluación de evidencia: integrar el fichero de umbrales en `pubmed-appraiser` o en flujos propios que ya usen PubMedBERT-8M.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUC, pares verdaderos frente a pares aleatorios | 0.97 (0.974) |
| Pares verdaderos en o por encima de `match` | 89% |
| Pares aleatorios en o por encima de `match` | 5.4% |
| Pares verdaderos por debajo de `switch` | 1.2% |

El AUC no depende de los umbrales; las otras tres tasas se midieron sobre los mismos pares con los que se eligieron los umbrales, por lo que son in-sample. El autor advierte que distinguir el desenlace propio de un ensayo frente al de otro aleatorio es mucho más fácil que detectar un cambio real de desenlace: en 59 cambios confirmados por expertos, la regla de similitud baja no detectó ninguno. La detección de cambios se realiza con una comprobación estructural (el desenlace primario reportado se parece más a un desenlace secundario registrado que a cualquier primario registrado), que sobre 218 ensayos revisados por expertos detecta el 79% de esos cambios y acierta el 46% de las veces que se activa.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo de embeddings base ocupa aproximadamente 30 MB y se ejecuta en CPU.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica, al no necesitar GPU.
- Despliegue: biblioteca `model2vec` para cargar el modelo estático; el fichero JSON se descarga con `huggingface_hub`. El flujo completo se ejecuta con `uv` desde el repositorio `pubmed-appraiser`.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo estático en CPU, la codificación de textos cortos es de baja latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Uso |
|---|---|---|---|---|---|
| victoria-lpt/pubmed-outcome-match-thresholds | Calibración JSON sobre Model2Vec | No aplica (base de 8M) | No disponible | MIT | Emparejamiento de desenlaces clínicos |
| NeuML/pubmedbert-base-embeddings-8M | Embeddings estáticos Model2Vec | 8M | No disponible | No disponible | Similitud de textos biomédicos en CPU |
| PubMedBERT (base) | Transformer encoder | Aproximadamente 110M | 512 tokens | No disponible | Embeddings y clasificación biomédica |
| Sentence-transformers biomédicos (por ejemplo, BioLORD) | Transformer con pooling | Variable (decenas a cientos de millones) | 512 tokens o menos | No disponible | Similitud semántica biomédica en GPU |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Calibrado solo con 242 ensayos controlados aleatorizados recientes que declaran desenlace primario en el resumen y enlazan un registro de ClinicalTrials.gov; no se probaron otros registros, ensayos más antiguos ni estudios no aleatorizados.
- El desenlace reportado se extrae automáticamente del resumen y puede corresponder a una frase equivocada.
- ClinicalTrials.gov no ofrece historial público de versiones, por lo que se usa el registro actual y no se pueden ver ediciones posteriores al inicio del ensayo.
- Solo inglés.
- Los umbrales pertenecen a este modelo de embeddings concreto; si se cambia el modelo hay que recalibrar con `pubmed-appraiser calibrate-outcomes`.
- No debe usarse para decisiones clínicas ni como prueba de mala praxis: una coincidencia parcial suele reflejar redacción distinta, un desenlace compuesto o un horizonte temporal diferente, no un desenlace cambiado.
- La similitud baja por sí sola no detecta cambios reales de desenlace; el autor documenta que esa regla no detectó ninguno de los 59 cambios confirmados.
- Las tasas distintas del AUC son in-sample, por lo que pueden sobreestimar el rendimiento en datos nuevos.
- El repositorio no contiene pesos; sin el modelo base y el preprocesamiento (expansión de acrónimos y eliminación de términos genéricos) los números de similitud no son comparables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/victoria-lpt/pubmed-outcome-match-thresholds
- Modelo de embeddings base: https://huggingface.co/NeuML/pubmedbert-base-embeddings-8M
- Demo Space: https://huggingface.co/spaces/victoria-lpt/pubmed-appraiser
- Repositorio GitHub del proyecto: https://github.com/victoria-lpt/pubmed-appraiser
- Sección de evaluación del proyecto: https://github.com/victoria-lpt/pubmed-appraiser#how-well-does-it-work
- Model card del modelo base: https://huggingface.co/NeuML/pubmedbert-bas
