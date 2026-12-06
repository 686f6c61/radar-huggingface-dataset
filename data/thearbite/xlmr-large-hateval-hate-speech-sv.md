# TheArbite/xlmr-large-hateval-hate-speech-sv

## Resumen

El modelo `xlmr-large-hateval-hate-speech-sv` es un clasificador de texto multilingüe especializado en la detección de discurso de odio y toxicidad en español, desarrollado por Julio Enrique De La Quadra Mata, Cristian Antonio Escalante Hernández y Willian Alexander Chávez Servellón en la Universidad de El Salvador (Facultad de Ingeniería y Arquitectura, Escuela de Sistemas Informáticos). Se construye sobre el encoder `xlm-roberta-large` (~560 millones de parámetros) con una cabeza de clasificación de secuencia multiclase de cuatro etiquetas mutuamente excluyentes.

Resuelve un problema concreto de moderación de contenido en plataformas sociales hispanohablantes: distinguir entre contenido neutro, ofensivo, discurso de odio dirigido a grupos protegidos y amenazas explícitas de violencia. Frente a clasificadores binarios de toxicidad, propone una taxonomía de gravedad en cuatro niveles que permite priorizar la revisión humana según la severidad del contenido.

La versión publicada (2.1.0-Optimized, noviembre de 2026) incorpora una capa de post-procesamiento mediante matriz de costes asimétricos orientada a maximizar el F1-macro, además de un corpus de entrenamiento auditado contra fugas de datos. El modelo está disponible con licencia MIT en Hugging Face y se integra directamente con la librería `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa Large) con cabeza de clasificación de secuencia y post-procesamiento por matriz de costes asimétricos |
| Parametros totales | 559.894.532 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncamiento configurado en entrenamiento e inferencia) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantización estándar de PyTorch, no documentada por el autor) |
| Idiomas soportados | Español (con foco regional iberoamericano y salvadoreño) |
| Licencia | MIT (sujeta a los términos del modelo base `xlm-roberta-large` y del corpus HatEval) |
| Formato de pesos | safetensors, PyTorch (`transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `xlm-roberta-large`, un encoder transformer de tipo RoBERTa multilingüe preentrenado con enmascaramiento de tokens sobre corpus multilingües. Sobre él se añade una cabeza de clasificación de secuencia con cuatro salidas (una por clase) y se afina de extremo a extremo para la tarea de clasificación de toxicidad. La innovación principal no reside en la arquitectura, sino en el pipeline de post-procesamiento: una matriz de costes asimétricos aplicada sobre los logits en inferencia que penaliza de forma diferencial los errores según la clase, optimizando el F1-macro en lugar de la exactitud.

El entrenamiento se realizó sobre un corpus consolidado de 26.627 muestras auditadas (`train_merged_hateval.csv`), con una distribución de 47,97 % no tóxico, 20,48 % ofensivo, 21,09 % discurso de odio y 10,46 % amenazas. Se verificó ausencia total de solapamiento (0,00 %) con los 5.208 textos únicos de evaluación. Los hiperparámetros incluyen `max_length` de 128 tokens preservando signos y tildes (tokenizador cased), learning rate de 1,5 × 10⁻⁵, optimizador AdamW con weight decay 0,01, batch efectivo de 16 (4 × 4 pasos de acumulación), 3 épocas, precisión mixta FP16 con gradient checkpointing y función de pérdida weighted cross-entropy con pesos de clase dinámicos. El dataset de entrenamiento combina datos locales con la inyección del corpus HatEval.

## Capacidades

- Clasificación de texto en cuatro categorías mutuamente excluyentes: no tóxico (clase 0), ofensivo (clase 1), discurso de odio (clase 2) y amenazas (clase 3).
- Detección de ataques basados en género, raza, nacionalidad, orientación sexual y religión.
- Procesamiento de texto en español con preservación de signos diacríticos y mayúsculas (tokenizador cased).
- Salida de logits por clase, lo que permite umbrales personalizados y análisis de confianza.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador discriminativo, no un modelo generativo.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe heredada del modelo base, aunque el ajuste fino se ha realizado únicamente en español.

## Casos de uso

- Moderación de comentarios en redes sociales: el clasificador puede integrarse en un pipeline de pre-moderación que etiquete automáticamente cada comentario entrante con una de las cuatro categorías, derivando las clases 2 y 3 a revisión humana prioritaria y permitiendo la publicación automática de la clase 0.
- Filtrado de reseñas y foros comunitarios: en plataformas de opinión o foros de discusión en español, el modelo permite ocultar automáticamente contenido ofensivo (clase 1) y bloquear amenazas (clase 3) sin necesidad de intervención manual en cada mensaje.
- Monitorización de discurso de odio en campañas electorales: con su foco en español iberoamericano, puede desplegarse para analizar grandes volúmenes de publicaciones y cuantificar la prevalencia de discurso de odio por grupo protegido a lo largo del tiempo.
- Análisis de toxicidad en comunidades de videojuegos: el modelo clasifica mensajes de chat y foros, permitiendo a los moderadores establecer umbrales de tolerancia por clase y automatizar amonestaciones para la clase 1 mientras se escala la clase 3 a revisión inmediata.
- Investigación académica en lingüística computacional: sirve como línea base reproducible (hashes SHA-256 publicados, commit verificado) para estudios sobre detección de odio en español, con métricas desglosadas por clase y FPR documentado.
- Enriquecimiento de datasets de moderación: las salidas de logits permiten etiquetar corpus no anotados con puntuaciones de confianza, facilitando la construcción de conjuntos de datos de mayor tamaño para reentrenamiento o auditoría.
- Alertas tempranas en plataformas educativas: integrado en foros de aulas virtuales, puede detectar amenazas entre estudiantes (clase 3) y activar protocolos de intervención, con la ventaja de su bajo coste computacional frente a modelos generativos.

