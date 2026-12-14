# Sufiyank02/restaurant-feedback-model

## Resumen

Restaurant Feedback Sentiment Model es un clasificador de texto clasico desarrollado por el usuario Sufiyank02, orientado a analisis de sentimiento en resenas de restaurantes y negocios de alimentacion en ingles. No es un modelo de lenguaje: se trata de un pipeline de scikit-learn que combina dos vectorizadores TF-IDF (a nivel de palabra y de caracter) con una regresion logistica base y un meta-clasificador de apilamiento que incorpora puntuaciones VADER. Devuelve una de tres etiquetas: `negative`, `neutral` o `positive`.

El modelo forma parte de una aplicacion mayor, Restaurant Feedback AI, disponible como Space en Hugging Face, que anade deteccion de aspectos (sabor, entrega, precio, servicio, etc.), etiquetas emocionales via NRCLex y una respuesta redactada sugerida. El pickle publicado contiene solo el clasificador y el vectorizador, no el pipeline completo de la aplicacion.

Es relevante por su caracter ligero (4,3 MB), su licencia MIT permisiva y su facilidad de despliegue en entornos con recursos minimos, aunque su rendimiento es modesto: macro F1 de 0,697 en el conjunto de validacion, muy por debajo de lo que ofrecen modelos neuronales o LLM para la misma tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FeatureUnion de dos TfidfVectorizer (palabra y char_wb) + LogisticRegression base + LogisticRegression meta (stacking con VADER) |
| Parametros totales | No disponible (modelo clasico; ~130.459 caracteristicas de entrada y coeficientes asociados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (TF-IDF con n-gramas; sin ventana definida, limitado por longitud practica de la resena) |
| Tipos de cuantizacion | No aplica (pesos en coma flotante dentro del pickle joblib) |
| Idiomas soportados | Ingles unicamente |
| Licencia | MIT |
| Formato de pesos | joblib pickle (`feedback-model.pkl`, ~4,3 MB) + JSON de configuracion (`feedback-config.json`) |

## Arquitectura y entrenamiento

El modelo es un pipeline clasico de procesamiento de lenguaje natural. La entrada de texto se transforma mediante una `FeatureUnion` de dos vectorizadores TF-IDF: uno a nivel de palabra con n-gramas (1, 2), `min_df=3` y un vocabulario de 100.000 terminos; y otro a nivel de caracter con analizador `char_wb`, n-gramas (3, 4), `min_df=5` y vocabulario de 30.459 terminos. El resultado son 130.459 caracteristicas que alimentan una regresion logistica base (`C=1`, `class_weight=balanced`, solver `lbfgs`, `max_iter=3000`).

Sobre la salida de ese clasificador base se aplica un meta-clasificador de apilamiento: otra regresion logistica (`C=1.0`, `class_weight=balanced`, `max_iter=2000`) que recibe 8 caracteristicas (las 3 probabilidades de clase del modelo base, 4 puntuaciones VADER y el logaritmo del numero de palabras). Finalmente se suma un sesgo logaritmico por clase (neutral 0,0; positive 1,0 en este checkpoint) y la API puede combinar la etiqueta textual con una valoracion opcional de 1 a 5 estrellas.

El modelo se entreno el 6 de octubre de 2026. El conjunto de entrenamiento no se publica en el repositorio. No hay indicios de RLHF, DPO ni ajuste por preferencias: es un entrenamiento supervisado clasico sobre resenas etiquetadas. La limpieza de texto (contracciones, jerga, mapa de emojis) debe replicarse exactamente igual que en entrenamiento; de lo contrario, las predicciones no coinciden con las del servicio.

## Capacidades

- Clasificacion de sentimiento en tres clases (`negative`, `neutral`, `positive`) sobre resenas de restaurantes en ingles.
- Deteccion de aspectos a nivel de servicio (no del pickle): sabor, entrega, embalaje, cantidad, precio, servicio, ambiente e higiene, mediante palabras clave del fichero de configuracion.
- Etiquetado de emociones (joy, trust, anticipation, anger, disgust, fear, sadness, surprise) a traves de NRCLex en la API, no en el modelo.
- Combinacion opcional con valoracion por estrellas (1 a 5) para ajustar la etiqueta final en el servicio.
- Generacion de una respuesta borrador sugerida por parte de la aplicacion que lo envuelve.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio.
- Capacidad multilingue: nula; solo ingles.

## Casos de uso

- Moderacion y triaje de resenas en plataformas de reparto o reservas: clasificar automaticamente miles de resenas en positivas, neutras y negativas para enrutar las negativas a atencion al cliente, aprovechando el tamano reducido del modelo (4,3 MB) y su baja latencia.
- Cuadro de mando de satisfaccion por restaurante: agregar predicciones por local y periodo para calcular la proporcion de resenas negativas y detectar caidas de calidad antes de que se reflejen en la valoracion media.
- Enrutamiento de tickets de soporte: usar la etiqueta y los aspectos detectados por la API para asignar incidencias de entrega, sabor o higiene al equipo correspondiente.
- Analisis de opiniones en encuestas internas de cadenas de restauracion: procesar respuestas abiertas en ingles y agrupar por sentimiento y aspecto sin depender de servicios en la nube.
- Prototipado rapido y pruebas de concepto: al ser un pickle de scikit-learn sin dependencias de GPU, permite validar un flujo de analisis de sentimiento en minutos antes de invertir en un modelo neuronal.
- Preetiquetado para anotacion humana: generar etiquetas iniciales sobre un corpus de resenas que luego se revisan manualmente, reduciendo el coste de construir un dataset de mayor calidad para entrenar un modelo superior.
- Filtro previo en pipelines de LLM: descartar resenas claramente positivas o neutras antes de enviar solo las negativas a un modelo generativo que redacte respuestas personalizadas, ahorrando coste de inferencia.

## Benchmarks y rendimiento

| Metrica | Modelo | Referencia |
|---|---|---|
| Macro F1 en holdout | 0,697 | VADER solo: 0,513 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. La unica metrica reportada es el macro F1 de validacion frente a VADER como linea base.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU.
- Memoria RAM: inferior a 500 MB para cargar el pickle y el vectorizador, mas el overhead de Python y scikit-learn.
- GPU recomendadas: ninguna. Cualquier CPU moderna es suficiente.
- Cabe en cualquier portatil, contenedor o instancia pequena (por ejemplo, una instancia de 1 vCPU y 1 GB de RAM).
- Opciones de despliegue: script Python con `joblib`, API FastAPI (como en el proyecto original), AWS Lambda, Cloud Run, contenedores Docker minimos, o integracion directa en un backend existente.
- Latencia y throughput: no se han publicado mediciones. Por la naturaleza del modelo (TF-IDF + regresion logistica) se espera latencia de milisegundos por peticion en CPU, aunque no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Restaurant Feedback Sentiment Model | TF-IDF + regresion logistica | No disponible (~130k features) | No aplica | Macro F1 0,697 (holdout) | MIT | Hugging Face |
| VADER (vaderSentiment) | Lexico basado en reglas | No aplica | No aplica | Macro F1 0,513 (misma evaluacion) | MIT | PyPI |
| DistilBERT fine-tuned para sentimiento | Transformer destilado | ~66 M | 512 tokens | No disponible en esta ficha | Apache 2.0 (base) | Hugging Face |
| RoBERTa-base fine-tuned para sentimiento | Transformer | ~125 M | 512 tokens | No disponible en esta ficha | MIT (base) | Hugging Face |

La comparacion con DistilBERT y RoBERTa es orientativa: no se dispone de resultados de esos modelos sobre el mismo conjunto de evaluacion, por lo que no es posible afirmar una diferencia cuantitativa concreta. En terminos generales, los transformers ajustados suelen superar ampliamente a los pipelines TF-IDF en tareas de sentimiento con lenguaje informal, a costa de mayor tamano y necesidad de GPU para despliegues de alto throughput.

## Limitaciones y advertencias

- Solo ingles: no soporta otros idiomas, ni siquiera resenas en ingles no nativo con estructuras gramaticales muy alejadas del corpus de entrenamiento.
- Modelo clasico pequeno: no es un LLM. Las resenas cortas, sarcasticas, con sentimiento mixto o con discrepancias entre texto y valoracion por estrellas producen errores con frecuencia.
- Macro F1 de 0,697 en holdout: el margen de error es considerable; no es adecuado para decisiones automatizadas sin revision humana en casos criticos.
- Dependencia estricta de versiones: el pickle debe cargarse con scikit-learn 1.8.0, numpy 2.3.5 y joblib 1.5.2. Otras versiones pueden romper la carga o alterar las predicciones.
- La limpieza de texto debe replicarse exactamente: una llamada directa a `model.predict(vectorizer.transform([text]))` sobre texto sin limpiar no coincide con el comportamiento del servicio.
- El conjunto de entrenamiento no se publica, por lo que no es posible auditar la composicion del corpus ni detectar sesgos de dominio (tipo de cocina, region, plataforma de reparto).
- Riesgo de sesgo por el vocabulario TF-IDF: terminos sobrerrepresentados en el corpus de entrenamiento pueden dominar las predicciones en dominios ligeramente distintos.
- El sesgo logaritmico aplicado (positive 1,0) favorece la clase positiva; puede inflar la proporcion de resenas positivas en produccion.
- Uso comercial permitido por la licencia MIT, pero sin garantias de ningun tipo; el autor no ofrece soporte ni mantenimiento declarado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sufiyank02/restaurant-feedback-model
- Demo en vivo (Space): https://huggingface.co/spaces/Sufiyank02/restaurant-feedback-ai
- Codigo fuente en GitHub: https://github.com/kazisufiyan-k2/restaurant-feedback-ai
- VADER Sentiment (dependencia de la API): https://github.com/cjhutto/vaderSentiment
- NRCLex (dependencia de la API): https://github.com/metalcorebear/NRCLex
- scikit-learn: https://scikit-learn.org
