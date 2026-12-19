# WhelkMono/wku-chatbot

## Resumen

wku-chatbot (también identificado como wku-run-06) es un modelo de generación de texto en coreano desarrollado por WhelkMono, derivado de Qwen/Qwen2.5-0.5B-Instruct mediante ajuste fino con LoRA. Está especializado en responder preguntas sobre la Universidad Wonkwang (원광대학교) devolviendo respuestas breves en formato JSON, apoyándose en documentos de referencia que el arnés de la aplicación (`src/student_bot`) envía junto con la pregunta.

El modelo se entrenó como parte de un proyecto académico de chatbot de fin de curso, con un conjunto de 68 preguntas (34 de tipo fact, 7 composite y 27 unknown) y 67 ejemplos de entrenamiento. Tras el ajuste LoRA (rank 16 sobre 7 capas lineales), se fusionó con el modelo base y se convirtió a GGUF en precisión f16, con un tamaño de fichero de 994 MB.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de evaluación para una tarea cerrada de extracción de respuestas con abstención. Aun así, resulta un ejemplo útil de cómo un modelo de 0,5B parámetros puede especializarse con muy pocos datos para una tarea estructurada de dominio concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen2.5-0.5B-Instruct (no se detalla más en la información disponible) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF en f16 (único formato publicado) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`wku-run-06.gguf`, 994 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct` (revisión `7ae557604adf67be50417f59c2c2f167def9a775`) y aplica un ajuste LoRA de rango 16 sobre 7 capas lineales. Posteriormente se fusiona el adaptador con el modelo base y se convierte a GGUF en f16. El entrenamiento se realizó durante 5 épocas (85 pasos) con tasa de aprendizaje 0,0002 sobre GPU CUDA, con una duración total de 89,1 segundos y una pérdida media de 0,0670.

El conjunto de entrenamiento contiene 68 preguntas (34 fact, 7 composite, 27 unknown), de las cuales se usaron 67 ejemplos (se excluyó train-25). Las preguntas se construyeron a partir de 40 ejemplos iniciales del arnés del proyecto y 28 adicionales propuestos por una herramienta de IA (Claude), sin edición manual. Las preguntas de tipo unknown (16 de las 27) se diseñaron específicamente para cubrir casos en los que el modelo debe abstenerse: datos ausentes en los documentos (nombre del rector, número de estudiantes, teléfono de admisiones, denominación en inglés) y preguntas que inducen a extraer años equivocados de otros pasajes (año de creación del himno, año de apertura de la web, número de primeros matriculados). Los documentos de referencia empleados son cinco: wku-location, wku-values, wku-symbols, wku-history y wku-services.

No se menciona en la información disponible el uso de RLHF, DPO u otras técnicas de alineación adicionales, ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en coreano orientada a preguntas y respuestas sobre la Universidad Wonkwang.
- Producción de respuestas estructuradas en JSON con los campos `answers`, `sources` y `abstain`.
- Abstención explícita (`abstain: true`) cuando la pregunta no puede responderse con los documentos de referencia proporcionados.
- Manejo de preguntas de tipo fact (un dato concreto), composite (varios datos en una misma pregunta) y unknown (datos no presentes en las fuentes).
- Integración con un arnés externo (`src/student_bot`) que aporta la pregunta junto con los documentos recuperados.
- Compatibilidad con Ollama (versión 0.40.24 mencionada en la model card).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Chatbot de información universitaria: el modelo responde consultas sobre ubicación, símbolos, historia y servicios de la Universidad Wonkwang devolviendo JSON con la respuesta y las fuentes citadas, lo que facilita la integración con un frontend que muestre trazabilidad documental.
- Evaluación académica de sistemas RAG: sirve como banco de pruebas para medir la precisión de extracción de respuestas y la tasa de abstención correcta en un dominio cerrado con 20 preguntas de validación y 20 públicas.
- Asistente de atención al estudiante en coreano: puede gestionar consultas frecuentes sobre dirección, teléfono, himno, árbol y flor representativos, o servicios como WAFFLE-i, siempre que el arnés aporte los documentos relevantes.
- Extracción estructurada de datos institucionales: el formato JSON de salida permite alimentar bases de datos o fichas de la universidad a partir de preguntas en lenguaje natural.
- Filtro de preguntas fuera de alcance: gracias a su capacidad de abstención, puede descartar consultas que exceden el corpus documental antes de escalarlas a un operador humano.
- Prototipo de bajo coste en hardware modesto: al tratarse de un modelo de 0,5B en GGUF f16, puede ejecutarse en equipos con recursos limitados para demostraciones o pruebas de concepto.
- Integración en pipelines de CI/CD para validación de chatbots: el arnés incluye comprobaciones (`uv run check`) que impiden solapamiento entre preguntas de entrenamiento y evaluación, lo que lo hace útil como ejemplo de control de calidad en proyectos de ajuste fino.

## Benchmarks y rendimiento

La model card reporta puntuaciones sobre un evaluador de la semana 14 (escala de 100 puntos) para dos conjuntos de 20 preguntas cada uno:

| Conjunto | Preguntas | Total | fact | composite | unknown |
|---|---:|---:|---:|---:|---:|
| valid | 20 | 79,90 | 75,00 | 74,50 | 100,00 |
| public | 20 | 81,47 | 71,11 | 94,00 | 100,00 |

Desglose de fallos en valid:

| Tipo | Preguntas | IDs | Puntos perdidos | Impacto en media |
|---|---:|---|---:|---:|
| Tiempo agotado | 0 | - | 0,00 | 0,00 |
| Error de ejecución | 0 | - | 0,00 | 0,00 |
| Error de formato | 0 | - | 0,00 | 0,00 |
| Responde cuando debe abstenerse | 0 | - | 0,00 | 0,00 |
| Se abstiene cuando puede responder | 1 | valid-08 | 100,00 | 5,00 |
| Omisión de hecho o respuesta innecesaria | 4 | valid-01, valid-12, valid-13, valid-15 | 280,00 | 14,00 |
| Omisión de fuente o fuente innecesaria | 2 | valid-13, valid-15 | 22,00 | 1,10 |

Desglose de fallos en public:

| Tipo | Preguntas | IDs | Puntos perdidos | Impacto en media |
|---|---:|---|---:|---:|
| Tiempo agotado | 0 | - | 0,00 | 0,00 |
| Error de ejecución | 0 | - | 0,00 | 0,00 |
| Error de formato | 0 | - | 0,00 | 0,00 |
| Responde cuando debe abstenerse | 0 | - | 0,00 | 0,00 |
| Se abstiene cuando puede responder | 3 | public-05, public-09, public-11 | 300,00 | 15,00 |
| Omisión de hecho o respuesta innecesaria | 1 | public-02 | 26,67 | 1,33 |
| Omisión de fuente o fuente innecesaria | 5 | public-02, public-07, public-08, public-14, public-16 | 44,00 | 2,20 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero GGUF f16 ocupa 994 MB, por lo que la huella de pesos en memoria ronda ese orden de magnitud, a lo que hay que sumar la memoria de contexto y el overhead del runtime (no cuantificado en la información proporcionada).
- GPU recomendadas: no se especifican en la información disponible. Por el tamaño del modelo (derivado de Qwen2.5-0.5B), es plausible su ejecución en GPU de consumo, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: no confirmado explícitamente; el tamaño del fichero (994 MB) sugiere que sí, pero no se aporta medición.
- Opciones de despliegue: Ollama (versión 0.40.24 mencionada), GGUF compatible con llama.cpp por el formato; el arnés `src/student_bot` se ejecuta con `uv run`.
- Latencia y throughput estimados: no disponibles. El entrenamiento completo tardó 89,1 segundos, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wku-chatbot (wku-run-06) | No disponible (base 0,5B) | No disponible | 79,90 valid / 81,47 public (evaluador propio) | Apache 2.0 | Hugging Face, GGUF f16 |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | No disponible en la información proporcionada | No evaluado en el evaluador del proyecto | Apache 2.0 | Hugging Face |
| Alternativas de 0,5B para QA en coreano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas con otros modelos ajustados para la misma tarea (chatbot de la Universidad Wonkwang) ni con modelos de tamaño similar evaluados en el mismo banco de preguntas.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo está entrenado para responder preguntas sobre la Universidad Wonkwang a partir de cinco documentos concretos; fuera de ese ámbito su comportamiento no está garantizado.
- Idioma único: solo se declara coreano; no hay soporte documentado para castellano, inglés u otros idiomas.
- Riesgo de alucinación en preguntas composite: en valid-15 el modelo devolvió tres veces el mismo valor ("백목련") para tres preguntas distintas, lo que indica confusión entre campos cuando la pregunta solicita múltiples datos.
- Confusión entre niveles administrativos: en valid-01 respondió "익산시" (ciudad) cuando se pedía la provincia ("전북특별자치도"), mostrando imprecisión en la granularidad geográfica.
- Falsos rechazos: en public-05, public-09 y public-11 el modelo se abstuvo cuando la respuesta estaba en los documentos, con una pérdida de 300 puntos acumulados en el conjunto público.
- Fuentes redundantes: en public-07 y public-08 añadió `wku-values` como fuente innecesaria junto a `wku-symbols`, lo que penaliza en la métrica de fuentes.
- Conjunto de entrenamiento muy pequeño (67 ejemplos) y parcialmente generado por IA sin revisión manual, lo que limita la generalización.
- Riesgo de sobreajuste a las 68 preguntas de entrenamiento: el autor indica que las preguntas de validación y públicas se excluyen explícitamente del entrenamiento mediante comprobaciones automáticas, pero el margen de generalización sigue siendo estrecho.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas; aun así, conviene revisar los términos del modelo base.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio (1,0 GB).
- No se documentan sesgos conocidos más allá de los derivados del corpus de entrenamiento y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/WhelkMono/wku-chatbot
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repositorios o demos) adicionales.
