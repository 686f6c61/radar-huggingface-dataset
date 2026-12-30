# susurofu/literary-ordinal-bert-sentiment-en-small

## Resumen

Literary ordinal BERT-small es un modelo BERT-small (28,8 millones de parametros) con una cabeza de regresion ordinal acumulativa, desarrollado por el usuario susurofu y entrenado para estimar el sentimiento en frases literarias en ingles sobre una escala de 1 a 10 (1-3 negativo, 4-6 casi neutro, 7-10 positivo). Deriva del checkpoint `google/bert_uncased_L-4_H-512_A-8` y se ha afinado con anotaciones de sentimiento generadas por LLM sobre un corpus literario ampliado.

El modelo resuelve un problema concreto: la clasificacion de sentimiento tradicional (positivo/negativo/neutro) pierde granularidad en texto literario, donde la intensidad emocional importa. Aqui se modela como regresion ordinal con nueve logits acumulativos en lugar de una softmax de clases independientes, lo que permite estimar la puntuacion esperada en la escala 1-10.

Es relevante porque forma parte de una familia de seis tamanos (tiny a large) publicada junto a un modelo profesor (Gemma 4 31B) y una comparativa con RoBERTa; el checkpoint incluido en esta ficha no esta en la model card publicada (el autor remite a la version previa como referencia) y se ha seleccionado por un compromiso de peso igual entre MAE y Kendall tau sobre 96 ejecuciones elegibles. La licencia no esta declarada, lo que limita su uso en produccion sin aclaracion previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) con cabeza de regresion ordinal acumulativa de 9 logits |
| Parametros totales | 28.764.169 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (arquitectura BERT-small de 4 capas; el checkpoint base suele usar 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo parte del backbone `google/bert_uncased_L-4_H-512_A-8` (4 capas, 512 dimensiones de oculto, 8 cabezas de atencion), un transformer encoder preentrenado enmascarado sin distincion de mayusculas. Sobre el se anade una cabeza de regresion ordinal acumulativa entrenada de forma supervisada: la salida son nueve logits acumulativos, y las probabilidades de pertenencia a cada nivel de la escala se obtienen aplicando la funcion sigmoide a las diferencias de umbrales (no es un softmax/argmax de clases). La decodificacion correcta pasa por calcular la distribucion cumulativa con `expit` y derivar la puntuacion esperada o la mediana.

El entrenamiento utiliza anotaciones de sentimiento generadas por un LLM sobre un corpus literario en ingles (1-10). La model card indica que existe un dataset ampliado (`susurofu/synthetic-sentiment-dataset-pg-gemma4-v2`) y que el modelo profesor es Gemma 4 31B. Este checkpoint corresponde a la etiqueta de tamano de entrenamiento 15.000 y a la semilla 296773, seleccionado entre 96 ejecuciones elegibles por minimizar la distancia normalizada entre el coste de MAE y el coste de Kendall tau (coste MAE normalizado 0,009653; coste Kendall normalizado 0,025156; distancia al ideal 0,019053). Se excluyeron las ejecuciones cuyas predicciones redondeadas quedaban restringidas a las clases 4, 5 y 6. El conjunto de evaluacion es *The Old Man and the Sea* de Hemingway con anotaciones humanas promediadas (1.923 frases; 305 no neutras), que ademas se uso para seleccionar esta candidata a release, por lo que las cifras son de conjunto de seleccion y no de un conjunto retenido limpio.

## Capacidades

- Extraccion de caracteristicas y representaciones de frases en ingles (`feature-extraction`).
- Regresion ordinal de sentimiento en escala 1-10 continua, con nueve logits acumulativos (negativo 1-3, casi neutro 4-6, positivo 7-10).
- Scoring de sentimiento a nivel de frase para texto literario en ingles.
- Salida calibrada como distribucion cumulativa, util para medir incertidumbre y ordenar frases por polaridad.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- No es multilingue: solo ingles.
- Requiere `trust_remote_code` para cargar el codigo personalizado de la cabeza ordinal.

## Casos de uso

- Analisis de arcos emocionales en narrativa: aplicar el modelo frase a frase sobre una novela completa y reconstruir la curva de sentimiento a lo largo del capitulo o de la obra, aprovechando la escala ordinal para variaciones graduales.
- Investigacion en analisis literario y humanidades digitales: puntuar corpus de ficcion y comparar intensidad emocional entre autores, generos o epocas con una metrica continua comparable entre frases.
- Filtrado previo en dataset de entrenamiento de LLM: clasificar frases de un corpus y separar las claramente negativas o positivas de las casi neutras antes de anotaciones manuales costosas.
- Sistemas de recomendacion editorial: ordenar pasajes o resenas literarias por polaridad esperada para construir indices de tono o de intensidad.
- Monitorizacion de contenido en plataformas de escritura creativa: detectar pasajes con polaridad extrema (>7 o <3) en envios de autores para revisar o priorizar moderacion.
- Benchmark de referencia interno: servir como baseline ligero y rapido (28,8M parametros) para comparar anotadores LLM en escala ordinal antes de desplegar modelos mas grandes como el teacher Gemma 4 31B.
- Clasificacion de fragmentos cortos en pipelines de NLP: al caber en CPU, permite procesar grandes volumenes de frases en entornos sin GPU, siempre que se implemente correctamente la decodificacion ordinal.

## Benchmarks y rendimiento

Resultados del checkpoint en *The Old Man and the Sea* (1.923 frases totales, 305 no neutras). Tolerancia ±1 calculada con redondeo ties-to-even y recorte a [1,10].

**Todas las frases:**

| Modelo | MAE ↓ | Pearson r ↑ | Spearman ρ ↑ | Kendall τ ↑ | Precision (±1) ↑ | Accuracy (±1) ↑ |
|---|---:|---:|---:|---:|---:|---:|
| Ordinal BERT-large | 0.719709 | 0.702061 | 0.664951 | 0.578731 | 0.586142 | 0.858034 |
| Ordinal BERT-base | 0.769631 | 0.703641 | 0.655294 | 0.568735 | 0.572272 | 0.833073 |
| Ordinal BERT-medium | 0.709828 | 0.648364 | 0.596422 | 0.516066 | 0.587836 | 0.852314 |
| **Ordinal BERT-small (este)** | **0.728029** | **0.620244** | **0.561048** | **0.484577** | **0.666476** | **0.857514** |
| Ordinal BERT-mini | 0.707748 | 0.606999 | 0.529103 | 0.456335 | 0.714002 | 0.854394 |
| Ordinal BERT-tiny | 0.671867 | 0.551641 | 0.485790 | 0.419993 | 0.733390 | 0.879355 |
| Gemma 4 31B (teacher) | 0.821633 | 0.711352 | 0.690025 | 0.603957 | 0.525082 | 0.791992 |
| twt_roberta | 0.972425 | 0.629784 | 0.567890 | 0.497359 | 0.443023 | 0.814353 |
| twt_roberta_xlm | 1.261149 | 0.625922 | 0.592516 | 0.504668 | 0.349319 | 0.598024 |
| Baseline neutro (siempre 5) | 0.596984 | — | — | — | 0.916797 | 0.916797 |

**Frases no neutras:**

| Modelo | MAE ↓ | Pearson r ↑ | Spearman ρ ↑ | Kendall τ ↑ | Precision (±1) ↑ | Accuracy (±1) ↑ |
|---|---:|---:|---:|---:|---:|---:|
| Ordinal BERT-large | 0.975410 | 0.868402 | 0.811765 | 0.664850 | 0.660282 | 0.757377 |
| Ordinal BERT-base | 1.004918 | 0.879328 | 0.816964 | 0.675327 | 0.646313 | 0.724590 |
| Ordinal BERT-medium | 0.945902 | 0.836254 | 0.798445 | 0.662934 | 0.763214 | 0.786885 |
| **Ordinal BERT-small (este)** | **1.047541** | **0.809098** | **0.783895** | **0.644670** | **0.735343** | **0.754098** |
| Ordinal BERT-mini | 0.988525 | 0.808390 | 0.782189 | 0.645782 | 0.772834 | 0.767213 |
| Ordinal BERT-tiny | 1.070492 | 0.752433 | 0.742896 | 0.606427 | 0.754970 | 0.754098 |
| Gemma 4 31B (teacher) | 1.116393 | 0.884827 | 0.790749 | 0.645630 | 0.599044 | 0.642623 |
| twt_roberta | 1.655724 | 0.796565 | 0.744653 | 0.573118 | 0.538589 | 0.491803 |
| twt_roberta_xlm | 1.612652 | 0.837916 | 0.774664 | 0.593808 | 0.458802 | 0.468852 |
| Baseline neutro (siempre 5) | 1.962295 | — | — | — | 0.475410 | 0.475410 |

## Requisitos de hardware

- Peso del repo: 0,1 GB. Con 28,8 millones de parametros, la inferencia en fp32 ocupa aproximadamente 115 MB de pesos, y alrededor de 1 GB de VRAM con overhead de CUDA y batch pequeno; en CPU es perfectamente viable.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM. Corre sin problemas en RTX 3060, RTX 4060, RTX 4090, A100, H100, T4 o incluso GPUs integradas modestas.
- Cabe en GPU consumer practicamente en cualquier tarjeta de los ultimos diez anos; tambien en Raspberry Pi en modo CPU si el throughput no es critico.
- Opciones de despliegue: `text-embeddings-inference` (el repo tiene tag `endpoints_compatible`), transformers con `trust_remote_code=True`, y ONNX si se exporta; el codigo personalizado de la cabeza ordinal obliga a revisarlo antes de desplegar en produccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Para un modelo de este tamano, el cuello de botella tipico sera el preprocesamiento y el batch, no la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MAE total | Kendall total | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Ordinal BERT-small (este) | 28,8 M | no disponible | 0,728029 | 0,484577 | no disponible | Hugging Face |
| Ordinal BERT-mini | menor que small | no disponible | 0,707748 | 0,456335 | no disponible | Hugging Face |
| Ordinal BERT-medium | mayor que small | no disponible | 0,709828 | 0,516066 | no disponible | Hugging Face |
| Ordinal BERT-base | mayor que medium | no disponible | 0,769631 | 0,568735 | no disponible | Hugging Face |
| Gemma 4 31B (teacher) | 31B | no disponible | 0,821633 | 0,603957 | no disponible | uso como profesor, no como modelo ligero |
| twt_roberta | no disponible | no disponible | 0,972425 | 0,497359 | no disponible | no disponible |
| twt_roberta_xlm | no disponible | no disponible | 1,261149 | 0,504668 | no disponible | no disponible |

La familia Ordinal BERT escala de forma razonable en correlacion pero el baseline neutro (predecir siempre 5) obtiene MEJOR MAE en todas las frases (0,596984 frente a 0,728029) y mejor precision/accuracy ±1. En frases no neutras el baseline se hunde (MAE 1,962295) y el modelo lo supera ampliamente (1,047541). Esto sugiere que el modelo aporta valor sobre todo en sentimiento con polaridad clara.

## Limitaciones y advertencias

- **Seleccion sobre el conjunto de evaluacion:** las metricas publicadas son de conjunto de seleccion (*The Old Man and the Sea*), no de un conjunto retenido limpio. La generalizacion a otras obras literarias no esta verificada.
- **Baseline neutro competitivo:** en todas las frases, predecir siempre 5 logra meno MAE (0,596984) y mejor precision/accuracy ±1 (0,916797) que el modelo. Si el caso de uso es predominantemente frases neutras, el modelo no aporta sobre un baseline trivial.
- **Decodificacion obligatoria:** la salida son nueve logits acumulativos; usar softmax/argmax esta mal y produce resultados invalidos. Hay que aplicar `expit` sobre los umbrales y derivar la puntuacion esperada o la mediana.
- **Riesgo de alucinacion sesgada por anotador:** las etiquetas provienen de anotaciones generadas por LLM, no humanas; el modelo hereda los sesgos del anotador y del modelo profesor.
- **Idioma:** solo ingles; no se ha entrenado ni evaluado en otros idiomas.
- **Contexto:** no disponible; hereda el limite del BERT-small subyacente (tipicamente 512 tokens), lo que limita el analisis a nivel de frase o parrafo corto.
- **Licencia sin declarar:** no se puede asumir uso comercial libre; el autor no ha publicado terminos y el modelo no tiene likes ni descargas al momento de la ficha.
- **`trust_remote_code` requerido:** debe revisarse el codigo personalizado de la cabeza ordinal antes de habilitarlo.
- **Version no publicada como model card:** el autor indica que este checkpoint concreto no cuenta con model card propia y remite a la version previa; conviene verificar los pesos antes de usar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-small
- Version previa referenciada: https://huggingface.co/susurofu/literary-bert-en-small
- Dataset de anotaciones sinteticas: https://huggingface.co/datasets/susurofu/synthetic-sentiment-dataset-pg-gemma4-v2
- Modelo base: https://huggingface.co/google/bert_uncased_L-4_H-512_A-8
- Variantes de la familia: https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-tiny, https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-mini, https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-medium, https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-base, https://huggingface.co/susurofu/literary-ordinal-bert-sentiment-en-large
- Paper asociado (segun tag): https://arxiv.org/abs/2611.02985
