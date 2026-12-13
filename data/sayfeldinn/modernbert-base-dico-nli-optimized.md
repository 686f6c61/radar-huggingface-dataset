# sayfeldinn/modernbert-base-dico-nli-optimized

## Resumen

`sayfeldinn/modernbert-base-dico-nli-optimized` es un ajuste fino de `answerdotai/ModernBERT-base` para la tarea SemEval-2027 Task 2 (DiCo-NLI, Track 1), consistente en clasificar pares de frases en ingles en cuatro categorias que capturan la relacion direccional de entailment entre ambas. El modelo resuelve un problema de clasificacion de cuatro clases (equivalencia, entailment directo, entailment inverso y negativo) sobre entradas linealizadas como `[CLS] text1 [SEP] text2 [SEP]`.

El checkpoint es el resultado de una busqueda equilibrada de 12 configuraciones sobre learning rate, batch efectivo, epocas, weight decay y dropout del clasificador, seleccionada sobre una particion interna disjunta por pares del 15% del conjunto de entrenamiento de 3.042 instancias. Con 149.607.940 parametros y un repositorio de 0,6 GB, se posiciona como un modelo compacto de clasificacion, no generativo, orientado a NLI direccional en ingles.

Su relevancia radica en que supera el baseline del starter kit de la competicion en todas las metricas publicadas (Weighted F1 0.7868 frente a 0.7036, HardCons 0.7581 frente a 0.7040), manteniendo un coste de inferencia bajo gracias a la arquitectura ModernBERT y a una longitud maxima de 32 tokens. Es un modelo especializado: no es un chat ni un generador, sino un clasificador de secuencias para una tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, base) |
| Parametros totales | 149.607.940 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32 tokens (longitud maxima usada en entrenamiento; el modelo base soporta contextos mucho mayores, pero este checkpoint se entreno con max_length 32 sin truncamiento en estos datos) |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos safetensors en bfloat16) |
| Idiomas soportados | ingles (Track 1 del dataset es en ingles; no se documentan otros idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer con atencion de tipo full y soporte nativo de longitudes de contexto amplias (aunque este checkpoint opera con secuencias de 32 tokens). Sobre esa base se anade una cabeza de clasificacion de secuencias con cuatro etiquetas (`EQUIVALENCE`, `FORWARD_ENTAILMENT`, `BACKWARD_ENTAILMENT`, `NEGATIVE_OTHER`) y se ajusta con `AutoModelForSequenceClassification`. La entrada es linealizada como `[CLS] text1 [SEP] text2 [SEP]`, sin token-type ids, y el intercambio de `text1` y `text2` intercambia las etiquetas de entailment directo e inverso.

El entrenamiento se realizo sobre el conjunto de entrenamiento de 3.042 instancias del dataset `semeval-2027-task2-dico-nli-track1`, con una particion interna disjunta por pares del 15% para seleccion de hiperparametros. La configuracion final usa learning rate `1e-4`, batch efectivo 16 sin acumulacion, 3 epocas, weight decay `1e-2`, dropout del clasificador 0, warmup lineal del 10% de los pasos, precision bfloat16 y semilla 42. El autor documenta que la configuracion es sensible a la optimizacion: con el warmup por defecto del 1% dos de cuatro semillas divergieron, por lo que se fijo un warmup del 10% manteniendo el resto de hiperparametros. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al tratarse de un clasificador y no de un modelo generativo.

## Capacidades

- Clasificacion de pares de frases en cuatro clases direccionales de NLI: equivalencia, entailment directo, entailment inverso y negativo.
- Consistencia direccional: el modelo esta optimizado para que el intercambio de `text1` y `text2` produzca la etiqueta simetrica correcta (medido con SoftCons y HardCons).
- Procesamiento de entradas linealizadas con separador `[SEP]` y sin token-type ids.
- Inferencia por lotes mediante `transformers` y compatibilidad declarada con `text-embeddings-inference` y endpoints.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo de clasificacion de secuencias.
- Capacidad multilingue: no documentada; el entrenamiento y evaluacion son en ingles.

## Casos de uso

- Deteccion de contradicciones en pares de frases: el modelo clasifica si dos afirmaciones se implican en una direccion, en ambas o en ninguna, lo que permite filtrar pares inconsistentes en pipelines de datos.
- Verificacion de parafrasis direccional: dado un par de frases, distingue equivalencia de entailment unidireccional, util para normalizar relaciones en bases de conocimiento.
- Aumento y limpieza de datasets de NLI: clasificar pares generados sinteticamente y descartar los `NEGATIVE_OTHER` mal etiquetados antes de incluirlos en entrenamiento.
- Evaluacion de consistencia en sistemas de recuperacion: comprobar si una frase recuperada implica o es implicada por la consulta, con la garantia de que el modelo respeta la direccion.
- Moderacion de contenido basada en relaciones: detectar si una respuesta implica una afirmacion prohibida o viceversa, aprovechando la distincion forward/backward.
- Investigacion en SemEval-2027 Task 2: punto de partida reproducible para comparar con el baseline del starter kit y con otros ajustes sobre ModernBERT.
- Clasificacion de bajo coste en produccion: con 149,6 M de parametros y secuencias de 32 tokens, cabe en CPU y en GPUs de gama baja para tareas de filtrado a gran escala.

## Benchmarks y rendimiento

Evaluacion con el scorer oficial sobre el conjunto de desarrollo de 660 instancias:

| Metrica | Este checkpoint | Baseline del starter kit |
|---|---|---|
| Weighted F1 | 0.7868 | 0.7036 |
| SoftCons | 0.8123 | 0.7942 |
| HardCons | 0.7581 | 0.7040 |
| Macro F1 | 0.7638 | no disponible |
| Accuracy | 0.7818 | no disponible |

SoftCons mide la autoconsistencia direccional sobre los 277 pares reversibles del conjunto de desarrollo; HardCons exige que ambas direcciones de un par sean correctas. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible, y no proceden para un clasificador de esta naturaleza.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en bfloat16 (149,6 M de parametros) mas el overhead de activaciones, muy por debajo de 1 GB para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 y H100 sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para lotes moderados.
- Opciones de despliegue: `transformers` (uso documentado), `text-embeddings-inference` (tag declarado), y en general servidores de inferencia compatibles con modelos de clasificacion de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada; con secuencias de 32 tokens y 149,6 M de parametros se espera un throughput alto, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sayfeldinn/modernbert-base-dico-nli-optimized` | 149,6 M | 32 tokens (entrenamiento) | Clasificacion NLI direccional 4 clases (ingles) | no disponible | Hugging Face |
| `sayfeldinn/modernbert-base-dico-nli-baseline` | no disponible | no disponible | Misma tarea (checkpoint baseline) | no disponible | Hugging Face |
| `answerdotai/ModernBERT-base` | ~149 M (base) | contexto largo (segun model card del base) | Encoder generico, sin cabeza de clasificacion NLI | no disponible en esta ficha | Hugging Face |

El baseline del starter kit obtiene Weighted F1 0.7036, SoftCons 0.7942 y HardCons 0.7040, frente a 0.7868, 0.8123 y 0.7581 del checkpoint optimizado. No se dispone de datos de otros modelos comparables de NLI direccional en la informacion proporcionada.

## Limitaciones y advertencias

- La clase negativa es heterogenea: los principales errores restantes se concentran en la frontera entre `NEGATIVE_OTHER` y las clases reversibles, no en inversiones de direccion.
- La configuracion de entrenamiento es sensible a la optimizacion; el autor documenta divergencias con warmup del 1% en dos de cuatro semillas, lo que sugiere reproducibilidad limitada fuera de la configuracion exacta.
- Entrenado y evaluado solo en ingles; no hay evidencia de rendimiento en otros idiomas.
- Longitud maxima de 32 tokens en entrenamiento: entradas mas largas no estan cubiertas por el ajuste y requeririan validacion.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en pares ambiguos o fuera de la distribucion del dataset.
- Conjunto de desarrollo de solo 660 instancias: las metricas publicadas tienen un margen de error apreciable.
- No es un modelo generativo: no debe usarse para chat, resumen, codigo ni tareas de tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sayfeldinn/modernbert-base-dico-nli-optimized
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Checkpoint baseline: https://huggingface.co/sayfeldinn/modernbert-base-dico-nli-baseline
- Repositorio con write-up, notebook, curvas y analisis de errores: https://github.com/sayfeldinn/semeval-2027-dico-nli
- Dataset: `semeval-2027-task2-dico-nli-track1` (referenciado en la model card; no se proporciona URL directa)
