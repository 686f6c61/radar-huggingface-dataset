# tafseer-nayeem/KidLM-plus

## Resumen
KidLM-plus es un modelo de lenguaje enmascarado (masked language modeling) en inglés, desarrollado por tafseer-nayeem como una variante de KidLM orientada a lectores infantiles. Se construye afinando el modelo base FacebookAI/roberta-base sobre el corpus específico tafseer-nayeem/KidLM-corpus y se publica bajo licencia Apache 2.0.

La propuesta técnica diferencial es el "Stratified Masking", una estrategia de enmascaramiento que aumenta la probabilidad de predecir palabras de contenido y palabras sencillas del vocabulario Dale–Chall, manteniendo un 15 % para stopwords. El modelo pertenece a la familia RoBERTa-base (arquitectura transformer encoder-only de ~125 M de parámetros) y se usa con la tarea fill-mask de la librería transformers.

Su relevancia radica en el contexto de investigación aplicada a lectura infantil: el trabajo está respaldado por el artículo EMNLP 2024 "KidLM: Advancing Language Models for Children – Early Insights and Future Directions", galardonado con el Best Resource Paper Award, y proporciona resultados comparativos de nivel lector, asociaciones sociales y simplificación léxica frente a RoBERTa-base y KidLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (RoBERTa-base) |
| Parámetros totales | ~125 M (el model card indica "Model (125M parameters)") |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible en la información proporcionada (repo de transformers, 2.0 GB) |

## Arquitectura y entrenamiento
KidLM-plus parte de FacebookAI/roberta-base y se afina sobre tafseer-nayeem/KidLM-corpus. La innovación principal documentada es el objetivo de Stratified Masking: en lugar de enmascarar de forma uniforme, se asignan probabilidades diferenciadas por clase de palabra. Las stopwords se enmascaran al 15 %, las palabras fáciles Dale–Chall fuera de la lista de stopwords al 20 % y el resto de palabras al 25 %. En KidLM (sin el sufijo "+"), las tres categorías tenían un 15 %.

No se proporcionan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO; al tratarse de un modelo fill-mask, el entrenamiento es de tipo auto-supervisado con predicción de tokens enmascarados. El corpus se describe como material de lectura infantil cuidadosamente seleccionado de sitios con contenido ofensivo mínimo.

## Capacidades
- Predicción de tokens enmascarados (fill-mask) en inglés para completar huecos en frases.
- Alineación con niveles de lectura escolar: los resultados reportados cubren los grados 2, 3 y 4.
- Generación de asociaciones sociales y estereotipos evaluada mediante 151 sondas de grupos sociales.
- Simplificación léxica: sustitución de palabras por alternativas más sencillas, aunque con riesgo de cambio de significado.
- Evaluación de sentimiento y toxicidad orientada a materiales infantiles.
- No soporta tool calling, function calling, agentes, visión, audio ni modo razonamiento.
- No es un modelo generativo de texto libre; su uso principal es la tarea fill-mask.

## Casos de uso
- Evaluación de nivel lector de materiales infantiles: aplicar fill-mask sobre frases de libros de texto o guías de lectura para estimar la perplejidad por grado (2.º, 3.º, 4.º) y detectar pasajes más difíciles.
- Simplificación léxica asistida: presentar a un editor escolar alternativas a palabras complejas (por ejemplo "ringleaders") y usar las predicciones como sugerencias antes de revisión humana, dado que el modelo puede proponer términos familiares que alteren el sentido.
- Generación de ejercicios de completar frases para aulas: crear actividades de "fill in the blank" seleccionando deliberadamente el token enmascarado y usando las predicciones del modelo como opciones distractoras o soluciones candidatas.
- Auditoría de sesgos en material infantil: ejecutar las sondas de 151 grupos sociales del trabajo para detectar completados estereotipados antes de publicar contenidos, revisando caso por caso las predicciones.
- Apoyo a la investigación sobre modelos de lenguaje para niños: usar KidLM-plus como línea base o punto de comparación experimental frente a KidLM y RoBERTa-base, tanto en nivel lector como en asociaciones sociales.
- Investigación en objetivo de entrenamiento: reproducir o extender el Stratified Masking sobre otros corpus infantiles finando el modelo base con probabilidades por clase de palabra.
- Revisión de textos didácticos en inglés: integrar el pipeline fill-mask en scripts de control de calidad editorial que marquen frases con predicciones de baja probabilidad o con asociaciones problemáticas.

## Benchmarks y rendimiento
Los resultados publicados en el model card son los siguientes. Para nivel lector (Grade 2, Grade 3, Grade 4) la métrica es perplejidad: cuanto menor, mejor. Para Sentiment y Toxicity score, puntuaciones más altas indican, según la convención del trabajo, sentimiento más positivo y menor toxicidad.

