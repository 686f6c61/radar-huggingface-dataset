# Venkatsaikiran/pubmedbert-ner-full-lora-qlora

## Resumen

Repositorio de adaptadores y pesos ajustados para reconocimiento de entidades nombradas (NER) biomédico en inglés, construido sobre el modelo base `microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract`. Lo publica el usuario Venkatsaikiran como material reproducible de un estudio comparativo titulado *Efficient and Reproducible Biomedical Named Entity Recognition: A Comparative Evaluation of Full Fine-Tuning, LoRA, and QLoRA Using PubMedBERT* (versión revisada).

Resuelve una tarea concreta de extracción de información: identificar menciones de fármacos o sustancias químicas y de enfermedades en texto biomédico, a partir del conjunto de datos BC5CDR y sus cinco etiquetas (O, B-Chemical, I-Chemical, B-Disease, I-Disease). Su relevancia ahora es metodológica: publica en un mismo repositorio las tres variantes de ajuste (completo, LoRA y QLoRA) entrenadas con semilla fija, lo que permite comparar el coste de adaptación frente al rendimiento obtenido en el mismo dato de prueba.

El modelo es un transformer encoder de tipo BERT, con pipeline `token-classification`, licencia MIT e idioma único inglés. El tamaño del repositorio es de 0,5 GB aproximados, coherente con contener las tres variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (PubMedBERT base, no-cased, vocabulario de resumenes de PubMed), con cabecera de clasificacion de tokens |
| Parametros totales | No disponible en la informacion proporcionada (arquitectura base PubMedBERT de tipo base; cifra exacta no indicada) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del encoder base; no declarada) |
| Tipos de cuantizacion | Entrenamiento con QLoRA sobre backbone cuantizado en 4 bits NF4 con doble cuantizacion |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers; adaptadores PEFT para las variantes LoRA y QLoRA) |

Otros datos disponibles: pipeline `token-classification`, biblioteca `transformers`, generado el 2026-12-28, 0 descargas y 0 likes en el momento de la ficha.

## Arquitectura y entrenamiento

La base es PubMedBERT (`BiomedNLP-PubMedBERT-base-uncased-abstract`), un encoder tipo BERT entrenado sobre resumenes de PubMed, adaptado aqui con una cabecera de clasificacion de tokens de cinco clases. Sobre ese backbone se publican tres variantes: ajuste completo (`full/`) con tasa de aprendizaje 5e-5, LoRA (`lora/`) con 1e-3 y QLoRA (`qlora/`) con 3e-4. La variante QLoRA se entrenó sobre el backbone cuantizado en 4 bits NF4 con doble cuantizacion y, segun la model card, debe cargarse sobre el mismo backbone.

El entrenamiento se realizó sobre las 5.228 frases de entrenamiento de BC5CDR con semilla fija 42, lo que hace los resultados reproducibles para esa semilla concreta. Las puntuaciones publicadas son estrictas a nivel de entidad sobre el conjunto de prueba de BC5CDR para esa semilla; el articulo del estudio informa de medias sobre cinco semillas, que no se detallan en la informacion disponible.

## Capacidades

- Reconocimiento de entidades nombradas en texto biomedico en ingles, con etiquetado BIO: sustancias quimicas o farmacos (B-Chemical, I-Chemical) y enfermedades (B-Disease, I-Disease).
- Clasificacion de tokens por secuencia, apta para extraccion de menciones con sus posiciones.
- No se declara soporte de tool calling, function calling ni comportamiento de agente.
- No se declara modo de razonamiento, vision ni audio.
- Monolingue en ingles; sin capacidades multilingues declaradas.
- Uso en investigacion como referencia reproducible de comparativa full fine-tuning frente a PEFT (LoRA y QLoRA).

## Casos de uso

- Extraccion de menciones de farmacos en literatura cientifica: para cada resumen o parrafo se ejecuta la clasificacion de tokens y se recuperan los spans etiquetados como Chemical, util para construir indices de busqueda sobre PubMed.
- Deteccion de enfermedades en corpus biomedicos: etiquetado de Disease para poblar ontologias o bases de conocimiento con menciones normalizables.
- Construccion de conjuntos de datos anotados asistidos: preetiquetado automatico de textos antes de una revision humana, reduciendo el coste de anotacion manual.
- Investigacion en eficiencia del ajuste: el repositorio permite reproducir la comparativa entre full fine-tuning (F1 0,9017), LoRA (0,8976) y QLoRA (0,8978) bajo la misma semilla 42 sobre BC5CDR.
- Evaluacion de cuantizacion en modelos encoders: la variante QLoRA sirve para estudios sobre el efecto de NF4 con doble cuantizacion en tareas de token classification.
- Componente de un pipeline de mineria de relaciones: los spans de Chemical y Disease extraidos pueden alimentar un clasificador posterior de interacciones farmaco-enfermedad.
- Baselines academicos: primera linea de comparacion (modelo encoder fino sobre 5.228 frases) frente a modelos generativos o de mayor tamano en tareas NER biomedicas.

