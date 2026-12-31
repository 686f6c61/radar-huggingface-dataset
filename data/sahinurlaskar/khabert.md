# sahinurlaskar/KhaBERT

## Resumen
KhaBERT es un modelo de representación del lenguaje basado en BERT-base-uncased, entrenado específicamente para el khasi, una lengua austroasiática hablada en Meghalaya (India). Lo desarrolla Sahinur Rahman Laskar junto a un equipo de investigación, y su objetivo es cubrir la carencia de modelos preentrenados de calidad para una lengua de bajos recursos, proporcionando una base sólida para tareas de comprensión de texto en khasi. Con 109.112.880 parámetros, una ventana de contexto de 512 tokens y un vocabulario WordPiece de 30.000 piezas, el modelo se preentrenó con un objetivo de modelado de lenguaje enmascarado (MLM) sobre un corpus monolingüe propio de 22.413.411 tokens extraído de portales de noticias digitales como Mawphor y Unongsainhima. Su relevancia actual radica en que demuestra que un transformer estándar, adaptado con un corpus modesto pero limpio, puede alcanzar un 95,44% de precisión en categorización de noticias en khasi, una tarea downstream evaluada en el conjunto MC-KhaNews1.0. La ficha corresponde a la versión publicada el 29 de septiembre de 2026 y actualizada el 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base-uncased (encoder transformer bidireccional) |
| Parametros totales | 109.112.880 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max position embeddings) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | khasi (código `kha`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos arquitectónicos adicionales: tamaño oculto de 768, tamaño intermedio de 3072, 12 cabezas de atención y 12 capas ocultas. Tokenizador WordPiece con vocabulario de 30.000 piezas.

## Arquitectura y entrenamiento
KhaBERT emplea la arquitectura estándar BERT-base-uncased, un encoder transformer bidireccional sin cambios estructurales respecto al modelo original de Devlin et al. El preentrenamiento se realizó con el objetivo de modelado de lenguaje enmascarado con una probabilidad de enmascaramiento del 15%, usando WordPiece con un vocabulario de 30.000 tokens adaptado al khasi. El corpus monolingüe se confeccionó a partir de portales de noticias digitales reputados, con 101,4 MB de texto, 22.413.411 tokens totales, 169.058 tokens únicos y 202.039 frases. El entrenamiento corrió durante unas 24 horas en una GPU NVIDIA RTX A6000 de 48 GB, con 100 épocas, tamaño de lote de 32 y una tasa de aprendizaje de 2e-5. La model card no menciona etapas de RLHF, DPO ni ajuste por instrucciones: es un modelo puramente de preentrenamiento MLM, lo que se refleja en su pipeline `fill-mask`.

En la evaluación del preentrenamiento, sobre un conjunto diverso de 5.051 muestras, se obtuvo una precisión MLM del 75,48%, una pérdida de evaluación de 1,2181 y una pérdida exponencial de 3,3807. Tras el ajuste fino en la tarea de clasificación multiclase de noticias del conjunto MC-KhaNews1.0, el modelo alcanzó un 95,44% de precisión, una precisión macro de 89,75%, una exhaustividad macro de 87,71% y un F1 macro de 88,65% (mejor punto de control con semilla 30). No se introducen innovaciones técnicas como decodificación especulativa o atención lineal; el mérito del trabajo es la construcción de un corpus y vocabulario específicos para una lengua de bajos recursos y su validación downstream.

## Capacidades
- Relleno de máscaras (fill-mask) sobre texto en khasi, tanto en la tarea de preentrenamiento como en inferencia directa con la pipeline de Hugging Face.
- Clasificación de texto y categorización de noticias, tras ajuste fino en el corpus MC-KhaNews1.0.
- Comprensión bidireccional del contexto, gracias a la atención bidireccional del encoder BERT.
- Generación de representaciones vectoriales de frases y documentos para tareas downstream (búsqueda semántica, clustering, clasificación).
- Capacidad multilingüe limitada al khasi; no se documentan otros idiomas.
- No dispone de modo de razonamiento (thinking mode), visión, audio ni capacidades generativas autoregresivas, al ser un encoder MLM.
- No se documenta soporte de tool calling ni de agentes.
- Tokenizador WordPiece adaptado al khasi con vocabulario de 30.000 tokens, útil para tokenizar texto de noticias en esta lengua.

## Casos de uso
- Categorización de noticias en khasi: el modelo, ajustado con el corpus MC-KhaNews1.0, alcanzó un 95,44% de precisión; puede desplegarse como clasificador automático de noticias en portales como Mawphor o Unongsainhima para etiquetar secciones (política, cultura, deportes, sociedad) sin revisión manual.
- Búsqueda semántica en un archivo de noticias en khasi: las representaciones del encoder permiten indexar frases y pasajes de 512 tokens y recuperar documentos similares a una consulta, algo útil para reconstruir un buscador histórico de una cabecera digital en esta lengua.
- Relleno de máscaras para herramientas de corrección y autocompletado en khasi: la pipeline `fill-mask` puede sugerir palabras plausibles en frases con huecos, lo que sirve para revisión ortográfica o asistencia a redactores bilingües.
- Clasificación de sentimiento o temas en redes sociales y comunicados: con un ajuste fino ligero (unas pocas épocas sobre un corpus etiquetado), el encoder puede adaptarse a clasificar comentarios o mensajes de usuarios, tarea frecuente en el análisis de opinión local.
- Extracción de entidades y de información para un periódico: aplicando una capa de token classification sobre KhaBERT se pueden detectar personas, lugares y organizaciones en noticias, tarea que encaja con el estilo del corpus de entrenamiento.
- Análisis de corpus y estadísticas léxicas: el tokenizador y el modelo pueden usarse para estudio lingüístico del khasi (frecuencias, colaciones, similitud semántica entre términos) en proyectos académicos o de documentación lingüística.
- Clasificación de documentos administrativos y formularios bilingües (khasi/inglés): con un ajuste fino específico, el modelo puede etiquetar tipos de formulario o prioridades en la administración de Meghalaya, aprovechando su familiaridad con el vocabulario de noticias.

## Benchmarks y rendimiento

**Evaluación de preentrenamiento (conjunto de 5.051 muestras)**

| Metrica | Valor |
|---|---|
| MLM Accuracy | 75,48% |
| Evaluation Loss | 1,2181 |
| Exponentiated Evaluation Loss | 3,3807 |

**Ajuste fino en MC-KhaNews1.0 (clasificación multiclase, mejor checkpoint, semilla 30)**

| Metrica | Valor |
|---|---|
| Accuracy | 95,44% |
| Precision (macro) | 89,75% |
| Recall (macro) | 87,71% |
| F1-Score (macro) | 88,65% |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, SQuAD, etc.) en la información disponible; los datos anteriores corresponden a métricas propias del preentrenamiento y de la tarea downstream descrita por el autor.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo tiene 109.112.880 parámetros; en fp32 el peso ronda los 436 MB, en fp16 aproximadamente 218 MB y en int8 unos 109 MB. Con las activaciones y el tokenizador, la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más, y también en CPU.
- GPU recomendadas: para entrenar el modelo se usó una NVIDIA RTX A6000 de 48 GB, aunque por el tamaño real del checkpoint la inferencia no requiere tanto; cualquier RTX 3060 (6–12 GB), RTX 4070, RTX 4090, A100, H100 o incluso una GPU integrada con suficiente RAM puede ejecutar el modelo en fp16.
- Cabe en GPU consumer: sí, en cualquier GPU con 2–4 GB de VRAM o en CPU con al menos 2 GB de RAM libre.
- Opciones de despliegue: Hugging Face `transformers` (pipeline `fill-mask` o `AutoModelForMaskedLM`), `safetensors`; también es compatible con ONNX Runtime, vLLM no aplica (no es un modelo generativo autoregresivo) y llama.cpp/Ollama no tienen soporte de encoder BERT MLM (solo embeddings en algunos casos). Para servir el modelo en producción, usar infraestructura de inferencia estándar de Transformers o FastAPI con el modelo cargado en memoria.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Con la arquitectura BERT-base, la inferencia de una máscara en GPU consumer suele estar en el orden de milisegundos, pero no se cita una cifra medida por el autor.
- Tamaño del repositorio en Hugging Face: 2,6 GB, que incluye pesos, tokenizador y posibles artefactos de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Rendimiento downstream | Disponibilidad |
|---|---|---|---|---|---|---|
| KhaBERT | 109.112.880 | 512 | Khasi | Apache 2.0 | 95,44% acc. en MC-KhaNews1.0 (clasificación) | Hugging Face |
| mBERT (bert-base-multilingual-cased) | 177 M | 512 | 104 idiomas (incluye lenguas de bajos recursos, sin garantía para khasi) | Apache 2.0 | no disponible para khasi | Hugging Face |
| IndicBERT (v2) | 33 M | 512 | 12 lenguas indias (khasi no está entre ellas) | Apache 2.0 | no disponible |
| XLM-RoBERTa base | 278 M | 512 | 100 idiomas (no garantiza khasi) | MIT / CC-BY-NC según variante | no disponible |

