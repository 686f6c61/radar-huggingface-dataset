# ROUL34/finance-headline-sentiment

## Resumen

`ROUL34/finance-headline-sentiment` es un modelo de clasificacion de sentimiento financiero publicado por el usuario ROUL34 en Hugging Face. No es un modelo generativo ni una red neuronal profunda: se trata de un pipeline clasico de `scikit-learn` que combina vectorizacion TF-IDF con regresion logistica, serializado en formato `joblib`. Su tarea concreta es asignar una de tres etiquetas (0 bearish, 1 bullish, 2 neutral) a titulares financieros cortos en ingles.

El modelo se reentrena mensualmente mediante GitHub Actions en el proyecto markets-lab, con ultimo entrenamiento el 2026-12-02. El autor reporta una precision de validacion de 0,811 y un macro F1 de 0,754 sobre el dataset `zeroshot/twitter-financial-news-sentiment`. Su relevancia practica radica en que ofrece una linea base ligera (repo de 0,0 GB, licencia MIT) para tareas de analisis de sentimiento en noticias financieras, ejecutable en CPU sin dependencias de GPU.

Al no disponer de ficha de modelo en el pipeline de Hugging Face ni de idiomas declarados, la informacion disponible se limita a la model card y a los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF + regresion logistica (scikit-learn) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada limitada a titulares cortos en ingles) |
| Tipos de cuantizacion | no disponible (no aplica; modelo clasico en joblib) |
| Idiomas soportados | ingles (solo titulares cortos, segun la model card) |
| Licencia | MIT |
| Formato de pesos | joblib (scikit-learn) |

## Arquitectura y entrenamiento

El modelo sigue el patron clasico de procesamiento de lenguaje natural supervisado: extraccion de caracteristicas mediante TF-IDF y clasificacion con regresion logistica multiclase. No emplea transformers, atencion ni representaciones contextuales; cada titular se representa como un vector disperso de frecuencias ponderadas y se clasifica de forma independiente.

El entrenamiento se realiza sobre el dataset `zeroshot/twitter-financial-news-sentiment`, con tres clases (bearish, bullish, neutral). El proceso se automatiza con GitHub Actions y se ejecuta con periodicidad mensual en el proyecto markets-lab, siendo el ultimo entrenamiento el 2026-12-02. No se documentan en la informacion disponible el numero de tokens, la composicion exacta del dataset, ni el uso de tecnicas de ajuste como RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Clasificacion de sentimiento financiero en tres clases: bearish (0), bullish (1) y neutral (2).
- Procesamiento de titulares cortos en ingles, segun la model card.
- Inferencia en CPU con baja latencia al tratarse de un pipeline de scikit-learn.
- Serializacion en joblib para carga directa con `sklearn`/`joblib`.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues declaradas.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Monitorizacion de titulares en tiempo real: el modelo puede clasificar cada titular entrante de un feed RSS o API de noticias en bearish, bullish o neutral, permitiendo construir indicadores agregados de sentimiento de mercado por franja horaria.
- Filtrado previo en pipelines de analisis: al ser un modelo ligero en CPU, puede actuar como primera etapa para descartar titulares neutrales antes de enviar el resto a modelos generativos mas costosos.
- Backtesting de estrategias cuantitativas: permite etiquetar historicamente titulares financieros y correlacionar el sentimiento agregado con movimientos de precio en estudios retrospectivos.
- Alertas operativas: integrado en un sistema de alertas, puede disparar notificaciones cuando la proporcion de titulares bearish supera un umbral configurable.
- Enriquecimiento de bases de datos de noticias: clasificacion batch de corpus historicos de titulares para anadir una columna de sentimiento a datasets de investigacion.
- Prototipado rapido de productos fintech: linea base de bajo coste para validar la viabilidad de una funcionalidad de sentimiento antes de invertir en modelos mas grandes.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los reportados por el autor en la model card:

| Metrica | Valor |
|---|---|
| Precision de validacion | 0,811 |
| Macro F1 | 0,754 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo es un pipeline de scikit-learn que se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier consumer GPU o incluso en equipos sin GPU dedicada.
- Opciones de despliegue: carga directa con `joblib.load` en Python, o exposicion mediante un microservicio (FastAPI, Flask). No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de pesos tipo transformer.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del pipeline (TF-IDF + regresion logistica) se espera baja latencia en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables con datos verificables. Como referencia cualitativa, la tarea de clasificacion de sentimiento financiero suele abordarse con modelos transformer pequenos (por ejemplo, variantes de BERT entrenadas sobre corpus financieros), pero no se incluyen datos de esos modelos en la informacion disponible para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ROUL34/finance-headline-sentiment | no disponible | no disponible | 0,811 acc / 0,754 macro F1 | MIT | Hugging Face |
| Alternativas transformer financieras | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo procesa titulares cortos en ingles; no se garantiza su comportamiento con textos largos, parrafos completos u otros idiomas.
- El autor indica explicitamente que el modelo no constituye asesoramiento financiero ("not investment advice").
- Al ser un modelo TF-IDF + regresion logistica, no captura contexto, negaciones complejas ni dependencias de largo alcance; el riesgo de errores en titulares ambiguos o ironicos es alto.
- No se documentan sesgos conocidos, pero al entrenarse sobre un dataset de Twitter financiero puede heredar los sesgos de dominio y de distribucion de ese corpus.
- El reentrenamiento mensual mediante GitHub Actions implica que el modelo publicado puede cambiar de comportamiento entre versiones sin aviso de versionado semantico.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del dataset de entrenamiento (`zeroshot/twitter-financial-news-sentiment`) antes de un despliegue en produccion.
- El repositorio figura con 0 descargas y 0 likes, por lo que no hay validacion externa de la comunidad sobre su calidad o estabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ROUL34/finance-headline-sentiment
- Dataset de entrenamiento: https://huggingface.co/datasets/zeroshot/twitter-financial-news-sentiment
