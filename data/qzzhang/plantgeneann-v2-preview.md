# qzzhang/PlantGeneAnn-v2-preview

## Resumen

PlantGeneAnn-v2-preview es un modelo de anotacion genetica para genomas de plantas desarrollado por el laboratorio hu-lab (Universidad de Huazhong Agricultural University, segun la afiliacion del contacto). Implementa una herramienta de anotacion *ab initio* de estructura de genes codificantes de proteinas: predice estados de genes a nivel de nucleotido en ambas hebras del genoma y los convierte en modelos genicos biologicamente validos mediante decodificacion con un modelo semi-Markov (SMM). El modelo se apoya en un genome foundation model (GFM) y la arquitectura base declarada en los tags es `caduceus_ph`, un transformer con atencion bidireccional adaptada a secuencias genomicas.

La variante v2-Angiospermae esta especializada en plantas con flor (angiospermas) y se presenta como un checkpoint de vista previa (*preview*) del proyecto PlantGeneAnn, publicado en bioRxiv en 2026. Es relevante porque plantea una alternativa *ab initio* (sin evidencia transcriptomica externa) de alta precision frente a los pipelines clasicos de prediccion genica, integrando un GFM con restricciones estructurales del modelo semi-Markov para garantizar marcos de lectura y modelos genicos coherentes.

