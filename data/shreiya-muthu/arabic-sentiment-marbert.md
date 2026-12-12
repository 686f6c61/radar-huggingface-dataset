# shreiya-muthu/arabic-sentiment-marbert

## Resumen

Arabic Sentiment MARBERT es un modelo de clasificación de secuencias derivado de MARBERTv2 (UBC-NLP), un encoder BERT preentrenado específicamente para árabe. El modelo ha sido ajustado por Shreiya Muthuvelan para una tarea de clasificación de cuatro clases sobre tuits en árabe: Neutral, Objective, Positive y Negative. Con 162.844.420 parámetros, se trata de un modelo compacto orientado a inferencia rápida y despliegue ligero en tareas de análisis de opinión sobre texto de redes sociales.

El problema que aborda es la clasificación de subjetividad y polaridad en árabe, un idioma con escasez relativa de recursos anotados y con una gran variación dialectal. El ajuste se realizó sobre ASTD (Arabic Sentiment Tweets Dataset), con aproximadamente 9.694 muestras tras limpieza, un conjunto fuertemente desbalanceado (66,74% de la clase Objective) que obligó a usar entropía cruzada con pesos de clase y Macro F1 como métrica principal.

Su relevancia es acotada pero clara: sirve como línea base reproducible para análisis de sentimiento en árabe sobre tuits, con resultados documentados frente a baselines mayoritario, TF-IDF con regresión logística y clasificación zero-shot con mDeBERTa-v3. Alcanza 68,39% de accuracy y 57,23% de Macro F1, lo que supone una mejora sustancial en equilibrio por clase respecto a los baselines, aunque el margen sobre el baseline mayoritario en accuracy es estrecho.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MARBERTv2, UBC-NLP) con cabeza de clasificación de secuencias |
| Parámetros totales | 162.844.420 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de secuencia usada en entrenamiento) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | Árabe (árabe estándar moderno y dialectos, texto de redes sociales) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | Clasificación de secuencias de 4 clases (Neutral, Objective, Positive, Negative) |
| Tamaño del repositorio | 0,7 GB |
| Descargas | 8 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo parte de MARBERTv2, un encoder bidireccional basado en la arquitectura BERT y preentrenado por UBC-NLP sobre grandes volúmenes de texto árabe, incluyendo contenido de redes sociales y dialectos. Sobre esa base se añade una cabeza de clasificación de secuencias con cuatro etiquetas, cuyo mapeo exacto se almacena en `id2label` dentro de `config.json`. No se trata de un modelo generativo ni de una arquitectura MoE, SSM o híbrida: es un encoder discriminativo clásico.

El ajuste se realizó durante 3 épocas con longitud máxima de secuencia de 128 tokens, pérdida de entropía cruzada ponderada por clase para contrarrestar el dominio de la clase Objective, y partición estratificada entre entrenamiento, validación y test. El preprocesamiento fue deliberadamente ligero para preservar la señal dialectal y de redes sociales: normalización Unicode NFKC, normalización de variantes de letras árabes (alef a alef simple, alef maksura a ya), eliminación de tatweel y descarte de muestras con marcadores de anotación embebidos. No se documenta uso de RLHF, DPO ni decodificación especulativa, dado que no es un modelo generativo.

## Capacidades

- Clasificación de sentimiento en árabe en cuatro clases: Neutral, Objective, Positive y Negative.
- Distinción entre texto objetivo (factual, sin opinión) y texto subjetivo neutro, además de polaridad positiva y negativa.
- Procesamiento de texto de redes sociales, incluyendo árabe estándar moderno y dialectos.
- Inferencia rápida y ligera gracias a su tamaño (162,8 M de parámetros) y ventana de 128 tokens.
- Integración directa con la librería `transformers` mediante `pipeline` o carga explícita de tokenizador y modelo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada exclusivamente al árabe; no se documenta soporte de otros idiomas.

## Casos de uso

- Análisis de opinión en redes sociales: clasificación por lotes de tuits en árabe para monitorizar la percepción de una marca o evento, aprovechando que el modelo fue entrenado y evaluado específicamente sobre tuits.
- Línea base en investigación académica: punto de partida reproducible para experimentos de análisis de sentimiento en árabe, con métricas documentadas (Macro F1 57,23%) frente a baselines mayoritario, TF-IDF y zero-shot.
- Enriquecimiento de pipelines de analítica de datos: etiquetado automático de grandes volúmenes de texto árabe recopilado de redes sociales antes de agregaciones y dashboards.
- Detección de subjetividad frente a factualidad: separación de contenido informativo (Objective) de contenido con carga opinativa, útil para filtrado previo a otros análisis.
- Prototipado rápido de APIs de análisis de sentimiento: el tamaño reducido del modelo permite desplegarlo en contenedores ligeros y servicios con requisitos modestos de memoria, como demuestra el espacio Gradio del autor.
- Filtrado y priorización de quejas o comentarios negativos: identificación de mensajes con polaridad negativa para su revisión humana en flujos de atención al cliente sobre canales sociales en árabe.
- Docencia y demostraciones de pipelines NLP completos: el autor documenta un flujo end-to-end (entrenamiento, evaluación, API, Docker, demo) reutilizable como material formativo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de ASTD:

