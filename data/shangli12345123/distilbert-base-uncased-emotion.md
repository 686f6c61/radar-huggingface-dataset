# ShangLi12345123/distilbert-base-uncased-emotion

## Resumen

`ShangLi12345123/distilbert-base-uncased-emotion` es un checkpoint de clasificacion de texto obtenido mediante fine-tuning de `distilbert-base-uncased` sobre el dataset Emotion (CARER) en ingles, con seis clases de emocion: tristeza, alegria, amor, ira, miedo y sorpresa. Lo publica el usuario ShangLi12345123 como resultado de un experimento academico ("Twitter emotion recognition with DistilBERT") y no como un modelo de proposito general.

Con 66,97 millones de parametros (incluida la cabeza lineal de 768 a 6 clases) y una arquitectura transformer encoder destilada, resuelve una tarea acotada de clasificacion multiclase de emociones en textos cortos en ingles, tipicamente tuits. Su relevancia practica es limitada: se trata de un artefacto docente, con 0 descargas y 0 valoraciones en el Hub en la fecha de la ficha, pero sirve como referencia reproducible de un pipeline de fine-tuning supervisado con metricas declaradas (92,25% de accuracy y 88,30 de macro-F1 en test).

La licencia Apache 2.0 y el formato `safetensors` lo hacen tecnicamente desplegable en entornos de inferencia estandar, aunque su alcance funcional queda restringido a clasificacion de emociones en ingles y a usos no criticos segun el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder destilado (DistilBERT, 6 capas, 12 cabezas, dimension oculta 768) con cabeza de clasificacion lineal de 768 a 6 clases |
| Parametros totales | 66.958.086 (66,96 M, incluida la cabeza de clasificacion) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | La del modelo base `distilbert-base-uncased`, 512 tokens; no se detalla en la model card |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser safetensors es compatible con cuantizacion a 8 y 4 bits en stacks de inferencia habituales, pero no hay conversiones publicadas por el autor |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB; libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un encoder tipo transformer de 6 capas y 66 M de parametros, al que se le anade una cabeza de clasificacion de 768 a 6 logits. El fine-tuning se realizo sobre el dataset Emotion (CARER) en ingles, con un reparto declarado de 16.000 ejemplos de entrenamiento, 2.000 de validacion y 2.000 de test, y un orden de etiquetas id2label fijado en 0 tristeza, 1 alegria, 2 amor, 3 ira, 4 miedo y 5 sorpresa.

La configuracion de entrenamiento indicada es: optimizador AdamW con decaimiento lineal de la tasa de aprendizaje, weight decay 0,02, tasa de aprendizaje 2e-5, tamano de batch efectivo 32, 2 epocas y semilla 42. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales; es un entrenamiento supervisado puro con seleccion por validacion y evaluacion unica en test con el checkpoint final. No se declara preprocesamiento especifico (longitud maxima, truncado ni limpieza de tuits), y no se mencionan innovaciones tecnicas mas alla del propio fine-tuning.

## Capacidades

- Clasificacion de texto en seis clases de emocion (tristeza, alegria, amor, ira, miedo, sorpresa) con salida de probabilidades por etiqueta.
- Procesamiento de textos cortos en ingles, adaptado al dominio de tuits y expresiones informales.
- Integracion directa con `pipeline("text-classification")` de la libreria transformers.
- Compatibilidad con Text Embeddings Inference y con endpoints compatibles, segun las etiquetas del Hub.
- Etiquetado en lote de corpus: al ser un encoder de 66 M, permite inferencia masiva sobre conjuntos grandes de frases cortas.
- No soporta tool calling, function calling, agentes, razonamiento multi paso ni generacion de texto: es un modelo discriminativo de clasificacion.
- Sin capacidades de vision, audio, modo de pensamiento ni razonamiento explicito.
- Multilingue: no; solo ingles.

## Casos de uso

- Analisis de sentimiento social en estudios academicos: sirve para replicar el experimento CARER y comparar variantes de fine-tuning de encoders destilados sobre el mismo conjunto de etiquetas.
- Monitorizacion de redes sociales a escala reducida: clasificar tuits o comentarios cortos en ingles en las seis emociones para medir la respuesta emocional ante un evento durante un periodo acotado, con lotes de miles de frases en CPU.
- Filtrado de resenas de producto en ingles: etiquetar resenas cortas por emocion dominante y priorizar las de ira o miedo para revision humana, aprovechando el bajo coste de inferencia del modelo.
- Modulo de enriquecimiento en un pipeline de datos: usar las etiquetas como caracteristica auxiliar en un sistema de analisis de conversaciones, siempre que el texto sea ingles y de longitud corta.
- Trabajo docente y evaluacion de alumnos: modelo de referencia para practicas de fine-tuning y de evaluacion con accuracy y F1 macro por clase.
- Pruebas de integracion de infraestructura de inferencia: por su tamano (0,3 GB) es util como modelo de humo para validar TGI, endpoints compatibles o pipelines de transformers en entornos nuevos.
- Preetiquetado de datasets propios en ingles: generar etiquetas iniciales sobre textos cortos para luego revisarlas manualmente, dado el rendimiento declarado de 92,25% de accuracy en test.

