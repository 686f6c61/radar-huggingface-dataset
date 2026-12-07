# realshahriya/mukhon-ai-guardian-v1

## Resumen

Mukhon AI Guardian v1 es un modelo de clasificación de texto basado en la arquitectura Electra, desarrollado por el usuario realshahriya, orientado a tareas de moderación de contenido, detección de noticias falsas y antifraude en bangla y banglish (bangla romanizado). Con 110,6 millones de parámetros, se posiciona como un modelo discriminativo compacto, no generativo, diseñado para clasificar y filtrar contenido en lugar de producirlo.

El modelo aborda un problema concreto y poco cubierto: la moderación automatizada de contenido en una lengua de bajos recursos como el bangla y sus variantes transliteradas al alfabeto latino, que son frecuentes en redes sociales y mensajería instantánea pero suelen quedar fuera de los sistemas de moderación entrenados principalmente en inglés. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, aunque el acceso al repositorio está restringido y requiere aceptar las condiciones en Hugging Face.

La relevancia actual del modelo radica en su especialización lingüística y en su tamaño reducido, que permite desplegarlo en hardware modesto para filtrar grandes volúmenes de texto en tiempo real. No obstante, la información pública disponible es escasa: no se han publicado detalles sobre el dataset de entrenamiento, los procedimientos de ajuste ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Electra (transformer encoder, preentrenamiento estilo replaced token detection) |
| Parametros totales | 110.620.420 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, cuantificacion a INT8/FP16 posible via herramientas estandar) |
| Idiomas soportados | bn (bangla), en; el modelo declara soporte de banglish (bangla romanizado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Electra, un transformer de tipo encoder que se preentrena con la tarea de detección de tokens reemplazados en lugar del enmascaramiento clásico de BERT. Esta familia de modelos está optimizada para tareas discriminativas como clasificación, y su tamaño de aproximadamente 110 millones de parámetros es coherente con una variante base de Electra. Al tratarse de un modelo de clasificación, no dispone de decodificador generativo ni de ventana de contexto autoregresiva en el sentido habitual.

No se dispone de información publicada sobre el número de tokens de entrenamiento, la composición del corpus, si se aplicaron técnicas de ajuste fino supervisado, RLHF o DPO, ni sobre innovaciones técnicas específicas. El repositorio referencia un dataset propio (`realshahriya/mukhon-banglish-moderation`), lo que sugiere que el ajuste se realizó sobre datos de moderación en banglish, pero no se detalla su volumen ni su procedencia.

## Capacidades

- Clasificación de texto para moderación de contenido en bangla y banglish.
- Detección de noticias falsas (fake news) según los tags del repositorio.
- Detección de fraude y contenido potencialmente malicioso (anti-fraud).
- Procesamiento de texto transliterado (banglish), cubriendo la variante romanizada frecuente en redes sociales.
- Capacidad multilingüe limitada a bangla e inglés, con foco en la mezcla de ambos.
- No soporta generación de texto, tool calling ni razonamiento multi-paso, al ser un modelo discriminativo.

## Casos de uso

- Moderación de comentarios en redes sociales: el modelo puede clasificar automáticamente comentarios en bangla y banglish como aptos o no aptos, integrándose en un pipeline de filtrado previo a la revisión humana.
- Detección de noticias falsas en medios locales: permite puntuar titulares y cuerpos de texto en bangla para señalar posibles desinformaciones antes de su publicación o difusión.
- Antifraude en mensajería: clasificación de mensajes sospechosos (phishing, estafas) escritos en banglish, un formato habitual en aplicaciones de mensajería de la región.
- Filtrado de spam en foros y comunidades: procesamiento por lotes de grandes volúmenes de texto con bajo coste computacional gracias a sus 110 millones de parámetros.
- Enriquecimiento de datasets de moderación: uso del modelo para etiquetar automáticamente corpus no anotados y ampliar conjuntos de entrenamiento de sistemas mayores.
- Prefiltrado en pipelines de Trust & Safety: primera capa de clasificación que reduce la carga sobre modelos generativos o revisores humanos, aprovechando su baja latencia esperada.
- Investigación en NLP de bajos recursos: base para experimentos de clasificación en bangla y banglish, dado su tamaño manejable y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP32 y alrededor de 0,25 GB en FP16 para los pesos; el consumo real depende del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, T4, A10 o A100 pueden ejecutarlo con holgura.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia por lotes de tamaño moderado.
- Opciones de despliegue: Hugging Face Transformers, Text Embeddings Inference (TEI) para clasificación, ONNX Runtime, o servicios gestionados de inferencia; no se ha confirmado soporte específico en vLLM o llama.cpp, orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo se espera un throughput alto en GPU, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mukhon AI Guardian v1 | 110,6 M | no disponible | Moderación bangla/banglish | Apache 2.0 | Gated en HF |
| Google Electra base | ~110 M | 512 tokens (estandar) | Representaciones generales | Apache 2.0 | Abierto en HF |
| BanglaBERT | ~110 M | 512 tokens (estandar) | Comprensión del bangla | MIT (segun publicacion) | Abierto en HF |

La comparación con Electra base y BanglaBERT es aproximada: no se dispone de datos de rendimiento del modelo de Mukhon frente a estas alternativas, por lo que la tabla refleja únicamente parámetros, licencia y disponibilidad. BanglaBERT está entrenado específicamente en bangla, mientras que Mukhon AI Guardian se orienta a moderación y cubre banglish, un nicho distinto.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos; al entrenarse presumiblemente con datos de redes sociales, puede heredar sesgos lingüísticos y culturales del corpus.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación, con impacto directo en moderación.
- La información sobre la longitud de contexto no está disponible, lo que dificulta planificar el truncado de textos largos.
- El acceso al modelo está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo, lo que puede complicar despliegues automatizados.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones adicionales del acceso restringido.
- El soporte de idiomas se limita a bangla e inglés; no se recomienda su uso con otras lenguas sin validación previa.
- No hay evidencia pública de validación en producción ni de métricas de precisión, por lo que su uso en sistemas críticos requiere evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/realshahriya/mukhon-ai-guardian-v1
- Dataset referenciado: https://huggingface.co/datasets/realshahriya/mukhon-banglish-moderation
- Paper de Electra (arquitectura base): https://arxiv.org/abs/2003.10555
