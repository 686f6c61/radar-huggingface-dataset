# paulacp95/clasificador-muchocine

## Resumen

clasificador-muchocine es un modelo de clasificación de texto en castellano obtenido mediante fine-tuning del modelo base mrm8488/electricidad-base-discriminator, un transformer tipo Electra entrenado especificamente para espanol. Lo desarrolla el usuario paulacp95 y esta publicado en Hugging Face bajo el pipeline de text-classification. El modelo resuelve una tarea concreta de clasificacion binaria o multiclase sobre textos, presumiblemente relacionados con el dominio de Muchocine (un corpus clasico de criticas de cine en espanol), aunque la model card no detalla el numero de etiquetas ni la naturaleza exacta del dataset de entrenamiento.

El modelo cuenta con 109.854.725 parametros (aproximadamente 110 millones), lo que lo situa en la categoria de modelos base ligeros, adecuados para inferencia en CPU o GPU de consumo. Se distribuye en formato safetensors con un tamano de repositorio de 0,9 GB, e incluye la etiqueta endpoints_compatible, lo que indica que puede desplegarse en la infraestructura de Inference Endpoints de Hugging Face.

Su relevancia es limitada pero practica: se trata de un clasificador especializado y ligero, con un accuracy declarado de 0,9981 en el conjunto de evaluacion, lo que sugiere un ajuste muy estrecho al dominio de entrenamiento. Es util como ejemplo de fine-tuning de Electricidad para tareas de clasificacion en espanol, pero la ausencia de documentacion sobre el dataset, las etiquetas y las limitaciones hace que deba evaluarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Electra (transformer encoder, discriminador) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Electricidad usa tipicamente 512 tokens, pero no se confirma en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es de espanol) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en mrm8488/electricidad-base-discriminator, un transformer tipo Electra en su variante discriminadora. Electra emplea un esquema de preentrenamiento tipo replaced token detection, en el que el discriminador aprende a distinguir tokens originales de tokens sustituidos por un generador, lo que resulta mas eficiente en computo que el enmascaramiento clasico de BERT. El modelo base Electricidad fue entrenado especificamente sobre corpus en espanol.

El fine-tuning se realizo con el Trainer de Hugging Face durante 3 epocas, con learning rate 5e-05, batch size de 64 (tanto en entrenamiento como en evaluacion), semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, y scheduler lineal. El conjunto de entrenamiento no se especifica en la model card ("None dataset"), aunque el nombre del modelo sugiere el corpus Muchocine de criticas cinematograficas. La perdida de validacion final fue de 0,0146 y el accuracy de 0,9981. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo esperable en un clasificador.

## Capacidades

- Clasificacion de texto: tarea principal del modelo, con salida de etiquetas de clase sobre textos de entrada.
- Especializacion en dominio: por el nombre y el origen, orientado a criticas de cine en espanol (corpus Muchocine).
- Inferencia ligera: 110 millones de parametros permiten ejecucion rapida en CPU y GPU de consumo.
- Compatibilidad con Inference Endpoints: la etiqueta endpoints_compatible indica despliegue directo en la infraestructura de Hugging Face.
- Integracion con transformers: carga estandar mediante AutoModelForSequenceClassification y AutoTokenizer.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking: es un clasificador, no un modelo generativo.
- Capacidades multilingues: no documentadas; el modelo base es de espanol, por lo que se espera un rendimiento limitado fuera de ese idioma.

## Casos de uso