## Benchmarks y rendimiento

El autor publica metricas de evaluacion sobre el dataset Emotion (six-class):

| Split | Accuracy | Macro-F1 | Weighted-F1 |
|---|---:|---:|---:|
| Validacion | 93,20% | 90,12% | 93,20% |
| Test | 92,25% | 88,30% | 92,26% |

F1 por clase en validacion: sadness 0,9658; joy 0,9499; love 0,8667; anger 0,9382; fear 0,8794; surprise 0,8075.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones numericas con modelos alternativos. Los unicos datos son los de la particion del propio dataset, por lo que la comparabilidad externa es limitada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB de pesos (66,96 M de parametros) mas el overhead de activaciones, del orden de 0,5 a 1 GB en total segun el tamano de lote.
- Cuantizacion: al no haber conversiones publicadas por el autor, el ahorro depende de stacks que permitan cargar safetensors en fp16 o bf16 (unos 0,13 GB de pesos) o en 8 bits (unos 0,07 GB).
- GPU recomendadas: innecesarias; el modelo cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, incluso integradas) y funciona en CPU a velocidad util para textos cortos.
- Opciones de despliegue: `transformers` en Python (via indicada en la model card), Text Embeddings Inference (etiqueta `text-embeddings-inference`), endpoints compatibles (etiqueta `endpoints_compatible`). Para stacks tipo llama.cpp u Ollama no hay GGUF publicado; vLLM y TGI son compatibles con safetensors, pero el autor no los documenta.
- Latencia y throughput: no disponibles; no se proporcionan mediciones. Se espera un throughput alto en CPU y GPU para secuencias de pocas decenas de tokens por el reducido tamano del modelo, pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|---|
| ShangLi12345123/distilbert-base-uncased-emotion | 66,96 M | 512 tokens (modelo base) | Apache 2.0 | Hub, 0 descargas | Accuracy 92,25%, macro-F1 88,30 en test (dataset Emotion) |
| distilbert-base-uncased | 66,96 M | 512 tokens | Apache 2.0 | Hub, ampliamente usado | No aplica: modelo general sin cabeza de emociones |
| bert-base-uncased-emotion u otros fine-tunes de BERT en CARER | 110 M (BERT base) | 512 tokens | Apache 2.0 (BERT) | Varios checkpoints en el Hub | No verificado en la busqueda web realizada para esta ficha |
| roberta-base-emotion u otros fine-tunes de RoBERTa en CARER | 125 M | 512 tokens | MIT (RoBERTa) | Varios checkpoints en el Hub | No verificado en la busqueda web realizada para esta ficha |

La comparacion cuantitativa con otros checkpoints de emocion en CARER no esta disponible en la informacion proporcionada; cualquier dato de terceros deberia verificarse antes de tomar decisiones de produccion.

## Limitaciones y advertencias

- Destinado por el propio autor a investigacion educativa sobre textos cortos en ingles; no debe usarse en decisiones de alto impacto (seleccion de personal, diagnostico, moderacion con consecuencias legales).
- Dataset desbalanceado: las clases `love` y `surprise` concentran mas errores (F1 en validacion de 0,8667 y 0,8075 frente a 0,9658 de `sadness`).
- Sensibilidad documentada a sarcasmo, negacion, emociones mixtas y perturbaciones adversariales simples a nivel de palabra clave.
- Solo ingles: cualquier texto en otros idiomas produce etiquetas no fiables.
- Riesgo de sobreajuste al dominio Twitter (texto corto e informal); el comportamiento en textos largos, tecnicos o formales no esta evaluado.
- No hay evaluacion de sesgo demografico ni lingu es: no se ha publicado analisis de sesgos por genero, raza o dialecto.
- Alucinacion: no aplica como generacion, pero si existe riesgo de etiquetado incorrecto confiado (clasificacion erronea con probabilidades altas) en casos ambiguos.
- El modelo base es `uncased`, por lo que se descarta informacion de mayusculas que puede ser relevante en enfasis o grito.
- Licencia Apache 2.0 permite uso comercial y modificaciones, con obligacion de conservar avisos; a cambio, el checkpoint no tiene soporte, versionado ni garantias del autor.
- Reputacion muy baja en el Hub (0 descargas, 0 likes) y creado y actualizado el mismo dia: no hay evidencia de uso en produccion ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/ShangLi12345123/distilbert-base-uncased-emotion
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset Emotion (CARER): https://huggingface.co/datasets/emotion
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
