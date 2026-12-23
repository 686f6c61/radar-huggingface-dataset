# qingqing423/distilbert-emotion-hw2

## Resumen

`qingqing423/distilbert-emotion-hw2` es un clasificador de emociones en ingles basado en DistilBERT (`distilbert-base-uncased`) y ajustado sobre el dataset `dair-ai/emotion`. Lo publica el usuario `qingqing423` como experimento de un curso (HW2), no como un modelo de produccion de un laboratorio. Clasifica textos cortos en seis etiquetas: sadness, joy, love, anger, fear y surprise.

El modelo resuelve una tarea de clasificacion de texto de una sola etiqueta (single-label) con 66,96 millones de parametros y un limite de 128 tokens por secuencia. Su relevancia es practica: sirve como ejemplo reproducible de fine-tuning ligero de DistilBERT, con metricas de validacion y test publicadas (accuracy 0,9245 y macro F1 0,8745 en test) y licencia Apache 2.0, lo que permite reutilizarlo como linea base o para prototipos de analisis de sentimiento y emociones en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, derivado de BERT-base) |
| Parametros totales | 66.958.086 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens (max_length usado en el entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precision de entrenamiento; cuantizacion posterior no documentada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, un transformer encoder de 6 capas obtenido por destilacion de BERT-base (Sanh et al., arXiv:1910.01108, 2019). Sobre esa base se anadio una cabeza de clasificacion secuencial con 6 clases correspondientes a las etiquetas sadness, joy, love, anger, fear y surprise. El modelo base es `distilbert/distilbert-base-uncased`, por lo que el vocabulario no distingue mayusculas de minusculas.

El ajuste fino se realizo sobre el split de entrenamiento de `dair-ai/emotion` con 16.000 ejemplos y se selecciono el checkpoint con el split de validacion (2.000 ejemplos) usando weighted F1; el split de test no se empleo para la seleccion. La configuracion del run seleccionado (`C_more_epochs`) fue: learning rate 2e-05, 2 epocas, batch size 8, semilla 42 y longitud maxima 128 tokens. No se documentan tecnicas adicionales como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Clasificacion de texto en ingles en una de seis emociones: sadness, joy, love, anger, fear y surprise.
- Salida de etiqueta unica (single-label) con puntuacion de confianza por clase mediante `pipeline("text-classification")`.
- Procesamiento de textos cortos de hasta 128 tokens.
- Integracion directa con la libreria `transformers` de Hugging Face.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles; no hay soporte documentado para otros idiomas.

## Casos de uso

- Analisis de sentimiento y emociones en resenas de producto: el modelo clasifica resenas cortas en ingles y permite agregar distribuciones de emociones por producto o categoria, aprovechando su tamano reducido (66,96 M de parametros) para procesar volumenes grandes en CPU.
- Moderacion de comentarios en foros y redes: detectar mensajes con carga de anger o fear para priorizar revision humana, con la advertencia de que el modelo no es un sistema de moderacion completo.
- Monitorizacion de redes sociales en tiempo real: clasificar tweets o mensajes cortos (por debajo de 128 tokens) en un pipeline de streaming para construir series temporales de emociones.
- Encuestas de experiencia de cliente: etiquetar respuestas abiertas breves en encuestas NPS o CSAT para segmentar por emocion dominante antes de un analisis cualitativo.
- Filtrado previo en datasets de investigacion: usar el clasificador para anotar o depurar corpus en ingles por emocion, como paso de preetiquetado antes de revision manual.
- Linea base en experimentos de NLP: servir como referencia reproducible (semilla 42, configuracion documentada) para comparar tecnicas de fine-tuning o modelos mas grandes en la misma tarea.
- Clasificacion en dispositivos con recursos limitados: al ser un modelo de ~67 M de parametros, puede ejecutarse en portatiles o entornos sin GPU para tareas de etiquetado por lotes.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Split | Accuracy | Weighted F1 | Macro F1 |
|---|---:|---:|---:|
| Validacion | 0,9410 | 0,9407 | 0,9143 |
| Test | 0,9245 | 0,9239 | 0,8745 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en precision de entrenamiento (fp32) para los 66,96 M de parametros; el tamano del repositorio es de 0,3 GB.
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo cabe holgadamente en tarjetas como RTX 3060, RTX 4090, T4 o superiores. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, exportacion a ONNX, y conversion a GGUF para llama.cpp si se desea (no documentada por el autor). vLLM y TGI son compatibles con arquitecturas BERT, aunque no hay configuracion publicada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qingqing423/distilbert-emotion-hw2 | 66,96 M | 128 tokens | Clasificacion de emociones (6 clases, en) | Apache 2.0 | Hugging Face |
| distilbert/distilbert-base-uncased | 66,96 M | 512 tokens | Modelo base sin cabeza de clasificacion | Apache 2.0 | Hugging Face |
| bert-base-uncased | ~110 M | 512 tokens | Modelo base sin cabeza de clasificacion | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos base de la misma familia, ya que no se dispone de datos sobre otros clasificadores de emociones comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo en ingles; no hay soporte documentado para otros idiomas.
- Ventana de contexto de 128 tokens: los textos mas largos se truncan, lo que puede degradar la clasificacion.
- La emocion de etiqueta unica es subjetiva; el propio autor advierte de errores en sarcasmo, negacion y emociones mixtas.
- No es una herramienta de evaluacion clinica ni debe usarse para diagnostico psicologico.
- Los resultados proceden de una unica semilla (42) y una unica particion de datos, por lo que la varianza entre ejecuciones no esta cuantificada.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de falsos positivos y negativos en la clasificacion.
- Es un experimento de curso con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de validacion externa ni mantenimiento.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qingqing423/distilbert-emotion-hw2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/dair-ai/emotion
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Referencia citada en la model card: Saravia et al. (EMNLP 2018), sobre el dataset de emociones.
