# seclore-ai-labs/contextual-ner-seclore-2

## Resumen

`seclore-ai-labs/contextual-ner-seclore-2` es un checkpoint de reconocimiento de entidades nombradas (NER) contextual orientado a seguridad de datos, desarrollado por seclore-ai-labs. Se trata de un ajuste fino del modelo base `knowledgator/gliner-pii-large-v1.0` de Knowledgator, biblioteca GLiNER, reentrenado sobre el checkpoint identificado como `checkpoint-kn_gliner_pii_l-g-8bba-c` y publicado bajo la etiqueta de version `release-v1`.

El modelo resuelve la deteccion de datos personales (PII), datos de salud (PHI), datos de tarjeta (PCI) y entidades contextuales en texto multilingue, tarea relevante para plataformas de proteccion de datos (DSPM) y cumplimiento normativo. Su relevancia actual radica en que aplica arquitectura GLiNER, que permite definir tipos de entidad en tiempo de inferencia mediante prompts en lenguaje natural, en lugar de depender de un conjunto fijo de etiquetas.

El repositorio ocupa 1,8 GB y el acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar pesos. No se dispone de informacion publicada sobre numero de parametros, longitud de contexto de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER (NER zero-shot basado en transformer bidireccional; familia no disponible en detalle) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Multilingue; ingles (en), hindi (hi), arabe (ar) declarados explicitamente |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos PyTorch para la libreria `gliner` (checkpoint estandar del repo; no se declara GGUF ni safetensors de forma explicita) |
| Pipeline | token-classification (NER) |
| Modelo base | knowledgator/gliner-pii-large-v1.0 |
| Tamano del repositorio | 1,8 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

El modelo parte de `knowledgator/gliner-pii-large-v1.0`, un modelo de la familia GLiNER especializado en PII. GLiNER combina un codificador de textos con un codificador de etiquetas de entidad, de modo que las entidades a detectar se especifican en tiempo de inferencia como prompts textuales y la salida se produce mediante emparejamiento entre representaciones de tokens y de etiquetas. Esta formulacion permite anadir tipos de entidad nuevos sin reentrenar.

El ajuste fino de seclore-ai-labs incorpora la variante de entidades contextuales ( contextual-entities) y las categorias PII, PHI y PCI declaradas en los tags, con soporte multilingue (en, hi, ar). No se han publicado detalles sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni tecnicas de decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Extraccion de entidades nombradas en modo zero-shot mediante etiquetas definidas por el usuario en inferencia.
- Deteccion de datos personales (PII), datos de salud protegidos (PHI) y datos de tarjeta de pago (PCI).
- Reconocimiento de entidades contextuales, es decir, entidades cuyo tipo depende del contexto que las rodea y no solo de su forma superficial.
- Cobertura multilingue: ingles, hindi y arabe declarados, sobre modelo base multilingue.
- Pipeline estandar de Hugging Face `token-classification`, compatible con la libreria `gliner` y con `transformers` mediante envoltorio.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni modo thinking en la informacion disponible.

## Casos de uso

