# pmarsan/clasificador-muchocine

## Resumen

clasificador-muchocine es un modelo de clasificación de texto en castellano obtenido mediante fine-tuning supervisado de mrm8488/electricidad-base-discriminator, un modelo base de tipo Electra entrenado especificamente para espanol. Lo desarrolla el usuario pmarsan y se publica en Hugging Face bajo la libreria transformers. El modelo resuelve una tarea de clasificacion de textos, presumiblemente relacionados con la web Muchocine (criticas o resenas de cine), aunque la model card no explicita las etiquetas ni el dataset utilizado.

Tecnicamente se trata de un transformer encoder de tipo Electra con 109.854.725 parametros totales, lo que corresponde a la variante base (aproximadamente 110 millones de parametros). El entrenamiento se realizo durante 3 epocas con un learning rate de 5e-05, batch size de 64 y optimizador AdamW, alcanzando una accuracy de 0,9984 y una perdida de validacion de 0,0104 sobre el conjunto de evaluacion.

Su relevancia es limitada: se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, y con una model card generada automaticamente por el Trainer que deja sin documentar aspectos esenciales (dataset, etiquetas, limitaciones). Resulta util como ejemplo de fine-tuning de Electricidad para clasificacion binaria o multiclase de resenas, pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Electra (transformer encoder, discriminador) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar via transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | no disponible (modelo base entrenado en espanol) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | mrm8488/electricidad-base-discriminator |
| Pipeline | text-classification |
| Tamano del repo | 0,4 GB |
| Framework | transformers 5.26.0, PyTorch 2.14.1+cu130, Datasets 5.2.0, Tokenizers 0.23.3 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de mrm8488/electricidad-base-discriminator, un Electra base para espanol. Electra emplea un esquema de preentrenamiento tipo discriminador: en lugar de predecir tokens enmascarados (como BERT), un generador produce tokens plausibles y el discriminador aprende a distinguir cuales son originales y cuales reemplazados, lo que proporciona senal densa en todas las posiciones y mejora la eficiencia del preentrenamiento. La variante base de Electricidad ronda los 110 millones de parametros, coherente con los 109.854.725 reportados.

El fine-tuning se realizo con el Trainer de transformers durante 3 epocas, learning rate 5e-05, batch size de entrenamiento y evaluacion de 64, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, y scheduler lineal. La evolucion de la perdida de validacion (0,0405 en la epoca 1, 0,0148 en la 2 y 0,0104 en la 3) y de la accuracy (0,9904, 0,9968 y 0,9984) muestra una convergencia rapida y sin signos de sobreajuste en el conjunto de evaluacion reportado. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, el numero de etiquetas ni si hubo aumentacion de datos o validacion cruzada.

## Capacidades

- Clasificacion de texto: el pipeline text-classification devuelve etiquetas y puntuaciones para un texto de entrada; el numero y nombre de las etiquetas no esta documentado en la model card.
- Clasificacion de resenas o criticas: por el nombre del modelo (muchocine), se orienta a clasificar textos de resenas cinematograficas, presumiblemente en categorias de sentimiento o puntuacion.
- Procesamiento de texto en espanol: el modelo base Electricidad esta entrenado en espanol, por lo que la tokenizacion y las representaciones estan adaptadas a ese idioma.
- No soporta generacion de texto: es un encoder discriminativo, no un modelo causal.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues: no documentadas; el modelo base es monolingue en espanol.

## Casos de uso

- Clasificacion de sentimiento en resenas de cine: el modelo puede asignar una etiqueta de polaridad a criticas de peliculas en espanol, aprovechando el fine-tuning sobre el dominio Muchocine. Es adecuado por su bajo coste de inferencia (110 M de parametros) y su alta accuracy reportada en validacion.
- Moderacion de comentarios en plataformas de contenido: se puede usar para etiquetar comentarios de usuarios en categorias predefinidas (por ejemplo, positivos, negativos, ofensivos) antes de publicarlos, con un coste computacional minimo.
- Enrutamiento de tickets de soporte: integrado en un pipeline de NLP, clasifica el texto de un ticket en categorias para dirigirlo al equipo adecuado; su tamano permite ejecutarlo en CPU con latencia baja.
- Etiquetado automatico de corpus: para proyectos de investigacion que necesiten anotar grandes volumenes de resenas en espanol, el modelo puede servir como preetiquetador y reducir el trabajo manual, sujeto a revision humana.
- Filtrado de resenas en e-commerce o agregadores: clasificar resenas de productos o contenidos en categorias de calidad o sentimiento para alimentar sistemas de recomendacion o dashboards de analitica.
- Baseline en experimentos de clasificacion: por su tamano reducido y su naturaleza de fine-tuning estandar, sirve como linea base reproducible para comparar con modelos mayores (RoBERTa, DeBERTa, LLMs) en tareas de clasificacion en espanol.
- Deteccion de resenas sospechosas o spam: si el autor entreno con etiquetas de ese tipo (no documentado), podria reutilizarse para filtrar contenido de baja calidad en plataformas de resenas.

