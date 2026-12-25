# zodumair/xlmr-fake-news-multilingual

## Resumen

`zodumair/xlmr-fake-news-multilingual` es un modelo de clasificación de texto basado en XLM-RoBERTa, desarrollado por el usuario zodumair como parte del proyecto SIFTA (trabajo de fin de grado). Su propósito declarado en el nombre es la detección multilingüe de noticias falsas, formulada como una tarea de clasificación de secuencias con `text-classification` en el pipeline de Hugging Face.

El checkpoint contiene 278.045.186 parámetros, lo que corresponde a la arquitectura XLM-RoBERTa base (encoder transformer de 12 capas con vocabulario multilingüe amplio). Se ha entrenado con el `Trainer` de Transformers sobre un conjunto de datos que el autor no identifica (la model card indica "None dataset") y publica métricas de validación: accuracy 0,8182 y F1 0,8176 en la mejor época.

Su relevancia es limitada pero acotada: es un experimento académico de bajo perfil (21 descargas, 0 likes) con documentación mínima, útil como referencia para tareas de moderación de contenido en varios idiomas, pero sin garantías de producción ni información sobre licencia, composición del dataset o idiomas reales cubiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa) |
| Parametros totales | 278.045.186 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (XLM-RoBERTa admite hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, cuantización no documentada) |
| Idiomas soportados | No disponibles (el nombre sugiere multilingüe, no confirmado) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Libreria | transformers 5.0.0 |
| Tamano del repositorio | 13,4 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura XLM-RoBERTa (encoder transformer con atención bidireccional y tokenizador multilingüe SentencePiece). Se trata de un ajuste fino (fine-tuning) para clasificación de secuencias, no de un modelo entrenado desde cero en el sentido estricto, aunque la model card generada automáticamente afirma "trained from scratch on the None dataset", texto que procede de la plantilla del `Trainer` y no debe interpretarse literalmente.

Los hiperparámetros documentados son: learning rate 1e-05, batch size de entrenamiento y evaluación de 8, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler coseno con 0,1 pasos de warmup, 4 épocas y precisión mixta nativa (AMP). El entrenamiento consta de 1436 pasos totales (359 por época). No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo técnicas de alineación como RLHF o DPO (no aplicables en un encoder de clasificación). No se describe ninguna innovación técnica adicional.

## Capacidades

- Clasificación de texto binaria o multiclase (la model card no especifica el número de etiquetas).
- Detección de noticias falsas según el nombre del modelo, aunque la model card no detalla las clases.
- Capacidad multilingüe inferida de la arquitectura XLM-RoBERTa y del nombre del modelo, no confirmada en la documentación.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Moderación de contenido en plataformas informativas: el modelo puede clasificar titulares o párrafos como sospechosos de desinformación, integrándose en un pipeline previo a revisión humana. Su accuracy de 0,8182 en validación lo hace adecuado como filtro de primera línea, no como decisión final.
- Investigación académica en detección de desinformación multilingüe: sirve como baseline reproducible en experimentos de PNL, dado que el checkpoint es público y ligero (278M parámetros).
- Clasificación por lotes de corpus periodísticos: al ser un encoder de 278M parámetros, puede procesar grandes volúmenes de artículos en GPU consumer con throughput alto comparado con modelos generativos.
- Prototipado de APIs de verificación de hechos: el modelo es compatible con `text-embeddings-inference` y `endpoints_compatible`, lo que facilita su despliegue como endpoint HTTP en Hugging Face Inference Endpoints.
- Filtrado de comentarios en foros o redes: combinado con reglas heurísticas, puede priorizar mensajes para revisión humana en un sistema de confianza y seguridad.
- Benchmark interno de modelos de clasificación: al ser un fine-tune de XLM-RoBERTa con métricas publicadas, permite comparar contra otros clasificadores multilingües en tareas de desinformación.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluación no identificado):

| Epoca | Paso | Validation loss | Accuracy | F1 |
|---|---|---|---|---|
| 1.0 | 359 | 0,3760 | 0,7774 | 0,7710 |
| 2.0 | 718 | 0,3658 | 0,7931 | 0,7894 |
| 3.0 | 1077 | 0,3974 | 0,8182 | 0,8176 |
| 4.0 | 1436 | 0,3938 | 0,8056 | 0,8048 |

Métricas finales reportadas en la cabecera de la model card: Loss 0,3973, Accuracy 0,8182, F1 0,8176. El `model-index` no contiene resultados adicionales. No se han publicado resultados de benchmarks estándar (MMLU, GLUE, XNLI, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB de pesos más activaciones; en fp16/bf16: unos 0,56 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en fp16; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas. El modelo cabe holgadamente en GPU consumer.
- Cabe en GPU consumer: sí, en cualquier tarjeta con 2 GB o más de VRAM (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: `transformers` (pipeline `text-classification`), `text-embeddings-inference` (tag declarado), Hugging Face Inference Endpoints (`endpoints_compatible`), y servidores compatibles con la API de Transformers como TGI. No se declara soporte para llama.cpp ni Ollama (no son formatos GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada. El tamaño del repositorio (13,4 GB) sugiere que puede contener checkpoints intermedios u otros artefactos además de los pesos del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy/F1 reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zodumair/xlmr-fake-news-multilingual | 278M | No disponible (XLM-R base: 512) | Accuracy 0,8182 / F1 0,8176 | No disponible | Hugging Face (21 descargas) |
| xlm-roberta-base | 278M | 512 tokens | No aplica (modelo base sin fine-tune) | MIT | Hugging Face |
| xlm-roberta-large | 560M | 512 tokens | No aplica (modelo base) | MIT | Hugging Face |
| bert-base-multilingual-cased | 178M | 512 tokens | No aplica (modelo base) | Apache 2.0 | Hugging Face |

La comparativa con otros clasificadores específicos de noticias falsas no está disponible en la información proporcionada. El modelo se distingue por ser un fine-tune de XLM-RoBERTa base con métricas publicadas, pero carece de licencia declarada y de documentación sobre el dataset, lo que limita su comparabilidad rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al no especificarse el dataset de entrenamiento, no es posible evaluar sesgos de dominio, idioma o ideología.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea (falsos positivos y negativos) con una accuracy de ~0,82, insuficiente para decisiones automatizadas sin supervisión humana.
- Limitaciones de contexto o idioma: la model card no confirma los idiomas cubiertos ni la longitud máxima de entrada. El nombre sugiere multilingüismo, pero no hay evidencia documentada.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no se puede asumir uso comercial libre; debe contactarse con el autor antes de cualquier despliegue comercial.
- Caveats para producción: la model card está generada automáticamente y contiene secciones vacías ("More information needed"); el dataset de entrenamiento es "None"; no hay información sobre el número de clases ni el esquema de etiquetas; el repositorio ocupa 13,4 GB para un modelo de 278M parámetros, lo que sugiere artefactos adicionales no documentados; el proyecto es un FYP (trabajo de fin de grado) sin mantenimiento declarado.
- El modelo no debe usarse como única fuente de verdad en sistemas de moderación o verificación de hechos.

## Enlaces

- Hugging Face: https://huggingface.co/zodumair/xlmr-fake-news-multilingual
- Proyecto SIFTA: https://sifta.site
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
