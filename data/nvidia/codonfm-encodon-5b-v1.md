# nvidia/CodonFM-Encodon-5B-v1

## Resumen

CodonFM-Encodon-5B-v1 es un modelo fundacional de RNA desarrollado por NVIDIA Biological Sciences que procesa secuencias codificantes de proteínas a resolución de codón, en lugar de a resolución de aminoácido. La mayoría de los modelos de proteínas colapsan los codones sinónimos (las distintas tripletas que codifican el mismo aminoácido) en un único token, descartando la señal que portan; CodonFM los mantiene como tokens independientes y aprende la gramática contextual del uso de codones a partir de datos a escala evolutiva. Esta gramática está condicionada por el contenido de GC, la disponibilidad de tRNA, la estructura del RNA y el contexto de tejido o huésped, y se manifiesta en eficiencia de traducción, estabilidad del mRNA, plegamiento proteico y variantes sinónimas patogénicas.

Con 5B parámetros, es el miembro más grande de la familia CodonFM y se publica junto a CodonFM-5B-CDWT, una variante preentrenada con enmascaramiento ponderado por frecuencia de codones en lugar de enmascaramiento aleatorio uniforme. El modelo se distribuye bajo la NVIDIA Open Model License y el repositorio ocupa 19,4 GB.

Su relevancia actual reside en que permite, a partir únicamente de la secuencia codificante, recuperar efectos de variantes sinónimas, patogenicidad de variantes missense y propiedades del mRNA, tareas que hasta ahora dependían de tablas de frecuencia o de intuición experta y de ciclos de laboratorio húmedo que solo prueban unas pocas docenas de construcciones por iteración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de RNA con tokenización a nivel de codón; objetivo de masked language modeling) |
| Parametros totales | 5B (según denominación del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés; el modelo opera sobre secuencias genómicas, no sobre lenguaje natural) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | no disponible (repositorio de 19,4 GB; no se detalla safetensors/GGUF) |

## Arquitectura y entrenamiento

CodonFM emplea una tokenización a nivel de codón: cada tripleta de nucleótidos se representa como un token propio, de modo que los codones sinónimos GAA y GAG no se colapsan en un único token de aminoácido E. El modelo se entrena con un objetivo de masked language modeling, y la familia incluye dos variantes de preentrenamiento: enmascaramiento aleatorio uniforme (esta versión) y enmascaramiento ponderado por frecuencia de codones (CodonFM-5B-CDWT).

El preentrenamiento se apoya en datos evolutivos de más de 130 millones de secuencias codificantes procedentes de más de 22 000 especies. La model card destaca tres pilares: los datos evolutivos a gran escala, el modelado a nivel de codón que captura el uso de codones sinónimos y el aprendizaje de la gramática contextual dependiente de GC, tRNA, estructura del RNA y contexto de huésped o tejido. No se especifica en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Modelado de secuencias codificantes de RNA y DNA a resolución de codón.
- Predicción de efectos de variantes sinónimas (synonymous variant effect prediction).
- Predicción de patogenicidad de variantes missense.
- Predicción de propiedades del mRNA: eficiencia de traducción, estabilidad del RNA y plegamiento proteico.
- Optimización de codones (codon optimization) para expresión proteica.
- Generación de embeddings de secuencia para tareas downstream.
- Masked language modeling sobre secuencias genómicas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica; el modelo opera sobre secuencias biológicas, no sobre lenguaje natural.
- Capacidades especiales: variante CDWT con enmascaramiento ponderado por frecuencia de codones; no se documentan modos de thinking, visión ni audio.

## Casos de uso

- Optimización de codones para terapias de mRNA: dado un péptido diana, el modelo evalúa distintas secuencias codificantes sinónimas y prioriza aquellas con mayor eficiencia de traducción y estabilidad, reduciendo el número de construcciones que hay que validar en laboratorio húmedo.
- Predicción de efectos de variantes sinónimas en diagnóstico genético: a partir de la secuencia codificante, estima si un cambio sinónimo altera el plegamiento o la estabilidad del transcrito, algo que las anotaciones basadas en aminoácidos no pueden representar.
- Priorización de variantes missense en estudios de asociación: el modelo puntúa la patogenicidad de variantes de cambio de sentido para filtrar candidatos antes de la validación experimental.
- Diseño de secuencias para expresión heteróloga: al ajustar el uso de codones al contexto de huésped (contenido de GC, disponibilidad de tRNA), ayuda a predecir qué construcciones expresarán mejor en un organismo o línea celular concretos.
- Generación de embeddings para modelos downstream: las representaciones a nivel de codón pueden alimentar clasificadores de función proteica, modelos de estabilidad o pipelines de anotación genómica.
- Investigación en evolución molecular: el modelo permite estudiar la selección sobre codones sinónimos comparando las preferencias aprendidas con las observadas en distintos linajes y especies.
- Filtrado en pipelines de biología computacional: integrado como etapa de scoring en flujos de diseño de proteínas y mRNA, reduce el espacio de búsqueda antes de recurrir a métodos experimentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5B parámetros, la inferencia en FP16 requeriría aproximadamente 10 GB solo para pesos, a lo que hay que sumar memoria para activaciones y secuencias largas.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar GPUs de datacenter tipo A100 o H100 para FP16/BF16, pero el autor no lo especifica.
- Cabe en GPU consumer: no confirmado; un modelo de 5B en cuantización de 8 bits podría ajustarse en GPUs con 12-16 GB de VRAM, pero no se documentan cuantizaciones soportadas.
- Opciones de despliegue: la librería indicada es `codonfm`, con código en el repositorio de GitHub de NVIDIA-BioNeMo; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría (modelos fundacionales de RNA a resolución de codón).

## Limitaciones y advertencias

- Sesgos conocidos: el preentrenamiento se basa en más de 130 millones de secuencias de más de 22 000 especies, por lo que la distribución del corpus puede sobrerrepresentar organismos modelo y sesgar las predicciones hacia ellos; no se detalla el balance taxonómico.
- Riesgo de alucinación: como modelo generativo de masked language modeling, puede producir predicciones plausibles pero incorrectas sobre secuencias fuera de la distribución de entrenamiento; los resultados deben validarse experimentalmente.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada, lo que impide conocer el límite de secuencias procesables de una vez; el modelo está etiquetado para inglés, aunque opera sobre secuencias biológicas y no sobre texto.
- Restricciones de licencia: la NVIDIA Open Model License es una licencia "other" con términos específicos; es necesario revisar el texto completo antes de un uso comercial, ya que puede imponer condiciones de atribución o restricciones de uso.
- Caveats para producción: no se documentan cuantizaciones ni formatos de pesos alternativos, ni latencias o throughput, lo que dificulta planificar el despliegue; la librería `codonfm` es específica y puede requerir integración a medida.
- El modelo está orientado a investigación biológica; sus predicciones no sustituyen la validación experimental ni el criterio clínico.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/CodonFM-Encodon-5B-v1
- Variante CDWT: https://huggingface.co/nvidia/CodonFM-Encodon-5B-CDWT-v1
- Código: https://github.com/NVIDIA-BioNeMo/CodonFM
- Preprint: https://research.nvidia.com/labs/dbr/assets/data/manuscripts/nv-codonfm-preprint.pdf
- Colección de modelos CodonFM: https://huggingface.co/collections/nvidia/codonfm
- NGC: https://catalog.ngc.nvidia.com/orgs/nvidia/teams/clara/models/nv_codonfm_encodon
- Blog: https://developer.nvidia.com/blog/boost-protein-expression-and-predict-variant-effects-with-codonfm-5b
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
