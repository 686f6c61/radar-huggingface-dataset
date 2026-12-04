# subin/twitter-roberta-finance-head-lora

## Resumen

twitter-roberta-finance-head-lora es un adaptador LoRA de tipo PEFT para clasificación de texto, construido sobre el modelo base cardiffnlp/twitter-roberta-base-sentiment-latest. Lo desarrolla el usuario subin y su propósito es especializar un clasificador de sentimiento generalista de Twitter en el dominio financiero, concretamente sobre titulares y noticias de mercados. El adaptador se entrena sobre el dataset zeroshot/twitter-financial-news-sentiment, remapeando las etiquetas originales bearish/bullish a negative/positive para mantener el esquema de tres clases del modelo base (negative, neutral, positive).

El modelo base es un RoBERTa base (arquitectura transformer encoder con aproximadamente 125 millones de parámetros) preentrenado sobre corpus de Twitter, por lo que su dominio natural son textos cortos, informales y ruidosos. El adaptador añade módulos LoRA de rango 8 y alpha 16 sobre las proyecciones query y value de la atención, así como sobre las dos capas lineales de la cabeza de clasificación (classifier.dense y classifier.out_proj), lo que permite ajustar tanto la representación como el clasificador sin modificar los pesos originales.

Su relevancia es acotada pero práctica: demuestra que un ajuste LoRA ligero (2 épocas, 9.543 filas de entrenamiento, batch 32) eleva la accuracy de validación del 70,3% al 88,6% sobre 2.388 filas, es decir, casi 18 puntos porcentuales. Es un ejemplo de especialización de dominio barata y reproducible para análisis de sentimiento financiero en redes sociales, con un repo de tamano prácticamente nulo (0,0 GB) y licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre RoBERTa base; adaptador en query, value, classifier.dense y classifier.out_proj |
| Parametros totales | No disponible (adaptador LoRA con r=8, alpha=16; el modelo base ronda los 125 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base RoBERTa, típicamente 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el base admite cuantizacion estándar de transformers) |
| Idiomas soportados | No disponible (el modelo base está orientado a inglés en Twitter) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre cardiffnlp/twitter-roberta-base-sentiment-latest, un transformer encoder de tipo RoBERTa entrenado sobre datos de Twitter para clasificación de sentimiento en tres clases. Los módulos LoRA se insertan en las proyecciones query y value de la atención y, de forma menos habitual, en las dos capas lineales de la cabeza de clasificación. El autor indica explícitamente que la cabeza no se guarda mediante modules_to_save, de modo que el adaptador ejerce LoRA también sobre classifier.dense y classifier.out_proj, ajustando la frontera de decisión además de la representación.

El entrenamiento se realizó sobre el dataset zeroshot/twitter-financial-news-sentiment, con las etiquetas bearish y bullish remapeadas a negative y positive respectivamente para conservar el esquema del modelo base. Se ejecutaron 2 épocas sobre 9.543 filas de entrenamiento, con batch de 32, optimizador AdamW, learning rate 5e-4 y dropout de 0,1. No se documenta el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO, que no aplican en un clasificador de este tipo.

## Capacidades

- Clasificación de sentimiento en tres clases (negative, neutral, positive) sobre textos cortos de temática financiera.
- Especialización en titulares y noticias de mercados, incluyendo la distinción entre sentimiento bajista y alcista mapeada a las clases negativa y positiva.
- Adaptación de dominio sobre un clasificador de Twitter ya existente, lo que permite reutilizar la comprensión del lenguaje informal del modelo base.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente: es un clasificador discriminativo.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües no documentadas; el modelo base está orientado al inglés.

## Casos de uso

