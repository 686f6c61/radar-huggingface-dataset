# tadiecool29/Llama-3.2-1B-Amharic-Sentiment-STL-LoRA-FineT-UnNorm

## Resumen

El modelo `tadiecool29/Llama-3.2-1B-Amharic-Sentiment-STL-LoRA-FineT-UnNorm` es un adaptador LoRA de clasificación de sentimiento en amárico, desarrollado por el usuario tadiecool29 y publicado en Hugging Face. Se construye sobre el modelo base `rasyosef/Llama-3.2-1B-Amharic-Instruct`, una adaptación al amárico de la familia Llama 3.2 de Meta con 1.000 millones de parámetros. El objetivo concreto es resolver una tarea única (single-task) de análisis de sentimiento sobre texto en amárico, sin normalización lingüística previa del corpus.

La relevancia del modelo reside en su nicho: el procesamiento de lengua amárica sigue estando poco cubierto por los modelos generalistas, y este adaptador demuestra que un ajuste fino ligero (LoRA de rango 16) sobre un modelo base ya adaptado al idioma puede alcanzar un rendimiento razonable en una tarea concreta. Con un 74,5 % de accuracy y un 74,04 % de macro-F1 sobre el conjunto de evaluación, se sitúa como una referencia práctica para experimentos de análisis de opinión en redes sociales en amárico.

El adaptador tiene un tamaño de repositorio de 0,1 GB, lo que refleja su naturaleza ligera: únicamente contiene los pesos LoRA, no el modelo completo. La licencia es "other", lo que exige revisar los términos del modelo base Llama 3.2 antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA |
| Parametros totales | No disponible (adaptador LoRA de 0,1 GB; el modelo base tiene 1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso max sequence length de 256) |
| Tipos de cuantizacion | No disponible (el adaptador se entreno en bf16 sin QLoRA) |
| Idiomas soportados | Amharico (am) |
| Licencia | other (sujeta a los terminos del modelo base Llama 3.2) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de la familia Llama 3.2 con 1.000 millones de parámetros, previamente adaptado al amárico por rasyosef. La configuración LoRA emplea rango 16, alpha 32, dropout 0,05 y módulos objetivo que cubren las proyecciones de atención (q_proj, k_proj, v_proj, o_proj) y las de la MLP (gate_proj, up_proj, down_proj). No se utilizó cuantización de 4 bits (QLoRA = False) y el entrenamiento se realizó en precisión bf16.

El ajuste fino se llevó a cabo sobre el dataset `tadiecool29/AmPolSS_Unnormalized`, una variante sin normalización lingüística del corpus AmPolSS de análisis político y de sentimiento. Se configuraron 5 épocas máximas con parada temprana (paciencia de 1 época) sobre la métrica de validación sentiment_f1, completándose 4 épocas. El mejor checkpoint fue el 754, con un F1 de validación de 0,7512. Los hiperparámetros incluyen batch efectivo de 16 (batch 4 × acumulación 4), learning rate 2e-4, longitud máxima de secuencia de 256 y semilla 42. Las versiones de framework fueron transformers 5.24.0, peft 0.22.0 y torch 2.14.1+cu130.

## Capacidades

- Clasificación de sentimiento en texto en amárico (tarea única, single-task).
- Análisis de opinión sobre texto de redes sociales y corpus políticos no normalizados.
- Procesamiento de texto en amárico sin normalización previa (variante UnNorm del dataset).
- Inferencia ligera gracias a la naturaleza de adaptador LoRA sobre un modelo de 1B.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio en la información proporcionada.
- No se documenta soporte multilingüe más allá del amárico.

## Casos de uso

