# Zheyaya/distilbert-emotion-hw2

## Resumen

Zheyaya/distilbert-emotion-hw2 es un clasificador de emociones en texto en ingles obtenido mediante ajuste fino de distilbert-base-uncased, un transformer encoder destilado de BERT con 66,9 millones de parametros. Lo publica el usuario Zheyaya como trabajo academico: el modelo se entrena sobre 16.000 ejemplos de entrenamiento, 2.000 de validacion y 2.000 de test reservado, y clasifica cada frase en una de seis emociones: sadness, joy, love, anger, fear y surprise.

El interes practico no reside en una arquitectura novedosa, sino en su coste de despliegue muy bajo: con 66,9 millones de parametros ocupa unos 0,3 GB en el repositorio y puede ejecutarse en CPU o en cualquier GPU consumer. Su utilidad queda acotada por el propio autor a uso educativo, porque solo se ha evaluado con una semilla y un conjunto de datos.

Las cifras publicadas de validacion (accuracy 0,943 y F1 ponderado 0,9428) y de test reservado (accuracy 0,926, F1 ponderado 0,9253, F1 macro 0,8804) indican un funcionamiento solido en etiquetas frecuentes y una brecha apreciable con la clases raras, coherente con el bajo recall de surprise (0,8025 sobre 81 ejemplos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT base uncased) |
| Parametros totales | 66.958.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; DistilBERT base admite 512 tokens |
| Tipos de cuantizacion | no disponible (el autor indica entrenamiento en precision completa; no cuantiza) |
| Idiomas soportados | en (solo ingles, segun el campo `language` de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales de publicacion: ID de pipeline `text-classification`, tamano del repositorio 0,3 GB, 27 descargas y 1 like en el momento de la consulta, creado el 2026-12-22 y actualizado el mismo dia.

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de distilbert-base-uncased con cabeza de clasificacion de secuencias y seis etiquetas. DistilBERT se obtiene por destilacion del conocimiento de BERT base, conservando un encoder de 6 capas y reduciendo los parametros a cerca de dos tercios del original. No se documenta en la model card ningun cambio estructural respecto a la base: no hay atencion lineal, decodificacion especulativa ni mecanismo MoE.

El entrenamiento se realizo sobre un split llamado "course emotion split" con 16.000 ejemplos de entrenamiento, 2.000 de validacion y 2.000 de test reservado. Entorno declarado: GPU NVIDIA A10 (23.945.805.824 bytes de memoria), PyTorch 2.13.0+cu130, CUDA 13.0, Transformers 4.44.2, semilla 42, padding dinamico y entrenamiento en precision completa. El hiperparametro elegido por F1 ponderado en validacion fue `lr_5e-5_epochs3`: tasa de aprendizaje 5e-05, 3 epocas y tamano de lote 8. No se mencionan RLHF, DPO ni datos sinteticos; el conjunto de test reservado se evaluo despues de la seleccion y no se uso para tunear hiperparametros.

## Capacidades

- Clasificacion de texto en seis emociones: sadness, joy, love, anger, fear y surprise.
- Salida con puntuaciones por clase mediante `pipeline("text-classification", top_k=None)`.
- Texto de entrada en ingles; no hay soporte multilingue declarado.
- No hay capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision: es un clasificador discriminativo.
- No dispone de tool calling, function calling ni comportamiento de agente.
- No tiene modo de razonamiento (thinking) ni etiquetas think.

## Casos de uso

- Moderacion de comunidades: clasificar en tiempo real mensajes de foros o chats en las clases anger y fear para derivarlos a revision humana. El coste de inferencia de un encoder de 67 millones de parametros permite procesar volumenes altos en CPU.
- Analisis de satisfaccion de cliente en preguntas abiertas: agregar la distribucion de joy y sadness por producto o periodos en encuestas en texto libre, con la ventaja de que se puede ejecutar en una instancia pequena sin GPU.
- Enrutado de tickets de soporte: etiquetar el tono emocional de una queja para priorizar anger por encima de sadness en la cola de atencion, como paso previo a un modelo generativo o a un sistema de asignacion.
- Investigacion academica y docencia: el propio autor lo destina a uso educativo, y sus cifras de validacion y test reservado con una sola semilla sirven como ejemplo reproducible de ajuste fino de clasificadores.
- Etiquetado asistido de datasets: preanotar corpus de emociones en ingles para revisar manualmente despues, reduciendo el coste de anotacion inicial, con la cautela del F1 macro de 0,8804.
- Monitorizacion de sentimiento durante eventos: procesar mensajes en directo de redes sociales o retransmisiones y producir series temporales de emociones dominantes, aprovechando la baja latencia de DistilBERT en hardware modesto.
- Filtrado previo en pipelines de contenido generado: marcar fragmentos con carga emocional negativa antes de enviarlos a un modelo mayor o a un revisor humano, actuando como primer filtro.

## Benchmarks y rendimiento

Resultados publicados en la model card (sin comparativa con otros modelos en la informacion disponible):

| Conjunto | Metrica | Valor |
|---|---|---|
| Validacion | Accuracy | 0,943000 |
| Validacion | F1 ponderado | 0,942772 |
| Validacion | F1 macro | 0,918136 |
| Validacion | Recall de surprise | 0,802469 (81 ejemplos) |
| Test reservado | Accuracy | 0,926000 |
| Test reservado | F1 ponderado | 0,925255 |
| Test reservado | F1 macro | 0,880373 |

Evaluacion exploratoria de challenges: en cinco retos emparejados, 3/5 predicciones correctas frente a 5/5 en los controles directos; el modelo fallo en un ejemplo de anger sarcastico y en un ejemplo de fear con negacion. El autor advierte que estos ejemplos, generados con asistencia de IA, no constituyen un benchmark representativo de robustez. No hay datos de MMLU, HumanEval ni GSM8K, que no aplican a un clasificador de emociones.

## Requisitos de hardware

- VRAM estimada: no disponible como dato del autor; con 66,9 millones de parametros en puntos flotantes de 32 bits los pesos rondan 0,27 GB, mas el overhead de activaciones, por lo que la inferencia cabe en menos de 1 GB en la mayoria de configuraciones.
- Entrenamiento observado: una NVIDIA A10 de 24 GB, que sobra para el ajuste fino descrito (lote 8, precision completa, 3 epocas).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; tambien cabe en CPU para cargas por lotes moderadas.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `pipeline`; al ser un encoder BERT, es compatible con exportacion a ONNX y con motores de inferencia habituales para transformers, aunque no se documentan configuraciones concretas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en la info disponible |
|---|---|---|---|---|
| Zheyaya/distilbert-emotion-hw2 | 66,9 M | no disponible (DistilBERT base: 512) | apache-2.0 | F1 ponderado 0,9253 en test reservado (6 clases, ingles) |
| distilbert-base-uncased (base) | 66,9 M (aprox.) | 512 | apache-2.0 | no disponible (modelo base sin cabeza de emociones) |
| Modelos comparables de clasificacion de emociones | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de los resultados de otros clasificadores de emociones del mismo tipo, por lo que la comparativa de rendimiento queda en "no disponible". La unica referencia segura es el modelo base: este checkpoint es el mismo tamano que distilbert-base-uncased y solo cambia la cabeza de clasificacion y los pesos ajustados.

## Limitaciones y advertencias

- Uso educativo: el autor lo declara explicitamente como "educational use only", pese a la licencia apache-2.0.
- Validacion limitada: una sola semilla y un solo dataset; no hay evidencia de generalizacion a otros dominios o corpus de emociones.
- Negacion, sarcasmo y emociones ambiguas producen errores; se documentan fallos concretos en anger sarcastico y fear negado.
- Desequilibrio de clases: el F1 macro (0,8804) queda mas de cuatro puntos por debajo del F1 ponderado (0,9253), y surprise tiene recall 0,8025, por lo que las clases raras son menos fiables.
- Idioma: solo ingles; no esta confirmado ni documentado el comportamiento en castellano.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si en forma de etiquetas incorrectas con puntuaciones no calibradas; el modelo no verifica sus salidas.
- Contexto: la model card no declara longitud maxima; usar mas de 512 tokens excede el limite estandar de DistilBERT y requiere truncado.
- La evaluacion de challenges se hizo con ejemplos asistidos por IA y no es un benchmark de robustez representativo.
- Licencia apache-2.0 permite uso comercial, pero las propias advertencias del autor desaconsejan produccion sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Zheyaya/distilbert-emotion-hw2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT (referencia del backbone): no disponible en la informacion proporcionada.
