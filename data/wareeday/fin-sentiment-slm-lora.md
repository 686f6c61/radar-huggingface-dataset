# Wareeday/fin-sentiment-slm-lora

## Resumen

fin-sentiment-slm-lora es un adaptador LoRA de clasificación de sentimiento financiero desarrollado por el usuario Wareeday. Se construye sobre el modelo base unsloth/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.210 millones de parámetros de Meta, y se entrena con QLoRA (rango 16, alpha 32) mediante la librería Unsloth. El adaptador resuelve una tarea acotada: asignar una de tres etiquetas (Bearish, Bullish, Neutral) a noticias financieras en inglés.

El modelo es relevante por su enfoque de bajo coste: con una sola época de entrenamiento, 849 segundos de ejecución y un pico de memoria GPU de 9,38 GB, se obtiene una pérdida de evaluación final de 0,093. Esto lo hace accesible para equipos que quieran desplegar un clasificador de sentimiento de dominio específico sin reentrenar un modelo completo. El repositorio ocupa 0,1 GB y se distribuye como adaptador PEFT en formato safetensors, por lo que requiere cargar el modelo base por separado.

La ficha describe un artefacto de nicho, con 31 descargas y sin métricas de benchmarks publicadas. Su utilidad práctica depende de la calidad del dataset Wareeday/fin-sentiment-slm-data, del que solo se conoce el hash de contenido y la versión del commit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA |
| Parametros totales | 3.210 millones (modelo base); adaptador LoRA con r=16, alpha=32 (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens durante el entrenamiento (contexto nativo del modelo base no disponible en la información proporcionada) |
| Tipos de cuantizacion | QLoRA durante el entrenamiento; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Inglés (en) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre unsloth/Llama-3.2-3B-Instruct, un transformer decoder-only con atención causal estándar y 3.210 millones de parámetros. El entrenamiento utiliza QLoRA con rango 16 y alpha 32, lo que introduce matrices de baja dimensión en las capas del modelo base mientras este permanece cuantizado. La librería Unsloth optimiza el proceso de fine-tuning para reducir consumo de memoria y tiempo.

Los datos de entrenamiento provienen del dataset Wareeday/fin-sentiment-slm-data, fijado en el commit a57273285b18 con hash de contenido 643419625362b29e. Se realizó una sola época con tasa de aprendizaje 0,0002, batch efectivo de 8x2 y longitud de secuencia 512. El entrenamiento duró 849 segundos y alcanzó una pérdida de evaluación final de 0,093, con un pico de memoria GPU de 9,38 GB. No se documenta el número total de tokens, la composición del dataset ni si hubo RLHF o DPO; tampoco se mencionan innovaciones técnicas adicionales más allá del uso de Unsloth y QLoRA.

## Capacidades

- Clasificación de sentimiento financiero en tres clases: Bearish, Bullish y Neutral.
- Procesamiento de noticias financieras en inglés, con prompts de la familia llama3.
- Generación de texto subyacente heredada del modelo base Llama-3.2-3B-Instruct, aunque el adaptador está orientado a clasificación.
- Soporte de tool calling y function calling: no documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Análisis de sentimiento de titulares financieros: el adaptador clasifica titulares de prensa económica en Bearish, Bullish o Neutral, lo que permite alimentar paneles de seguimiento de mercado con señales agregadas por activo o sector.
- Filtrado de noticias para alertas de trading: integrado en un pipeline que consuma feeds RSS o APIs de noticias, el modelo etiqueta cada artículo y dispara alertas cuando el sentimiento es claramente negativo o positivo.
- Enriquecimiento de datasets de investigación: investigadores pueden etiquetar corpus históricos de noticias financieras para estudiar la relación entre sentimiento mediático y movimientos de precios.
- Monitorización de reputación de empresas cotizadas: el clasificador permite agregar el tono de la cobertura periodística sobre una compañía a lo largo del tiempo y detectar cambios de tendencia.
- Preprocesamiento para modelos de forecasting: las etiquetas de sentimiento pueden incorporarse como features categóricas en modelos de predicción de volatilidad o retorno.
- Moderación y curaduría de contenido en plataformas financieras: el adaptador ayuda a clasificar y organizar grandes volúmenes de noticias y comentarios según su orientación de mercado.
- Evaluación comparativa de fuentes: al aplicar el mismo clasificador a distintos medios, se pueden comparar sesgos de cobertura y tono editorial de forma cuantitativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la pérdida de evaluación final de 0,093 tras una época de entrenamiento, que no es directamente comparable con métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en sí ocupa una fracción pequeña de los 0,1 GB del repositorio; el modelo base de 3.210 millones de parámetros requiere aproximadamente 6,4 GB en FP16 y alrededor de 2-3 GB en cuantización de 4 bits, aunque estas cifras no se detallan en la información proporcionada.
- GPU recomendadas: el entrenamiento se realizó con un pico de 9,38 GB de memoria GPU, compatible con GPUs de gama alta de consumo como RTX 3090 o RTX 4090; para inferencia, cualquier GPU con al menos 8 GB de VRAM en FP16 o 4 GB en 4 bits es suficiente.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: PEFT con Transformers, vLLM, llama.cpp (tras conversión a GGUF), Ollama y TGI, aunque la combinación específica con el adaptador no está documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fin-sentiment-slm-lora (este) | 3.210 M (base) + LoRA | 512 en entrenamiento | Clasificación de sentimiento financiero | llama3.2 | Hugging Face |
| FinBERT | ~110 M | 512 | Clasificación de sentimiento financiero | Apache 2.0 | Hugging Face |
| Llama-3.2-3B-Instruct (base) | 3.210 M | No disponible | Generación general e instrucciones | llama3.2 | Hugging Face |
| Modelos de sentimiento financiero especializados | Variable | Variable | Clasificación de sentimiento | Variable | Hugging Face |

La comparación con FinBERT es la más directa por dominio y tarea, aunque FinBERT es un modelo encoder-only mucho más pequeño y con licencia permisiva. Frente al modelo base, este adaptador sacrifica generalidad a cambio de especialización en una tarea concreta. No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un dataset de noticias financieras en inglés, puede heredar sesgos de las fuentes originales.
- Riesgo de alucinación: aunque la tarea es de clasificación, el modelo base generativo puede producir etiquetas fuera del conjunto esperado si no se restringe la decodificación.
- Limitaciones de contexto: el entrenamiento usó secuencias de 512 tokens, por lo que textos más largos pueden truncarse y perder información relevante.
- Limitaciones de idioma: solo se declara soporte para inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere cumplir la Llama 3.2 Community License, incluida la atribución y las restricciones de uso aceptable.
- Caveats para producción: no se han publicado métricas de precisión, recall ni F1; la pérdida de 0,093 no garantiza un rendimiento equilibrado entre clases. Además, el adaptador requiere cargar el modelo base, lo que añade complejidad de despliegue y consumo de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/Wareeday/fin-sentiment-slm-lora
- Dataset: https://huggingface.co/datasets/Wareeday/fin-sentiment-slm-data
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