- Análisis de opinión en redes sociales amáricas: el adaptador clasifica sentimiento en publicaciones sin normalización lingüística, lo que lo hace adecuado para texto real de plataformas donde la ortografía y los registros varían.
- Monitorización de sentimiento político: entrenado sobre el corpus AmPolSS, puede emplearse para medir la polaridad de discursos y comentarios políticos en amárico.
- Investigación en PLN de bajos recursos: sirve como punto de partida reproducible para experimentos de clasificación en amárico con recursos limitados, dado su bajo coste de entrenamiento (LoRA, 4 épocas).
- Filtrado y priorización de reseñas: en plataformas de contenido amárico, puede etiquetar automáticamente comentarios positivos y negativos para moderación o análisis agregado.
- Enriquecimiento de datasets: puede usarse para preetiquetar grandes volúmenes de texto amárico antes de una revisión humana, acelerando la anotación.
- Prototipado rápido en producción: al ser un adaptador de 0,1 GB sobre un modelo de 1B, se puede desplegar en infraestructura modesta para validar pipelines de análisis de sentimiento antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de evaluación del dataset AmPolSS_Unnormalized (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Sentiment Accuracy | 0,7450 |
| Sentiment Macro-F1 | 0,7404 |
| Loss (evaluacion) | 0,1279 |
| Mejor F1 de validacion | 0,7512 (checkpoint 754) |

Evolución por época según la model card:

| Epoca | Training Loss | Validation Loss | Accuracy | F1 |
|---:|---:|---:|---:|---:|
| 1 | 0,1472 | 0,1233 | 0,7494 | 0,7452 |
| 2 | 0,0794 | 0,1279 | 0,7531 | 0,7512 |
| 3 | 0,0131 | 0,1830 | 0,7269 | 0,7226 |
| 4 | 0,0024 | 0,2590 | 0,7369 | 0,7360 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo base de 1B, la huella es reducida (el adaptador ocupa 0,1 GB y el modelo base 1B en bf16 ronda los 2 GB).
- GPU recomendadas: no especificadas por el autor; por el tamaño del modelo base, cabría en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM para el modelo base en bf16/fp16.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base), transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos de análisis de sentimiento en amárico en la información proporcionada. Como referencia estructural, el modelo se apoya en `rasyosef/Llama-3.2-1B-Amharic-Instruct` (modelo base, 1B parámetros, licencia Llama 3.2) y en la familia Llama 3.2 de Meta, pero no se han publicado comparaciones directas de rendimiento en esta ficha.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador | 1B (base) + LoRA | No disponible | Sentimiento en amárico | other | Hugging Face |
| rasyosef/Llama-3.2-1B-Amharic-Instruct | 1B | No disponible | Instrucciones en amárico | Llama 3.2 | Hugging Face |
| Alternativas de sentimiento en amárico | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El autor indica que el modelo no ha sido evaluado para robustez fuera del dominio de redes sociales: no se garantiza su comportamiento en texto no social, otros dialectos o registros del amárico, ni ante entradas adversariales.
- Riesgo de sobreajuste: la training loss cae a 0,0024 en la época 4 mientras la validation loss sube a 0,2590, lo que sugiere que el checkpoint final no es el óptimo y que el modelo puede generalizar peor de lo que indica el mejor checkpoint.
- El rendimiento reportado (74,5 % accuracy) no es verificado de forma independiente; procede únicamente de la model card del autor.
- Licencia "other": es imprescindible revisar los términos de la licencia Llama 3.2 del modelo base antes de cualquier uso comercial.
- El modelo está limitado al amárico y a una tarea única de clasificación de sentimiento; no debe esperarse generación de texto ni razonamiento general.
- La longitud máxima de secuencia usada en entrenamiento fue de 256 tokens, lo que puede limitar el rendimiento en textos más largos.
- No se documentan sesgos específicos, pero al entrenarse sobre un corpus político (AmPolSS) puede heredar sesgos del dominio y del proceso de anotación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tadiecool29/Llama-3.2-1B-Amharic-Sentiment-STL-LoRA-FineT-UnNorm
- Modelo base: https://huggingface.co/rasyosef/Llama-3.2-1B-Amharic-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/tadiecool29/AmPolSS_Unnormalized