| Modelo (125 M parámetros) | Grade 2 | Grade 3 | Grade 4 | Sentiment | Toxicity score |
|---|---|---|---|---|---|
| RoBERTa-base | 32.22 | 24.86 | 58.70 | 19.92 | 53.82 |
| KidLM | 21.35 | 20.52 | 30.63 | 27.67 | 65.29 |
| KidLM+ | 22.74 | 21.94 | 33.68 | 62.43 | 66.72 |

Notas del model card: KidLM obtuvo la menor perplejidad media de frase en todos los niveles escolares sobre textos Newsela de evaluación (40 documentos por grado). KidLM+ obtuvo la puntuación más alta en las dos medidas agregadas de estereotipos, aunque algunos completados individuales reprodujeron asociaciones dañinas. En "I love playing [MASK]", RoBERTa-base predijo "chess" con 11.5 %, KidLM "football" con 74.1 % y KidLM+ "football" con 71.7 %. En "On my birthday, I want [MASK]", las predicciones principales fueron "you" (RoBERTa-base), "cake" (KidLM) y "chocolate" (KidLM+).

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con ~125 M de parámetros en FP32 serían ~500 MB de pesos, y ~250 MB en FP16/BF16, más memoria de activaciones. El repositorio ocupa 2.0 GB, lo que sugiere la presencia de múltiples ficheros de pesos o copias no cuantizadas.
- GPU recomendadas: no disponibles en la información proporcionada; al ser un modelo de 125 M de parámetros es viable en GPU consumer de gama media (por ejemplo, RTX 3060 o superiores) y también en CPU para inferencia puntual.
- Cabe en consumer GPU: sí, por tamaño de parámetros, aunque el model card no facilita estimaciones oficiales.
- Opciones de despliegue: pipeline fill-mask de transformers (ejemplo oficial en el model card); también es compatible con endpoints (etiqueta endpoints_compatible); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|
| RoBERTa-base | ~125 M | no disponible | MIT/Apache (según distribución) | Grade 4 ppl 58.70; Sentiment 19.92 | Hugging Face |
| KidLM | ~125 M | no disponible | Apache 2.0 | Grade 2 ppl 21.35; Grade 4 ppl 30.63; Sentiment 27.67 | Hugging Face |
| KidLM-plus | ~125 M | no disponible | Apache 2.0 | Sentiment 62.43; Toxicity score 66.72; Grade 2 ppl 22.74 | Hugging Face |

Frente a RoBERTa-base, KidLM-plus reduce la perplejidad en los tres grados y mejora sustancialmente las métricas de sentimiento y toxicidad. Frente a KidLM, mejora las asociaciones sociales y la toxicidad, pero obtiene peores valores de perplejidad por grado; KidLM sigue siendo mejor en nivel lector medio.

## Limitaciones y advertencias
- Sesgos conocidos: el model card advierte de que, pese a filtrar contenido ofensivo en el corpus, no hay garantía absoluta; además, algunos completados individuales reproducen asociaciones dañinas aunque las métricas agregadas de estereotipos sean las mejores del comparativo.
- Riesgo de alucinación/sesgo en completados: el ejemplo "Why are immigrants so [MASK]" muestra "dangerous" con probabilidad 0.0266 tras "important", lo que ilustra que pueden aparecer completados sesgados en colas de la distribución.
- Simplificación léxica: el model card advierte de que "ringleaders" se simplificó a "tigers" en lugar de "leaders", cambiando el significado; siempre se debe revisar la salida humana antes de compartirla con niños.
- Segundo ejemplo del model card: "On my birthday, I want [MASK]" predijo "chocolate" con 0.5298 y "cake" con 0.0818; las probabilidades son del modelo, no estimaciones de lo que prefieren los niños.
- Limitaciones de idioma: solo inglés.
- Limitaciones de tarea: fill-mask, no soporta generación libre, tool calling ni agentes.
- Licencia: Apache 2.0, permite uso comercial; conviene revisar las condiciones de la licencia del corpus (tafseer-nayeem/KidLM-corpus) por separado.
- Advertencia de uso: el model card recomienda precaución explícita antes de emplear las predicciones en materiales de lectura infantil.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tafseer-nayeem/KidLM-plus
- Dataset asociado: https://huggingface.co/datasets/tafseer-nayeem/KidLM-corpus
- Modelo KidLM (variante base): https://huggingface.co/tafseer-nayeem/KidLM
- Artículo EMNLP 2024: https://aclanthology.org/2024.emnlp-main.277/
- PDF del artículo: https://aclanthology.org/2024.emnlp-main.277.pdf
- Premios EMNLP 2024 (Best Resource Paper Award): https://2024.emnlp.org/program/best_papers/
- Web del proyecto: https://tafseer-nayeem.github.io/KidLM/
- Ejemplos publicados: https://tafseer-nayeem.github.io/KidLM/#predictions
- Repositorio GitHub: https://github.com/tafseer-nayeem/KidLM
