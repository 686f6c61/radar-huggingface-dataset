# shazly1/egyptian-arabic-sentiment-marbertv2

## Resumen

`shazly1/egyptian-arabic-sentiment-marbertv2` es un modelo de clasificacion de sentimientos en tres clases (negativo, neutro, positivo) especializado en arabe egipcio y en franco-arabe o arabizi (escritura del arabe con caracteres latinos y digitos). Lo desarrolla el usuario de Hugging Face shazly1 y parte del encoder BERT `UBC-NLP/MARBERTv2`, afinado en dos fases sobre resenas y opiniones del dominio egipcio.

El problema que aborda es el analisis de sentimiento en variedades dialectales del arabe poco cubiertas por los modelos multilingues genericos, con especial atencion al argot escrito en alfabeto latino, al sarcasmo y a la mezcla de idiomas. Su relevancia actual es practica: permite montar un clasificador ligero (162,8 M de parametros, 0,7 GB de repositorio) para monitorizacion de resenas de restaurantes, comercios y aplicaciones en mercados de habla egipcia.

La ficha se basa unicamente en los metadatos del Hub y en la model card publicada; no se dispone de informacion adicional sobre datos de entrenamiento fuera de la que el autor declara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), afinado desde UBC-NLP/MARBERTv2 |
| Parametros totales | 162.843.651 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base MARBERTv2; no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision completa; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | ar (arabe, con enfasis en egipcio y franco-arabe/arabizi) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Etiquetas de salida | 0: Negative, 1: Neutral, 2: Positive |
| Modelo base | UBC-NLP/MARBERTv2 |
| Descargas / likes | 39 descargas, 1 like |
| Fecha de creacion / actualizacion | 2026-11-30 / 2026-12-29 |

## Arquitectura y entrenamiento

Es un clasificador de secuencia basado en encoder BERT, derivado de `UBC-NLP/MARBERTv2` y con cabeza de clasificacion para tres clases. El autor declara un afinado en dos fases: una primera fase en dominio con ponderacion de clases sobre 4.005 resenas cortas y medias de arabe y arabe egipcio (resenas de Talabat mediante el dataset `Aishaaaaaahdiei3u/thawq-reviews`, resenas de restaurantes, productos y hoteles de `hadyelsahar`, y resenas de aplicaciones de `irfan-ahmad/AURA-Sentiment`), y una segunda fase de adaptacion al dominio objetivo sobre el conjunto curado `train_1400.csv`, con 1.049 resenas en arabe egipcio, franco-arabe y con sarcasmo.

El entrenamiento de la segunda fase se ejecuto con tres semillas (42, 7 y 123) y el checkpoint se selecciono estrictamente por Macro-F1 en el conjunto de validacion `val_1400` (mejor resultado con semilla 42, `val_1400_F1 = 0.736`). El autor indica que verifico ausencia de solapamiento exacto o casi duplicado con `test_1400.csv` mediante el script `check_overlap.py`. No se documenta uso de RLHF ni DPO: al tratarse de un modelo discriminativo, no aplica. Tampoco se detalla la composicion exacta del dataset base de MARBERTv2 ni el numero de tokens de preentrenamiento, mas alla de lo que declara el modelo base.

## Capacidades

- Clasificacion de texto en tres clases: Negative, Neutral y Positive, con probabilidades por clase mediante `top_k=None`.
- Analisis de sentimiento en arabe egipcio escrito en alfabeto arabe.
- Analisis de sentimiento en franco-arabe o arabizi (arabe transliterado a caracteres latinos con digitos).
- Deteccion de polaridad en textos con sarcasmo: la model card reporta accuracy especifica para la subpoblacion sarcastica.
- Tratamiento de texto corto y medio propio de resenas de plataformas (reparto, restaurantes, comercios, aplicaciones).
- Preprocesamiento recomendado por el autor: funcion `clean_tweet()`, normalizacion del arabe, conversion de franco-arabe mediante `egyptian-arabizi-franco` y preservacion de emojis y negaciones.
- No dispone de generacion de texto, razonamiento multiturno, tool calling, capacidades de agente, vision ni audio: es un encoder de clasificacion, no un modelo generativo.
- Modelo complementario de deteccion de sarcasmo: `shazly1/egyptian-arabic-sarcasm-marbertv2`.

## Casos de uso

- Monitorizacion de resenas de plataformas de reparto y restauracion en Egipto: el modelo puntua cada resena en negativo, neutro o positivo y permite agregar indicadores de satisfaccion por comercio o zona; es adecuado porque se entreno en resenas de Talabat y de restaurantes.
- Analisis de resenas de aplicaciones moviles en mercados egipcios: util para extraer senales de deterioro de calidad tras un despliegue, ya que el conjunto de entrenamiento incluye resenas de apps y vermengen datos en arabe y arabizi.
- Procesamiento de encuestas y formularios abiertos con respuestas cortas en arabe egipcio: el modelo cabe en un pipeline de transformers y clasifica lotes pequenos sin infraestructura de GPU dedicada.
- Moderacion y triaje de comentarios de redes sociales: el autor recomienda el preprocesamiento `clean_tweet()` disenado para textos tipo tuit, por lo que encaja en flujos de clasificacion de quejas y quejas sarcasticas.
- Deteccion de riesgo reputacional en conversaciones de atencion al cliente: combinar este clasificador con el modelo de sarcasmo `shazly1/egyptian-arabic-sarcasm-marbertv2` permite marcar mensajes con polaridad negativa y sarcasmo para revision humana.
- Investigacion linguistica sobre variacion dialectal y transliteracion: su comparativa interna entre accuracy en arabe (0,752) y en franco-arabe (0,696) sirve para cuantificar la brecha de rendimiento entre sistemas de escritura.
- Etiquetado previo (weak labeling) para construir datasets de resenas egipcias: con licencia MIT y un coste de inferencia bajo, se puede usar para preanonar grandes volumenes y revisar manualmente los casos de mayor entropia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Test accuracy (`test_1400.csv`, 144 filas) | 0,743 (74,3 %) |
| Test Macro-F1 | 0,719 |
| Accuracy en arabe | 0,752 |
| Accuracy en franco-arabe | 0,696 |
| Accuracy en textos sin sarcasmo | 0,750 |
| Accuracy en textos con sarcasmo | 0,727 |
| Media ± desviacion tipica entre 3 semillas (accuracy) | 0,724 ± 0,016 |
| Media ± desviacion tipica entre 3 semillas (Macro-F1) | 0,697 ± 0,020 |
| Val F1 en `val_1400` (mejor checkpoint, semilla 42) | 0,736 |

