# SpiderHomie/goodjob

## Resumen

GoodJob es un clasificador de texto basado en `bert-base-uncased` desarrollado por el usuario SpiderHomie. Su funcion es leer publicaciones de Twitter/X o LinkedIn y clasificarlas en cuatro categorias relacionadas con la busqueda de oportunidades laborales: ML Job (empleo en IA/ML), Job (empleo en ingenieria de software, freelance y servicios), Other (trabajo remunerado fuera del software, como anotacion o RLHF) y Not Job (todo lo demas, incluidas personas que buscan empleo).

El modelo resuelve un problema concreto de los pipelines de descubrimiento de oportunidades: filtrar el ruido de las redes sociales para surfacer ofertas de trabajo relevantes. En lugar de generar texto, produce una clasificacion de cuatro clases con probabilidades asociadas y dos campos derivados: `is_job` (que equivale a `type != "Not Job"`) y `p_job` (que equivale a `1 - P("Not Job")`).

Con 109,5 millones de parametros y una ventana de entrada de 256 tokens, es un modelo compacto pensado para inferencia economica, incluso en CPU. Su relevancia actual reside en que ofrece un componente especializado y ligero para automatizar la deteccion de oportunidades laborales a gran escala, con metricas declaradas de accuracy del 87,2% y macro-F1 de 0,854 en el conjunto de test retenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base) |
| Parametros totales | 109.485.316 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (entradas mas largas se truncan) |
| Tipos de cuantizacion | No disponible (el autor reporta inferencia en CPU sin cuantizacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors, ONNX |
| Modelo base | google-bert/bert-base-uncased |
| Tarea | Clasificacion de texto (4 clases) |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

GoodJob parte de `bert-base-uncased`, un transformer encoder de 12 capas y 768 dimensiones ocultas, adaptado como cabecera de clasificacion de secuencias para cuatro clases. El modelo utiliza codigo personalizado (`trust_remote_code=True`) que expone un metodo `predict` para clasificar una o varias publicaciones y devolver un diccionario con la clase predicha, las probabilidades por clase, `is_job` y `p_job`.

El autor no detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se indica que la evaluacion se realizo con particiones de validacion y test separadas, agrupando las publicaciones por autor para evitar que una misma cuenta apareciera en train, validacion y test, lo que reduce la fuga de informacion. El modelo solo utiliza el texto de la publicacion como entrada.

## Capacidades

- Clasificacion de texto en cuatro categorias: ML Job, Job, Other y Not Job.
- Generacion de probabilidades por clase (`type_probs`) para umbralizar decisiones.
- Campo derivado `is_job` para filtrar oportunidades de empleo.
- Campo derivado `p_job` para ajustar el equilibrio entre precision y recall mediante un umbral configurable.
- Procesamiento por lotes (`batch_size`) con seleccion automatica de dispositivo (`device="auto"`).
- Acceso a logits crudos mediante la llamada estandar de transformers.
- Capacidad multilingue limitada al ingles.
- No soporta tool calling, agentes, vision ni audio.

## Casos de uso

- Descubrimiento de ofertas en redes sociales: el modelo permite procesar flujos de publicaciones de Twitter/X o LinkedIn y filtrar las que describen oportunidades laborales, usando `p_job` con un umbral para priorizar recall o precision segun el objetivo del pipeline.
- Monitorizacion de contratacion en IA/ML: la clase ML Job permite aislar ofertas especificas de inteligencia artificial y machine learning, util para paneles de seguimiento del mercado laboral.
- Agregadores de freelance y servicios: la clase Job captura trabajos de ingenieria de software, freelance y servicios, lo que facilita construir un feed de encargos para plataformas de talento.
- Filtrado de ruido en datasets de investigacion: al clasificar como Not Job las publicaciones irrelevantes, el modelo sirve para limpiar corpus de redes sociales antes de analisis posteriores.
- Deteccion de gigs de anotacion y RLHF: la clase Other identifica trabajos remunerados fuera del software, como tareas de etiquetado, util para plataformas que reclutan anotadores.
- Enrutamiento de candidaturas: el campo `is_job` permite separar automaticamente publicaciones de personas que buscan empleo (Not Job) de las que ofrecen trabajo, evitando falsos positivos en sistemas de alertas.
- Procesamiento a escala en CPU: con un throughput medido de 35,9 a 39,0 publicaciones por segundo en CPU de 6 hilos, el modelo es adecuado para trabajos por lotes sin GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Accuracy (test retenido) | 0,872 |
| Macro-F1 (test retenido) | 0,854 |

Metricas detalladas del conjunto de test retenido (823 muestras) segun la model card:

| Clase | Precision | Recall | F1 | Soporte |
|---|---:|---:|---:|---:|
| ML Job | 0,840 | 0,894 | 0,866 | 94 |
| Job | 0,949 | 0,876 | 0,911 | 346 |
| Other | 0,865 | 0,847 | 0,856 | 170 |
| Not Job | 0,892 | 0,981 | 0,934 | 213 |

Rendimiento en CPU (6 hilos, batch 32, sin cuantizacion, solo forward pass):

| Split | Latencia por publicacion | Throughput |
|---|---:|---:|
| Validacion | 27,86 ms | 35,9 publicaciones/s |
| Test | 25,62 ms | 39,0 publicaciones/s |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 109,5 millones de parametros; puede reducirse aun mas con cuantizacion, aunque el autor no reporta configuraciones cuantizadas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en GPU de datacenter (A100, H100) si se comparte con otros servicios.
- Cabe en GPU consumer y en CPU: el autor reporta inferencia en CPU con 6 hilos a 35,9-39,0 publicaciones por segundo.
- Opciones de despliegue: transformers con `trust_remote_code=True`, exportacion ONNX incluida en el repositorio; compatible con frameworks de servicio estandar de transformers.
- Latencia y throughput: medidos en CPU (ver seccion de benchmarks); no se reportan mediciones en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GoodJob (SpiderHomie) | 109,5 M | 256 tokens | Clasificacion de ofertas laborales (4 clases) | No disponible | Hugging Face |
| bert-base-uncased (Google) | 110 M | 512 tokens | Modelo base generico | Apache 2.0 | Hugging Face |
| DistilBERT base | 66 M | 512 tokens | Modelo base generico | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros clasificadores especializados en ofertas laborales con los que comparar directamente; los modelos anteriores son alternativas genericas de la misma familia de tamano.

## Limitaciones y advertencias

- Solo admite ingles; el rendimiento en otros idiomas no esta evaluado.
- La ventana de entrada es de 256 tokens y las publicaciones mas largas se truncan, lo que puede perder informacion relevante.
- El modelo solo utiliza el texto de la publicacion; no analiza metadatos, imagenes ni enlaces.
- Riesgo de confusion entre las clases Job y Other: el autor reporta 20 casos de Job predicho como Other y 12 de Job predicho como ML Job en el test retenido.
- Las metricas por clase se basan en muestras finitas (94 para ML Job, 170 para Other), por lo que diferencias pequenas deben interpretarse con cautela.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- La licencia no esta disponible, lo que impide confirmar si se permite el uso comercial; es necesario contactar con el autor antes de usarlo en produccion.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene revisarlo antes de desplegarlo.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea en publicaciones ambiguas o con sarcasmo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpiderHomie/goodjob
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
