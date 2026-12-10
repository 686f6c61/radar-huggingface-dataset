# sayfeldinn/modernbert-base-dico-nli-baseline

## Resumen

ModernBERT-base para DiCo-NLI Track 1 es un checkpoint de clasificación de texto obtenido por ajuste fino supervisado de `answerdotai/ModernBERT-base` sobre la tarea SemEval-2027 Task 2 (DiCo-NLI, Track 1). El autor es el usuario de Hugging Face `sayfeldinn`. El modelo resuelve un problema de inferencia de lenguaje natural direccional: dado un par ordenado de frases en inglés, decide entre cuatro etiquetas (`EQUIVALENCE`, `FORWARD_ENTAILMENT`, `BACKWARD_ENTAILMENT`, `NEGATIVE_OTHER`), lo que permite capturar la asimetría entre "A implica B" y "B implica A".

Se trata de la variante baseline del autor, pensada como referencia reproducible del recetario del starter kit de los organizadores; el mismo autor publica un checkpoint optimizado (`sayfeldinn/modernbert-base-dico-nli-optimized`) que mejora sus métricas en el mismo conjunto de desarrollo. El modelo tiene 149.607.940 parámetros y un tamaño de repositorio de 0,6 GB en formato safetensors, lo que lo hace ligero y desplegable en hardware modesto.

Su relevancia es acotada pero clara: sirve como línea base verificable para quien participe en la pista DiCo-NLI, como ejemplo de ajuste fino de ModernBERT para clasificación de pares de frases y como componente de evaluación de consistencia direccional en sistemas de extracción de relaciones o verificación de hechos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, base) |
| Parametros totales | 149.607.940 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con max length 32) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenamiento y evaluacion en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea (pipeline) | text-classification |
| Etiquetas | EQUIVALENCE, FORWARD_ENTAILMENT, BACKWARD_ENTAILMENT, NEGATIVE_OTHER |
| Modelo base | answerdotai/ModernBERT-base |
| Dataset | semeval-2027-task2-dico-nli-track1 |
| Libreria | transformers |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer de la familia ModernBERT, y se ajusta como cabeza de clasificación de secuencias (`AutoModelForSequenceClassification`) con cuatro clases de salida. La entrada sigue el formato `[CLS] text1 [SEP] text2 [SEP]`, es decir, un par de frases ordenado que el modelo procesa conjuntamente para predecir la relación direccional entre ambas.

El entrenamiento sigue el recetario del starter kit de los organizadores: tasa de aprendizaje 5e-5, batch efectivo de 64 (16 × 4 de acumulación de gradientes), 3 épocas, weight decay 1e-5, dropout del clasificador 0,1, warmup lineal del 1 %, longitud máxima 32 tokens, precisión bfloat16 y semilla 42, sobre las 3.042 instancias de entrenamiento. No se documentan en la información disponible fases de RLHF, DPO ni innovaciones técnicas adicionales más allá del ajuste fino supervisado.

## Capacidades

- Clasificación de pares de frases en inglés en cuatro categorías direccionales: equivalencia, implicación hacia delante, implicación hacia atrás y otra relación negativa.
- Captura de consistencia direccional: distingue si la relación de implicación va de la primera a la segunda frase o al contrario.
- Inferencia de lenguaje natural (NLI) sobre pares cortos de frases, con longitud máxima de entrada de 32 tokens en entrenamiento.
- Uso como extractor de logits y probabilidades por clase para análisis de errores y calibración.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso; es un modelo exclusivamente discriminativo.
- Capacidades multilingües: no disponibles; el ajuste y la evaluación se realizan en inglés.

## Casos de uso

