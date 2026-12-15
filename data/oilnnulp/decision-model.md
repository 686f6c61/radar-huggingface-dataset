# oilnnulp/decision-model

## Resumen

`oilnnulp/decision-model` es un modelo de clasificación de texto basado en el encoder `jhu-clsp/mmBERT-base`, publicado por el usuario `oilnnulp` en Hugging Face. Su propósito declarado es responder a un texto de entrada junto con una lista de preguntas (de tipo sí/no, elección múltiple o escala) devolviendo probabilidades calibradas de respuesta en un formato compatible con una API propia denominada `/v1/systemone`.

El modelo se distribuye junto a un conjunto de scripts y un notebook (`decision_model.ipynb`, `systemone.py`, `data.py`, `train.py`, `server.py`) que documentan el pipeline completo de preparación de datos, entrenamiento en Colab, calibración mediante temperature scaling y despliegue con FastAPI. Está orientado a los idiomas ucraniano (`uk`) e inglés (`en`).

La relevancia de esta ficha es limitada: el repositorio no registra descargas ni likes, no declara licencia y no publica métricas de rendimiento en la información disponible. Se trata, por tanto, de un proyecto experimental o de autor individual, no de un modelo listo para producción sin validación adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base: `jhu-clsp/mmBERT-base`) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | ucraniano (`uk`), inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio incluye scripts Python y un notebook; los pesos se generan al ejecutar el notebook) |

## Arquitectura y entrenamiento

El modelo se construye sobre `jhu-clsp/mmBERT-base`, un encoder transformer de la familia BERT orientado a lenguas eslavas y multilingües. La tarea que resuelve es de clasificación de texto y clasificación zero-shot: recibe un texto y una lista de preguntas con opciones (sí/no, elección entre alternativas o escala) y devuelve probabilidades calibradas.

El pipeline de entrenamiento está documentado en los archivos del repositorio: `data.py` construye los ejemplos a partir de datasets de Hugging Face, `train.py` realiza el entrenamiento y la calibración mediante temperature scaling, y `decision_model.ipynb` recoge la preparación de datos, el entrenamiento en Colab, la calibración y las métricas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

## Capacidades

- Clasificación de texto y clasificación zero-shot sobre un texto de entrada y una lista de preguntas.
- Respuesta a preguntas de tipo sí/no.
- Respuesta a preguntas de elección múltiple entre opciones.
- Respuesta a preguntas en formato de escala.
- Devolución de probabilidades calibradas (calibración por temperature scaling).
- Exposición mediante una API HTTP implementada con FastAPI (`server.py`) en el formato `/v1/systemone`.
- Soporte multilingüe limitado a ucraniano e inglés.
- No se documentan capacidades de generación de texto libre, razonamiento multi-paso, tool calling, visión ni audio.

## Casos de uso

- Moderación y filtrado de contenido: el modelo puede clasificar textos de usuario frente a preguntas binarias del tipo "¿es ofensivo?" o "¿contiene spam?", devolviendo probabilidades calibradas que permiten fijar umbrales de decisión.
- Encuestas y formularios automatizados: dado un texto libre y una lista de preguntas con escala, el modelo puede inferir la respuesta más probable, útil para procesar respuestas abiertas de cuestionarios.
- Enrutamiento de tickets de soporte: con preguntas de elección múltiple sobre la categoría del ticket, el modelo puede asignar una probabilidad a cada categoría y alimentar un sistema de triaje.
- Anotación asistida de datasets: el modelo puede preetiquetar ejemplos en inglés o ucraniano con probabilidades calibradas, reduciendo el trabajo manual de revisión humana.
- Clasificación zero-shot sin reentrenamiento: al aceptar preguntas definidas en tiempo de inferencia, permite adaptar la clasificación a nuevas categorías sin reentrenar el modelo.
- Integración en servicios HTTP: el servidor FastAPI incluido (`server.py`) permite desplegar el modelo como microservicio y consumirlo desde aplicaciones externas en el formato `/v1/systemone`.
- Evaluación de decisiones en pipelines de datos: el formato de probabilidades calibradas facilita combinar la salida del modelo con reglas de negocio o umbrales configurables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio menciona un conjunto de test en ucraniano (`uk_test.json`) y métricas calculadas en el notebook, pero no se incluyen valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al estar basado en `jhu-clsp/mmBERT-base` (un encoder de tamaño base), es previsible que quepa en GPU de consumo, pero no se confirma en la información disponible.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: el repositorio incluye un servidor FastAPI (`server.py`) que se ejecuta con `python server.py decision-model` tras instalar `requirements.txt`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a características estructurales frente a encoders comparables.

| Modelo | Arquitectura base | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `oilnnulp/decision-model` | `jhu-clsp/mmBERT-base` | `uk`, `en` | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| `jhu-clsp/mmBERT-base` | Encoder transformer | multilingüe (eslavas) | no disponible | no disponible en esta ficha | Hugging Face |
| `bert-base-multilingual-cased` | Encoder transformer | multilingüe | 512 tokens (estándar BERT) | Apache 2.0 | Hugging Face |
| `xlm-roberta-base` | Encoder transformer | multilingüe | 512 tokens (estándar XLM-R) | MIT | Hugging Face |

La comparativa de rendimiento no está disponible porque el modelo no publica métricas.

## Limitaciones y advertencias

- No se declara licencia en el repositorio, por lo que el uso comercial no está autorizado de forma explícita y requiere contactar con el autor.
- El repositorio no registra descargas ni likes, lo que sugiere que no ha sido validado por la comunidad.
- No se publican métricas de rendimiento ni benchmarks, por lo que no es posible evaluar su calidad frente a alternativas.
- El soporte de idiomas se limita a ucraniano e inglés; no hay evidencia de buen rendimiento en castellano.
- La longitud de contexto no está documentada; al heredar de un encoder tipo BERT, es previsible una ventana limitada, pero no se confirma.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas o mal calibradas fuera de la distribución de entrenamiento.
- El formato de respuesta está acoplado a la API propietaria `/v1/systemone`, lo que puede dificultar la integración con frameworks estándar de clasificación.
- Los pesos no se distribuyen como artefacto listo para usar: deben generarse ejecutando el notebook de entrenamiento, lo que añade fricción al despliegue.
- No se documentan sesgos conocidos, pero al entrenarse sobre datasets de Hugging Face sin detalle de composición, pueden heredar sesgos de esas fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/oilnnulp/decision-model
- Modelo base: `jhu-clsp/mmBERT-base` (referenciado en la model card; no se proporciona URL directa en la información disponible)