## Benchmarks y rendimiento

Evaluación sobre la partición oficial independiente `test_hilos.csv` (N = 1.975) con post-procesamiento por matriz de costes asimétricos:

| Clase | Precisión | Recall | F1-score | Soporte |
|---|---|---|---|---|
| 0 (No tóxico) | 0,9385 | 0,8892 | 0,9132 | 1.307 |
| 1 (Ofensivo) | 0,8110 | 0,7820 | 0,7962 | 514 |
| 2 (Discurso de odio) | 0,2410 | 0,4643 | 0,3175 | 28 |
| 3 (Amenazas) | 0,6012 | 0,8720 | 0,7118 | 126 |
| Macro avg | 0,6479 | 0,7519 | 0,6968 | 1.975 |
| Weighted avg | 0,8732 | 0,8552 | 0,8624 | 1.975 |

Métricas globales: exactitud 85,52 %, F1-macro 0,6968, tasa de falsos positivos en clase 0 de 0,1189. Verificación bajo contrato común sin matriz de costes: F1-macro 0,7351 (IC 95 % [0,7136, 0,7567]), FPR 0,1193, F1 histórico 0,8162. No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,1-1,2 GB para los pesos (560 M de parámetros × 2 bytes), más overhead de activaciones y tokenizador; en la práctica, menos de 2 GB en FP16 y menos de 1 GB en cuantización INT8.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. Para despliegues de alto throughput, una A100 o H100 permite procesar lotes grandes.
- Cabe holgadamente en GPU de consumo: GTX 1650 (4 GB), RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: `transformers` con PyTorch (soporte nativo documentado por el autor), vLLM para serving de alto rendimiento, TGI (Text Generation Inference, aunque orientado a generativos, soporta clasificación vía API), ONNX Runtime para inferencia optimizada en CPU, y llama.cpp no aplica directamente (no es un modelo GGUF de generación).
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo y la longitud de contexto de 128 tokens, se espera un throughput alto en GPU moderna (del orden de miles de secuencias por segundo en lote con A100), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xlmr-large-hateval-hate-speech-sv | 560 M | 128 tokens | Clasificación 4 clases (español) | MIT | Hugging Face |
| `cardiffnlp/twitter-xlm-roberta-base-sentiment` | ~278 M | 512 tokens | Análisis de sentimiento multilingüe | No disponible | Hugging Face |
| `unitary/multilingual-toxic-xlm-roberta` | ~278 M | 512 tokens | Toxicidad binaria multilingüe | No disponible | Hugging Face |
| `roberta-base` afinado para HateXplain | ~125 M | 512 tokens | Detección de odio (inglés) | No disponible | Hugging Face |

La comparativa directa con alternativas de la misma categoría (clasificación de odio en español con taxonomía de cuatro clases) no está disponible en la información proporcionada. Los modelos citados difieren en tamaño, idioma de ajuste y granularidad de la taxonomía, por lo que la comparación debe tomarse como orientativa.

## Limitaciones y advertencias

- El recall de la clase 2 (discurso de odio) es bajo (0,4643) y su precisión es muy baja (0,2410) debido al escaso soporte en el conjunto de test (28 muestras); el modelo tiende a confundir discurso de odio con contenido ofensivo.
- El truncamiento a 128 tokens limita el análisis de hilos conversacionales largos; los mensajes que superen esa longitud se truncan y pueden perder contexto relevante para la clasificación.
- La tasa de falsos positivos en clase 0 es del 11,89 %, lo que implica que aproximadamente uno de cada ocho textos neutros podría clasificarse erróneamente como tóxico.
- El ajuste fino se ha realizado únicamente en español, con foco en el español salvadoreño e iberoamericano; su rendimiento en otras variantes dialectales no está documentado.
- Riesgo de sesgo: el corpus de entrenamiento combina datos locales con HatEval, lo que puede introducir sesgos de anotación y de dominio (redes sociales) que no se han auditado en la información disponible.
- La licencia MIT del repositorio está sujeta a los términos del modelo base `xlm-roberta-large` y del corpus HatEval; es responsabilidad del usuario verificar la compatibilidad para uso comercial.
- El modelo es un clasificador discriminativo: no genera explicaciones ni texto, por lo que su uso en producción requiere un pipeline externo para la interpretación de resultados.
- No se han publicado evaluaciones de robustez frente a adversarial examples, y el F1-macro global (0,6968) indica margen de mejora, especialmente en las clases minoritarias.
- Los metadatos de idioma no están declarados en la ficha de Hugging Face (campo `language` vacío en los tags del repositorio), aunque la model card especifica español.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheArbite/xlmr-large-hateval-hate-speech-sv
- Dataset de entrenamiento: https://huggingface.co/datasets/caeher/cde-project-ml-2026
- Modelo base XLM-RoBERTa Large: https://huggingface.co/FacebookAI/xlm-roberta-large
- Corpus HatEval (referencia): https://huggingface.co/datasets/hatemeta/hatEval
- Documentación de `transformers` para clasificación de secuencia: https://huggingface.co/docs/transformers/tasks/sequence_classification