- Clasificacion de criticas cinematograficas: el escenario natural del modelo. Recibiria un texto de resena y devolveria una etiqueta (por ejemplo, positiva o negativa), aprovechando el ajuste sobre el corpus Muchocine.
- Moderacion de resenas de usuario: en una plataforma de cine, el modelo podria filtrar o etiquetar automaticamente resenas para su enrutamiento a moderacion humana o a secciones tematicas.
- Analisis de sentimiento en espanol: como clasificador de polaridad sobre textos breves en castellano, siempre que se valide su comportamiento fuera del dominio de entrenamiento.
- Etiquetado de datasets: uso como anotador automatico de grandes volumenes de resenas para preetiquetar y acelerar la revision manual.
- Enrutamiento de tickets o comentarios: en un sistema de atencion al cliente de un portal de cine, clasificar mensajes por tematica o sentimiento para dirigirlos al equipo adecuado.
- Prototipado rapido de pipelines de NLP: por su tamano reducido, sirve como baseline en experimentos de clasificacion en espanol antes de escalar a modelos mayores.
- Inferencia en entornos con recursos limitados: despliegue en CPU o en GPUs de gama baja para servicios de bajo coste y alta disponibilidad.

## Benchmarks y rendimiento

La model card declara los siguientes resultados sobre el conjunto de evaluacion, sin especificar su composicion:

| Metrica | Valor |
|---|---|
| Loss (validacion) | 0,0146 |
| Accuracy | 0,9981 |

Evolucion por epoca segun la model card:

| Epoca | Step | Training loss | Validation loss | Accuracy |
|---|---|---|---|---|
| 1.0 | 654 | 0,0563 | 0,0341 | 0,9940 |
| 2.0 | 1308 | 0,0222 | 0,0166 | 0,9980 |
| 3.0 | 1962 | 0,0053 | 0,0146 | 0,9981 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El model-index del autor no contiene resultados adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,44 GB solo para pesos (110 M de parametros); en fp16, unos 0,22 GB. Con overhead de activaciones y tokenizador, el consumo real se situa en torno a 0,5-1 GB en fp32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tambien funciona en CPU. No requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en Raspberry Pi para inferencia por lotes pequenos.
- Opciones de despliegue: transformers con PyTorch, Hugging Face Inference Endpoints (etiqueta endpoints_compatible), ONNX Runtime, y en general cualquier runtime compatible con modelos de clasificacion de transformers. No se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia de milisegundos por muestra en GPU y de decenas de milisegundos en CPU, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-muchocine | 109,9 M | no disponible | Clasificacion de texto (espanol) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | no disponible | Modelo base Electra (espanol) | no disponible | Hugging Face |
| BERT-base-multilingual-cased | ~178 M | 512 | Clasificacion/generacion de representaciones | Apache 2.0 | Hugging Face |
| RoBERTa-base-bne | ~125 M | 512 | Modelo base en espanol | no disponible | Hugging Face |

La comparativa se limita a modelos base de tamano similar, ya que no se dispone de datos de rendimiento comparables del clasificador. El modelo de referencia directa es su base Electricidad; frente a BERT multilingual aporta especializacion en espanol, y frente a RoBERTa-BNE no hay datos que permitan comparar rendimiento en esta tarea concreta.

## Limitaciones y advertencias

- Documentacion insuficiente: la model card no especifica el dataset, el numero de etiquetas, el esquema de clases ni el proceso de anotacion, lo que impide conocer con precision que predice el modelo.
- Riesgo de sobreajuste: un accuracy de 0,9981 con solo 3 epocas y sin descripcion del conjunto de evaluacion sugiere un ajuste muy estrecho al dominio; el rendimiento fuera de ese dominio puede degradarse notablemente.
- Sesgos desconocidos: al no documentarse la composicion del dataset de entrenamiento, no es posible evaluar sesgos de genero, origen o tematica.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si existe riesgo de clasificaciones erroneas con alta confianza en entradas fuera de distribucion.
- Limitaciones de idioma: el modelo base es de espanol; su uso en otros idiomas no esta validado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor o revisar la licencia del modelo base antes de usarlo en produccion.
- Sin mantenimiento documentado: 26 descargas y 0 likes indican un modelo de nicho sin validacion por parte de la comunidad.
- Fecha de creacion futura en los metadatos (2026-12-05): conviene verificar la integridad del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paulacp95/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Repositorio de transformers: https://github.com/huggingface/transformers
- Documentacion de Inference Endpoints: https://huggingface.co/docs/inference-endpoints