- Línea base reproducible en SemEval-2027 Task 2 (DiCo-NLI, Track 1): permite a los participantes comparar sus propios sistemas contra un punto de referencia con métricas oficiales publicadas sobre el conjunto de desarrollo de 660 instancias.
- Verificación de hechos direccional: dado un par "afirmación de origen" y "afirmación candidata", el modelo indica si la segunda se sigue de la primera, si ocurre lo contrario o si son equivalentes, lo que ayuda a detectar inversiones de relación en pipelines de fact-checking.
- Extracción de relaciones con orientación: en la construcción de grafos de conocimiento, clasificar pares de entidades o frases para decidir la dirección de la arista antes de insertarla.
- Filtrado de pares en aumento de datos: descartar pares de frases que no mantienen una relación de implicación válida en la dirección esperada, mejorando la calidad de conjuntos sintéticos.
- Evaluación de consistencia en resúmenes y paráfrasis: comprobar si una paráfrasis implica el original y viceversa, detectando pérdidas o añadidos de información.
- Componente de ranking en recuperación semántica: usar las probabilidades de `EQUIVALENCE` y de implicación como señal de reordenación de candidatos recuperados por un buscador vectorial.
- Docencia y experimentación con ModernBERT: ejemplo completo y ligero (0,6 GB) de ajuste fino para clasificación de pares, útil en entornos con GPU de gama media.

## Benchmarks y rendimiento

Resultados publicados por el autor con el scorer oficial sobre el conjunto de desarrollo de 660 instancias:

| Metrica | Baseline | Optimized |
|---|---|---|
| Weighted F1 | 0,7036 | 0,7868 |
| SoftCons | 0,7942 | 0,8123 |
| HardCons | 0,7040 | 0,7581 |
| Macro F1 | 0,6784 | no disponible |
| Accuracy | 0,7076 | no disponible |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones con otros sistemas en el conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 0,3 GB de pesos más activaciones; con overhead de runtime, menos de 1 GB en la mayoría de configuraciones.
- VRAM estimada en fp32: aproximadamente 0,6 GB de pesos.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en CPU para lotes pequeños.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes; el modelo es lo bastante pequeño como para que la CPU sea viable en cargas bajas.
- Opciones de despliegue: transformers (uso documentado en la model card), Text Embeddings Inference (el repo incluye la etiqueta `text-embeddings-inference`), y endpoints compatibles; no se documentan instrucciones específicas para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sayfeldinn/modernbert-base-dico-nli-baseline | 149,6 M | max length 32 en entrenamiento | Weighted F1 0,7036; Accuracy 0,7076 (dev, 660) | no disponible | Hugging Face |
| sayfeldinn/modernbert-base-dico-nli-optimized | no disponible (mismo base) | no disponible | Weighted F1 0,7868; SoftCons 0,8123; HardCons 0,7581 (mismo dev) | no disponible | Hugging Face |
| answerdotai/ModernBERT-base | no disponible en la informacion | no disponible en la informacion | no ajustado a esta tarea | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros sistemas participantes en la pista ni de comparaciones con encoders alternativos (RoBERTa, DeBERTa) en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente discriminativo: no genera texto ni admite instrucciones; su salida es una de cuatro etiquetas.
- Entrenado con longitud máxima de 32 tokens, por lo que pares de frases largas pueden truncarse y degradar la predicción.
- Entrenado y evaluado únicamente en inglés; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Entrenado sobre 3.042 instancias: riesgo de sobreajuste y de baja generalización fuera de la distribución de SemEval-2027 Task 2.
- Licencia no disponible: no puede asumirse uso comercial sin verificar los términos del modelo base y del autor.
- Riesgo de sesgos heredados de `answerdotai/ModernBERT-base` y de los datos de entrenamiento; no se documenta ninguna mitigación.
- Métricas reportadas solo sobre el conjunto de desarrollo de 660 instancias; no hay resultados de test que confirmen el rendimiento en producción.
- El checkpoint baseline queda superado por la variante optimizada del mismo autor en todas las métricas publicadas; para uso práctico conviene evaluar esa variante.
- No se documentan calibración de probabilidades ni umbrales recomendados para decisiones de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sayfeldinn/modernbert-base-dico-nli-baseline
- Checkpoint optimizado: https://huggingface.co/sayfeldinn/modernbert-base-dico-nli-optimized
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Repositorio con write-up, notebook, curvas, análisis de errores y comandos de reproducción: https://github.com/moatasemmohamed656/kbai-agentic-rag (carpeta `semeval-2027-dico-nli/`)
- Dataset: https://huggingface.co/datasets/semeval-2027-task2-dico-nli-track1
