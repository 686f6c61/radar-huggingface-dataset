# SupengQin/disaster-tweet-bert

## Resumen

`SupengQin/disaster-tweet-bert` es un checkpoint de `google-bert/bert-base-uncased` ajustado para clasificacion binaria de tuits en ingles: distinguir si un tuit se refiere a un desastre real (clase 1) o no (clase 0). Lo publica el usuario SupengQin como proyecto de curso, con 109,5 millones de parametros y una ventana de contexto efectiva de 128 tokens en el entrenamiento.

El modelo se entrena sobre el dataset de Kaggle *Real or Not? NLP with Disaster Tweets* (`nlp-getting-started`), deduplicado y dividido 80/10/10 (6.000/751/751 con semilla 42), con 3 epocas, batch 32, learning rate 2e-5 y seleccion por mejor F1 de validacion (epoca 1). En el conjunto de test retenido de 751 tuits alcanza accuracy 0,8282 y F1 0,7975 para la clase desastre.

Su relevancia es limitada: no es un modelo de proposito general, no tiene descargas ni likes en el Hub y el propio autor lo describe como demostracion de curso, sin uso valido para respuesta a emergencias reales. Resulta util como ejemplo reproducible de fine-tuning de BERT para clasificacion de texto corto y como pieza de bajo coste en pipelines de filtrado de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional) con cabeza de clasificacion de secuencia (`num_labels=2`) |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima usada en entrenamiento; BERT base soporta hasta 512 posiciones) |
| Tipos de cuantizacion | no disponible (el repo incluye pesos en safetensors y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Arquitectura transformer encoder estandar de BERT base: 12 capas, atencion bidireccional completa y vocabulario WordPiece en minusculas (`bert-base-uncased`). Sobre el encoder se anade una cabeza lineal de dos clases para clasificacion de secuencia. El ajuste es completo (todos los parametros), no mediante adaptadores ni LoRA.

El entrenamiento usa el dataset de Kaggle *Real or Not? NLP with Disaster Tweets*, deduplicado y partido en 6.000 ejemplos de entrenamiento, 751 de validacion y 751 de test (semilla 42). Hiperparametros: 3 epocas, batch 32, longitud maxima 128, learning rate 2e-5, weight decay 0,01, decaimiento lineal con 10 % de warmup, precision fp32 y optimizador AdamW. El checkpoint final se selecciona por mejor F1 de validacion en la epoca 1, ya que las epocas posteriores sobreajustan. El umbral de decision final es 0,50. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion binaria de texto corto en ingles: desastre real (1) frente a no desastre (0).
- Salida de probabilidades por clase mediante softmax sobre los logits, util para ajustar el umbral de decision.
- Procesamiento de tuits de hasta 128 tokens; los textos mas largos se truncan.
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni function calling.
- No soporta agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue nula: solo ingles.

## Casos de uso

- Filtrado de flujo de redes sociales: clasificar en tiempo real tuits en ingles y enrutar los positivos a un panel de monitorizacion, con umbral ajustable para priorizar recall.
- Etiquetado previo de datasets: generar etiquetas iniciales sobre corpus de tuits para revision humana posterior, reduciendo el coste de anotacion manual.
- Deteccion de menciones de emergencias en foros o comentarios: usar el modelo como primer filtro antes de un sistema de alertas interno, siempre con validacion humana.
- Analisis de cobertura mediatica: procesar historicos de tuits y medir la proporcion de mensajes que refieren a desastres reales frente a usos metaforicos.
- Clasificacion de contenido para moderacion: como componente auxiliar en pipelines que separan contenido sensible de ruido, con revision humana obligatoria.
- Demostracion academica y comparativa de fine-tuning: servir de linea base reproducible para comparar tecnicas de ajuste de BERT en clasificacion de texto corto.
- Prototipado rapido en entornos con recursos limitados: al ser un BERT base con pesos ONNX, se puede integrar en servicios ligeros de inferencia por CPU.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test retenido (751 tuits, umbral 0,50):

| Metrica | Valor |
|---|---:|
| Accuracy | 0,8282 |
| Precision (clase desastre) | 0,8013 |
| Recall (clase desastre) | 0,7937 |
| F1 (clase desastre) | 0,7975 |
| ROC-AUC | 0,8835 |

Matriz de confusion (umbral 0,50): TN = 368, FP = 63, FN = 66, TP = 254.

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo de pesos, mas activaciones; en la practica menos de 1 GB.
- VRAM estimada en fp16: aproximadamente 0,22 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en GPU consumer y en CPU sin problemas; tambien en entornos de inferencia en el borde.
- Opciones de despliegue: `transformers` (PyTorch), `onnxruntime` mediante los pesos ONNX del repo, y servidores de inferencia como TorchServe o TGI para BERT. `llama.cpp` y Ollama no aplican porque no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con batch 32 y secuencias de 128 tokens en GPU consumer se espera un throughput alto, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento en la tarea |
|---|---|---|---|---|---|
| SupengQin/disaster-tweet-bert | 109,5 M | 128 tokens (entrenamiento) | Apache 2.0 | Hub, 0 descargas | F1 0,7975 en test propio |
| google-bert/bert-base-uncased | 109,5 M | 512 tokens | Apache 2.0 | Hub, ampliamente usado | No ajustado a la tarea; requiere fine-tuning |
| roberta-base | 124,6 M | 512 tokens | MIT | Hub | No disponible en la informacion proporcionada |
| distilbert-base-uncased | 66 M | 512 tokens | Apache 2.0 | Hub | No disponible en la informacion proporcionada |

No hay datos publicados que permitan comparar el rendimiento de estos modelos en el mismo conjunto de test.

## Limitaciones y advertencias

- El propio autor indica que es una demostracion de curso y que no debe usarse para respuesta a emergencias reales, decisiones de seguridad ni verificacion de hechos.
- Los tuits son cortos y figurativos; el modelo puede confundir metaforas o usos humoristicos con desastres reales.
- Puede reflejar ruido de etiquetas presente en el dataset de origen.
- Solo procesa ingles y trunca a 128 tokens, por lo que pierde informacion en textos mas largos.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos en la clasificacion.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo no tiene validacion de produccion ni mantenimiento documentado.
- Sin descargas ni likes en el Hub; no hay evidencia de uso externo ni evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SupengQin/disaster-tweet-bert
- Demo Gradio: https://huggingface.co/spaces/SupengQin/disaster-tweet-classifier
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
