# nvidia/CodonFM-Encodon-5B-CDWT-v1

## Resumen

CodonFM-Encodon-5B-CDWT-v1 es un modelo fundacional de RNA desarrollado por NVIDIA Biological Sciences que procesa secuencias codificantes de proteínas a resolución de codón. A diferencia de los modelos proteicos tradicionales, que colapsan los codones sinónimos en un único token de aminoácido, CodonFM mantiene cada codón como una unidad distinta, de modo que variantes como `GAA` y `GAG` (ambas codificantes de glutamato) se representan de forma separada. Esta distinción es relevante porque la elección entre codones sinónimos afecta a la velocidad de traducción del ribosoma, la estabilidad del transcrito y el efecto clínico de variantes aparentemente silenciosas.

El modelo tiene 5.000 millones de parámetros y se entrena con un objetivo de modelado de lenguaje enmascarado (masked language modeling) sobre codones. La variante CDWT (codon-frequency-weighted) aplica un enmascaramiento ponderado por frecuencia de codón, lo que otorga más peso a los codones raros y hace al modelo más sensible a las preferencias de codón específicas de cada especie. Según la model card, es el mejor modelo de la familia para separar variantes sinónimas patogénicas de benignas en ClinVar, mientras que el CodonFM-5B estándar rinde igual o mejor en variantes somáticas y predicción de expresión.

La relevancia actual del modelo radica en su aplicación a optimización de codones, diseño de mRNA, predicción de efectos de variantes y generación de embeddings de secuencia, tareas con impacto directo en biotecnología y genómica clínica. El modelo se distribuye bajo la NVIDIA Open Model License, con el código asociado bajo Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder con modelado de lenguaje enmascarado sobre codones |
| Parámetros totales | 5B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 2.046 codones; secuencias más largas se truncan |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (metadatos); entrada biológica: secuencias CDS de nucleótidos |
| Licencia | NVIDIA Open Model License (pesos); Apache-2.0 (código) |
| Formato de pesos | Safetensors (`CodonFM-Encodon-5B-CDWT-v1.safetensors`) |

## Arquitectura y entrenamiento

CodonFM-Encodon-5B-CDWT-v1 es un encoder transformer de 5.000 millones de parámetros entrenado con un objetivo de masked language modeling adaptado al espacio de codones. La tokenización opera directamente sobre tripletes de nucleótidos, preservando la identidad de cada codón en lugar de colapsarlo a su aminoácido correspondiente. El modelo produce, por posición, probabilidades de codón, verosimilitudes de secuencia y embeddings del encoder.

La innovación diferencial de esta variante es el enmascaramiento ponderado por frecuencia de codón (codon-frequency-weighted masking): durante el preentrenamiento, los codones raros reciben mayor peso en la pérdida, lo que fuerza al modelo a modelar explícitamente las preferencias de codón específicas de especie. Esto lo hace especialmente adecuado para variantes germinales y diferencias entre especies, a costa de un rendimiento ligeramente inferior en variantes somáticas y predicción de expresión frente al CodonFM-5B con enmascaramiento aleatorio. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Predicción de probabilidades de codón por posición sobre secuencias codificantes de proteínas.
- Cálculo de verosimilitudes de secuencia, útiles para scoring de variantes.
- Generación de embeddings de secuencia a partir del encoder.
- Predicción de efectos de variantes (variant effect prediction), con especial sensibilidad a variantes sinónimas.
- Discriminación entre variantes sinónimas patogénicas y benignas en ClinVar (principal fortaleza de esta variante).
- Modelado de preferencias de codón específicas de especie gracias al enmascaramiento ponderado por frecuencia.
- Soporte para optimización de codones y diseño de mRNA.
- Predicción de expresión y análisis de variantes somáticas (aunque en estas tareas el CodonFM-5B estándar es igual o mejor).
- No es un modelo generativo de texto ni soporta tool calling, agentes o razonamiento multi-paso.

## Casos de uso

