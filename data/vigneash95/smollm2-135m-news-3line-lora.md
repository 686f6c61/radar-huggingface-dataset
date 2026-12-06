# Vigneash95/smollm2-135m-news-3line-lora

## Resumen

Vigneash95/smollm2-135m-news-3line-lora es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base HuggingFaceTB/SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parámetros desarrollado por Hugging Face. El adaptador convierte artículos breves de noticias financieras indias en un resumen de exactamente tres líneas. Se trata de un proyecto de aprendizaje personal del autor, no de un modelo listo para producción.

El adaptador se entrenó mediante SFT (supervised fine-tuning) con la librería TRL y PEFT sobre el dataset kdave/Indian_Financial_News, filtrado a artículos de 300 palabras o menos. El conjunto final consta de 586 filas divididas en 527 de entrenamiento y 59 de test. El objetivo declarado es didáctico: es el primer fine-tune del autor y la propia model card lo presenta como tal.

Su relevancia es limitada fuera del ámbito educativo. El modelo base es muy pequeño (135M parámetros), el adaptador entrena apenas 2,44M parámetros (1,78% del total), la licencia es research-learning-only y los propios datos de evaluación muestran que el adaptador aprende principalmente el formato de tres líneas, no la calidad del resumen. Resulta útil como ejemplo reproducible de un pipeline LoRA completo y como caso de estudio de las limitaciones de los modelos pequeños en tareas extractivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-135M-Instruct) con adaptador LoRA |
| Parametros totales | 136,96M (modelo base); 2,44M entrenables en el adaptador (1,78%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con max_length 512) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de SmolLM2) |
| Idiomas soportados | Ingles (en) |
| Licencia | research-learning-only (licencia personalizada, no comercial) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-135M-Instruct, un transformer decoder-only de 135M parámetros. La configuración LoRA usa r=8, alpha=16, dropout=0.05 y se aplica a todas las capas lineales del modelo base. El entrenamiento se realizó con SFTTrainer de TRL y PEFT, con 3 épocas, batch de 4, learning rate 2e-4 y max_length de 512, en un Apple M3 Pro con backend MPS durante aproximadamente 9 minutos.

Los datos provienen del dataset kdave/Indian_Financial_News, filtrado a artículos de 300 palabras o menos y con solapamiento entre artículo y resumen inferior a 0,80, lo que dejó 586 filas (527 de entrenamiento, 59 de test). Los objetivos son los resúmenes del dataset, deduplicados, recortados a las tres primeras frases y separados una por línea. La pérdida de entrenamiento bajó de 3,15 a aproximadamente 1,9, calculada sobre prompt y respuesta conjuntamente. No se registró pérdida de validación ni se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto breve en inglés orientada a resúmenes de tres líneas de noticias financieras indias.
- Formateo estructurado: el adaptador aprende a producir tres líneas separadas, una por frase.
- Extracción de contenido: el modelo tiende a copiar frases completas del artículo fuente en lugar de parafrasear.
- Seguimiento de instrucciones básico mediante plantilla de chat (chat template) del modelo base.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés; el modelo base puede tener nociones de otros idiomas, pero el adaptador no se entrenó para ellos.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Demostración educativa de fine-tuning LoRA: sirve como ejemplo completo y reproducible de un pipeline SFT + PEFT sobre un modelo pequeño, útil en cursos y tutoriales de ajuste fino.
- Prototipado rápido de resúmenes extractivos: para experimentar con la generación de resúmenes de tres líneas en artículos financieros breves antes de invertir en un modelo mayor.
- Pruebas de formato en pipelines de generación: permite validar mecanismos de post-procesado y evaluación automática de formato (por ejemplo, contar líneas) sin coste de cómputo.
- Investigación sobre extractividad frente a abstracción: el contraste documentado entre el modelo base (más abstracto, con invenciones) y el adaptador (más extractivo) lo hace útil para estudiar ese equilibrio en modelos pequeños.
- Generación de borradores en entornos con recursos mínimos: al requerir muy poca memoria, puede ejecutarse en portátiles y dispositivos de gama baja para pruebas offline.
- Evaluación de calidad de datos: el caso ilustra cómo resúmenes generados automáticamente y errores de segmentación (cortes en decimales como "33.8%") degradan el entrenamiento, útil como material de análisis de datasets.

