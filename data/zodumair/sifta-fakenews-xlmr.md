# zodumair/sifta-fakenews-xlmr

## Resumen

SIFTA-fakenews-xlmr es un modelo de clasificacion de texto en binario (TRUE/FAKE) obtenido mediante fine-tuning de `xlm-roberta-base` sobre un corpus combinado de noticias falsas en ingles y urdu. Lo desarrolla Muhammad Umair Khan (batch 2023F-BCET-010) en el Sir Syed University of Engineering and Technology de Karachi, como componente central de la plataforma SIFTA de deteccion de desinformacion, presentada como proyecto de fin de carrera 2025-26.

El modelo resuelve la tarea de detectar noticias falsas en entornos multilingues de bajos recursos, cubriendo ingles y urdu con un unico checkpoint de aproximadamente 278 millones de parametros. Su relevancia radica en que la mayoria de los detectores de desinformacion publicados se limitan al ingles; este modelo incorpora el corpus UrduFakeNews-AxToGrind para extender la clasificacion al urdu, un idioma con escasa cobertura en herramientas de verificacion automatica.

La arquitectura es un transformer encoder XLM-RoBERTa base con una cabeza de clasificacion binaria. El autor declara una precision del 96,96 % y un macro-F1 de 0,9695 sobre su propio split de test estratificado, con un rendimiento notablemente inferior en urdu (macro-F1 de 0,9053) que en ingles (0,9854). El modelo se distribuye bajo licencia MIT y esta pensado para integrarse en un motor de decision mas amplio que combina la probabilidad del clasificador con senales de verificacion de fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa base (transformer encoder) con cabeza de clasificacion binaria |
| Parametros totales | 278.045.186 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), urdu (ur) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Etiquetas | TRUE (clase 0), FAKE (clase 1) |
| Pipeline | text-classification |
| Tamano del repositorio | 6,7 GB |

## Arquitectura y entrenamiento

El modelo parte de `xlm-roberta-base`, un encoder transformer multilingue preentrenado con enmascaramiento de tokens sobre 100 idiomas. Sobre esa base se anade una cabeza de clasificacion binaria y se realiza un fine-tuning supervisado con `CrossEntropyLoss` ponderada por frecuencia inversa de clase para compensar el desbalance del corpus. La configuracion de entrenamiento es: 256 tokens maximos, 5 epocas, batch efectivo de 32 (16 x 2 de acumulacion de gradientes), learning rate de 2e-5 con schedule coseno y 10 % de warmup lineal, weight decay de 0,01, dropout de 0,1, early stopping con paciencia 3 sobre macro-F1 de validacion, precision mixta fp16 en GPU T4 y semilla aleatoria 42.

El conjunto de entrenamiento combina 40.536 muestras: 32.482 del dataset ISOT (noticias reales de Reuters frente a fuentes poco fiables, en ingles) y 8.054 del corpus UrduFakeNews-AxToGrind (10.106 items de redes sociales y medios paquistanies, casi balanceado con 5.039 falsas y 4.997 verdaderas, longitud media de 351 caracteres). La model card menciona tambien el dataset LIAR (12.836 declaraciones politicas de PolitiFact con etiquetas de 6 clases mapeadas a binario), aunque no queda claro si sus muestras estan incluidas en el total de 40.536 o si se citan solo como referencia. No se documenta uso de RLHF ni DPO: es un fine-tuning supervisado clasico.

## Capacidades

- Clasificacion binaria de noticias como TRUE o FAKE con una puntuacion de confianza por clase.
- Deteccion de desinformacion en ingles y urdu con un unico modelo multilingue.
- Procesamiento de titulares y fragmentos cortos de hasta 256 tokens.
- Salida de probabilidad compatible con pipelines de `transformers` y con la Inference API de Hugging Face.
- Integracion en un motor de decision de cinco niveles (Verified Real, Likely Real, Uncertain, Unable to Verify, Likely Fake) cuando se combina con senales de verificacion de fuentes.
- No soporta generacion de texto, razonamiento multi-paso, tool calling, agentes, vision ni audio: es un clasificador puro.

## Casos de uso