- Análisis de sentimiento de titulares financieros en tiempo real: el adaptador clasifica cada titular en negative, neutral o positive, y su accuracy de validación del 88,6% lo hace adecuado para alimentar paneles de monitorización de noticias de mercados.
- Filtrado y priorización de alertas: en un pipeline de noticias, se puede usar para marcar titulares con sentimiento negativo fuerte y enrutarlos a analistas o a sistemas de alerta, reduciendo el ruido manual.
- Señales auxiliares para estrategias cuantitativas: agregando la distribución de sentimiento por activo o sector a lo largo del día, se obtienen features de texto para modelos de trading o de riesgo.
- Monitorización de reputación de empresas cotizadas: clasificar menciones y noticias sobre una compañía concreta para detectar cambios de tono antes de que se reflejen en precios.
- Enriquecimiento de datasets financieros: etiquetar automáticamente grandes volúmenes de tuits y titulares para construir corpus anotados o para validar anotaciones humanas en proyectos de investigación.
- Prototipado rápido y bajo coste: al ser un adaptador LoRA de tamano mínimo, se puede desplegar en CPU o en una GPU consumer para pruebas de concepto de análisis de sentimiento financiero sin infraestructura pesada.

## Benchmarks y rendimiento

| Modelo | Accuracy de validación (2.388 filas) |
|---|---|
| Modelo base (cardiffnlp/twitter-roberta-base-sentiment-latest) | 70,3% |
| Con este adaptador LoRA | 88,6% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa prácticamente nada (repo de 0,0 GB); el coste real lo determina el modelo base RoBERTa de aproximadamente 125 M de parámetros.
- Inferencia en CPU viable para lotes pequenos o moderados, dado el tamano reducido del modelo base.
- VRAM estimada: en fp32, en torno a 0,5 GB para los pesos; en fp16, alrededor de 0,25 GB, más memoria para activaciones y batch.
- Cabe holgadamente en cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) e incluso en entornos sin GPU dedicada.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, y exportación a ONNX o a formatos de inferencia ligeros; no se documenta soporte específico para vLLM, TGI o llama.cpp, que están orientados a modelos generativos.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| subin/twitter-roberta-finance-head-lora | Adaptador LoRA sobre RoBERTa base (~125 M) | No disponible | 88,6% accuracy en validación del dataset financiero | cc-by-4.0 | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ~125 M | No disponible | 70,3% accuracy en la misma validación | No disponible en la información | Hugging Face |
| FinBERT (ProsusAI/finbert) | ~110 M (BERT base) | No disponible | No disponible en la información | No disponible en la información | Hugging Face |

La comparación directa con FinBERT u otros clasificadores financieros no puede establecerse con datos de esta ficha, ya que no se aportan resultados homogéneos. La única comparación verificable es contra el modelo base, donde el adaptador mejora 18,3 puntos porcentuales de accuracy.

## Limitaciones y advertencias

- El adaptador se evaluó únicamente sobre el conjunto de validación del mismo dataset de entrenamiento (zeroshot/twitter-financial-news-sentiment); no hay evidencia de generalización a otros dominios o fuentes.
- Riesgo de sobreajuste al estilo y vocabulario de ese dataset concreto; el rendimiento puede degradarse en titulares de otras fuentes, idiomas o registros.
- El remapeo de bearish a negative y bullish a positive simplifica la semántica financiera y puede perder matices (por ejemplo, sentimiento negativo no equivale necesariamente a movimiento bajista del precio).
- El modelo base está orientado a inglés y a texto de Twitter; no se documentan capacidades multilingües.
- Al ser un clasificador, puede heredar sesgos del corpus de Twitter y del dataset financiero, incluyendo sesgos de cobertura hacia empresas o sectores sobrerrepresentados.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene verificar la licencia del modelo base y del dataset de entrenamiento antes de un despliegue en producción.
- No se documentan métricas por clase (precisión, recall, F1) ni matrices de confusión, por lo que el 88,6% de accuracy puede ocultar desequilibrios entre clases.
- El repo no incluye información sobre el proceso de tokenización, la longitud máxima de entrada ni el preprocesado aplicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/subin/twitter-roberta-finance-head-lora
- Modelo base: https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest
- Dataset de entrenamiento: https://huggingface.co/datasets/zeroshot/twitter-financial-news-sentiment
