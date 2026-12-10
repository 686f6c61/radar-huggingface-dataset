# sukh0i57/fake-news-distilbert-robust

## Resumen

NewsLens es un clasificador binario de texto en ingles construido mediante fine-tuning de DistilBERT sobre un corpus de articulos de noticias etiquetados como REAL o FAKE. Lo desarrolla el usuario sukh0i57 como proyecto experimental de deteccion de desinformacion, y su interes principal no reside en el rendimiento bruto sino en la honestidad con la que el autor documenta las limitaciones del modelo y la brecha entre validacion interna y evaluacion externa.

El modelo parte de distilbert-base-uncased, con 66.955.010 parametros, 6 capas de transformer, 12 cabezas de atencion y una dimension oculta de 768. Se entreno sobre 44.898 articulos (38.646 tras eliminar duplicados exactos) de un dataset compuesto por Fake.csv y True.csv, con una configuracion registrada de AdamW, learning rate 2e-5, batch size 16 y 2 epocas.

La relevancia de esta ficha es doble: por un lado, ofrece un ejemplo de clasificador ligero desplegable en CPU; por otro, documenta de forma ejemplar el fenomeno de sobreajuste a patrones del dataset, con una precision interna del 99,94 % que cae al 65,35 % en la evaluacion externa sobre WELFake. Es un caso de estudio util sobre por que no debe confiarse en metricas de validacion interna para tareas de verificacion factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado, 6 capas, 12 cabezas, hidden 768) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 posiciones maximas; limite de inferencia documentado de 256 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision completa; no se documentan variantes GGUF, ONNX ni int8) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,3 GB) |
| Vocabulario | 30.522 tokens |
| Tarea | Clasificacion binaria de texto (REAL = clase 0, FAKE = clase 1) |
| Framework | PyTorch y Transformers |

## Arquitectura y entrenamiento

DistilBERT es una version destilada de BERT-base que conserva el 97 % del rendimiento del modelo original con un 40 % menos de parametros y aproximadamente un 60 % mas rapida. La destilacion se realizo originalmente sobre el mismo corpus que BERT-base, con triple perdida (destilacion, MLM y similitud coseno entre estados ocultos). Sobre esa base, este checkpoint aplica un fine-tuning de clasificacion con una cabeza lineal de dos clases.

El entrenamiento registrado empleo AdamW con learning rate 2e-5, batch size 16, 2 epocas y longitud maxima de entrada de 256 tokens. El dataset original contenia 23.481 articulos falsos y 21.417 reales, reducidos a 38.646 tras eliminar duplicados exactos. El autor documenta ademas un experimento de robustez con conciencia de similitud para mitigar la fuga de datos entre splits. Es importante senalar que el autor advierte explicitamente de que la procedencia completa de este checkpoint concreto no se ha establecido de forma independiente, y que la asociacion entre las metricas de validacion robusta registradas y estos pesos exactos tampoco esta verificada.

## Capacidades

- Clasificacion binaria de articulos de noticias en ingles en las categorias REAL y FAKE.
- Salida de probabilidades calibradas mediante softmax sobre dos logits, lo que permite aplicar umbrales de decision personalizados.
- Procesamiento de entradas de hasta 256 tokens en inferencia (512 posiciones maximas en el encoder).
- Inferencia rapida en CPU gracias al tamano reducido del modelo (67 M de parametros).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.
- Capacidad multilingue limitada al ingles; el vocabulario es el de bert-base-uncased, sin entrenamiento especifico en otras lenguas.

## Casos de uso

- Filtrado previo en pipelines de moderacion de contenido: el modelo puede actuar como primera capa de triaje sobre titulares y cuerpo de articulos, derivando solo los casos dudosos a revision humana o a un verificador mas costoso.
- Etiquetado masivo de corpus historicos de noticias: con 67 M de parametros y ejecucion en CPU, permite clasificar cientos de miles de documentos en un servidor modesto sin GPU.
- Sistema de alertas editoriales: integrado en el CMS de un medio, marca articulos entrantes con alta probabilidad de FAKE para que un editor los revise antes de publicacion.
- Investigacion academica sobre desinformacion: sirve como baseline reproducible para comparar tecnicas de deteccion, con la advertencia documentada de que su rendimiento externo cae al 65,35 %.
- Deteccion de estilo sensacionalista: dado que el modelo aprende patrones textuales (no veracidad factual), es util para identificar registros estilisticos asociados a noticias falsas en un dominio concreto.
- Clasificacion de comentarios y respuestas en foros: con truncamiento a 256 tokens puede procesar mensajes individuales y marcar aquellos que replican patrones de bulos conocidos.
- Demo educativa sobre sesgo de dataset: el contraste entre el 99,94 % interno y el 65,35 % externo lo convierte en un caso practico ideal para ensenar fuga de datos y sobreajuste.

