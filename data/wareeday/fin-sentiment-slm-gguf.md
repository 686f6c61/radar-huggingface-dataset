# Wareeday/fin-sentiment-slm-gguf

## Resumen

fin-sentiment-slm v1.0.0 es un modelo de clasificación de texto especializado en sentimiento de noticias financieras, desarrollado por el usuario Wareeday. Se trata de un ajuste fino (fine-tuning) mediante QLoRA del modelo base unsloth/Llama-3.2-3B-Instruct, orientado a etiquetar fragmentos de noticias financieras en tres categorías: Bearish (bajista), Bullish (alcista) y Neutral. El modelo se distribuye en formato GGUF, lo que facilita su despliegue en entornos de inferencia local como Ollama o llama.cpp.

El modelo resuelve un problema concreto y acotado: la clasificación automática de sentimiento en el dominio financiero, una tarea habitual en sistemas de análisis de mercado, agregadores de noticias y pipelines de trading algorítmico. Al partir de un modelo de 3.212.749.888 parámetros (aproximadamente 3,2 mil millones), ofrece un equilibrio entre capacidad y requisitos de hardware moderados, lo que permite ejecutarlo en GPUs de consumo.

La relevancia actual del modelo radica en su especialización de dominio y en su empaquetado en GGUF, que reduce la fricción de despliegue. No obstante, se trata de un modelo con un historial de uso muy limitado (274 descargas y 1 like en el momento de la consulta) y con información pública escasa sobre evaluación, idiomas soportados y benchmarks, lo que condiciona su adopción en producción sin una validación adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con seq_len=512) |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | GGUF |
| Tamano del repo | 2,0 GB |
| Pipeline | text-classification |
| Modelo base | unsloth/Llama-3.2-3B-Instruct |
| Dataset de entrenamiento | Wareeday/fin-sentiment-slm-data (hash 643419625362b29e) |
| Etiquetas de salida | Bearish, Bullish, Neutral |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, un modelo de aproximadamente 3,2 mil millones de parámetros. Sobre esta base se aplicó un ajuste fino supervisado mediante QLoRA con rango r=16 y alpha=32, utilizando la librería Unsloth para optimizar el entrenamiento. El entrenamiento se realizó durante 1,0 época, con una tasa de aprendizaje de 0,0002, batch efectivo de 8x2, longitud de secuencia de 512 tokens y un tiempo total de ejecución de 849 segundos. La pérdida de evaluación final reportada es de 0,093 y el pico de memoria GPU durante el entrenamiento fue de 9,38 GB.

El dataset de entrenamiento es Wareeday/fin-sentiment-slm-data, con un hash de contenido 643419625362b29e y una revisión concreta (a57273285b18). La familia de prompts utilizada es `llama3`, según se indica en la referencia al módulo `dslm/prompts.py`. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO posteriores al ajuste supervisado. La innovación técnica principal es el uso de QLoRA con Unsloth para adaptar un modelo instructivo general a una tarea de clasificación de dominio específico con recursos computacionales reducidos.

## Capacidades

