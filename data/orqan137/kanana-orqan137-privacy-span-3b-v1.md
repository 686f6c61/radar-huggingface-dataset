# orqan137/Kanana-ORQAN137-Privacy-Span-3B-v1

## Resumen

Kanana-ORQAN137-Privacy-Span-3B-v1 es un modelo de clasificación de tokens (token-classification) especializado en la detección de entidades de tipo persona (PERSON) en texto coreano, con devolución de offsets exactos a nivel de carácter. Lo desarrolla el autor independiente orqan137 como parte de la familia ORQAN137 Privacy, y se construye como un adaptador LoRA de rango 16 más una cabeza BIO de 13 etiquetas sobre el backbone de texto Kanana 2 3B Instruct de Kakao, con atención bidireccional explícita para que cada carácter pueda usar contexto a izquierda y derecha. No es un modelo generativo ni un sistema de decisión de políticas de privacidad: es un componente de preprocesado asistido de documentos.

El modelo resuelve un problema concreto: localizar nombres de persona en coreano y enmascararlos junto con otros formatos sensibles (correo electrónico, teléfonos coreanos y cadenas con forma de número de registro de residente con validación de fecha) mediante reglas de código separadas. Su relevancia radica en que combina un backbone de 3B con un adaptador ligero entrenado específicamente para spans, y en que publica métricas de evaluación con intervalos de confianza y comparación frente a un baseline encoder (KoELECTRA), algo poco habitual en modelos de este tamaño y nicho.

La arquitectura parte de un transformer decoder de 3B parámetros adaptado a clasificación de tokens, con 3.207.670.797 parámetros totales incluyendo adaptador y cabeza. El contexto disponible no se declara en la información proporcionada. La licencia es la Kanana Open License, heredada del modelo base, y el único idioma soportado es el coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Kanana 2 3B Instruct) adaptado a token-classification con LoRA rango 16 y cabeza BIO de 13 etiquetas, atención bidireccional explícita |
| Parametros totales | 3.207.670.797 (incluye adaptador y cabeza) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la inferencia registrada se ejecuta en FP32 sobre CPU; el backbone se compara en BF16) |
| Idiomas soportados | coreano (ko) |
| Licencia | kanana-open-license (other) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo adapta el backbone de texto Kanana 2 3B Instruct, un transformer decoder de 3B parámetros, mediante un LoRA de rango 16 y una cabeza de clasificación BIO de 13 etiquetas. La innovación principal es la atención bidireccional explícita: cada carácter puede atender tanto al contexto izquierdo como al derecho, lo que es adecuado para detección de spans donde el límite de una entidad depende de lo que viene después. El wrapper suministrado por el autor es necesario porque una pipeline genérica de token-classification no reproduce la codificación por carácter ni la adaptación de atención del modelo.

El entrenamiento usó 19.001 frases durante 2 épocas, con 1.188 pasos de optimizador y 27.034.125 parámetros actualizados. La selección de checkpoint se hizo únicamente sobre 2.000 frases de desarrollo, eligiendo la época 2. La evaluación se realizó sobre 4.999 frases del dataset KLUE NER previamente observadas, con coincidencia estricta de spans sobre los caracteres originales. No se documenta en la información disponible el uso de RLHF, DPO ni el volumen total de tokens de entrenamiento del backbone.

## Capacidades

- Detección de spans de nombre de persona en coreano con offsets exactos a nivel de carácter y puntuación de confianza por span.
- Enmascaramiento de nombres seleccionados mediante el wrapper `KananaPrivacy`, que devuelve `masked_text`, lista de `spans` y la marca `review_required`.
- Aplicación de reglas de formato separadas para correo electrónico, teléfonos coreanos y cadenas con forma de número de registro de residente con validación de fecha.
- Umbral de persona configurable (`person_threshold`), con valor por defecto 0.64 y una configuración alternativa de 0.87 orientada a reducir falsos positivos.
- Clasificación de 13 etiquetas BIO sobre el esquema de entidades, aunque solo los nombres de persona son objetivos de enmascaramiento aprendidos en el wrapper público.
- Inferencia local sin peticiones de red con el texto del documento y sin código remoto personalizado.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es un modelo de etiquetado, no un asistente conversacional.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Preprocesado de documentos internos antes de enviarlos a un LLM externo: el modelo localiza nombres de persona y los sustituye por `<PERSON>`, reduciendo la exposición de datos personales en pipelines de terceros.
- Anonimización asistida de transcripciones de atención al cliente: dado que trabaja a nivel de carácter con offsets exactos, permite reconstruir el texto original y auditar qué se enmascaró en cada frase.
- Cumplimiento normativo en coreano: integrado como paso previo a la publicación de datasets o informes, marca nombres y formatos sensibles (correo, teléfono, identificadores) para revisión humana obligatoria.
- Enriquecimiento de datasets de NER: los spans con offsets y scores sirven como preetiquetado para revisión manual en proyectos de anotación coreana, acelerando el etiquetado de entidades PERSON.
- Filtrado de logs y tickets de soporte: el modelo detecta nombres en texto libre coreano antes de almacenar o exportar registros, con umbral ajustable según la tolerancia a falsos positivos del equipo.
- Construcción de capas de privacidad en aplicaciones de RRHH o sanidad: el wrapper devuelve `review_required: true` en cada resultado, encajando en flujos donde la decisión final es humana y el modelo solo asiste.
- Evaluación comparativa de detectores de PII en coreano: sirve como referencia reproducible frente a baselines encoder como KoELECTRA con el mismo split y etiquetas a nivel de carácter.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 4.999 frases de KLUE NER previamente observadas, con coincidencia estricta de spans sobre caracteres originales. No son datos de test intactos ni un envío oficial al leaderboard de KLUE; el solapamiento del pretraining con KLUE es desconocido.

