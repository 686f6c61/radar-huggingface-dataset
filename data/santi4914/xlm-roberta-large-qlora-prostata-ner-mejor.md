# Santi4914/xlm-roberta-large-qlora-prostata-ner-mejor

## Resumen

El modelo `Santi4914/xlm-roberta-large-qlora-prostata-ner-mejor` es un ajuste fino mediante QLoRA del modelo base `FacebookAI/xlm-roberta-large` para la tarea de reconocimiento de entidades nombradas (NER) sobre un corpus denominado "próstata". Segun la model card, se trata de un trabajo academico del Taller 2 de la asignatura de Procesamiento de Lenguaje Natural de la Universidad del Valle. El autor es el usuario de Hugging Face Santi4914.

El modelo parte de la arquitectura XLM-RoBERTa en su variante large (encoder transformer multilingue) y aplica un adaptador LoRA entrenado en cuantizacion de 4 bits (NF4) sobre el modelo base. No se trata de un modelo generativo, sino de un clasificador de tokens orientado a extraer entidades de un dominio muy concreto: textos relacionados con prostata, presumiblemente informes clinicos o literatura biomedica en espanol.

Su relevancia es limitada y de nicho: es un artefacto de investigacion academica con un rendimiento declarado alto en el conjunto de prueba (F1 de 0,9707), pero publicado sin pipeline declarado, sin licencia especificada y con un repositorio de 0,0 GB, lo que sugiere que los pesos del adaptador podrian no estar efectivamente subidos o ser de tamano despreciable. No debe considerarse un modelo listo para produccion sin verificacion previa de los artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con adaptador LoRA y cuantizacion QLoRA NF4 |
| Parametros totales | no disponible (el modelo base XLM-RoBERTa large tiene aproximadamente 560 M, pero no se confirma en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base XLM-RoBERTa admite 512 tokens, pero no se especifica en la informacion) |
| Tipos de cuantizacion | 4 bits NF4 para el modelo base durante la carga; el adaptador LoRA se almacena presumiblemente en safetensors |
| Idiomas soportados | no disponible (el modelo base es multilingue, pero el ajuste se orienta a un corpus concreto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo se construye sobre `FacebookAI/xlm-roberta-large`, un encoder transformer multilingue basado en RoBERTa con vocabulario SentencePiece. Sobre este se aplica QLoRA: el modelo base se cuantiza a 4 bits en formato NF4 y se entrena un adaptador LoRA de bajo rango, lo que reduce drasticamente los requisitos de memoria durante el ajuste fino. La cabeza de clasificacion es de tipo token classification, adecuada para etiquetado BIO de entidades.

Segun la model card, el entrenamiento se realizo durante 6 epocas con un tamano de lote de 8, seleccionado como el mejor entre las configuraciones de lote 8, 16 y 32 en funcion del F1 de validacion; la mejor epoca fue la sexta. No se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de regularizacion o decodificacion especulativa. Tampoco se especifica el esquema de etiquetas NER utilizado ni el origen exacto del corpus "prostata".

## Capacidades

- Reconocimiento de entidades nombradas (NER) sobre textos del dominio del corpus de prostata.
- Clasificacion a nivel de token con etiquetas BIO (presumiblemente, aunque el esquema exacto no se detalla).
- Ajuste mediante adaptador LoRA cargable con `PeftModel.from_pretrained` sobre el modelo base cuantizado en 4 bits.
- Capacidad multilingue heredada del modelo base XLM-RoBERTa, aunque no se confirma su rendimiento fuera del dominio de entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Extraccion de entidades en informes clinicos de urologia: el modelo puede etiquetar terminos relacionados con prostata (patologias, procedimientos, marcadores) en textos biomedicos, aprovechando el ajuste especifico sobre ese dominio.
- Preprocesamiento de corpus de investigacion: util para anotar automaticamente grandes volumenes de literatura sobre prostata antes de un analisis cualitativo o de mineria de texto.
- Prototipado academico de pipelines NER: sirve como punto de partida para comparar estrategias de cuantizacion y ajuste con LoRA en tareas de etiquetado de secuencias.
- Enriquecimiento de bases de datos clinicas: el modelo puede extraer menciones de entidades para poblar campos estructurados en un sistema de gestion documental sanitaria.
- Filtrado y clasificacion de documentos: combinado con reglas, puede priorizar documentos que contengan entidades de interes en un repositorio biomedico.
- Docencia y reproduccion de experimentos: el repositorio incluye `desempeno_batches.json` con metricas por lote, lo que facilita reproducir y comparar configuraciones de entrenamiento en un contexto formativo.
- Analisis de historias clinicas anonimizadas: extraccion de entidades para auditoria o estudios retrospectivos, siempre que se verifique la calidad del adaptador y se cumplan las normativas de proteccion de datos.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card y corresponden al conjunto de prueba del corpus propio, no a benchmarks estandar:

| Metrica | Valor (conjunto de prueba) |
|---|---|
| Precision | 0,9682 |
| Recall | 0,9732 |
| F1 | 0,9707 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, GLUE, etc.) en la informacion disponible. Las metricas anteriores no son comparables con las de otros modelos fuera de este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: al cargar el modelo base en 4 bits NF4, el uso de memoria ronda los 1-2 GB, mas el adaptador LoRA, que es de tamano reducido. No se dispone de mediciones oficiales.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM deberia ser suficiente para el modelo base cuantizado; una RTX 3060 o superior es un margen comodo. Para entrenamiento o ajuste adicional, se recomienda una GPU con 16 GB o mas (RTX 4090, A100, H100).
- Cabe en GPU consumer: si, presumiblemente en la mayoria de GPU modernas con 4 GB o mas, dada la cuantizacion a 4 bits.
- Opciones de despliegue: al ser un modelo de token classification con adaptador PEFT, el despliegue tipico es mediante la libreria `transformers` junto con `peft`, cargando el modelo base cuantizado y el adaptador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas, ya que no hay benchmarks estandar publicados ni se detalla el esquema de etiquetas. A modo orientativo, se podria comparar con el modelo base sin ajustar y con otros ajustes NER sobre XLM-RoBERTa, pero no se dispone de sus metricas en este corpus.