- Moderacion de contenidos en plataformas de noticias: el modelo puntua titulares y entradas breves en ingles y urdu antes de su publicacion, permitiendo marcar automaticamente contenidos con alta probabilidad de ser falsos para revision humana.
- Verificacion rapida en redacciones: un periodista puede pasar un titular sospechoso por el pipeline y obtener una probabilidad de FAKE en milisegundos, usando el resultado como primera senal antes de contrastar con fuentes primarias.
- Filtrado de bulos en redes sociales paquistanies: al cubrir urdu con macro-F1 de 0,9053, es adecuado para prefiltrar publicaciones en urdu en un flujo de moderacion que despues revise un humano.
- Componente de un sistema de alerta temprana de desinformacion: integrado via Inference API en un backend que combina la probabilidad del clasificador con senales de verificacion de fuentes para emitir un veredicto de confianza de cinco clases.
- Analisis de corpus historicos de noticias: clasificar articulos de ISOT o de medios paquistanies en lote para estudiar la evolucion de la desinformacion en un periodo concreto.
- Investigacion academica en PLN multilingue de bajos recursos: servir como linea base reproducible (semilla 42, hiperparametros documentados) para comparar tecnicas de deteccion de noticias falsas en urdu.
- Deteccion de campanas coordinadas: procesar grandes volumenes de titulares en streaming y agrupar los clasificados como FAKE para identificar patrones de difusion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Accuracy (test estratificado, 5.067 muestras) | 0,9696 |
| Macro F1 | 0,9695 |
| F1 clase TRUE | 0,9676 |
| F1 clase FAKE | 0,9713 |
| Macro F1 en ingles | 0,9854 |
| Macro F1 en urdu | 0,9053 |

Informe de clasificacion completo:

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| TRUE | 0,9632 | 0,9721 | 0,9676 | 2.369 |
| FAKE | 0,9753 | 0,9674 | 0,9713 | 2.698 |
| Accuracy | | | 0,9696 | 5.067 |
| Macro avg | 0,9693 | 0,9698 | 0,9695 | 5.067 |
| Weighted avg | 0,9697 | 0,9696 | 0,9696 | 5.067 |

Matriz de confusion: 2.303 verdaderos negativos, 66 falsos positivos, 88 falsos negativos, 2.610 verdaderos positivos. Recall de TRUE del 97,2 % y de FAKE del 96,7 %.

Advertencia del propio autor: existe una version posterior, `sifta-fake-news-detector-v2`, que obtuvo un 79,5 % de accuracy sobre 200 afirmaciones reales retenidas; este modelo no formo parte de esa prueba y su 0,9696 procede de su propio split de test.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB solo para pesos (278 M de parametros), mas overhead de activaciones; en fp16 alrededor de 560 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en fp16; el entrenamiento se realizo en una T4 (16 GB).
- Cabe en GPU de consumo: si, en tarjetas como GTX 1660, RTX 3050, RTX 3060 o superiores, con margen amplio.
- Tambien es viable en CPU para inferencia por lotes de titulares cortos, dado el tamano moderado del modelo.
- Opciones de despliegue: `transformers` pipeline, Inference API de Hugging Face (usada por el backend de SIFTA), y en general cualquier runtime compatible con safetensors (vLLM, TGI, ONNX Runtime). No se documenta una version GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| sifta-fakenews-xlmr | 278 M | 256 tokens | en, ur | MIT | Accuracy 0,9696 en su propio test |
| xlm-roberta-base (base sin fine-tuning) | 278 M | 512 tokens | 100 idiomas | MIT | No es un clasificador de noticias falsas; requiere fine-tuning |
| sifta-fake-news-detector-v2 | no disponible | no disponible | no disponible | no disponible | 79,5 % accuracy en 200 afirmaciones reales retenidas |

No se dispone de datos publicados de otros clasificadores comparables de noticias falsas en urdu en la informacion proporcionada.

## Limitaciones y advertencias

- Optimizado para titulares y extractos cortos de menos de 256 tokens; textos mas largos se truncan.
- El rendimiento en urdu (macro-F1 de 0,9053) es inferior al de ingles (0,9854) por el menor tamano del corpus de entrenamiento en urdu.
- La satira y los articulos de opinion pueden clasificarse erroneamente.
- El autor recomienda usarlo junto a verificacion de fuentes y no como unica herramienta de decision.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos: 66 FP y 88 FN en el test.
- Las metricas de 0,9696 proceden del propio split de test del autor y no han sido verificadas de forma independiente; la evaluacion externa de la version v2 sobre 200 afirmaciones reales arrojo un 79,5 %, lo que sugiere una posible brecha entre el rendimiento en distribucion y el rendimiento en el mundo real.
- No hay informacion sobre sesgos demograficos, politicos o geograficos del corpus de entrenamiento.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene revisar las condiciones de los datasets de origen (ISOT, LIAR, UrduFakeNews-AxToGrind) si se redistribuyen datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zodumair/sifta-fakenews-xlmr
- Version posterior: https://huggingface.co/zodumair/sifta-fake-news-detector-v2
- Modelo base: https://huggingface.co/xlm-roberta-base
- Plataforma SIFTA: https://sifta.site
- Dataset LIAR (Wang, 2017): no disponible como enlace directo en la informacion proporcionada
- Dataset GonzaloA/fake_news: https://huggingface.co/datasets/GonzaloA/fake_news
- Dataset UrduFakeNews-AxToGrind: no disponible como enlace directo en la informacion proporcionada