## Benchmarks y rendimiento

Resultados publicados en la model card (valores estrictos a nivel de entidad en BC5CDR test, semilla 42):

| Metodo | Carpeta | Tasa de aprendizaje | Precision | Recall | F1 |
|---|---|---|---|---|---|
| Full fine-tuning | `full/` | 5e-5 | 0,9093 | 0,8942 | 0,9017 |
| LoRA | `lora/` | 1e-3 | 0,8855 | 0,9101 | 0,8976 |
| QLoRA | `qlora/` | 3e-4 | 0,8886 | 0,9072 | 0,8978 |

No se publican en la informacion disponible resultados comparativos con otros modelos en modelos como MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un encoder base (repositorio de 0,5 GB para las tres variantes) el ajuste completo cabe comodamente en GPUs de 8-16 GB en precision completa o con cuantizacion.
- La variante QLoRA requiere cargar el backbone en 4 bits NF4 con doble cuantizacion para reproducir las condiciones de entrenamiento.
- GPU recomendadas: al no declararse requisitos, cualquier GPU consumer o profesional con al menos 8 GB de VRAM es suficiente para inferencia; para entrenamiento de las tres variantes se necesita mas margen, no especificado.
- Cabe en GPUs consumer: si, al ser un encoder de tipo base con vocabulario de resumenes de PubMed.
- Opciones de despliegue: pipeline `token-classification` de `transformers`; las variantes PEFT se cargan con `AutoModelForTokenClassification` mas `PeftModel`. No se declara compatibilidad verificada con vLLM, llama.cpp, Ollama ni TGI; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento NER BC5CDR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Venkatsaikiran/pubmedbert-ner-full-lora-qlora | No disponible (base PubMedBERT) | No disponible | F1 0,9017 (full), 0,8976 (LoRA), 0,8978 (QLoRA) | MIT | Hugging Face |
| microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract | No disponible | No disponible | No disponible como NER sin ajuste | No disponible en la informacion | Hugging Face (modelo base) |
| Otras versiones ajustadas de PubMedBERT para BC5CDR | No disponible | No disponible | No disponible | Varía | No disponible |

La model card no ofrece comparativas frente a otros modelos publicados; solo compara las tres variantes del propio estudio. Cualquier cifra externa de modelos como BioBERT o PubMedBERT ajustado no se recoge en esta ficha para no inventar datos.

## Limitaciones y advertencias

- Uso solo para investigacion; la propia model card indica explicitamente que no es para uso clinico.
- Entrenado unicamente en ingles; el rendimiento en otros idiomas no esta garantizado.
- Las puntuaciones publicadas corresponden a una semilla (42) y son estrictas a nivel de entidad; el articulo informa de medias sobre cinco semillas que no se detallan, por lo que las cifras pueden variar entre ejecuciones.
- Etiquetas limitadas a Chemical y Disease (esquema BIO de cinco clases); no cubre otras entidades biomedicas.
- Ambiguedad conocida en BC5CDR entre farmacos y enfermedades (por ejemplo, sustancias usadas como tratamiento o efectos adversos) inherente al conjunto de datos.
- La variante QLoRA debe cargarse sobre un backbone cuantizado en 4 bits NF4 con doble cuantizacion; cargarla en precision completa o en otra configuracion invalida las condiciones de entrenamiento.
- El repositorio es reciente (creado el 2026-12-28) y no registra descargas ni validaciones externas, por lo que no ha sido auditado por la comunidad.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero la advertencia de investigacion limita las recomendaciones de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Venkatsaikiran/pubmedbert-ner-full-lora-qlora
- Modelo base: https://huggingface.co/microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract
- Conjunto de datos: https://huggingface.co/datasets/tner/bc5cdr
- Articulo de referencia: *Efficient and Reproducible Biomedical Named Entity Recognition: A Comparative Evaluation of Full Fine-Tuning, LoRA, and QLoRA Using PubMedBERT* (version revisada); enlace no disponible en la informacion proporcionada.
