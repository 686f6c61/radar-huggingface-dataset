# qzzhang/PlantGeneAnn-v2-Angiospermae

## Resumen

PlantGeneAnn-v2-Angiospermae es un modelo de anotación génica *ab initio* para genomas de angiospermas (plantas con flor), desarrollado por el grupo hu-lab. La tarea que aborda es predecir la estructura de genes codificantes de proteínas a nivel de nucleótido en ambas hebras del genoma, sin depender de evidencia transcriptómica o de homología proteica. Es decir, sustituye o complementa pipelines clásicos de anotación como AUGUSTUS, BRAKER o GeneMark mediante un modelo profundo entrenado sobre genomas.

El modelo se construye sobre un *genome foundation model* (GFM) con backbone de tipo `caduceus_ph` (familia Caduceus, un transformer con atención bidireccional adaptada a contexto genómico) y convierte las predicciones a nivel de nucleótido en modelos génicos biológicamente válidos mediante decodificación con un modelo semi-Markov (SMM). La versión `v2` está especializada en angiospermas, la variante de modelo preentrenado orientada a plantas con flor.

Es relevante para investigadores en genómica vegetal y bioinformática que necesitan anotaciones de alta precisión en genomas recién ensamblados o en especies poco anotadas, donde no existe un catálogo de transcritos disponible. El checkpoint está publicado en Hugging Face con licencia MIT y el pipeline completo en GitHub. El tamaño del repositorio es de 0,8 GB, consistente con un checkpoint de cientos de millones de parámetros. El contexto de secuencia, el detalle de parámetros y los datos de entrenamiento no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone tipo Caduceus (`caduceus_ph`, transformer bidireccional para genómica) + decodificación con modelo semi-Markov (SMM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de genómica, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repo contiene `custom_code` y pesos PyTorch, 0,8 GB) |

## Arquitectura y entrenamiento

PlantGeneAnn combina dos componentes: un modelo fundacional de genoma y un decodificador estructural. El primero, identificado en los tags como `caduceus_ph`, pertenece a la familia Caduceus, que adapta la arquitectura transformer con atención bidireccional y rotaciones posicionales para procesar secuencias de ADN a nivel de nucleótido. Sobre esas representaciones se predicen estados del genoma por posición y hebra (posiciones de exón, intrón, sitios de empalme, etc.). El segundo componente es un modelo semi-Markov (SMM) que impone restricciones biológicas sobre la secuencia de estados predicha, de modo que el resultado sea un modelo génico válido (fases de marco de lectura, coherencia de sitios donador/aceptor, longitudes de exón e intrón, etc.).

Los detalles de entrenamiento (número de tokens genómicos, composición del corpus de genomas, si hubo ajuste fino supervisado frente a preentrenamiento, uso de RLHF o DPO) no están disponibles en la información proporcionada. Sí se indica que la versión `v2-Angiospermae` está "fine-tuned from a genome foundation model" según el título del artículo citado, lo que sugiere un ajuste fino del GFM para la tarea de anotación de genes en angiospermas. El modelo requiere `custom_code` para su carga y ejecución, por lo que no funciona con carga estándar de transformers sin el código asociado.

## Capacidades

- Predicción de estados génicos a nivel de nucleótido en ambas hebras del genoma.
- Anotación *ab initio* de genes codificantes de proteínas: genera modelos génicos completos (exones, intrones, fases, sitios de empalme) sin evidencia transcriptómica.
- Aplicación específica a angiospermas (plantas con flor).
- Decodificación biológicamente restringida vía modelo semi-Markov, que garantiza modelos génicos válidos estructuralmente.
- Trabajo directamente sobre secuencia genómica cruda.
- No dispone de tool calling, function calling, agentes multirronda ni capacidades multilingües: es un modelo especializado de genómica, no un modelo de lenguaje conversacional.
- No se dispone de información sobre capacidades multimodales (visión, audio) ni de modo de razonamiento explícito.

## Casos de uso