Nota: no se han localizado en la información disponible comparativas publicadas de KhaBERT frente a mBERT o IndicBERT en tareas específicas de khasi. Los modelos multilingües genéricos no declaran cobertura explícita del khasi, por lo que la comparación directa de rendimiento no está documentada.

## Limitaciones y advertencias
- Sesgos conocidos: el corpus de entrenamiento proviene exclusivamente de dos portales de noticias digitales (Mawphor y Unongsainhima), lo que puede inducir sesgos de dominio periodístico y de la línea editorial de esas fuentes; no se documenta un análisis de sesgos.
- Riesgo de alucinación: al ser un encoder MLM y no un modelo generativo, no produce texto libre; las predicciones de fill-mask pueden ser plausibles pero incorrectas, especialmente con máscaras ambiguas.
- Limitación de contexto: 512 tokens máximo, insuficiente para documentos largos; habrá que segmentar los textos.
- Limitación de idioma: entrenado solo en khasi; su rendimiento en inglés u otras lenguas no está garantizado ni documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; se recomienda revisar la licencia del corpus de noticias original si se redistribuye el modelo en un producto derivado.
- Caveat de producción: es un modelo de preentrenamiento sin cabecera de clasificación; para tareas concretas hay que ajustarlo con datos etiquetados. Las métricas reportadas (95,44% de precisión) provienen de un único conjunto y un mejor punto de control, por lo que la generalización a otros dominios no está validada.
- No dispone de tool calling, agentes ni razonamiento multi-paso; no es adecuado para aplicaciones conversacionales generativas.
- El estado del repositorio indica 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción comunitaria ni de mantenimiento continuado.
- El tamaño del repositorio (2,6 GB) es notablemente mayor que el de los pesos (unos 436 MB en fp32), lo que sugiere la presencia de artefactos de entrenamiento o checkpoints intermedios que conviene revisar antes de clonar.

## Enlaces
- Hugging Face: https://huggingface.co/sahinurlaskar/KhaBERT
- Artículo citado: Laskar, S. R., Paul, B., Badhani, R., Sangma, R. T., Pinto, D., Warjri, S. (2026). "Khasi News Categorization Using Pretrained Transformer Model". Computación y Sistemas, 30(4), 1751–1770. DOI: https://doi.org/10.13053/CyS-30-4-6155
- ISSN de la revista: 2007-9737
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repos o demos) distintos del repositorio de Hugging Face y la referencia bibliográfica del artículo.