No se han publicado en la informacion disponible resultados de benchmarks estandar del ecosistema (MMLU, HumanEval, GSM8K u similares); el modelo es un clasificador, por lo que las metricas reportadas son las propias del conjunto de evaluacion del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,65 GB solo de pesos (162,8 M de parametros), alrededor de 1-1,5 GB incluyendo activaciones y overhead de framework.
- En fp16/bf16 la huella de pesos baja a unos 0,33 GB; el checkpoint publicado es safetensors en precision completa.
- GPU recomendadas: innecesarias en la practica para lotes pequenos; ejecuta en CPU. Para procesamiento masivo, cualquier GPU consumer reciente (RTX 3060, RTX 4090) resulta sobrada. No se requiere A100 ni H100.
- Cabe en cualquier GPU consumer con al menos 2 GB de VRAM, y en entornos sin GPU.
- Opciones de despliegue: transformers (`pipeline("text-classification")`), servidores de inferencia basados en transformers (TGI), ONNX Runtime o exportacion a otros runtimes de encoder. No hay GGUF publicado, aunque la conversion a llama.cpp es tecnicamente posible al ser un BERT estandar.
- Latencia y throughput: no disponibles; no se reportan mediciones en la informacion proporcionada. Al tratarse de un encoder de 162,8 M de parametros y entradas cortas, se espera inferencia por debajo de decenas de milisegundos en GPU y decenas o cientos de milisegundos en CPU por muestra, estimacion sujeta a la longitud del texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shazly1/egyptian-arabic-sentiment-marbertv2 | 162,8 M | no disponible | Sentimiento 3 clases (egipcio y franco-arabe) | MIT | Hugging Face, 39 descargas |
| UBC-NLP/MARBERTv2 (modelo base) | no disponible en la informacion proporcionada | no disponible | Encoder arabe para fine-tuning | no disponible en la informacion proporcionada | Hugging Face |
| shazly1/egyptian-arabic-sarcasm-marbertv2 (complementario) | no disponible en la informacion proporcionada | no disponible | Deteccion de sarcasmo | no disponible en la informacion proporcionada | Hugging Face |
| Clasificadores multilingues genericos de sentimiento | no disponible | no disponible | Sentimiento multilingue | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos cuantitativos de modelos comparables de la misma categoria (encoder arabe afinado para sentimiento dialectal egipcio), por lo que la comparativa se limita a la relacion base-derivado y al modelo complementario del mismo autor.

## Limitaciones y advertencias

- El conjunto de evaluacion es pequeno (144 filas), por lo que las metricas tienen alta varianza; la desviacion entre semillas es de 0,016 en accuracy y 0,020 en Macro-F1.
- El rendimiento en franco-arabe (0,696) es notablemente inferior al de arabe (0,752); si el trafico es mayoritariamente arabizi, la fiabilidad baja.
- El modelo esta muy especializado en el dominio de resenas cortas y medias egipcias; puede degradarse en textos largos, formal, dialectos no egipcios o registros de noticias.
- Riesgo de alucinacion bajo respecto a un modelo generativo, pero existe riesgo de falsos positivos y negativos en categorias fronterizas (neutral frente a negativo leve) y en sarcasmo sutil.
- Sesgos: pueden persistir los del corpus de preentrenamiento de MARBERTv2 y los de los datasets de resenas usados (Talabat, `hadyelsahar`, `irfan-ahmad/AURA-Sentiment`), incluyendo posibles desequilibrios de clase mitigados solo parcialmente con ponderacion de clases.
- La model card recomienda preprocesar con `clean_tweet()` y `egyptian-arabizi-franco`; usar el modelo sin ese preprocesamiento puede reducir la accuracy declarada.
- Licencia MIT: permite uso comercial y modificacion; conviene revisar igualmente si los datasets de entrenamiento imponen condiciones adicionales sobre los pesos resultantes.
- No hay documentacion de contexto maximo ni de cuantizaciones probadas en la informacion disponible; para produccion conviene validar la longitud de entrada aceptada con el tokenizador de MARBERTv2.
- Con solo 39 descargas y 1 like, no existe evidencia publica amplia de uso en produccion ni auditoria externa del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shazly1/egyptian-arabic-sentiment-marbertv2
- Modelo base: UBC-NLP/MARBERTv2 (no se proporciona URL en la informacion disponible; referencia en los metadatos como `UBC-NLP/MARBERTv2`)
- Modelo complementario de sarcasmo: https://huggingface.co/shazly1/egyptian-arabic-sarcasm-marbertv2
- Demo Gradio: https://huggingface.co/spaces/shazly1/egyptian-arabic-sentiment-demo
- Datasets citados en la model card: `Aishaaaaaahdiei3u/thawq-reviews`, `hadyelsahar`, `irfan-ahmad/AURA-Sentiment` (sin URL en la informacion proporcionada)