## Benchmarks y rendimiento

Evaluacion interna (registrada por el autor, sobre 7.727 articulos de validacion):

| Experimento | Accuracy |
|---|---|
| TF-IDF + regresion logistica | 98,51 % |
| DistilBERT original | 99,94 % |
| Experimento de validacion robusta registrado | 99,92 % |

Evaluacion externa sobre 27.196 articulos de WELFake tras eliminar solapamiento exacto con los datos de origen:

| Metrica | Resultado |
|---|---|
| Accuracy | 65,35 % |
| Precision ponderada | 75,55 % |
| Recall ponderado | 65,35 % |
| F1 ponderado | 61,53 % |
| Recall clase REAL | 33,84 % |
| Recall clase FAKE | 96,92 % |

Matriz de confusion (filas = etiqueta real, columnas = prediccion):

| Real / Predicho | REAL | FAKE |
|---|---|---|
| REAL | 4.606 | 9.005 |
| FAKE | 418 | 13.167 |

El modelo presenta un sesgo marcado hacia la clase FAKE: detecta el 96,92 % de las noticias falsas pero solo identifica correctamente el 33,84 % de las reales, con 9.005 falsos positivos sobre noticias reales.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (67 M de parametros, aproximadamente 268 MB de pesos mas activaciones); en fp16 alrededor de 150 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; incluso una GTX 1050 Ti o una iGPU moderna pueden ejecutarlo. Para lotes grandes se recomienda RTX 3060 o superior.
- Cabe holgadamente en cualquier GPU de consumo actual y en Raspberry Pi 4/5 con cuantizacion o fp32 en CPU.
- Opciones de despliegue: Transformers con PyTorch, Text Embeddings Inference (el repo es compatible con endpoints), ONNX Runtime para CPU, y exportacion manual a GGUF mediante herramientas de conversion de llama.cpp (no se publican pesos GGUF oficiales).
- Latencia y throughput: no se publican mediciones oficiales. Por el tamano del modelo, se espera inferencia en el orden de milisegundos por muestra en GPU y decenas de milisegundos en CPU, pero estos valores no estan documentados por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NewsLens (este modelo) | 66,9 M | 512 (256 en inferencia) | Clasificacion binaria REAL/FAKE | no disponible | Hugging Face, 0 descargas |
| BERT-base-uncased fine-tuned para fake news | ~110 M | 512 | Clasificacion binaria | Apache 2.0 (base) | Multiples checkpoints en HF |
| RoBERTa-base fine-tuned para deteccion de desinformacion | ~125 M | 512 | Clasificacion binaria | MIT (base) | Multiples checkpoints en HF |
| TF-IDF + regresion logistica (baseline del autor) | no aplica | no aplica | Clasificacion binaria | no aplica | Reproducible con scikit-learn |

No se dispone de benchmarks comparativos publicados entre este checkpoint y las alternativas citadas en la informacion proporcionada. El propio autor incluye el baseline TF-IDF como referencia interna con un 98,51 % de accuracy en validacion, lo que sugiere que gran parte de la senal aprendida es capturable con modelos mucho mas simples.

## Limitaciones y advertencias

- El modelo clasifica patrones textuales, no veracidad factual: una noticia real redactada en estilo sensacionalista puede clasificarse como FAKE y viceversa. El autor lo advierte explicitamente.
- Brecha severa entre validacion interna (99,94 %) y evaluacion externa (65,35 %), indicativa de sobreajuste a artefactos del dataset de entrenamiento (posible fuga por similitud, estilo de fuente o formato).
- Sesgo de clase muy marcado: recall de solo 33,84 % en la clase REAL, con 9.005 falsos positivos sobre 27.196 articulos externos. Inadecuado como unico filtro en produccion.
- La eliminacion de solapamiento exacto no elimina duplicados cercanos ni fuga por fuente, segun reconoce el autor.
- Procedencia del checkpoint no verificada de forma independiente; la relacion entre las metricas registradas y estos pesos exactos no esta establecida.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Solo ingles; no se ha evaluado su comportamiento en otras lenguas ni en dominios distintos al periodistico.
- Sin mantenimiento aparente: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de soporte o correcciones.
- No debe presentarse como sistema de verificacion de hechos ante usuarios finales sin supervision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sukh0i57/fake-news-distilbert-robust
- Repositorio del proyecto en GitHub: https://github.com/sukh0i57/fake-news-detection-distilbert
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Dataset WELFake (evaluacion externa): https://arxiv.org/abs/2104.01191