| Modelo | Parametros | Contexto | F1 en este corpus | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Santi4914/xlm-roberta-large-qlora-prostata-ner-mejor | no disponible (base ~560 M) | no disponible | 0,9707 (prueba) | no disponible | Hugging Face |
| FacebookAI/xlm-roberta-large (sin ajustar) | ~560 M | 512 tokens (segun documentacion del modelo base) | no disponible | MIT (segun el modelo base) | Hugging Face |
| Otros ajustes NER sobre XLM-RoBERTa | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio tiene un tamano de 0,0 GB, lo que sugiere que los pesos del adaptador podrian no estar efectivamente disponibles o ser practicamente vacios; conviene verificar la descarga antes de usarlo.
- No se especifica licencia, lo que impide determinar si el uso comercial esta permitido.
- No se declara pipeline ni idiomas soportados en la ficha de Hugging Face.
- El modelo esta ajustado a un unico corpus ("prostata") y no se ha evaluado su generalizacion a otros dominios ni a otros idiomas.
- Riesgo de sobreajuste: con 6 epocas y un unico conjunto, las metricas de prueba pueden no reflejar el rendimiento en datos externos.
- No se detalla el esquema de etiquetas ni el proceso de anotacion, lo que dificulta la interpretacion y reutilizacion de las predicciones.
- Al ser un modelo de clasificacion de tokens, no genera texto libre ni soporta conversacion, tool calling ni agentes.
- Posibles sesgos heredados del corpus de entrenamiento y del modelo base; no se documenta ninguna evaluacion de sesgos.
- Para uso clinico real seria necesario validar el modelo con datos independientes y cumplir la normativa aplicable de proteccion de datos y dispositivos medicos.

## Enlaces

- Hugging Face: https://huggingface.co/Santi4914/xlm-roberta-large-qlora-prostata-ner-mejor
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Paper de XLM-RoBERTa: https://arxiv.org/abs/1911.02116
- Paper de QLoRA: https://arxiv.org/abs/2305.14314
- Libreria PEFT: https://github.com/huggingface/peft