## Benchmarks y rendimiento

La model card declara los siguientes resultados sobre el conjunto de evaluacion durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Loss (epoca 1) | 0,0405 |
| Accuracy (epoca 1) | 0,9904 |
| Loss (epoca 2) | 0,0148 |
| Accuracy (epoca 2) | 0,9968 |
| Loss (epoca 3) | 0,0104 |
| Accuracy (epoca 3) | 0,9984 |

El model-index del modelo no contiene resultados adicionales (lista vacia). No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para pesos (110 M de parametros x 4 bytes), mas activaciones y overhead del runtime; en la practica, menos de 2 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,22 GB para pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, A100, H100). Tambien funciona en CPU con latencia aceptable para clasificacion de textos cortos.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, e incluso en Raspberry Pi o entornos sin GPU para inferencia por lotes.
- Opciones de despliegue: transformers (pipeline text-classification), Text Generation Inference no aplica (no es generativo), vLLM no aplica, llama.cpp no aplica (no hay GGUF), ONNX Runtime y TorchScript son opciones viables para optimizar la inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput de miles de textos por segundo en GPU moderna y decenas por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pmarsan/clasificador-muchocine | 109,9 M | no disponible | Clasificacion de texto (es) | no disponible | Hugging Face, 0 descargas |
| mrm8488/electricidad-base-discriminator | ~110 M | no disponible | Modelo base Electra (es) | no disponible | Hugging Face |
| BERT-base-multilingual-cased (fine-tune para clasificacion) | 178 M | 512 tokens | Clasificacion multilingue | Apache 2.0 | Hugging Face, ampliamente usado |
| RoBERTa-base-bne (fine-tune para clasificacion) | 125 M | 512 tokens | Clasificacion en espanol | Apache 2.0 | Hugging Face |

La comparacion con alternativas es aproximada: no se dispone de resultados de benchmarks del modelo frente a estos, por lo que la eleccion entre ellos deberia basarse en validacion propia sobre el dominio objetivo. La ventaja principal de clasificador-muchocine es su especializacion en el dominio Muchocine y su bajo coste; su desventaja es la falta de documentacion, licencia e idiomas declarados.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor; el modelo base Electricidad tampoco declara licencia en la informacion proporcionada.
- Model card incompleta: generada automaticamente por el Trainer, sin descripcion del dataset, etiquetas, numero de clases ni limitaciones. No se puede saber que etiquetas devuelve el pipeline sin inspeccionar la configuracion.
- Riesgo de sobreajuste al dominio: la accuracy de 0,9984 en validacion sugiere un conjunto de evaluacion pequeno o poco diverso; el rendimiento en produccion sobre textos fuera de dominio puede ser muy inferior.
- Sesgos desconocidos: al no documentarse la composicion del dataset de entrenamiento, no se pueden evaluar sesgos de genero, origen o ideologia en las etiquetas.
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero si de clasificaciones erroneas con alta confianza en entradas fuera de distribucion.
- Limitaciones de contexto: no se documenta la longitud maxima de entrada; el modelo base Electra suele limitarse a 512 tokens, por lo que textos mas largos requeriran truncamiento.
- Idioma: aunque el modelo base es en espanol, la model card no declara idiomas soportados; no se garantiza un buen rendimiento en otras lenguas.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion ni validacion independiente.
- Fecha de creacion futura (2026-12-05) en los metadatos: conviene verificar la procedencia y el estado real del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pmarsan/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Paper de Electra: https://arxiv.org/abs/2003.10555
- Documentacion de transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
