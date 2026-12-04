# Noor-Khan/emotion-detection

## Resumen

Emotion detection es un clasificador de texto clasico, no neuronal, desarrollado por Noorullah Zamindar (Noor-Khan) como parte de una serie de publicaciones diarias en Hugging Face. Resuelve una tarea acotada: asignar a una frase en ingles una de seis emociones basicas (sadness, joy, love, anger, fear, surprise) y devolver la probabilidad asociada a cada clase. Su interes no esta en la potencia, sino en la reproducibilidad: todo el pipeline (vectorizador TF-IDF, regresion logistica y Naive Bayes multinomial) se reconstruye desde cero con `train.py` y se verifica con `evaluate.py`.

Tecnicamente es un modelo de bolsa de palabras: TF-IDF con 10.000 caracteristicas, n-gramas de 1 a 2, `min_df=2` y TF sublineal, sobre texto en minusculas sin preprocesado adicional. No hay transformer, ni embeddings contextuales, ni fine-tuning. El repositorio ocupa 0.0 GB y las descargas y likes registrados son 0, lo que lo situa como un artefacto de referencia educativa mas que como un modelo de produccion.

Su relevancia actual es la de un baseline honesto: publica accuracy de 0,8415 y macro F1 de 0,7561 en el split oficial de test de 2.000 filas, con matriz de confusion y metricas por clase, ademas de una seccion de limitaciones inusualmente explicita. Sirve para comparar contra modelos neuronales y para tareas de clasificacion emocional en texto corto informal donde un clasico bien medido basta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal clasico: TF-IDF + regresion logistica (por defecto) y Naive Bayes multinomial (comparacion) |
| Parametros totales | No disponible (no es una red neuronal; el vectorizador tiene 10.000 caracteristicas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de bolsa de palabras, sin ventana definida) |
| Tipos de cuantizacion | No disponible (no aplica; artefactos joblib/pickle) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | `.pkl` (joblib): `tfidf_vectorizer.pkl`, `emotion_model_lr.pkl`, `emotion_model_nb.pkl` |

## Arquitectura y entrenamiento

El pipeline es estrictamente clasico. El texto se pasa a minusculas y se vectoriza con TF-IDF de 10.000 caracteristicas, n-gramas de 1 a 2, `min_df=2` y TF sublineal. Sobre esa representacion se entrenan dos clasificadores: una regresion logistica con `max_iter=1000`, que es el modelo por defecto, y un Naive Bayes multinomial con `alpha=0.1`, incluido como comparacion. No existe red neuronal, atencion, capa de embedding ni transformer afinado.

Los datos provienen del dataset `dair-ai/emotion` (Saravia et al., CARER): 20.000 mensajes de Twitter en ingles etiquetados con seis emociones. Se usan los splits oficiales sin rebarajar (16.000 de entrenamiento y 2.000 de test), y el split de validacion de 2.000 filas no se emplea ni para entrenar ni para ajustar hiperparametros. La distribucion es muy desigual: sadness 4.666/581, joy 5.362/695, love 1.304/159, anger 2.159/275, fear 1.937/224 y surprise 572/66 (train/test). Se conserva un duplicado exacto presente entre train y test. No hay RLHF, DPO ni ninguna fase de alineacion; el ajuste se limita a los hiperparametros indicados.

## Capacidades

- Clasificacion de emociones en texto corto en ingles: devuelve la etiqueta mas probable y la probabilidad de las seis clases.
- Interfaz de modulo (`from emotion_detector import predict`) y de linea de comandos (`python emotion_detector.py "texto"`), con seleccion de modelo mediante `--model nb`.
- Reproducibilidad completa: `train.py` reentrena ambos modelos y reescribe `metrics.json`; `evaluate.py` vuelve a puntuar los artefactos ya publicados.
- Evaluacion con metricas por clase, macro F1, weighted F1 y matriz de confusion.
- Capacidades multilingues: no disponibles; solo ingles.
- Sin soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.
- Sin generacion de texto: es exclusivamente un clasificador.

## Casos de uso