## Benchmarks y rendimiento

Evaluación sobre 59 artículos reservados con decodificación greedy:

| Modelo | Exactamente 3 líneas | Solapamiento medio de palabras con el artículo | Palabras medias |
|---|---|---|---|
| Base (adaptador desactivado) | 1/59 (2%) | 0,75 | 48 |
| Base + este LoRA | 40/59 (68%) | 0,83 | 42 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La evaluación del autor se limita a métricas automáticas de formato y solapamiento, más lectura manual de algunas muestras.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo base de 135M parámetros en precisión completa ocupa menos de 1 GB, y el adaptador LoRA añade apenas unos megabytes.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también funciona en CPU y en Apple Silicon vía MPS (el autor entrenó en un M3 Pro).
- Cabe en cualquier GPU consumer, incluidos portátiles con gráfica integrada y dispositivos de gama baja.
- Opciones de despliegue: transformers con PEFT (método documentado), llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, y vLLM o TGI para el modelo base fusionado.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia muy baja en hardware consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct + este LoRA | 136,96M (2,44M entrenables) | No disponible | Resumen de 3 líneas de noticias financieras | research-learning-only | Hugging Face |
| SmolLM2-135M-Instruct (base) | 135M | No disponible | Generación de texto e instrucciones general | Apache 2.0 (según el modelo base) | Hugging Face |
| SmolLM2-360M-Instruct | 360M | No disponible | Generación de texto e instrucciones general | Apache 2.0 (según el modelo base) | Hugging Face |
| Modelos de resumen dedicados de mayor tamaño (por ejemplo, familia T5/BART) | Cientos de millones a miles de millones | No disponible | Resumen abstractivo | Variable | Hugging Face |

La comparación directa con alternativas de resumen específicas no está disponible en la información proporcionada; los datos de la tabla de modelos base proceden de conocimiento general y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Formato distinto de calidad: el adaptador aprende a producir tres líneas, pero a menudo elige detalles secundarios en lugar del punto principal y repite líneas para alcanzar las tres; el 32% de las salidas no tienen exactamente tres líneas.
- Mayor extractividad: el solapamiento con el artículo sube a 0,83, por lo que copia frases completas con más frecuencia que el modelo base.
- Datos de entrenamiento ruidosos: los resúmenes del dataset son generados automáticamente (algunos con alucinaciones) y el separador de frases del autor cortó en puntos decimales (por ejemplo, "33.8%" dividido en "33." y "8%"), generando objetivos corruptos.
- Copia de ruido web: el modelo puede reproducir fragmentos como "For all recommendations, click here".
- Datos antiguos: las noticias proceden aproximadamente de 2018-2020 (Moneycontrol y otras fuentes).
- Riesgo de alucinación numérica: al ser un modelo de 135M, puede inventar cifras; es obligatorio verificar contra la fuente.
- Evaluación limitada: la pérdida incluyó tokens del prompt, no se registró pérdida de validación y la evaluación combina métricas automáticas con lectura manual de pocas muestras.
- Licencia restrictiva: la licencia research-learning-only y la ausencia de licencia declarada en el dataset de entrenamiento impiden el uso comercial.
- Fuera de distribución: textos que no sean noticias financieras indias breves (opiniones, ensayos, conversación) producen copia de frases, repeticiones y ruptura del formato de tres líneas.
- No es asesoramiento financiero: proyecto educativo sin garantías de exactitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vigneash95/smollm2-135m-news-3line-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/kdave/Indian_Financial_News
- Librería PEFT: https://github.com/huggingface/peft
- Librería TRL: https://github.com/huggingface/trl
- Artículo de referencia encontrado en la búsqueda web (no relacionado con el modelo): https://money.usnews.com/investing/news/articles/2026-09-23/mcdonalds-to-create-tiered-loyalty-program-to-lure-repeat-visitors