- Anotación de genomas recién ensamblados: en especies angiospermas sin ARN-seq disponible, el modelo predice la estructura de genes directamente a partir de la secuencia ensamblada, evitando la necesidad de bibliotecas de transcritos.
- Anotación de especies huérfanas o mal anotadas: para genomas de organismos poco estudiados que carecen de proteínas homologas curadas, PlantGeneAnn aporta una línea base de modelos génicos para downstream (comparativas de sintenia, análisis de familias génicas, estudios de evolución).
- Validación y comparación con pipelines clásicos: permite ejecutar una anotación alternativa a AUGUSTUS/BRAKER sobre el mismo ensamblaje y medir concordancia entre métodos, útil para controles de calidad en proyectos de genómica comparativa.
- Priorización de regiones candidatas en genomas vegetales de gran tamaño: no requiere la anotación completa previa de la especie, lo que agiliza exploraciones en genomas de varios gigabases donde otros pipelines generan muchos modelos génicos espurios.
- Integración en pipelines de reanotación masiva: el modelo puede invocarse contra conjuntos de genomas de angiospermas para armonizar anotaciones con un único método uniforme y reproducible, útil en bases de datos comparativas.
- Análisis de integridad de ensamblajes: la distribución de genes predichos por el modelo (densidad por cromosoma, genes incompletos en contigs cortos) sirve como indicador de calidad y continuidad de un borrador de genoma.
- Docencia e investigación en bioinformática: como referencia práctica de cómo combinar un GFM con decodificación estructurada (SMM) para incrementar la coherencia biológica de las predicciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El artículo citado (bioRxiv, 2026) reporta métricas de evaluación del pipeline, pero no se dispone de los números concretos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio de pesos ocupa 0,8 GB, lo que sugiere un checkpoint de tamaño moderado, pero la memoria de inferencia real depende de la longitud de contexto genómico procesado, que es un dato no disponible.
- GPU recomendadas: no disponible en la información proporcionada. Dado el uso de PyTorch y de un backbone transformer de genómica, cabría esperar GPU CUDA de gama media o superior (A100, H100, RTX 3090/4090), pero el fabricante no publica recomendaciones concretas.
- Cabe en GPU consumer: no disponible de forma confirmada; por el tamaño del checkpoint (0,8 GB) es plausible que sí en GPU con 16-24 GB de VRAM, pero no hay una estimación oficial de picos de memoria.
- Opciones de despliegue: nivel de Python/PyTorch con `custom_code` a partir del repositorio de Hugging Face; el pipeline completo está disponible en GitHub. No se indica conversión a GGUF, llama.cpp ni integración con vLLM/Ollama/TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con modelos equivalentes. La información disponible menciona exclusivamente el pipeline y el modelo del propio grupo (PlantGeneAnn), sin métricas frente a métodos como AUGUSTUS, BRAKER, GeneMark o modelos de genoma como Caduceus originales. Comparativa disponible: no disponible.

| Modelo | Parametros | Contexto | Anotacion ab initio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlantGeneAnn-v2-Angiospermae | no disponible | no disponible | Si (angiospermas) | MIT | Hugging Face + GitHub |
| Alternativas comparativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en genómica: no es un modelo de lenguaje; no procesa texto libre ni idiomas naturales, por lo que no se le debe evaluar con benchmarks de LLM ni usar para tareas de generación textual.
- Ámbito restringido a angiospermas: la versión `Angiospermae` está preentrenada para plantas con flor. No se garantiza su precisión en gimnospermas, briófitos, algas, hongos, bacterias o animales.
- Riesgo de sesgo dependiente del corpus de preentrenamiento: los genomas disponibles en bases de datos están sesgados hacia especies modelo (Arabidopsis, arroz, maíz), de modo que el rendimiento en genomas de plantas con características atípicas (genomas enormes, alta tasa de repetición, poliploidía reciente) puede degradarse.
- Riesgo de falsos positivos y modelos génicos espurios: como todo anotador *ab initio*, no dispone de evidencia experimental para cada predicción; las regiones repetitivas y las secuencias con alta densidad génica son fuentes típicas de errores.
- Requiere `custom_code`: la carga del modelo no es directamente compatible con transformers estándar sin el código del autor; la reproducibilidad depende de mantener la versión correcta del código y de las dependencias.
- Licencia MIT: permite uso comercial y modificación con obligación de conservar el aviso de copyright; no hay restricciones conocidas adicionales por parte del autor.
- Ausencia de documentación de contexto: sin datos de longitud máxima de secuencia soportada, no se puede planificar la segmentación de genomas en ventanas con garantías.
- Dependencia del decodificador SMM: la validez biológica de la salida está ligada al modelo semi-Markov empleado; errores de calibración de sus parámetros afectan directamente al número y estructura de los genes predichos.

## Enlaces

- Hugging Face: https://huggingface.co/qzzhang/PlantGeneAnn-v2-Angiospermae
- GitHub (pipeline completo): https://github.com/qzzhang0131/PlantGeneAnn
- Preprint bioRxiv: https://www.biorxiv.org/content/10.64898/2026.06.25.733695v2
- Contacto del autor: qzzhang@webmail.hzau.edu.cn
