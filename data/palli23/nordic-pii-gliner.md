# palli23/nordic-pii-gliner

## Resumen

nordic-pii-gliner es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de informacion personal identificable (PII) en lenguas nordicas. Lo desarrolla el usuario palli23 como un fine-tuning de urchade/gliner_multi_pii-v1, un modelo GLiNER multilingue orientado a privacidad. Su proposito es permitir la desidentificacion automatica de textos en islandes, danes, noruego (bokmal y nynorsk), sueco, fines y feroes, un conjunto de idiomas con escasa cobertura en herramientas comerciales de anonimizacion.

El modelo se apoya en la arquitectura GLiNER (Generalist and Lightweight Model for Named Entity Recognition), un enfoque basado en transformers que permite detectar entidades mediante prompts de tipo zero-shot, sin necesidad de reentrenar para cada categoria. Al heredar el backbone de gliner_multi_pii-v1 y afinarlo sobre datos nordicos, el modelo busca cubrir categorias tipicas de PII como nombres de personas, direcciones, numeros de telefono, identificadores nacionales o correos electronicos.

Es relevante ahora porque la mayoria de soluciones de anonimizacion de PII estan optimizadas para ingles y unos pocos idiomas mayoritarios, mientras que el cumplimiento del RGPD en administraciones y empresas nordicas exige herramientas que funcionen en las lenguas locales. El modelo tiene un tamano de repositorio de 1,2 GB, licencia CC BY 4.0 y acceso restringido en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER (transformer encoder con deteccion de entidades basada en prompts) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | is, da, no, nb, sv, fi, fo |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible (repositorio de 1,2 GB, compatible con la libreria gliner y PyTorch) |

## Arquitectura y entrenamiento

El modelo se basa en GLiNER, una arquitectura que combina un encoder transformer con un mecanismo de matching entre representaciones de entidades y representaciones de tokens del texto. A diferencia de los NER clasicos con un conjunto fijo de etiquetas, GLiNER acepta en tiempo de inferencia una lista de tipos de entidad en lenguaje natural, lo que permite adaptar la deteccion a esquemas de PII personalizados sin reentrenar. El modelo parte de urchade/gliner_multi_pii-v1, ya especializado en PII multilingue, y se ha afinado sobre datos de las lenguas nordicas.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion exacta del dataset nordico ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si se congelaron capas del backbone durante el fine-tuning o se ajusto el modelo completo. La informacion publica se limita a los metadatos de Hugging Face: tags de token-classification, base_model y los siete codigos de idioma soportados.

## Capacidades

- Deteccion de entidades nombradas orientada a PII: nombres de personas, direcciones, telefonos, correos, identificadores nacionales y otras categorias definibles mediante prompts.
- Clasificacion de tokens (pipeline token-classification) con etiquetas configurables en tiempo de inferencia gracias al enfoque GLiNER.
- Cobertura multilingue en siete lenguas nordicas: islandes, danes, noruego (no y nb), sueco, fines y feroes.
- Capacidad zero-shot para nuevas categorias de entidad no vistas durante el entrenamiento, heredada del modelo base.
- Integracion con la libreria gliner y con PyTorch.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling; es un modelo exclusivamente extractivo de entidades.

## Casos de uso

- Anonimizacion de historiales clinicos: el modelo puede etiquetar nombres, identificadores de paciente y direcciones en textos medicos en danes, sueco o noruego antes de almacenarlos o compartirlos con terceros, reduciendo el riesgo de reidentificacion.
- Cumplimiento del RGPD en administraciones publicas: integrado en pipelines de redaccion de documentos, permite detectar PII en expedientes en islandes o feroes, idiomas sin cobertura en herramientas comerciales.
- Preprocesamiento de datasets para entrenamiento de modelos: filtrar o enmascarar PII en corpus nordicos antes de publicarlos en abierto o usarlos en fine-tuning.
- Atencion al cliente y registros de soporte: anonimizar transcripciones de chat y tickets en sueco o noruego antes de enviarlos a sistemas de analitica o a modelos externos.
- Investigacion en ciencias sociales: desidentificar entrevistas y encuestas en fines o danes para su archivo y publicacion con garantias de privacidad.
- Enmascaramiento en logs de aplicaciones: detectar correos, telefonos e identificadores en registros de servidores de empresas nordicas antes de exportarlos a plataformas de observabilidad.
- Deteccion de PII en correos y documentos ofimaticos: clasificar entidades en correos corporativos redactados en varias lenguas nordicas dentro de un flujo de DLP (data loss prevention).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 1,2 GB, por lo que en fp32 el modelo podria requerir del orden de 2 a 4 GB de VRAM, aunque no se confirma el numero de parametros.
- GPU recomendadas: no disponible. Por el tamano del repositorio, es probable que quepa en GPUs de consumo como RTX 3060, RTX 4060 o superiores, pero no hay datos oficiales.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repositorio, aunque no confirmado.
- Opciones de despliegue: libreria gliner con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| palli23/nordic-pii-gliner | no disponible | no disponible | is, da, no, nb, sv, fi, fo | CC BY 4.0 | Restringido (gated) |
| urchade/gliner_multi_pii-v1 | no disponible | no disponible | Multilingue (incluye nordicos parcialmente) | no disponible en la informacion | Publico |
| Modelos NER nordicos tipo spaCy o Stanza | no disponible | no disponible | Nordicos | Varía | Publico |

La comparativa se limita al modelo base y a alternativas genericas de NER nordico; no se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso automatizado en produccion.
- No hay benchmarks publicados que permitan estimar su precision o recall en las lenguas nordicas; conviene validarlo con un conjunto propio antes de desplegarlo.
- Riesgo de falsos negativos en PII: al ser un modelo zero-shot sobre categorias definidas por prompt, la cobertura depende de la formulacion de las etiquetas y puede dejar escapar entidades.
- Riesgo de falsos positivos: la deteccion de entidades puede marcar terminos que no son PII, afectando a la legibilidad de los textos anonimizados.
- Cobertura limitada a siete lenguas nordicas; no se debe asumir su funcionamiento en otras lenguas sin validacion.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero no se detallan restricciones adicionales del modelo base que pudieran aplicar.
- No se documentan sesgos especificos; al entrenarse sobre datos nordicos, podria tener un rendimiento desigual entre los distintos idiomas y variantes (por ejemplo, entre noruego bokmal y nynorsk).
- No es un modelo generativo: no puede redactar, resumir ni razonar; solo extrae entidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palli23/nordic-pii-gliner
- Modelo base: https://huggingface.co/urchade/gliner_multi_pii-v1
- Repositorio de la libreria GLiNER: https://github.com/urchade/GLiNER
