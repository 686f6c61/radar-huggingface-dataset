# tadiecool29/STL-Sentiment-FullFT-UnNorm-afriteva_v2_base

## Resumen

STL-Sentiment-FullFT-UnNorm-afriteva_v2_base es un ajuste fino completo (full fine-tuning) del modelo base castorini/afriteva_v2_base, un encoder-decoder de la familia T5 especializado en lenguas africanas. El modelo resultante se ha entrenado para una tarea concreta de análisis de sentimiento, presumiblemente en amhárico segun las etiquetas de la model card, aunque el autor no documenta el conjunto de datos de entrenamiento ni los idiomas exactos cubiertos.

El modelo cuenta con 428.850.432 parametros (aproximadamente 429 millones) y se distribuye en formato safetensors con un tamano de repositorio de 0,9 GB. La arquitectura subyacente es T5 (text-to-text), por lo que la tarea de clasificacion de sentimiento se aborda como generacion de texto: el modelo recibe una secuencia y produce una etiqueta como salida textual.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de investigacion publicado sin documentacion adicional, con metricas de evaluacion declaradas por el autor (accuracy de 0,7219 y Macro F1 de 0,7129) y sin resultados de benchmarks estandar. Es util como punto de partida para quien necesite un clasificador de sentimiento en amhárico y quiera evaluar el modelo base afriteva_v2, pero no debe considerarse un modelo listo para produccion sin una validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder transformer, text-to-text) |
| Parametros totales | 428.850.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | no disponible (etiqueta "amharic" en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de castorini/afriteva_v2_base, un T5 preentrenado sobre lenguas africanas (AfriTeVa). Sobre esa base se aplica un ajuste fino completo (no LoRA ni adaptadores) para la tarea de analisis de sentimiento. La arquitectura es un transformer encoder-decoder estandar de tipo T5, con 428,85 millones de parametros totales, lo que corresponde a la variante base de la familia.

Los hiperparametros documentados en la model card son: learning rate de 3e-4, batch de entrenamiento de 8 con acumulacion de gradientes de 4 pasos (batch efectivo de 32), optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, scheduler coseno con 300 pasos de warmup, 10 epocas, semilla 42 y label smoothing de 0,1. El entrenamiento se ejecuto con Transformers 5.26.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; el autor indica explicitamente "unknown dataset" y "more information needed" en varias secciones de la model card. La perdida de validacion final fue de 1,7510.

## Capacidades

- Clasificacion de sentimiento como tarea text-to-text: el modelo genera una etiqueta de sentimiento a partir de un texto de entrada.
- Generacion de texto condicionada por la tarea de ajuste fino (no se documenta uso generativo general).
- Capacidad multilingue heredada del modelo base afriteva_v2, orientada a lenguas africanas; el autor etiqueta el modelo como "amharic".
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan modos especiales como thinking mode, vision o audio.

## Casos de uso

- Analisis de sentimiento en amhárico para monitorizacion de redes sociales: el modelo puede clasificar publicaciones y comentarios en amhárico en categorias de sentimiento, aprovechando el preentrenamiento de afriteva_v2 en lenguas africanas.
- Moderacion de contenido en plataformas locales: clasificar comentarios de usuarios en amhárico para detectar tono negativo o conflictivo antes de la revision humana.
- Analisis de opiniones de clientes en mercados etiopes: procesar encuestas y resenas en amhárico para obtener agregados de sentimiento por producto o servicio.
- Investigacion en procesamiento de lenguas de bajos recursos: servir como baseline reproducible para experimentos de clasificacion de sentimiento en amhárico con arquitectura T5.
- Etiquetado asistido de corpus: preanotar grandes volumenes de texto en amhárico con sentimiento estimado para acelerar la creacion de datasets supervisados, con revision humana posterior.
- Prototipado rapido en entornos de investigacion: al ser un modelo de 429 millones de parametros con licencia apache-2.0, puede desplegarse en una sola GPU para pruebas de concepto sin coste de licencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluacion no especificado):

| Metrica | Valor |
|---|---|
| Loss (validacion) | 1,7510 |
| Sentiment-accuracy | 0,7219 |
| Macro F1 | 0,7129 |

Evolucion por epoca (seleccion):

| Epoca | Validation loss | Accuracy | Macro F1 |
|---|---|---|---|
| 1 | 2,5175 | 0,3342 | 0,2527 |
| 3 | 1,7577 | 0,7032 | 0,6913 |
| 5 | 1,7451 | 0,7257 | 0,7142 |
| 7 | 1,7480 | 0,7257 | 0,7179 |
| 10 | 1,7510 | 0,7219 | 0,7129 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El model-index del autor esta vacio.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,7 GB solo para pesos, mas overhead de activaciones y tokenizador; en la practica, entre 2 y 3 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,9 GB para pesos, con un total practico de 1,5 a 2 GB.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs de gama baja con 4 GB o mas.
- Despliegue compatible con transformers, text-generation-inference (segun etiquetas) y endpoints compatibles; no se han publicado pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles; al tratarse de un modelo encoder-decoder de 429 millones de parametros, se espera un throughput alto en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STL-Sentiment-FullFT-UnNorm-afriteva_v2_base | 428,85 M | no disponible | Sentimiento (amhárico) | apache-2.0 | Hugging Face |
| castorini/afriteva_v2_base | no disponible | no disponible | Modelo base multilingue (lenguas africanas) | no disponible | Hugging Face |
| Modelos de sentimiento multilingues tipo XLM-R fine-tuned | ~278 M (base) | 512 tokens | Sentimiento multilingue | variable | Hugging Face |

La comparacion con alternativas concretas no esta disponible en la informacion proporcionada; no se han publicado comparaciones directas con otros modelos de sentimiento en amhárico.

## Limitaciones y advertencias

- El autor no documenta el conjunto de datos de entrenamiento ni su composicion, lo que impide evaluar sesgos y cobertura.
- Las metricas declaradas (accuracy 0,7219, Macro F1 0,7129) corresponden a un conjunto de evaluacion no especificado; no son comparables con resultados de benchmarks publicos.
- Riesgo de alucinacion y de salidas fuera de las etiquetas esperadas, ya que la tarea se modela como generacion de texto y no como clasificacion con cabeza discriminativa.
- La longitud de contexto no esta documentada; debe verificarse contra la configuracion del modelo base antes de usarlo con textos largos.
- El soporte idiomatico real no esta verificado mas alla de la etiqueta "amharic"; el rendimiento en otras lenguas africanas es desconocido.
- Aunque la licencia es apache-2.0 y permite uso comercial, la falta de documentacion y de validacion independiente desaconseja su uso en produccion sin una evaluacion propia.
- El modelo se publico sin pipeline declarado en Hugging Face y con cero descargas, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tadiecool29/STL-Sentiment-FullFT-UnNorm-afriteva_v2_base
- Modelo base: https://huggingface.co/castorini/afriteva_v2_base
