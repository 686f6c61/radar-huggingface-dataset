# pyaging/systemsagemusculoskeletal

## Resumen

systemsagemusculoskeletal es el componente específico del sistema musculoesquelético del reloj epigenético Systems Age, un score de metilación de ADN en sangre completa que estima la edad biológica de dicho sistema y la devuelve en una escala asimilable a años. Lo desarrolla el equipo de pyaging a partir del trabajo publicado por Sehgal, Markov, Qin y colaboradores en *Nature Aging* (2025), y se distribuye como pesos listos para usar con la librería pyaging mediante una única llamada a `predict_age`.

El modelo aborda un problema concreto: los relojes de edad epigenéticos clásicos ofrecen una estimación global del envejecimiento, pero no desagregan la heterogeneidad entre órganos y sistemas fisiológicos. Systems Age propone once scores independientes, uno por sistema, entrenados contra biomarcadores y medidas funcionales específicas y contra mortalidad, de modo que cada uno captura el envejecimiento de un sistema concreto. Este repositorio contiene únicamente la rama musculoesquelética.

Técnicamente no es una red neuronal ni un transformer: es un pipeline estadístico de análisis de componentes principales seguido de una regresión elastic net sobre datos de metilación de ADN. El repositorio ocupa 8,1 GB, un tamaño que refleja el conjunto de datos y artefactos asociados más que la complejidad del estimador, y la licencia declarada en Hugging Face es MIT, si bien la model card restringe explícitamente los pesos a uso de investigación bajo los términos de los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PCA + regresión elastic net |
| Parametros totales | no disponible (modelo lineal sobre componentes principales; el número de coeficientes no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada tabular de metilación, no secuencias) |
| Tipos de cuantizacion | no disponible (no procede cuantización de pesos en el sentido habitual de LLM) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT declarada en Hugging Face; los pesos quedan restringidos a uso de investigación según los términos de los autores |
| Formato de pesos | artefactos de pyaging (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El estimador es un pipeline en dos etapas: primero una reducción de dimensionalidad mediante análisis de componentes principales sobre las betas de metilación de ADN en sangre completa, y después una regresión elastic net que proyecta esos componentes sobre la variable objetivo. La variable objetivo combina biomarcadores del sistema musculoesquelético, medidas funcionales y señal de mortalidad, y la salida se reescala a una magnitud interpretable como edad. Este diseño es habitual en relojes epigenéticos de segunda generación: la PCA mitiga la colinealidad extrema entre CpGs y la elastic net impone regularización L1 y L2, lo que produce modelos dispersos y estables con muestras de tamaño moderado.

No se dispone en la información proporcionada del número exacto de CpGs de entrada, del número de componentes principales retenidos, de los hiperparámetros de la elastic net ni del tamaño y composición del conjunto de entrenamiento. La model card tampoco documenta si hubo validación externa, ajuste por edad cronológica o corrección por composición celular. El año de referencia es 2025 y la especie es *Homo sapiens*, con tejido de entrada restringido a sangre completa.

## Capacidades

- Predicción de edad biológica del sistema musculoesquelético a partir de datos de metilación de ADN en sangre completa.
- Salida en escala asimilable a años, lo que permite comparar la edad estimada del sistema con la edad cronológica del individuo.
- Integración nativa con pyaging: se invoca mediante `pya.pred.predict_age(adata, ["systemsagemusculoskeletal"])` sobre un objeto AnnData.
- Inclusión en el catálogo de relojes de pyaging, lo que facilita combinarlo con los otros diez componentes de Systems Age.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües, de visión ni de audio.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Investigación en envejecimiento diferencial por sistema: permite estimar la edad musculoesquelética de una cohorte y contrastarla con la de otros sistemas para estudiar si el deterioro óseo y muscular precede o sigue al de otros órganos.
- Estudios de fragilidad y sarcopenia: el score puede emplearse como variable explicativa o de resultado en análisis que relacionan metilación en sangre con medidas funcionales como fuerza de prensión o velocidad de marcha.
- Análisis de mortalidad y supervivencia: al haberse entrenado con señal de mortalidad, el score es candidato a covariable en modelos de riesgo en cohortes longitudinales con seguimiento disponible.
- Estratificación de participantes en ensayos clínicos: permite seleccionar subpoblaciones con edad musculoesquelética acelerada para intervenciones de ejercicio, nutrición o farmacológicas.
- Reanálisis de datos públicos de metilación: cualquier estudio con arrays de metilación en sangre completa puede reprocesarse con pyaging para obtener este score sin generar datos nuevos.
- Control de calidad biológica en biobancos: detectar muestras con edad musculoesquelética atípica respecto a la cronológica como señal de alerta para revisión de metadatos o de calidad de la muestra.
- Comparación de relojes en estudios metodológicos: útil como referencia de un reloj específico de sistema frente a relojes globales como PhenoAge o GrimAge en análisis de validez convergente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 8,1 GB, pero el estimador en sí es un modelo lineal sobre componentes principales; el peso real en memoria durante la inferencia es muy inferior al tamaño del repositorio.
- No requiere GPU para la predicción: la carga dominante es la lectura y el preprocesado de la matriz de metilación, que puede ejecutarse en CPU.
- GPU recomendadas: no aplica. Cualquier GPU consumer sirve únicamente para acelerar operaciones matriciales del preprocesado si se procesan cohortes grandes.
- Cabe en cualquier equipo de sobremesa o portátil con RAM suficiente para alojar la matriz de betas; para cohortes de miles de muestras conviene disponer de 16 GB de RAM o más.
- Despliegue mediante la librería pyaging sobre objetos AnnData; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Predictor | Tejido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| systemsagemusculoskeletal | PCA + elastic net | Edad del sistema musculoesquelético | Sangre completa | MIT declarada, pesos restringidos a investigación | Hugging Face, vía pyaging |
| Otros componentes de Systems Age (11 sistemas) | PCA + elastic net | Edad de cada sistema fisiológico | Sangre completa | Mismos términos | Hugging Face, vía pyaging |
| Relojes epigenéticos globales de primera generación (p. ej. Horvath, Hannum) | Regresión penalizada sobre CpGs | Edad cronológica | Múltiples tejidos | Variable según publicación | Implementaciones en pyaging y otras librerías |
| Relojes de segunda generación orientados a mortalidad (p. ej. PhenoAge, GrimAge) | Regresión penalizada sobre CpGs | Riesgo y edad fenotípica | Sangre | Variable según publicación | Implementaciones en pyaging y otras librerías |

La comparación directa de rendimiento numérico entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Restricción de uso: aunque Hugging Face declara MIT, la model card indica que los pesos conservan los términos de los autores originales y quedan restringidos a investigación. La licencia MIT del software pyaging no relicencia los pesos. Verificar los términos antes de cualquier uso comercial.
- Entrada restringida a sangre completa: no se ha validado en otros tejidos y su aplicación fuera de ese contexto no está respaldada por la documentación.
- Especificidad de plataforma: al depender de un conjunto concreto de CpGs, los resultados pueden degradarse si los datos provienen de arrays con cobertura distinta a la del entrenamiento.
- Sin datos publicados en la información disponible sobre sesgos poblacionales, diversidad ancestral de la cohorte de entrenamiento ni calibración en poblaciones distintas a la original.
- Riesgo de interpretación excesiva: un score de un solo sistema no equivale a un diagnóstico clínico ni a una medición funcional directa; es una estimación estadística derivada de metilación.
- Sin información sobre corrección por composición celular, un factor que puede confundir las estimaciones en sangre completa.
- El número de descargas (43) y de likes (0) indica adopción muy temprana; la validación independiente por terceros es previsiblemente escasa.
- No es un modelo de lenguaje: no admite prompts, instrucciones en lenguaje natural ni generación de texto, por lo que no debe evaluarse con los criterios habituales de un LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/systemsagemusculoskeletal
- Artículo de referencia: Sehgal, R., Markov, Y., Qin, C., et al. (2025). Systems Age: a single blood methylation test to quantify aging heterogeneity across 11 physiological systems. *Nature Aging*, 5, 1880–1896. https://doi.org/10.1038/s43587-025-00958-3
- Catálogo de relojes de pyaging: https://pyaging.readthedocs.io