| Enfoque | Accuracy | Macro F1 |
|---|---:|---:|
| Baseline mayoritario | 66,74% | 20,01% |
| TF-IDF + regresión logística (muestra distinta: 774 vs. 968) | 60,34% | 45,02% |
| Zero-shot NLI (mDeBERTa-v3-base-mnli-xnli) | 24,00% | 21,00% |
| MARBERT (este modelo) | 68,39% | 57,23% |

Resultados por clase de este modelo:

| Clase | Precision | Recall | F1 |
|---|---:|---:|---:|
| Neutral | 0,259 | 0,469 | 0,333 |
| Objective | 0,868 | 0,732 | 0,794 |
| Positive | 0,478 | 0,701 | 0,568 |
| Negative | 0,595 | 0,592 | 0,593 |
| Macro promedio | 0,550 | 0,624 | 0,572 |
| Weighted promedio | 0,740 | 0,684 | 0,704 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en precisión original (fp32) para los pesos; en la práctica, menos de 1,5 GB incluyendo activaciones y tokenizador con lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está claramente sobredimensionado para GPUs de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en CPU para inferencia por lotes moderados.
- Opciones de despliegue: `transformers` (pipeline o carga directa), TorchServe, FastAPI con `transformers`, contenedores Docker (el autor documenta un pipeline con Docker), y exportación a ONNX no documentada pero viable por la arquitectura BERT estándar. No se documenta soporte específico de vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño y la ventana de 128 tokens, se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Macro F1 en ASTD | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Arabic Sentiment MARBERT (este modelo) | 162,8 M | 128 | Clasificación 4 clases | 57,23% | no disponible | Hugging Face |
| MARBERTv2 (UBC-NLP) | no disponible | no disponible | Encoder base preentrenado | no aplica (base) | no disponible | Hugging Face |
| mDeBERTa-v3-base-mnli-xnli (zero-shot) | no disponible | no disponible | NLI multilingüe zero-shot | 21,00% (zero-shot en ASTD) | no disponible | Hugging Face |
| TF-IDF + regresión logística | no aplica | no aplica | Clasificación clásica | 45,02% | no aplica | Implementación propia |

La comparación con mDeBERTa y TF-IDF proviene de la propia model card y, en el caso de TF-IDF, se evaluó sobre una muestra distinta (774 frente a 968), por lo que no es una comparación completamente controlada. No se dispone de datos de otros clasificadores de sentimiento en árabe en la información proporcionada.

## Limitaciones y advertencias

- La clase Neutral es la más débil (F1 0,333), con solapamiento importante respecto a Objective y precisión baja (0,259).
- El conjunto de entrenamiento está fuertemente desbalanceado (66,74% Objective); el accuracy de 68,39% apenas supera el baseline mayoritario de 66,74%, por lo que el accuracy aislado es engañoso y debe priorizarse el Macro F1.
- El compromiso precision/recall derivado del peso de clases mejora el recall en clases minoritarias a costa de precisión.
- Evaluado únicamente sobre tuits de ASTD; el rendimiento en reseñas de productos, comentarios de noticias u otros dominios no está probado.
- La cobertura dialectal no se evaluó por separado, por lo que el rendimiento puede variar entre dialectos regionales.
- No se manejan específicamente el sarcasmo ni el code-switching.
- Las puntuaciones de confianza son probabilidades del modelo y no están garantizadas como calibradas.
- El modelo puede reflejar sesgos presentes en los datos de entrenamiento y en el modelo base preentrenado.
- Uso fuera de alcance: decisiones de alto impacto sobre personas y moderación automática sin revisión humana.
- Licencia no disponible: debe verificarse antes de cualquier uso comercial.
- El modelo solo ha sido evaluado sobre tuits; no debe asumirse su validez en otros tipos de texto sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shreiya-muthu/arabic-sentiment-marbert
- Repositorio GitHub: https://github.com/Shreiya-Muthuvelan/arabic-sentiment-analyzer
- Demo en Gradio Space: https://huggingface.co/spaces/shreiya-muthu/arabic-sentiment-analyzer
- Modelo base MARBERTv2: https://huggingface.co/UBC-NLP/MARBERTv2
- Paper ARBERT & MARBERT (ACL 2021): Abdul-Mageed, M., Elmadany, A., & Nagoudi, E. M. B. (2021)
- Paper ASTD (EMNLP 2015): Nabil, M., Aly, M., & Atiya, A. (2015)