- Clasificacion y redaccion previa de documentos en pipelines de ingestion: el modelo etiqueta PII/PHI/PCI en contratos, informes medicos o extractos antes de almacenarlos o enviarlos a terceros, lo que permite aplicar politicas de redaccion selectiva.
- Plataformas DSPM (Data Security Posture Management): integrado como microservicio `token-classification`, permite inventariar datos sensibles en repositorios, unidades compartidas y exportaciones de SaaS, etiquetando entidades por tipo PII, PHI o PCI.
- Cumplimiento de proteccion de datos en atencion al cliente: deteccion de nombres, identificadores, direcciones y datos de tarjeta en transcripciones de chats o correos para enmascararlos antes de construir conjuntos de analitica.
- Enmascarado y tokenizacion en logs de aplicaciones: el modelo identifica identificadores personales en trazas y registros de aplicaciones antes del envio a sistemas de observabilidad, reduciendo el riesgo de exposicion en centralizacion de logs.
- Revision de contenido multilingue en ingles, hindi y arabe: permite desplegar una unica instancia de NER para flujos con usuarios en esos idiomas, evitando modelos separados por idioma.
- Etiquetado zero-shot de categorias propias: al poder definir etiquetas en inferencia, un equipo de seguridad puede anadir tipos de entidad especificos (por ejemplo, numero de poliza o identificador fiscal regional) sin reentrenar el modelo.
- Filtrado previo en pipelines de anonimizacion de datasets para entrenamiento: deteccion de entidades sensibles en corpus antes de la fase de tokenizacion y mezcla del dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se dispone de puntuaciones de MMLU, HumanEval, GSM8K ni de metricas de NER (F1 por conjunto de prueba) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta al no publicarse el numero de parametros; el repositorio de 1,8 GB sugiere un checkpoint de varios cientos de millones de parametros, por lo que la inferencia en fp16 o bf16 seria viable en GPU consumer de 8-16 GB, y en cuantizacion de 4-8 bits podria ejecutarse en GPU de 4-8 GB. Estas cifras son estimaciones basadas en el tamano del repo, no datos publicados.
- GPU recomendadas: no disponibles en la informacion. Por arquitectura de codificador bidireccional, el modelo es compatible con GPU de centro de datos (A100, H100, L40S) y con GPU consumer de gama media-alta (RTX 3060, 4070, 4080, 4090).
- Cabe en GPU consumer: si, con seguridad en 16-24 GB y probablemente en 8-12 GB segun cuantizacion; no verificado con datos publicados.
- Opciones de despliegue: libreria `gliner` (metodo declarado en tags), `transformers` con pipeline `token-classification`, y servidores de inferencia compatibles con modelos PyTorch de token classification como TGI o vLLM en modo encoder-only (no verificado). No se declara soporte de llama.cpp ni Ollama al no existir pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| seclore-ai-labs/contextual-ner-seclore-2 | GLiNER NER contextual (PII/PHI/PCI) | Multilingue, en, hi, ar | Apache 2.0 | Gated | Ajuste fino sobre gliner-pii-large-v1.0 |
| knowledgator/gliner-pii-large-v1.0 | GLiNER NER de PII | Multilingue (segun modelo base) | no disponible en esta ficha | no disponible en esta ficha | Modelo base declarado de este checkpoint |
| Modelos NER tipo spaCy o BERT token-classification | NER supervisado de etiquetas fijas | Depende del checkpoint | Variable | Abierto en la mayoria de casos | No permiten definir etiquetas en inferencia; requieren reentrenamiento para nuevas clases |

No se dispone de resultados de rendimiento comparados en la informacion proporcionada para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- No se han publicado metricas de evaluacion: no es posible verificar precision o recall por tipo de entidad (PII, PHI, PCI) ni comparar con el modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada. Al ser un ajuste sobre un modelo multilingue, es esperable un comportamiento desigual entre idiomas (en, hi, ar), pero no hay datos publicados que lo cuantifiquen.
- Riesgo de alucinacion de entidades: como cualquier NER, puede marcar falsos positivos o negativos en texto ambiguo; en un contexto de seguridad de datos esto implica riesgo de redaccion excesiva o de fuga de entidades no detectadas. Se recomienda validacion humana en flujos de alto impacto.
- Longitud de contexto: no disponible. No hay informacion sobre el maximo de tokens por ventana, lo que limita la planificacion de documentos largos.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion y avisos; no obstante, el acceso al repositorio es restringido (gated) y requiere aceptar condiciones en Hugging Face, que pueden anadir obligaciones contractuales adicionales.
- Dependencia del modelo base: el comportamiento final hereda las limitaciones de `knowledgator/gliner-pii-large-v1.0`, cuyos detalles no se recogen en la informacion disponible.
- Estado del release: el modelo se publico el 23 de diciembre de 2026 con etiqueta `release-v1` y sin descargas ni likes registrados en el momento de la consulta; no hay evidencia publica de uso en produccion.
- Caveat de despliegue: no se ofrecen pesos cuantizados oficiales; cualquier despliegue en entornos con poca VRAM requerira convertir y cuantizar los pesos por cuenta del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/seclore-ai-labs/contextual-ner-seclore-2
- Modelo base: https://huggingface.co/knowledgator/gliner-pii-large-v1.0
- Libreria GLiNER (referencia de la arquitectura): https://github.com/urchade/GLiNER
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