- Clasificación de sentimiento financiero en tres clases: Bearish, Bullish y Neutral.
- Procesamiento de texto de noticias financieras en fragmentos de hasta 512 tokens (longitud de secuencia de entrenamiento).
- Generación de texto y razonamiento general heredados del modelo base Llama 3.2 3B Instruct (aunque el ajuste está orientado a clasificación).
- Soporte de conversación multi-turno heredado del modelo base (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponible (los idiomas no están declarados en la model card).
- Tool calling / function calling: no disponible (no se documenta en la información proporcionada).
- Modo thinking: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Análisis de sentimiento de noticias financieras en tiempo real: el modelo puede clasificar titulares y cuerpos de noticias en Bearish, Bullish o Neutral, integrándose en un pipeline que consuma fuentes RSS o APIs de noticias y agregue el sentimiento por activo o sector.
- Señales auxiliares para trading algorítmico: las etiquetas de sentimiento pueden incorporarse como features en modelos cuantitativos o como filtros de riesgo, dado que el modelo está especializado en el dominio financiero y se ejecuta con requisitos de hardware moderados.
- Monitorización de reputación de empresas cotizadas: clasificación de menciones en prensa económica para detectar cambios de tono (de Neutral a Bearish, por ejemplo) y alertar a equipos de comunicación o análisis.
- Enriquecimiento de bases de datos de noticias: etiquetado masivo retrospectivo de corpus históricos de noticias financieras para construir series temporales de sentimiento y estudiar su correlación con movimientos de precio.
- Filtrado previo en sistemas de alertas: descarte o priorización de noticias irrelevantes o neutrales antes de enviarlas a analistas humanos, reduciendo el volumen de revisión manual.
- Prototipado rápido en local: gracias al formato GGUF y a su tamaño de 2,0 GB, el modelo puede desplegarse en estaciones de trabajo con GPU de consumo para validar hipótesis de producto sin infraestructura cloud.
- Clasificación por lotes en pipelines de CI/CD de datos: integración en tareas programadas que procesen lotes de documentos financieros y generen informes de sentimiento agregado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento: final_eval_loss=0.093, train_runtime_s=849 y peak_gpu_mem_gb=9.38. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de evaluación específica de clasificación de sentimiento (accuracy, F1, matriz de confusión) sobre un conjunto de test independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 2,0 GB, lo que sugiere cuantizaciones de 4-5 bits; la VRAM necesaria rondará entre 2,5 y 4 GB para el modelo cuantizado, más el overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones agresivas; RTX 3060, RTX 4060, RTX 4090 para mayor throughput; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y GPUs integradas con suficiente memoria unificada (por ejemplo, Apple Silicon).
- Opciones de despliegue: Ollama (etiqueta explícita en el repo), llama.cpp, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles. El entrenamiento se completó en 849 segundos con un pico de 9,38 GB de VRAM, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Wareeday/fin-sentiment-slm-gguf | 3,21 B | no disponible (entrenado a 512) | GGUF | llama3.2 | Clasificación de sentimiento financiero |
| unsloth/Llama-3.2-3B-Instruct | 3,21 B | 128 K (modelo base Llama 3.2) | safetensors, GGUF | llama3.2 | Instrucciones generales |
| FinBERT | ~110 M | 512 | safetensors | Apache 2.0 (variantes) | Clasificación de sentimiento financiero |
| Modelos de sentimiento financiero basados en Llama 3.1 8B | ~8 B | 128 K | safetensors, GGUF | llama3.1 | Clasificación de sentimiento financiero |

La comparativa con FinBERT es la más directa en cuanto a tarea: FinBERT es mucho más pequeño (~110 M de parámetros) y está específicamente preentrenado en corpus financiero, mientras que fin-sentiment-slm parte de un modelo general de 3,2 B y se ajusta con QLoRA. No se dispone de datos de rendimiento comparativo entre ambos. Frente a su modelo base, fin-sentiment-slm pierde la orientación generalista y gana especialización, a costa de un contexto de entrenamiento mucho menor (512 tokens frente a los 128 K del base).

## Limitaciones y advertencias

- Información pública muy escasa: la model card no documenta idiomas, benchmarks, cuantizaciones concretas ni evaluación independiente, lo que impide validar su calidad antes de usarlo en producción.
- Riesgo de alucinación: aunque la tarea es de clasificación, el modelo es un transformer generativo y podría producir salidas no conformes a las tres etiquetas esperadas si no se restringe la decodificación.
- Sesgos conocidos: no documentados; al derivar de Llama 3.2, puede heredar sesgos del modelo base y del dataset financiero utilizado, cuya composición no se detalla.
- Limitación de contexto: el entrenamiento usó seq_len=512, por lo que fragmentos más largos pueden degradar la clasificación o requerir truncamiento.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere cumplir la política de Llama 3.2; es necesario revisar los términos antes de un despliegue comercial.
- Historial de uso limitado: 274 descargas y 1 like, sin comunidad ni issues documentados, lo que reduce la confianza en su robustez.
- Sin garantías de calibración: no se reportan métricas de precisión, recall ni F1 por clase, por lo que el umbral de decisión y la fiabilidad de las etiquetas no están validados.
- Fecha de creación futura (2026-12-10) en los metadatos, lo que puede indicar inconsistencias en el registro del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Wareeday/fin-sentiment-slm-gguf
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Dataset: https://huggingface.co/datasets/Wareeday/fin-sentiment-slm-data
- Unsloth: https://github.com/unslothai/unsloth
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggerganov/llama.cpp
