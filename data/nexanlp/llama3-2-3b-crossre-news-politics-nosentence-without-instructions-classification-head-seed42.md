# NexaNLP/llama3.2-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed42

## Resumen

`NexaNLP/llama3.2-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed42` es un ajuste fino completo (full fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, realizado por el usuario NexaNLP sobre el conjunto de datos `fahmidiqbal/crossre_without_instructions_news-politics`. El modelo está orientado a una tarea de clasificación de relaciones (CrossRE) en el dominio de noticias y política, sin prefijo `Sentence:` en la entrada y sin instrucciones explícitas en el prompt, empleando una semilla concreta (seed 42) para garantizar reproducibilidad.

Se trata de un modelo de 3.212.765.184 parámetros (aproximadamente 3,2 mil millones) derivado de la arquitectura Llama 3.2, con pesos en formato safetensors y un tamaño de repositorio de 6,4 GB, lo que sugiere la presencia de múltiples artefactos (posiblemente pesos en precisión completa o mixta junto con ficheros de evaluación). El autor indica que se han guardado las diez condiciones de evaluación en el directorio `evaluation/`, lo que lo convierte en un artefacto de investigación reproducible más que en un modelo de propósito general listo para producción.

Su relevancia radica en que documenta un experimento controlado de ajuste fino para extracción de relaciones en el ámbito periodístico y político, un caso de uso sensible para sistemas de análisis de información y verificación de hechos. No obstante, la información pública disponible es mínima: no se especifican licencia, idiomas soportados ni resultados numéricos de benchmarks, por lo que cualquier evaluación adicional debe realizarse por cuenta del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), con cabeza de clasificación ajustada |
| Parametros totales | 3.212.765.184 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Llama 3.2 3B Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (el repositorio contiene safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponibles (la model card no los declara) |
| Licencia | No disponible (la model card remite a la licencia aplicable del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2 con 3.212.765.184 parámetros. Sobre esa base se ha realizado un ajuste fino completo (*full fine-tuning*), no un ajuste mediante adaptadores como LoRA, según la model card. El entrenamiento se ha llevado a cabo sobre el conjunto `fahmidiqbal/crossre_without_instructions_news-politics`, que corresponde a una variante del benchmark CrossRE (Cross-domain Relation Extraction) centrada en el dominio de noticias y política, en la que las entradas no incluyen instrucciones explícitas ni el prefijo `Sentence:`.

La model card indica que el modelo se ha construido con una "classification head" para la tarea de clasificación de relaciones, y que se ha fijado la semilla 42 (*seed 42*) para asegurar la reproducibilidad del experimento. Se han conservado las diez condiciones de evaluación en el directorio `evaluation/` del repositorio. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá del ajuste fino supervisado.

## Capacidades

- Clasificación de relaciones (relation extraction) en textos del dominio de noticias y política, sin necesidad de prefijo `Sentence:` ni instrucciones explícitas en la entrada.
- Generación de texto y razonamiento heredados del modelo base Llama 3.2 3B Instruct, aunque el ajuste fino está orientado a la tarea de clasificación.
- Capacidad multilingüe: no documentada en la model card; debe asumirse la del modelo base, sin confirmación.
- Soporte de tool calling / function calling: no documentado para este ajuste fino; el modelo base lo soporta, pero el ajuste puede degradar dicha capacidad.
- Soporte de agentes y razonamiento multi-paso: no documentado; el ajuste está focalizado en clasificación.
- Modo "thinking": no disponible.
- Capacidades de visión o audio: no disponibles (el modelo base Llama 3.2 3B Instruct es solo texto).

## Casos de uso

- Análisis de relaciones en noticias políticas: el modelo puede clasificar relaciones entre entidades (personas, organizaciones, países) en textos periodísticos del dominio político, aprovechando el ajuste específico sobre CrossRE sin instrucciones.
- Sistemas de verificación de hechos (*fact-checking*): extracción de relaciones entre actores políticos en artículos para alimentar pipelines de contraste de afirmaciones.
- Construcción de grafos de conocimiento: etiquetado automático de aristas entre entidades extraídas de corpus de noticias políticas para generar bases de conocimiento estructurales.
- Monitorización de medios: clasificación de relaciones en grandes volúmenes de artículos para detectar patrones de cobertura política (enfrentamientos, alianzas, declaraciones).
- Investigación reproducible en NLP: el repositorio incluye las diez condiciones de evaluación y la semilla 42, lo que permite reproducir y comparar experimentos de extracción de relaciones en el dominio político.
- Análisis de discurso parlamentario o declaraciones públicas: clasificación de relaciones entre sujetos mencionados en transcripciones y notas de prensa políticas.
- Componente de enriquecimiento en pipelines de búsqueda: anotación semántica de documentos de noticias para mejorar la recuperación basada en relaciones entre entidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las diez condiciones de evaluación se encuentran en el directorio `evaluation/` del repositorio, pero no se incluyen cifras numéricas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y memoria de contexto (estimación orientativa en torno a 8-10 GB para secuencias moderadas).
- VRAM estimada en cuantización de 8 bits: en torno a 3,5-4 GB; en 4 bits: en torno a 2-2,5 GB (no se documentan versiones cuantizadas en el repositorio).
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en producción; NVIDIA RTX 4090 o RTX 3090 para uso en un solo equipo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en FP16/BF16, y en tarjetas de 6 GB si se cuantiza a 4 u 8 bits (cuantización a generar por el usuario, no incluida en el repositorio).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF), Transformers con `AutoModelForCausalLM`/`AutoModelForSequenceClassification` según la cabeza de clasificación implementada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (NexaNLP / llama3.2-3b-crossre-news-politics) | 3,2 B | No disponible | Clasificación de relaciones (CrossRE) | No disponible (heredada del base) | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | No disponible en esta ficha (modelo base) | Generación de texto general e instrucciones | Licencia de Llama 3.2 | Hugging Face (ampliamente disponible) |
| Llama-3.2-1B-Instruct | ~1,2 B | No disponible en esta ficha | Generación de texto general e instrucciones | Licencia de Llama 3.2 | Hugging Face |

La comparativa se limita al modelo base y a su variante de 1B; no se dispone de información sobre otros ajustes finos equivalentes para la tarea CrossRE en el dominio de noticias y política.

## Limitaciones y advertencias

- Licencia no especificada en la model card: remite a la licencia aplicable del modelo base (`meta-llama/Llama-3.2-3B-Instruct`), por lo que el uso comercial está sujeto a los términos de dicha licencia de Llama 3.2 y a las políticas de uso aceptable de Meta.
- Sesgos conocidos: no documentados; al estar entrenado sobre un dataset de noticias políticas, puede reflejar los sesgos presentes en dicho corpus.
- Riesgo de alucinación: inherente al modelo base; el ajuste fino para clasificación no elimina la posibilidad de etiquetas incorrectas o inconsistentes.
- Limitaciones de contexto o idioma: no se declaran idiomas soportados ni longitud de contexto en la model card; debe verificarse antes de su uso en producción.
- El modelo está diseñado para una tarea muy específica (clasificación de relaciones sin instrucciones y sin prefijo `Sentence:`); fuera de ese formato de entrada, el rendimiento no está garantizado.
- Repositorio con 0 descargas y 0 likes: no hay evidencia pública de validación por parte de la comunidad.
- No se incluyen versiones cuantizadas en el repositorio, lo que obliga al usuario a generarlas si necesita despliegue en hardware limitado.
- Es un artefacto de investigación con semilla fijada (42); no se documenta validación cruzada ni estabilidad entre semillas.

## Enlaces

- Hugging Face: https://huggingface.co/NexaNLP/llama3.2-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed42
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
