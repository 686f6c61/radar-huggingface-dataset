# NikosKprl/en_deberta_v3_base_ner_historical_people_v2

## Resumen

en_deberta_v3_base_ner_historical_people_v2 es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de personas historicas en traducciones al ingles de textos clasicos grecolatinos. Lo desarrolla el usuario NikosKprl y se construye mediante fine-tuning de microsoft/deberta-v3-base, empaquetado como pipeline de spaCy para token-classification. El modelo resuelve un problema concreto: la mayoria de los NER genericos fallan al distinguir nombres propios de personajes historicos, divinidades y figuras mitologicas en corpus como Pausanias o Heródoto, donde la convencion de anotacion de ToposText etiqueta bajo un unico label `PERSON` tanto a "Themistocles" como a "Zeus" o "Heracles".

La relevancia actual reside en su rendimiento sobre datos held-out: un F1 de 95,29 sobre el libro de Pausanias, muy por encima de la version anterior del mismo autor (F1 38,22), lo que lo convierte en una pieza util para proyectos de humanidades digitales, mineria de texto clasico y construccion de indices onomasticos automatizados.

Arquitectura transformer encoder-only (DeBERTa-v3-base) con 86 millones de parametros, contexto de 512 tokens y licencia MIT, lo que facilita su integracion en pipelines academicos y comerciales sin restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DeBERTa-v3-base, disentangled attention con attention de contenido y posicion relativa) |
| Parametros totales | 86 millones (heredados de microsoft/deberta-v3-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (limite de DeBERTa-v3-base) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; el repo contiene pesos en formato spaCy) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | pesos spaCy empaquetados en wheel (`en_deberta_v3_base_ner_historical_people_v2-2.0.0-py3-none-any.whl`); pesos subyacentes en safetensors via transformers |
| Tamano del repo | 1,4 GB |
| Etiquetas | un unico label `PERSON` |
| Libreria | spaCy (con spacy-transformers) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-v3-base, un transformer encoder-only que introduce attention desacoplada (disentangled attention) separando los embeddings de contenido y de posicion, y que emplea una variante mejorada de ELECTRA en el preentrenamiento. Sobre esta base se aplica un cabezal de token-classification para BIO tagging con una sola etiqueta, `PERSON`.

El entrenamiento se realizo con anotaciones plateadas (silver) extraidas de los enlaces de personas (`/people/N`) de ToposText, abarcando 635 obras y aproximadamente 91.000 parrafos, con un tope de 1.500 parrafos por obra. Se descartaron los parrafos en los que ToposText probablemente habia omitido una etiqueta, para reducir ruido en las anotaciones. La obra de Pausanias (ToposText work 213) se excluyo tanto del entrenamiento como de la seleccion del modelo, reservandose como test held-out. No se documenta el uso de RLHF, DPO ni datos adicionales de preferencia; el entrenamiento es supervisado sobre etiquetas derivadas de un corpus enlazado.

Una innovacion practica es la convencion de anotacion adoptada: el label `PERSON` cubre personas historicas, dioses, heroes y figuras mitologicas, siguiendo el criterio de ToposText. Esto simplifica el esquema de etiquetas (una sola clase) y evita la ambiguedad tipica entre `PER`, `MISC` y `ORG` en corpus clasicos.

## Capacidades