El checkpoint tiene un tamano de repositorio de 0,8 GB y esta distribuido bajo licencia MIT, lo que facilita su uso en investigacion y en desarrollo comercial con atribucion. No se detallan el numero de parametros, la longitud de contexto ni el conjunto de datos de entrenamiento en la model card, por lo que esos campos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `caduceus_ph` (modelo basado en transformer para genomica, con atencion segun el tag de arquitectura); decodificacion semi-Markov (SMM) para anotacion de genes |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias genomicas, no de texto natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch`, `custom_code`); no se especifica si hay safetensors o GGUF |

## Arquitectura y entrenamiento

PlantGeneAnn utiliza una arquitectura de genome foundation model etiquetada como `caduceus_ph`, que combina prediccion a nivel de nucleotido con la restriccion estructural de un modelo semi-Markov para convertir las probabilidades por nucleotido en modelos genicos validos (exones, intrones, marcos de lectura y heuristicas de splicing (splice sites)). El pipeline predice estados de genes en ambas hebras (forward y reverse) de forma simultanea, lo que permite al modelo resolver solapamientos entre genes en hebras opuestas.

La model card indica que el modelo esta especializado en angiospermas (plantas con flor) y que ha sido fine-tuned sobre un GFM. No se proporcionan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset (especies, genomas, anotaciones de referencia), ni si se emplearon tecnicas de RLHF/DPO (poco habituales en genomica). Tampoco se documentan innovaciones adicionales como decodificacion especulativa o attention linear mas alla del esquema genome foundation model + SMM mencionado.

## Capacidades

- Prediccion de estados de genes a nivel de nucleotido sobre ambas hebras del genoma.
- Anotacion *ab initio* de estructura de genes codificantes de proteinas, sin requerir evidencia externa de expresion.
- Decodificacion con modelo semi-Markov (SMM) que impone restricciones biologicas a las predicciones: marcos de lectura validos, coherencia estructural de exones e intrones.
- Especializacion en genomas de angiospermas (plantas con flor).
- Integracion en pipeline de anotacion completo mediante el repositorio GitHub asociado.
- No se detallan capacidades de generacion de texto, codigo, matematicas, tool calling o agentes, ya que el modelo no es un LLM de texto natural.
- No se documentan modos especiales (thinking mode, vision, audio) en la informacion disponible.

## Casos de uso

- Anotacion de genomas de plantas recien secuenciados: util para obtener una propuesta inicial de genes codificantes a partir de la secuencia ensamblada, sin depender de transcriptomas o datos de RNA-seq propios, gracias a su enfoque *ab initio*.
- Reanotacion comparativa de genomas publicos: aplicar PlantGeneAnn como anotador alternativo y contrastar sus modelos genicos con anotaciones existentes (por ejemplo, de bases como Phytozome o Ensembl Plants) para identificar genes omitidos o estructura genica discrepante.
- Priorizacion de candidatos en estudios de genetica funcional: generar anotaciones de exones y marcos de lectura sobre regiones de interes (QTL, asociaciones GWAS) antes de disenar experimentos de validacion.
- Construccion de datasets de entrenamiento para modelos genomicos: usar las predicciones a nivel de nucleotido del modelo como etiquetas para entrenar otros modelos de genomica (clasificacion de splicing, prediccion de exones).
- Analisis de genomas de especies no modelo: al estar especializado en angiospermas, puede aplicarse a genomas de plantas con pocos recursos de anotacion, proporcionando una estructura genica base para estudios comparativos.
- Integracion en pipelines bioinformaticos reproducibles: el codigo esta disponible en GitHub, por lo que puede encadenarse en flujos Snakemake/Nextflow para anotacion masiva de colecciones de genomas.
- Investigacion en splicing y estructura de genes: las predicciones por nucleotido permiten explorar patrones de sitios de splicing y estructura de intrones/exones a escala de genoma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas numericas (ni sensibilidad/exactitud de genes, ni comparaciones con herramientas como BRAKER, Augustus, GeneMark-ES/ET u otras) en los datos proporcionados; solo se referencia el preprint de bioRxiv como fuente de los resultados del estudio, que no se ha podido consultar en detalle.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con exactitud; el repositorio ocupa 0,8 GB, lo que sugiere un checkpoint de peso moderado (posiblemente en el rango de cientos de millones de parametros), pero no se confirma.
- GPU recomendadas: no disponible. Por el tamano del checkpoint, es presumible que funcione en GPUs consumer con memoria moderada, pero no se documenta.
- Capacidad en GPU consumer: no disponible de forma explicita; el tamano del repositorio sugiere que podria caber en GPUs como RTX 3090/4090, si bien el modelo carga con `custom_code` y requiere el entorno de dependencias del repositorio GitHub.
- Opciones de despliegue: inferencia PyTorch con `trust_remote_code=True` (tags `custom_code`, `pytorch`). El pipeline completo se ejecuta desde GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (logico, al no ser un LLM de texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlantGeneAnn-v2-preview | GFM (`caduceus_ph`) + decodificacion SMM para anotacion *ab initio* de genes en angiospermas | no disponible | no disponible | MIT | Hugging Face (qzzhang) y GitHub |
| No disponible: no se han documentado en la informacion proporcionada otros modelos comparables con specs verificables | - | - | - | - | - |

No se dispone de datos verificados de otras herramientas de anotacion *ab initio* (Augustus, BRAKER, GeneMark-ES/ET) ni de modelos genomicos comparables dentro de la informacion suministrada, por lo que la comparativa numerica no se puede completar sin inventar cifras.

## Limitaciones y advertencias

- Version *preview*: el propio nombre del repositorio indica que es una vista previa; el estado del modelo puede cambiar y no se garantiza estabilidad de la API ni del checkpoint.
- Ambito taxonomico limitado: esta variante esta especializada en angiospermas; su rendimiento en gimnospermas, helechos, musgos, algas o genomas no vegetales no esta documentado y previsiblemente sera inferior.
- Sin informacion de entrenamiento: al no conocerse la composicion del dataset ni el numero de tokens, no se pueden evaluar sesgos hacia especies sobremuestreadas en el entrenamiento ni la generalizacion a genomas con contenido GC extremo o genomas muy fragmentados.
- Requiere `custom_code`: la carga del modelo depende de codigo personalizado del autor (`trust_remote_code=True`) y de dependencias del repositorio GitHub; conviene auditar el codigo antes de desplegarlo en entornos de produccion.
- Riesgo de alucinacion estructural: como modelo generativo de anotacion, puede producir modelos genicos plausibles pero incorrectos (genes quimericos, marcos de lectura incoherentes) en regiones con poca senal o con genes solapados; se recomienda validacion con evidencia transcriptomica o proteinas homologas.
- Salida no calibrada: no se documentan metricas de confianza por prediccion ni umbrales recomendados.
- Licencia MIT: permite uso comercial y modificaciones con atribucion; debe conservarse el aviso de copyright y la licencia original. Se recomienda citar tambien el preprint bioRxiv en publicaciones derivadas.
- Sin soporte de idiomas ni de texto natural: no es un LLM general; cualquier expectativa de uso conversacional o de generacion de texto no aplica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qzzhang/PlantGeneAnn-v2-preview
- Checkpoint v2-Angiospermae: https://huggingface.co/qzzhang/PlantGeneAnn-v2-Angiospermae
- Repositorio GitHub del pipeline: https://github.com/qzzhang0131/PlantGeneAnn
- Preprint bioRxiv: https://www.biorxiv.org/content/10.64898/2026.06.25.733695v2
- Contacto del autor: qzzhang@webmail.hzau.edu.cn
