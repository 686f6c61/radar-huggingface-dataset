# Sachin0496as/distilbert-finance-sentiment

## Resumen

Distilbert-finance-sentiment es un clasificador de sentimiento financero basado en DistilBERT, desarrollado por el usuario Sachin0496as y publicado en Hugging Face en diciembre de 2026. El modelo se ajustó (fine-tuning) a partir de distilbert-base-uncased sobre 12.000 titulares sintéticos de prensa económica generados a partir de plantillas, y se presenta explícitamente como un estudio de caso sobre concept drift: muestra cómo el rendimiento de un clasificador desplegado se derrumba cuando el lenguaje del dominio cambia con el tiempo.

Su relevancia no está en el rendimiento en producción, sino en lo que demuestra: el modelo alcanza un 100 % de accuracy en el conjunto de test pre-drift (in-distribution), pero cae al 50,3 % en el post-drift, tras seis meses de cambios lingüísticos simulados (jerga de inversores minoristas, polarización de etiquetas, cambio sectorial y sarcasmo). Es útil para investigadores que necesitan un artefacto reproducible y ligero para ilustrar, docencia o demos sobre deriva de datos en NLP financiero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder) para clasificación de texto |
| Parametros totales | 66.955.779 (66,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (longitud máxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | INT8 (build ONNX cuantizado en `onnx/model_quantized.onnx`) |
| Idiomas soportados | no disponible (entrenado con titulares en inglés, estilo mercado indio, con símbolos de rupia) |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX (incluye versión cuantizada) |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un encoder transformer de 6 capas y unos 67 millones de parámetros destilado de BERT-base. Sobre él se realizó un fine-tuning clásico de clasificación con tres etiquetas: `bearish` (0), `neutral` (1) y `bullish` (2). Los hiperparámetros publicados son: 3 épocas, learning rate 5e-5, batch de 64, longitud máxima de secuencia de 64 tokens con dynamic padding, entrenado en hardware Apple MPS.

El dato de entrenamiento es la parte más notable: solo se usó el split pre-drift del dataset sintético synthetic-finance-sentiment-drift (12.000 titulares de negocio generados por plantillas), replicando un escenario realista de despliegue donde el modelo se entrena con datos de un periodo y el mundo cambia después. No hay información sobre RLHF ni DPO (no aplican a este tipo de modelo). El dataset post-drift incorpora cambios simulados de seis meses: jerga de trading minorista, polarización de etiquetas, cambio de sectores dominantes y titulares sarcásticos.

## Capacidades

- Clasificación de sentimiento en titulares financieros en tres clases: bullish, neutral y bearish.
- Compatible con el pipeline `text-classification` de transformers (Python) y con transformers.js para ejecución en el navegador vía ONNX cuantizado.
- Compatible con text-embeddings-inference y endpoints de inferencia de Hugging Face (endpoints_compatible).
- Diseñado como artefacto didáctico para estudiar y visualizar concept drift en clasificadores de texto.
- No soporta generación de texto, razonamiento, código ni capacidades multimodales; no hay información sobre tool calling.

## Casos de uso

- Docencia y formación en MLOps: sirve como ejemplo reproducible para explicar el concept drift en producción; se puede mostrar en clase cómo un modelo con accuracy perfecta en test cae al 50 % cuando cambia el lenguaje.
- Demostraciones en el navegador: gracias a la versión ONNX int8 y a transformers.js, se puede desplegar sin backend ni GPU, ideal para visualizaciones interactivas del gap de rendimiento.
- Investigación en detección de deriva: puede usarse como modelo base o punto de comparación al desarrollar métodos de monitoring, detección de drift o reentrenamiento incremental.
- Prototipado de pipelines de clasificación de texto: su tamaño reducido (67 M de parámetros, repo de 0,3 GB) lo hace adecuado para probar integraciones de inferencia con bajo coste.
- Benchmarking de hardware ligero: al ser un encoder pequeño cuantizado, es útil para medir latencia de clasificación en CPU, portátiles o dispositivos modestos.
- Estudio de robustez frente a sarcasmo y jerga emergente: el subset post-drift con sarcasmo (52,9 % de accuracy) permite analizar fallos concretos de los clasificadores de sentimiento.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Test | Accuracy | Baseline mayoritario |
|---|---|---|
| test_pre_drift (in-distribution) | 100,0 % | 35,3 % |
| test_post_drift (regimen con drift) | 50,3 % | 41,9 % |
| Subset post-drift con sarcasmo | 52,9 % | — |

El propio autor advierte que el 100 % en pre-drift refleja la facilidad de aprender plantillas sintéticas, no rendimiento en el mundo real; el dato relevante es el gap de 49,7 puntos de accuracy entre ambos regímenes.

## Requisitos de hardware

- VRAM para inferencia: mínima; con 67 M de parámetros en FP32 ocupa aproximadamente 270 MB, y menos de 100 MB en INT8 (ONNX). Cabe sobradamente en cualquier GPU moderna o funciona directamente en CPU.
- GPU recomendadas: no requiere GPU para inferencia; el entrenamiento se realizó en Apple MPS (portátiles Apple Silicon).
- Consumer GPUs: totalmente viable en cualquier GPU doméstica; también es ejecutable en CPU y en el navegador mediante transformers.js con la build ONNX q8.
- Despliegue: transformers (pipeline de text-classification), transformers.js, ONNX Runtime, text-embeddings-inference y Hugging Face Endpoints. No hay evidencia de soporte específico para vLLM, TGI, llama.cpp u Ollama (son herramientas orientadas a modelos generativos).
- Latencia y throughput: no disponible; al ser un encoder de 6 capas con secuencias de 64 tokens, la latencia esperada por predicción es de milisegundos en CPU moderno, pero no hay medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Datos | Licencia |
|---|---|---|---|---|
| distilbert-finance-sentiment | 66,9 M | Sentimiento financiero (3 clases) | Sintético, 12.000 titulares (pre-drift) | MIT |
| distilbert-base-uncased (base) | 66,9 M | Modelo base sin ajustar | Preentrenamiento genérico | Apache 2.0 |
| finbert (ProsusAI/financial-expression, FinBERT) | ~110 M | Sentimiento financiero | Titulares financieros reales (Financial PhraseBank y similares) | no disponible |

Distilbert-finance-sentiment destaca por ser más ligero que FinBERT y por su licencia MIT permisiva, pero a diferencia de FinBERT no está entrenado con datos reales de mercado, lo que limita su uso práctico frente a alternativas entrenadas con corpus financieros reales.

## Limitaciones y advertencias

- Los datos de entrenamiento y evaluación son 100 % sintéticos y generados por plantillas; el 100 % de accuracy en pre-drift no predice rendimiento con titulares reales.
- Entrenado y evaluado solo con el régimen pre-drift: su rendimiento degrada drásticamente ante lenguaje real o cambiante (gap de 49,7 puntos documentado por el propio autor).
- No entrenado ni evaluado con noticias reales de mercado; el autor advierte explícitamente de no usarlo para decisiones de trading reales.
- Empresas y tickers ficticios; el vocabulario está orientado al estilo del mercado indio (símbolos Rs), lo que puede reducir la transferencia a otros mercados.
- Longitud de contexto muy corta (64 tokens), pensada para titulares: no apto para documentos largos.
- Idiomas soportados no documentados formalmente; el contenido es en inglés.
- Riesgo de sesgo: al derivar de plantillas sintéticas, cualquier uso fuera del dominio del dataset no está caracterizado; no hay auditoría de sesgos publicada.
- Métricas no verificadas de forma independiente (verified: false en el model-index); el modelo tiene 0 descargas y 0 likes, sin adopción comunitaria conocida.
- Sin restricciones de licencia para uso comercial (MIT), pero las advertencias de uso del autor siguen aplicando.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sachin0496as/distilbert-finance-sentiment
- Dataset: https://huggingface.co/datasets/Sachin0496as/synthetic-finance-sentiment-drift
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Sachin0496as/finance-sentiment-drift-demo
- GitHub del autor: https://github.com/Sachin0496
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