- Reconocimiento de entidades nombradas de tipo `PERSON` en textos en ingles de tradicion clasica.
- Deteccion de antroponimos historicos (Themistocles, Philip, Agamemnon) con alta precision y recall.
- Deteccion de divinidades y figuras mitologicas (Zeus, Heracles, Artemis) bajo el mismo label.
- Integracion nativa con spaCy como componente de pipeline (`nlp.add_pipe`), lo que permite encadenarlo con tokenizacion, lematizacion y otras tareas.
- Procesamiento por lotes sobre documentos de hasta 512 tokens por fragmento.
- No soporta tool calling ni function calling (es un modelo discriminativo, no generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles; no cubre textos en griego o latin original.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Indices onomasticos de ediciones digitales: procesar traducciones inglesas de Pausanias, Heródoto o Plutarco para extraer automaticamente la lista de personas mencionadas por parrafo, generando indices navegables en bibliotecas digitales.
- Humanidades digitales y mineria de texto: analizar la frecuencia y coocurrencia de personajes historicos y divinos en corpus clasicos, alimentando estudios de prosopografia o redes sociales historicas.
- Enriquecimiento de corpus para proyectos de linked data: vincular menciones detectadas con identificadores de ToposText, Pleiades o Wikidata, usando el modelo como paso previo de entity linking.
- Curaduria y control de calidad editorial: detectar menciones de personas no anotadas en transcripciones nuevas o revisar anotaciones existentes antes de publicar una edicion digital.
- Construccion de datasets de entrenamiento: usar el modelo como anotador automatico (weak supervision) para generar etiquetas plateadas en obras clasicas adicionales y ampliar el corpus de entrenamiento de futuros modelos.
- Busqueda semantica en archivos clasicos: indexar pasajes por personaje mencionado para permitir consultas del tipo "donde aparece Alejandro" sobre una biblioteca de traducciones.
- Preprocesamiento para sistemas de resumen o QA sobre textos clasicos: identificar entidades antes de aplicar un LLM generativo, mejorando la coherencia de resumenes y respuestas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Modelo | Precision | Recall | F1 |
|---|---|---|---|
| en_deberta_v3_base_ner_historical_people_v2 | 96,33 | 94,27 | 95,29 |
| en_deberta_v3_base_ner_historical_people (v1) | 85,32 | 24,62 | 38,22 |

Dataset de evaluacion: Pausanias, *Description of Greece* (traduccion de Jones y Ormerod), held-out, 3.169 parrafos y 16.575 menciones gold. En el conjunto de desarrollo (otras obras de ToposText) el F1 reportado es 96,20.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,6 GB en fp32 para los 86 M de parametros del encoder, mas overhead de activaciones y del pipeline spaCy; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para volumenes moderados. Para procesamiento por lotes a gran escala se recomienda una RTX 3060/4060 o superior, o una T4/A10 en entornos cloud.
- Cabe en GPU consumer: si, en cualquier tarjeta con 4 GB o mas (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: spaCy con spacy-transformers (metodo oficial documentado); tambien es posible cargar los pesos subyacentes via transformers y usarlos con pipelines de token-classification, o exportarlos a ONNX para servir con Triton u otros runtimes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano del modelo (86 M parametros) y el contexto de 512 tokens, se espera un throughput alto en GPU y aceptable en CPU, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en el mismo test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| en_deberta_v3_base_ner_historical_people_v2 | 86 M | 512 | 95,29 | MIT | Hugging Face (spaCy) |
| en_deberta_v3_base_ner_historical_people (v1) | 86 M | 512 | 38,22 | MIT | Hugging Face (spaCy) |
| microsoft/deberta-v3-base (NER generico) | 86 M | 512 | no disponible | MIT | Hugging Face |
| spaCy `en_core_web_trf` (NER generico) | ~110 M | 512 | no disponible | MIT | spaCy |

La comparacion con NER genericos no es directa porque sus esquemas de etiquetas (`PER`, `ORG`, `LOC`, `MISC`) no siguen la convencion de ToposText y no incluyen dioses ni heroes bajo `PERSON`. El modelo del autor esta optimizado para un dominio muy concreto y no pretende competir en NER general.

## Limitaciones y advertencias

- Sesgos de dominio: entrenado exclusivamente sobre anotaciones de ToposText en traducciones inglesas; el rendimiento puede degradarse en otros generos (prosa cientifica, prensa, textos modernos).
- Nombres de grupo ambiguos: el autor documenta fallos en gentilicios que ToposText a veces enlaza como personas y a veces como etnicos ("Dorians", "Ionians"), lo que puede generar falsos positivos y negativos.
- Epitetos en titulos de culto: expresiones como "Ephesian Artemis" o "Heavenly Aphrodite" suelen reducirse al nombre de la deidad, perdiendo el epiteto.
- Riesgo de alucinacion: bajo en sentido estricto (es un modelo discriminativo, no genera texto), pero puede producir falsos positivos al etiquetar como `PERSON` terminos que no lo son en contextos fuera de dominio.
- Limite de contexto de 512 tokens: documentos largos deben fragmentarse, lo que puede partir menciones en los bordes de fragmento.
- Solo ingles: no procesa textos en griego antiguo, latin ni otras lenguas clasicas.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantias sobre la calidad en dominios distintos al evaluado.
- Nota tecnica de compatibilidad: con `transformers>=5`, los pesos de DeBERTa se cargan en fp16 por defecto; el reentrenamiento requiere `dtype="float32"` en `from_pretrained` de spacy-transformers. La inferencia funciona sin cambios.
- Resultados no verificados: las metricas del model-index estan declaradas por el autor y no han sido auditadas de forma independiente.
- Trazas de datos plateados: al derivarse de enlaces automaticos de ToposText, los errores sistematicos de ese corpus pueden propagarse al modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NikosKprl/en_deberta_v3_base_ner_historical_people_v2
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- ToposText (fuente de anotaciones): https://topostext.org
- Version anterior del modelo: https://huggingface.co/NikosKprl/en_deberta_v3_base_ner_historical_people
- Documentacion de spaCy: https://spacy.io
- Paper de DeBERTa-v3: https://arxiv.org/abs/2111.09543
