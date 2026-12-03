# permissive-models/multilingual-financial-sentiment-small

## Resumen

`multilingual-financial-sentiment-small` es un modelo de clasificación de texto especializado en análisis de sentimiento financiero multilingüe, desarrollado por el colectivo `permissive-models`. Se trata de un fine-tuning del encoder `jhu-clsp/mmBERT-small` (arquitectura ModernBERT) sobre datos de sentimiento financiero, y resuelve el problema de clasificar comunicados corporativos, noticias y anuncios financieros en ocho idiomas (en, de, fr, es, it, pt, nl, ja) con una única cabeza de clasificación.

El modelo es relevante porque se posiciona como alternativa ligera y permisiva (licencia Apache 2.0) a FinBERT y otros clasificadores financieros monolingües, con solo 140,6 millones de parámetros y pesos disponibles tanto en `safetensors` como en `onnx`, lo que facilita su despliegue en CPU y en entornos de producción con latencia baja.

Con 96 descargas y una fecha de creación de noviembre de 2026, es un modelo reciente y de nicho, pensado para pipelines de análisis de noticias financieras y monitorización de comunicados regulatorios donde se necesita cobertura multilingüe sin recurrir a un LLM generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tuning de `jhu-clsp/mmBERT-small` |
| Parametros totales | 140.642.691 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors y ONNX; cuantizaciones no documentadas) |
| Idiomas soportados | en, de, fr, es, it, pt, nl, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Tarea | text-classification (sentimiento financiero) |
| Tamano del repositorio | 3.4 GB |
| Dataset de entrenamiento | `zeroshot/twitter-financial-news-sentiment` (declarado) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder de la familia ModernBERT orientado a multilingüismo y eficiencia, y se afina como clasificador de secuencias para la tarea de sentimiento financiero. Al ser un encoder bidireccional y no un modelo generativo, su uso está restringido a clasificación (no genera texto ni soporta tool calling).

La model card declara el dataset `zeroshot/twitter-financial-news-sentiment` como fuente de entrenamiento, aunque los benchmarks se evalúan sobre "real company announcements" en siete idiomas, etiquetados por dos modelos open-weight que también participaron en el etiquetado de los datos de entrenamiento. El autor advierte explícitamente que este conjunto de evaluación "favorece a este modelo", lo que introduce un sesgo de circularidad en las métricas. No se documentan el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF/DPO (no aplicable en un encoder de clasificación).

## Capacidades

- Clasificación de sentimiento financiero (positivo, negativo, neutral) sobre textos corporativos y noticias.
- Cobertura multilingüe en ocho idiomas: inglés, alemán, francés, español, italiano, portugués, neerlandés y japonés.
- Procesamiento de comunicados de empresas, titulares de prensa financiera y anuncios regulatorios.
- Inferencia eficiente en CPU y GPU gracias a su tamaño reducido (140,6 M de parámetros) y a la exportación ONNX.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso (es un encoder de clasificación).
- No dispone de modo "thinking", visión ni audio.

## Casos de uso

- Monitorización de comunicados regulatorios: clasificar en tiempo real los anuncios de resultados y hechos relevantes de empresas cotizadas en varios mercados europeos, usando las etiquetas de sentimiento para priorizar alertas en un sistema de vigilancia.
- Análisis de sentimiento de noticias financieras multilingües: procesar titulares y cuerpos de noticias en en, de, fr, es, it, pt, nl y ja para alimentar un indicador agregado de sentimiento de mercado por región.
- Filtrado previo en pipelines de research cuantitativo: etiquetar grandes volúmenes de documentos (miles por hora en CPU con ONNX) antes de pasarlos a un LLM generativo, reduciendo coste computacional.
- Enrutamiento de alertas en mesas de trading: clasificar comunicados entrantes y dirigir los de sentimiento negativo a revisión humana inmediata.
- Análisis de cartera y reporting ESG: evaluar el tono de los informes anuales y comunicados de las participadas para detectar deterioro reputacional o financiero.
- Extracción de señal en datasets históricos: etiquetar corpus retrospectivos de anuncios corporativos para construir series temporales de sentimiento y correlacionarlas con precios.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados; los conjuntos "real company announcements" favorecen al modelo según el propio autor):

| Conjunto de evaluacion | Accuracy | Macro F1 |
|---|---|---|
| Real company announcements, 7 idiomas | 0,9273 | 0,9175 |
| Real company announcements (de) | 0,9295 | 0,9212 |
| Real company announcements (en) | 0,9194 | 0,9115 |
| Real company announcements (es) | 0,9591 | 0,8765 |
| Real company announcements (fr) | 0,9084 | 0,9005 |
| Real company announcements (it) | 0,9498 | 0,9217 |
| Real company announcements (nl) | 0,9167 | 0,9117 |
| Real company announcements (pt) | 0,9308 | 0,8806 |
| Kenpache financial-sentiment-eval-7lang (global) | 0,8147 | 0,8151 |
| Kenpache financial-sentiment-eval-7lang (en) | 0,8000 | 0,7981 |
| Kenpache financial-sentiment-eval-7lang (de) | 0,8000 | 0,7994 |
| Kenpache financial-sentiment-eval-7lang (es) | 0,8519 | 0,8431 |
| Kenpache financial-sentiment-eval-7lang (fr) | 0,7575 | 0,7560 |
| Kenpache financial-sentiment-eval-7lang (ja) | no disponible (truncado en la informacion) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB (140,6 M de parámetros × 4 bytes); en fp16, unos 0,3 GB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes; para uso individual, cualquier RTX con al menos 2 GB de VRAM.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (pesos ONNX incluidos), Text Embeddings Inference (tag `text-embeddings-inference`), y endpoints compatibles (`endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en CPU con ONNX, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| multilingual-financial-sentiment-small | 140,6 M | no disponible | 8 | Apache 2.0 | Fine-tuning de mmBERT-small; pesos ONNX y safetensors |
| FinBERT (ProsusAI) | ~110 M | 512 tokens | en | Apache 2.0 | Clasificador financiero monolingüe en inglés, muy extendido |
| `jhu-clsp/mmBERT-small` (base) | ~140 M | no disponible | multilingüe | no disponible | Encoder base sin fine-tuning financiero |
| Modelos FinBERT multilingües de la comunidad | variable | variable | variable | variable | No disponible comparativa directa verificada |

No se dispone de resultados de benchmarks comparativos directos con FinBERT u otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks "real company announcements" están etiquetados por modelos que también participaron en el etiquetado del entrenamiento, por lo que el autor reconoce que favorecen al modelo; tómense como cota superior, no como rendimiento real.
- El modelo es un clasificador, no un generador: no puede explicar sus decisiones ni producir texto.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, irónicos o con jerga financiera específica de mercado.
- Cobertura limitada a ocho idiomas; no se documenta el rendimiento en otros idiomas ni en dominios distintos al financiero.
- El dataset de entrenamiento declarado (`zeroshot/twitter-financial-news-sentiment`) es de titulares de Twitter, lo que puede introducir sesgo de dominio frente a comunicados corporativos formales.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento subyacentes.
- No se documentan sesgos demográficos, geográficos ni de sector; se recomienda evaluar en el dominio concreto de despliegue antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/permissive-models/multilingual-financial-sentiment-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de entrenamiento declarado: https://huggingface.co/datasets/zeroshot/twitter-financial-news-sentiment
- Dataset de evaluación: https://huggingface.co/datasets/Kenpache/financial-sentiment-eval-7lang