| Modelo / punto de operación | Precisión persona | Recall | F1 | Falsas alarmas en frases sin nombre |
|---|---:|---:|---:|---:|
| KoELECTRA publicado | 94,43% | 76,77% | 84,69% | 1,29% |
| Kanana sin filtrar | 91,79% | 93,39% | 92,58% | 1,93% |
| Kanana por defecto (umbral 0,64) | 93,55% | 93,25% | 93,40% | 1,33% |
| Kanana umbral 0,87 | 95,90% | 91,06% | 93,42% | 0,69% |

En el punto por defecto, todas las entidades anotadas se encuentran en el 90,68% de las frases que contienen nombres, y el 89,23% contienen todos los nombres gold sin predicciones extra. El F1 estricto sin filtrar para las seis categorías de entidad es del 86,00%. Estas cifras son resultados de regresión observados, no datos de test no vistos.

## Requisitos de hardware

- El modelo cargado tiene 3.207.670.797 parámetros, por lo que es más pesado que baselines encoder compactos como KoELECTRA.
- La inferencia registrada por el autor se ejecutó en CPU en FP32, lo que indica que el modelo puede correr sin GPU, aunque con latencia mayor.
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 3B en BF16 requiere del orden de 6-7 GB solo para pesos, más overhead de activaciones y contexto.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 4090 (24 GB) o superior permite inferencia BF16 con holgura; A100 y H100 son adecuadas para despliegues por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 y en tarjetas de 12-16 GB si se aplica cuantización, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: el autor suministra el wrapper `kanana_privacy.py` con dependencias fijadas (`requirements-cpu-lock.txt`) y carga de safetensors locales sin código remoto. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor solo publica una salida registrada en CPU FP32, sin tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | F1 persona (split del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kanana-ORQAN137-Privacy-Span-3B-v1 | 3.207.670.797 | no disponible | Detección de spans PERSON y PII en coreano | 93,40% | kanana-open-license | Hugging Face, repo de 0,1 GB más base separada |
| KoELECTRA (baseline del autor) | no disponible en la información | no disponible | NER coreano | 84,69% | no disponible | Checkpoint publicado |
| kakaocorp/kanana-2-3b-instruct (modelo base) | 3B | no disponible | Generación de texto instruct en coreano | no aplica (no es detector de spans) | kanana-open-license | Hugging Face |

La comparación directa con otros detectores de PII coreanos de propósito general no está disponible en la información proporcionada. El único contraste cuantificado es frente a KoELECTRA con el mismo split y etiquetas.

## Limitaciones y advertencias

- Solo detecta nombres de persona como objetivo aprendido de enmascaramiento; correo, teléfono e identificadores dependen de reglas de código separadas y no se contabilizan como rendimiento aprendido.
- Los nombres no detectados permanecen en el texto: el propio autor advierte de que cada resultado requiere revisión humana y que el modelo no garantiza anonimización completa de documentos.
- Las métricas proceden de frases KLUE NER previamente observadas, no de un test intacto, y el solapamiento entre el pretraining del backbone y KLUE es desconocido; pueden existir sesgos de evaluación.
- El modelo está entrenado únicamente para coreano; su uso con otros idiomas no está soportado ni evaluado.
- Riesgo de alucinación de spans: el 1,33% de falsas alarmas en frases sin nombre en el punto por defecto implica enmascaramientos espurios que pueden degradar el texto si no se revisan.
- La licencia kanana-open-license impone condiciones heredadas del modelo base; es necesario conservar LICENSE y NOTICE y verificar los términos antes de uso comercial.
- Requiere descargar el backbone base de forma separada y fijar una revisión inmutable del modelo para despliegues reproducibles.
- No funciona con una pipeline genérica de token-classification: hay que usar el wrapper suministrado para respetar la codificación por carácter y la adaptación de atención.
- No es un sistema de decisión de políticas de privacidad ni un modelo generativo; no debe emplearse para tareas de razonamiento, código o conversación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-ORQAN137-Privacy-Span-3B-v1
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- README en coreano: README_KO.md (en el repositorio del modelo)
- Guía de reproducción: REPRODUCTION.md (en el repositorio del modelo)
- Documento de seguridad: SECURITY.md (en el repositorio del modelo)
- Benchmarks agregados: benchmarks.json (en el repositorio del modelo)
- Ejemplos de salida registrados: examples/outputs.json (en el repositorio del modelo)
- Visor offline: examples/viewer.html (en el repositorio del modelo)
