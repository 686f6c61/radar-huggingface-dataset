# opirs/Margaux-Guardian-0.1-GGUF

## Resumen

Margaux Guardian 0.1 es un modelo de lenguaje especializado en ciberseguridad desarrollado por OPIRS (operado por SILPION LIMITED). Está construido sobre Gemma 4 E2B de Google DeepMind y afinado para tareas de análisis de vulnerabilidades, clasificación de debilidades (CVE y CWE) y evaluación de eventos de seguridad a partir de texto. La versión descrita aquí es la cuantizada en GGUF, pensada para su uso en Ollama, llama.cpp y LM Studio.

El modelo está orientado a profesionales que protegen sistemas y redes: recibe material (avisos de seguridad, extractos de logs, trabajos programados) y emite un juicio estructurado. Su relevancia radica en que ofrece un modelo pequeño (4.647.450.147 parámetros en los metadatos del Hub) con licencia Apache 2.0, desplegable en hardware moderado y con un modo de razonamiento previo a la respuesta activado por defecto. La versión GGUF incluye dos cuantizaciones: Q4_K_M (4 bits, 3,4 GB) y Q8_0 (8 bits, 5,0 GB).

Según la model card, sobre 160 preguntas de la prueba de seguridad de OPIRS, el archivo de 4 bits obtuvo un 72,5 % frente al 74,4 % del modelo completo, coincidiendo en la misma respuesta en el 86 % de los casos; el archivo de 8 bits es el más cercano al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 E2B; detalles de capas no disponibles) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits, 3,4 GB) y Q8_0 (8 bits, 5,0 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en formato no especificado) |

## Arquitectura y entrenamiento

El modelo es un transformer de texto derivado de Gemma 4 E2B de Google DeepMind, según indica la model card. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF, DPO u otras fases de alineación.

La innovación destacable de esta variante es el modo de razonamiento previo a la respuesta, activado por defecto: el modelo "piensa antes de responder" y puede desactivarse con la opción `--think=false` para obtener respuestas más rápidas y breves. La model card también señala que el modelo identifica el número CWE correcto para una debilidad descrita con más fiabilidad de la que recuerda el nombre o la descripción del CWE, por lo que recomienda verificar nombres y descripciones contra cwe.mitre.org.

## Capacidades

- Generación de texto en el dominio de ciberseguridad: análisis de avisos de seguridad y CVEs.
- Identificación de debilidades y clasificación por número CWE a partir de descripciones.
- Evaluación de extractos de logs y trabajos programados para determinar si muestran una amenaza o compromiso.
- Emisión de veredictos estructurados (THREAT, SUSPICIOUS o CLEAN) cuando se solicita.
- Respuesta a preguntas de seguridad en lenguaje natural.
- Modo de razonamiento previo a la respuesta (etiquetas think), activado por defecto y desactivable.
- Conversación multi-turno (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (`endpoints_compatible` en el Hub).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el modelo es solo de texto.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Triaje de avisos de seguridad: pegar un CVE o un advisory y pedir al modelo que identifique la debilidad subyacente y qué comprobar primero. Es adecuado porque está afinado específicamente para clasificación CWE y análisis de vulnerabilidades.
- Análisis de logs en incidentes: introducir un extracto de log y solicitar un veredicto inicial (THREAT, SUSPICIOUS o CLEAN) para priorizar la investigación humana. El formato de veredicto solicitado mantiene la respuesta clara y accionable.
- Revisión de trabajos programados (cron, tareas planificadas): pegar la definición de un job y preguntar si presenta indicios de compromiso o configuración sospechosa.
- Formación y soporte a analistas: responder preguntas de seguridad en lenguaje natural para consultas rápidas durante el turno, con la ventaja de que el modelo razona antes de responder.
- Enriquecimiento de tickets de seguridad: integrar el modelo en un pipeline que reciba descripciones de incidencias y devuelva el CWE probable y una recomendación de primera comprobación, reduciendo el trabajo manual de clasificación.
- Despliegue local en entornos aislados: al estar en GGUF y con licencia Apache 2.0, puede ejecutarse con Ollama o llama.cpp en máquinas sin acceso a internet, algo relevante en entornos de seguridad con requisitos de confidencialidad.
- Asistencia en documentación de vulnerabilidades: generar borradores de descripción de debilidades a partir de notas técnicas, verificando después los nombres de CWE contra cwe.mitre.org.

## Benchmarks y rendimiento

La model card reporta resultados sobre 160 preguntas de la prueba de seguridad de OPIRS:

| Modelo | Precisión en la prueba OPIRS (160 preguntas) | Coincidencia con el modelo completo |
|---|---|---|
| Margaux Guardian 0.1 (completo) | 74,4 % | — |
| Margaux Guardian 0.1 GGUF Q4_K_M | 72,5 % | 86 % |
| Margaux Guardian 0.1 GGUF Q8_0 | No disponible (la model card indica que es el más cercano al completo) | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB para Q4_K_M y 5,0 GB para Q8_0, más el overhead de contexto y del runtime (no cuantificado en la información disponible).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el modelo cabe en GPU de consumo con 8 GB o más de VRAM en ambas cuantizaciones.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más de VRAM (Q4_K_M y Q8_0); no se especifican modelos concretos.
- Opciones de despliegue: Ollama (`ollama run hf.co/opirs/Margaux-Guardian-0.1-GGUF:Q4_K_M`), llama.cpp (`llama-server -hf opirs/Margaux-Guardian-0.1-GGUF:Q4_K_M --jinja`) y LM Studio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Margaux Guardian 0.1 GGUF | 4.647.450.147 | no disponible | Apache 2.0 | GGUF (Ollama, llama.cpp, LM Studio) | Especializado en ciberseguridad; derivado de Gemma 4 E2B |
| Gemma 4 E2B (base) | no disponible | no disponible | no disponible | no disponible | Modelo base de Google DeepMind sobre el que se construye |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de información sobre modelos comparables especializados en ciberseguridad en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: la model card advierte que el modelo recuerda con menos fiabilidad los nombres y descripciones de los CWE que sus números, por lo que recomienda verificar nombres y descripciones contra cwe.mitre.org.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles; el modelo es solo de texto.
- Restricciones de licencia: Apache 2.0, sin restricciones conocidas para uso comercial; debe conservarse el aviso de licencia y atribución.
- Caveat para producción: el modelo lee lo que se le proporciona y no vigila un sistema por sí mismo; su juicio debe ser revisado por una persona antes de actuar sobre él, según la propia model card.
- El modo de razonamiento previo a la respuesta está activado por defecto, lo que aumenta la latencia; puede desactivarse con `--think=false`.
- La cuantización Q4_K_M introduce una pérdida medible frente al modelo completo (72,5 % frente a 74,4 % en la prueba OPIRS); para mayor fidelidad se recomienda Q8_0.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/opirs/Margaux-Guardian-0.1-GGUF
- Modelo base: https://huggingface.co/opirs/Margaux-Guardian-0.1
- Rankings y resultados: https://opirs.org/rankings.html
- Sitio de OPIRS: https://opirs.org
- Base de datos CWE (MITRE): https://cwe.mitre.org