- Moderacion de comunidades en ingles: clasificar mensajes cortos de foros o redes para enrutar contenido con carga emocional negativa (anger, fear, sadness) a revision humana, aprovechando el recall de 0,91 en sadness y la precision de 0,90 en anger.
- Enrutado de tickets de soporte: etiquetar la emocion dominante de un mensaje entrante y priorizar los que expresan frustracion o miedo, con un coste de inferencia minimo al ser un modelo lineal.
- Analisis de sentimiento emocional en encuestas abiertas de texto breve: agregar las probabilidades de las seis clases por respuesta para obtener distribuciones poblacionales, teniendo en cuenta que cada entrada recibe una unica etiqueta.
- Baseline en investigacion: punto de partida reproducible para comparar contra transformers afinados sobre `dair-ai/emotion`, con numeros verificables desde `evaluate.py`.
- Filtrado previo en pipelines de NLP: descartar o marcar textos con alta probabilidad de joy o anger antes de pasarlos a un modelo mas caro, reduciendo el volumen de inferencia.
- Docencia y demostracion de TF-IDF: ejemplo completo y autocontenido de vectorizacion, entrenamiento, evaluacion y analisis de errores con matriz de confusion.
- Deteccion de sorpresa en titulares o comentarios: uso acotado y con cautela, dado el recall de 0,35 en surprise; conviene revisar manualmente los positivos.

## Benchmarks y rendimiento

Resultados medidos sobre el split oficial de test de 2.000 filas (Python 3.12.3, scikit-learn 1.9.1), reproducidos de forma independiente segun la model card.

| Modelo | Accuracy | Macro F1 | Weighted F1 |
|---|---|---|---|
| Regresion logistica (por defecto) | 0,8415 (1.683/2.000) | 0,7561 | 0,8334 |
| Naive Bayes multinomial | 0,8000 (1.600/2.000) | 0,6968 | 0,7865 |

Metricas por clase de la regresion logistica:

| Emocion | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| sadness | 0,87 | 0,91 | 0,89 | 581 |
| joy | 0,80 | 0,96 | 0,87 | 695 |
| love | 0,83 | 0,52 | 0,64 | 159 |
| anger | 0,90 | 0,77 | 0,83 | 275 |
| fear | 0,87 | 0,75 | 0,81 | 224 |
| surprise | 0,85 | 0,35 | 0,49 | 66 |

No se han publicado comparaciones con modelos neuronales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo corre en CPU.
- GPU recomendadas: ninguna; no requiere aceleracion por hardware.
- Cabe en cualquier consumer GPU y en cualquier CPU moderna; los artefactos son de tamano reducido (repositorio de 0.0 GB).
- Opciones de despliegue: script Python con scikit-learn 1.9.1, joblib y pandas; invocacion como modulo o CLI. No hay integracion con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de pesos neuronales.
- Latencia y throughput estimados: no disponibles de forma medida; al ser un modelo lineal sobre TF-IDF, la inferencia es de orden de milisegundos por texto en CPU, aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Accuracy en dair-ai/emotion | Licencia |
|---|---|---|---|---|---|
| Noor-Khan/emotion-detection | TF-IDF + regresion logistica | No aplica (10.000 caracteristicas) | No disponible | 0,8415 | MIT |
| Naive Bayes multinomial (incluido en el repo) | TF-IDF + NB | No aplica | No disponible | 0,8000 | MIT |
| Transformers afinados en dair-ai/emotion (p. ej. DistilBERT, RoBERTa) | Transformer encoder | Decenas de millones a cientos de millones | 512 tokens tipicamente | No disponible en la informacion proporcionada | Variable segun modelo base |

La comparacion con transformers afinados no puede cuantificarse con los datos disponibles; se indica como referencia cualitativa de categoria.

## Limitaciones y advertencias

- Sorpresa muy debil: solo 572 ejemplos de entrenamiento y 66 de test, con recall de 0,35; dos tercios de los textos reales de sorpresa se clasifican como joy o fear.
- Amor confundido con alegria: recall de 0,52; 63 de las 159 filas de love en test se predicen como joy, por el solapamiento entre ambas clases en el dataset.
- Solo ingles de Twitter: el entrenamiento son tweets cortos e informales; el rendimiento cae en texto formal largo, otros idiomas (incluidos pashto, dari y urdu), sarcasmo y emociones mixtas.
- Modelo de recuento de palabras: no capta negacion, ironia ni contexto no visto; una unica etiqueta por entrada, sin posibilidad de emociones multiples.
- Calibracion de la confianza limitada: el ejemplo de la model card sobre un vuelo cancelado solo alcanza 0,45 en anger, es decir, acierta la etiqueta pero no la intensidad.
- No es una herramienta clinica: las etiquetas son una convencion de clasificacion de texto, no un diagnostico del estado mental de nadie.
- Licencia MIT: permite uso comercial, pero sin garantias; conviene validar en el dominio objetivo antes de desplegar.
- Sin mantenimiento ni adopcion: 0 descargas y 0 likes en el momento de la consulta, y sin benchmarks frente a alternativas neuronales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Noor-Khan/emotion-detection
- Perfil del autor: https://huggingface.co/Noor-Khan
- Dataset de entrenamiento: https://huggingface.co/datasets/dair-ai/emotion