- Priorización de variantes sinónimas en diagnóstico genético: el modelo puntúa la verosimilitud de secuencias portadoras de la variante frente a la referencia, lo que permite separar variantes sinónimas patogénicas de benignas en paneles clínicos, aprovechando su ventaja específica en ClinVar.
- Optimización de codones para expresión heteróloga: dado un CDS, se evalúan variantes sinónimas con las probabilidades de codón del modelo para seleccionar aquellas alineadas con las preferencias de codón del organismo huésped.
- Diseño de mRNA terapéutico: el scoring de secuencias permite comparar candidatos por verosimilitud y eficiencia de traducción estimada antes de la síntesis.
- Análisis de diferencias entre especies: el enmascaramiento ponderado por frecuencia hace al modelo adecuado para estudiar cómo cambian las preferencias de codón entre organismos y su impacto en la traducción.
- Filtrado de variantes en pipelines de secuenciación: los embeddings del encoder pueden alimentar clasificadores downstream para anotar variantes germinales en estudios de asociación.
- Búsqueda de similitud de secuencias: los embeddings permiten agrupar CDS funcionalmente relacionados o detectar secuencias atípicas en conjuntos genómicos grandes.
- Investigación en biología computacional: como modelo fundacional abierto, sirve de base para fine-tuning en tareas específicas de genómica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 19,4 GB en safetensors, lo que sugiere pesos en precisión de 16 bits; se requiere al menos esa cantidad de VRAM más overhead de activaciones y contexto (2.046 codones).
- GPU recomendadas: GPU de datacenter con 24 GB o más (A100, H100, L40S). La model card indica que funciona en el mismo hardware que CodonFM-5B.
- Cabe en GPU de consumo: no disponible con precisión completa; requeriría cuantización, cuyos formatos no están documentados.
- Opciones de despliegue: la librería `codonfm` con el código de NVIDIA-BioNeMo/CodonFM; soporte para vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Enmascaramiento | Contexto | Fortaleza principal | Licencia |
|---|---|---|---|---|---|
| CodonFM-5B-CDWT (este) | 5B | Ponderado por frecuencia de codón | 2.046 codones | Variantes germinales y diferencias entre especies | NVIDIA Open Model License |
| CodonFM-5B | 5B | Aleatorio | 2.046 codones | Optimización de codones, diseño de mRNA, predicción de expresión, variantes somáticas | NVIDIA Open Model License |
| Encodon-1B | 911M | Aleatorio | No disponible | Fine-tuning y post-entrenamiento con menos recursos | NVIDIA Open Model License |
| Encodon-Cdwt-1B | 911M | Ponderado por frecuencia de codón | No disponible | Fine-tuning con sensibilidad a especie | NVIDIA Open Model License |
| Encodon-600M | 609M | Aleatorio | No disponible | Fine-tuning ligero | NVIDIA Open Model License |
| Encodon-80M | 77M | Aleatorio | No disponible | Escenarios con recursos mínimos | NVIDIA Open Model License |

## Limitaciones y advertencias

- Sesgos: el modelo aprende las preferencias de codón presentes en sus datos de entrenamiento, que no se detallan; puede estar sesgado hacia las especies sobrerrepresentadas en el corpus.
- Alucinación: al ser un modelo de scoring y no generativo, el riesgo se manifiesta como verosimilitudes mal calibradas fuera de la distribución de entrenamiento.
- Contexto limitado: las secuencias de más de 2.046 codones se truncan, lo que puede perder información en transcritos largos.
- Rendimiento inferior en variantes somáticas y predicción de expresión respecto al CodonFM-5B estándar; la model card recomienda explícitamente el modelo base para esas tareas.
- Licencia: los pesos se rigen por la NVIDIA Open Model License, con condiciones específicas para uso comercial; el código es Apache-2.0. Es necesario revisar los términos antes de un despliegue en producción.
- La model card no documenta el dataset de entrenamiento, el número de tokens ni los procedimientos de alineación, lo que limita la reproducibilidad.
- No es un modelo de propósito general: no genera texto, no soporta tool calling ni agentes, y su uso está restringido a secuencias biológicas.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/CodonFM-Encodon-5B-CDWT-v1
- Modelo base CodonFM-5B: https://huggingface.co/nvidia/CodonFM-Encodon-5B-v1
- Colección CodonFM: https://huggingface.co/collections/nvidia/codonfm
- Código: https://github.com/NVIDIA-BioNeMo/CodonFM
- Preprint: https://research.nvidia.com/labs/dbr/assets/data/manuscripts/nv-codonfm-preprint.pdf
- Blueprint de análisis genómico: https://build.nvidia.com/nvidia/genomics-analysis
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Encodon-1B: https://huggingface.co/nvidia/NV-CodonFM-Encodon-1B-v1
- Encodon-Cdwt-1B: https://huggingface.co/nvidia/NV-CodonFM-Encodon-Cdwt-1B-v1
- Encodon-600M: https://huggingface.co/nvidia/NV-CodonFM-Encodon-600M-v1
- Encodon-80M: https://huggingface.co/nvidia/NV-CodonFM-Encodon-80M-v1
