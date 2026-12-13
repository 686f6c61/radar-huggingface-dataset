# sayfeldinn/modernbert-base-dico-nli-baseline

## Resumen

El modelo `sayfeldinn/modernbert-base-dico-nli-baseline` es un ajuste fino de `answerdotai/ModernBERT-base` para una tarea de clasificación de cuatro clases sobre pares de frases ordenados en inglés, en el marco de SemEval-2027 Task 2 (DiCo-NLI, pista 1). Lo desarrolla el usuario de Hugging Face `sayfeldinn` como checkpoint de referencia (baseline) del recetario del starter kit de los organizadores, y sirve de punto de partida frente al que se compara el checkpoint optimizado del mismo autor.

El problema que aborda es la inferencia de relación direccional entre dos frases: el modelo debe distinguir entre equivalencia, implicación en sentido directo, implicación en sentido inverso y una categoría negativa (sin relación). La entrada se compone como par `[CLS] text1 [SEP] text2 [SEP]` y la salida es una de las cuatro etiquetas `EQUIVALENCE`, `FORWARD_ENTAILMENT`, `BACKWARD_ENTAILMENT` o `NEGATIVE_OTHER`.

Se trata de un modelo pequeño (149.607.940 parámetros reales según safetensors, aproximadamente 0,6 GB de repositorio), con contexto de entrenamiento muy corto (longitud máxima 32 tokens) y licencia no especificada. Su relevancia es acotada: es un artefacto de competición y reproducibilidad, útil para quien quiera replicar el baseline de DiCo-NLI o partir de él, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) con cabeza de clasificación de secuencias |
| Parametros totales | 149.607.940 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32 tokens en entrenamiento (longitud máxima configurada); contexto nativo de ModernBERT no disponible en la información |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | inglés (conjunto de datos y tarea en inglés); lista oficial de idiomas no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | answerdotai/ModernBERT-base |
| Etiquetas de salida | EQUIVALENCE, FORWARD_ENTAILMENT, BACKWARD_ENTAILMENT, NEGATIVE_OTHER |
| Descargas / likes | 29 / 0 |
| Fecha de creación / actualización | 2026-12-10 / 2026-12-12 |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer de la familia ModernBERT, al que se le añade una cabeza de clasificación para cuatro clases. La innovación arquitectónica de ModernBERT (atención con rotação posicional, capas eficientes, etc.) proviene del modelo base; esta ficha no dispone de detalles adicionales sobre la configuración interna más allá de lo indicado por el autor.

El entrenamiento sigue el recetario del starter kit de los organizadores: tasa de aprendizaje `5e-5`, batch efectivo 64 (16 × 4 de acumulación de gradientes), 3 épocas, weight decay `1e-5`, dropout de clasificador `0.1`, warmup lineal del 1%, longitud máxima 32, precisión bfloat16 y semilla 42. Se entrenó sobre las 3.042 instancias de entrenamiento del conjunto `semeval-2027-task2-dico-nli-track1`. No se menciona uso de RLHF, DPO ni decodificación especulativa; es un ajuste supervisado estándar de clasificación.

## Capacidades

- Clasificación de pares de frases en inglés en cuatro categorías direccionales (equivalencia, implicación directa, implicación inversa, negativa).
- Detección de consistencia direccional entre frases, que es el núcleo de la tarea DiCo-NLI.
- Inferencia de lenguaje natural (NLI) restringida a pares cortos (hasta 32 tokens).
- Integración con `transformers` mediante `AutoModelForSequenceClassification` y `AutoTokenizer`.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe: no documentada; el entrenamiento y la evaluación son en inglés.

## Casos de uso

- Replicación de baselines en SemEval-2027 Task 2: sirve para verificar la receta del starter kit y comparar mejoras del checkpoint optimizado sobre el mismo conjunto de desarrollo.
- Investigación en NLI direccional: permite estudiar cómo un encoder pequeño modela la asimetría entre implicación directa e inversa en pares de frases cortas.
- Filtrado de pares en pipelines de datos: clasificar pares de frases cortas para descartar relaciones no informativas (`NEGATIVE_OTHER`) antes de un procesamiento posterior.
- Evaluación de consistencia en sistemas de paráfrasis: comprobar si dos formulaciones cortas son equivalentes o si una implica a la otra y en qué dirección.
- Docencia y experimentación: ejemplo reproducible de ajuste fino de ModernBERT con receta fija y métricas publicadas (F1 ponderado 0,7036 en dev).
- Punto de partida para ajustes propios: al ser un baseline con hiperparámetros documentados, es adecuado para partir de él y aplicar mejoras (más épocas, mayor longitud, datos adicionales) midiendo la ganancia frente a esta referencia.

## Benchmarks y rendimiento

Evaluación con el scorer oficial sobre el conjunto de desarrollo de 660 instancias:

| Métrica | Valor |
|---|---|
| Weighted F1 | 0,7036 |
| SoftCons | 0,7942 |
| HardCons | 0,7040 |
| Macro F1 | 0,6784 |
| Accuracy | 0,7076 |

El checkpoint optimizado del mismo autor alcanza, según la model card, Weighted F1 0,7868, SoftCons 0,8123 y HardCons 0,7581 en el mismo conjunto de desarrollo, seleccionado sin usar las etiquetas de dev. No se han publicado comparaciones con otros modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,6 GB en fp32 (149,6 M de parámetros) y aproximadamente 0,3 GB en bf16/fp16; el repositorio ocupa 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (PyTorch), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles de Hugging Face. No se documentan variantes GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño y la longitud máxima de 32 tokens se espera un coste bajo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-base-dico-nli-baseline (este) | 149,6 M | 32 tokens (entrenamiento) | Clasificación direccional 4 clases | no disponible | Hugging Face |
| modernbert-base-dico-nli-optimized | no disponible | no disponible | Clasificación direccional 4 clases | no disponible | Hugging Face |
| answerdotai/ModernBERT-base | no disponible en la información | no disponible en la información | Encoder base (clasificación, embeddings) | no disponible en la información | Hugging Face |

La comparación con alternativas de la misma categoría (otros modelos NLI ajustados) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Longitud máxima de 32 tokens: los pares de frases más largos se truncan, lo que puede degradar la clasificación.
- Entrenado sobre un único conjunto de 3.042 instancias; riesgo de sobreajuste al dominio y de generalización limitada fuera de SemEval-2027 Task 2.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de usarlo en producción.
- Idiomas: solo se documenta inglés; el comportamiento en otros idiomas no está evaluado.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí de clasificaciones erróneas en pares ambiguos o sin relación clara.
- Sesgos: no documentados por el autor; al derivar de ModernBERT-base, puede heredar sesgos del corpus de preentrenamiento del modelo base.
- Es un checkpoint de baseline de competición, no un modelo de producción; sus métricas (F1 ponderado 0,7036) son moderadas y el checkpoint optimizado del mismo autor lo supera.
- No soporta generación de texto, tool calling ni agentes; su uso está restringido a clasificación de pares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sayfeldinn/modernbert-base-dico-nli-baseline
- Checkpoint optimizado: https://huggingface.co/sayfeldinn/modernbert-base-dico-nli-optimized
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Repositorio con write-up, notebook, curvas y comandos de reproducción: https://github.com/sayfeldinn/semeval-2027-dico-nli
- Conjunto de datos: semeval-2027-task2-dico-nli-track1 (referenciado en la model card; no se proporciona URL directa)
