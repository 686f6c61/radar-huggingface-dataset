# unified-analytics/ops-coach-gemma-4-12b-GGUF

## Resumen

`ops-coach-gemma-4-12b-GGUF` es un ajuste fino del modelo `google/gemma-4-12B-it` publicado por Unified Analytics, un estudio noruego, y distribuido en formato GGUF para ejecución 100 % local en Ollama, LM Studio o `llama.cpp`. Está especializado en coaching operativo y asesoría laboral: liderazgo, gestión de la fatiga, resolución de conflictos, absentismo y retorno al trabajo, cambio organizacional, feedback de desempeño, desescalada de clientes, contratación estructurada y control de mermas. El modelo combina razonamiento guiado por preguntas con marcos de referencia explícitos como ISO 31000, análisis bow-tie, BPM y la teoría Job Demands-Resources.

La versión v3 se entrenó sobre 3.455 diálogos trilingües (noruego bokmål, sueco e inglés) revisados por hablantes nativos y fundamentados en fuentes en línea, con unas 900 conversaciones nuevas respecto a v2. El ajuste incide en la separación cultural e institucional entre Noruega y Suecia (por ejemplo, `arbeidsmiljøloven` y `oppfølgingsplan` frente a `AFS`/`OSA` y `plan för återgång i arbete`), lo que lo hace útil para equipos nórdicos que necesitan respuestas alineadas con su marco legal y laboral local.

Su relevancia actual reside en dos factores: el modelo base mantiene una ventana de contexto nativa de 262.144 tokens y modo de razonamiento (etiquetas think), y la cuantización Q4_K_M (7,38 GB) cabe en GPUs de 12-16 GB y en Apple Silicon de 16 GB, de modo que horarios, planes de ausencia, registros de incidentes y notas de contratación permanecen en la infraestructura de la empresa sin salir a la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de `google/gemma-4-12B-it`), con modo de razonamiento nativo |
| Parámetros totales | 11.907.350.576 (≈11,9 mil millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos en el modelo base; las pruebas del autor usaron ventanas de 16.384 a 32.768 tokens |
| Tipos de cuantización | GGUF: Q4_K_M y Q8_0 |
| Idiomas soportados | Noruego bokmål (nb), sueco (sv), inglés (en) |
| Licencia | No disponible (no consta en la información proporcionada; el modelo base es `google/gemma-4-12B-it`, cuya licencia tampoco se detalla) |
| Formato de pesos | GGUF (librería `gguf`; repo de 47,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer denso de aproximadamente 11,9 mil millones de parámetros con ventana de contexto nativa de 262.144 tokens y razonamiento mediante etiquetas think. Sobre esa base, Unified Analytics realizó un ajuste fino supervisado con 3.455 diálogos de coaching operativo en tres idiomas (nb, sv, en), fundamentados en fuentes en línea y revisados por hablantes nativos. La v3 añade unas 900 conversaciones nuevas centradas en absentismo y retorno al trabajo, gestión del cambio, feedback cotidiano y seguimiento del desempeño, desescalada de clientes y recuperación del servicio, entrevistas estructuradas basadas en evidencia y control de robos y mermas.

No se detalla en la información disponible el volumen total de tokens de entrenamiento, la composición exacta del dataset, ni el uso de técnicas de alineación como RLHF o DPO. El autor destaca un objetivo de estilo: el modelo prioriza escuchar y formular preguntas ancladas en el contexto real antes de proponer pasos accionables, evitando listas genéricas de diez puntos o cifras de folklore comercial en el primer turno. Se documenta además que funciona en tres modos: pensamiento estructurado en bloque, chat con razonamiento activado y chat con razonamiento desactivado.

## Capacidades

- Generación de texto conversacional multilingüe en noruego bokmål, sueco e inglés.
- Razonamiento estructurado mediante etiquetas think, con modo de pensamiento activable o desactivable.
- Coaching operativo y asesoría laboral: liderazgo, gestión de la fatiga, autogestión, resolución de problemas, pensamiento crítico y resolución de conflictos.
- Aplicación de marcos de referencia: ISO 31000, análisis bow-tie, gestión por procesos (BPM) y teoría Job Demands-Resources.
- Ciclo de vida del empleado: incorporación (onboarding), desarrollo de competencias, transferencia de conocimiento, retención, gestión del desempeño y feedback cotidiano.
- Gestión del absentismo por enfermedad y planes de retorno al trabajo, con separación explícita entre el marco noruego y el sueco.
- Gestión del cambio y despliegue cotidiano de iniciativas.
- Desescalada de clientes y recuperación del servicio.
- Contratación basada en evidencia y entrevistas estructuradas.
- Control de robos, mermas y controles internos (shrinkage controls).
- Soporte para RAG local y despliegue en Ollama, LM Studio y `llama.cpp`.
- No se mencionan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Asesoría interna de RR. HH. sobre absentismo y retorno al trabajo: el modelo distingue entre terminología y obligaciones noruegas (`oppfølgingsplan`, `dialogmøte`, `NAV`) y suecas (`plan för återgång i arbete`, `Försäkringskassan`), lo que permite redactar borradores de planes ajustados a la jurisdicción sin salir de la red corporativa.
- Coaching a mandos intermedios en feedback cotidiano: con 16K-32K tokens de contexto, el modelo mantiene el historial de la conversación y de las notas de reuniones previas, y pregunta antes de proponer un guion de conversación de desempeño.
- Preparación de entrevistas estructuradas y basadas en evidencia: admite notas de candidato y descripciones de puesto en contexto y devuelve guías de entrevista, criterios de evaluación y preguntas de seguimiento.
- Desescalada de clientes en servicios de atención: el modo de razonamiento permite ensayar respuestas a reclamaciones reales, revisando el tono y las concesiones antes de emitirlas al cliente.
- Gestión del cambio en pymes: el modelo usa BPM y gestión por procesos para descomponer un despliegue en pasos, con preguntas de diagnóstico sobre el estado actual de la operación.
- Análisis de incidentes con bow-tie e ISO 31000: permite documentar amenazas, eventos de pérdida, barreras de prevención y mitigación en conversación iterativa con los responsables del turno.
- Control de mermas y robos: sirve como interlocutor para diseñar controles proporcionales y detectar puntos ciegos en procedimientos internos, sin exponer datos sensibles a servicios externos.
- Formación de mandos y transferencia de conocimiento: genera conversaciones de onboarding y material de estudio adaptado a los procedimientos que el usuario pega en el contexto.
- Evaluación de políticas de personal en contexto legal local: al soportar consultas sobre `stillingsvern`, `drøftingsmøte`, `MBL` o `LAS`, ayuda a revisar borradores antes de pasar por asesoría jurídica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica una medición de inferencia real con la cuantización Q4_K_M (contexto de 16.384 tokens, temperatura 0,5, razonamiento activado) en una NVIDIA Quadro RTX 5000 de 2019 con 16 GB, ejecutando una conversación noruega de seis turnos sobre coaching en atención al cliente.

| Métrica | Resultado medido (Quadro RTX 5000 16 GB, 2019) |
|---|---|
| Volcado en GPU | 100 % GPU, sin derrame a CPU |
| VRAM usada (contexto de 16K) | 10,2 GB de 16,4 GB disponibles (6,2 GB libres) |
| Preprocesamiento de prompt en caliente | 1.005,8 tok/s |
| Velocidad de generación en caliente | 43,2 tok/s de media (rango 42,4-44,3 tok/s en los seis turnos) |
| Tiempo por turno completo (razonamiento y respuesta) | 4,5-6,7 s; 12,2 s para un plan detallado de 490 tokens |
| Temperatura de GPU | 47 °C |

El autor añade una tabla orientativa de GPUs asequibles con velocidades esperadas para Q4_K_M: RTX 3060 de 12 GB (~32-38 tok/s), Quadro RTX 5000 de 16 GB (43,2 tok/s medidos), RTX 4060 Ti de 16 GB (~26-32 tok/s), RTX 5060 Ti de 16 GB (~45-55 tok/s), RTX 3090 de 24 GB (~70-85 tok/s con Q8_0) y Mac mini M4 de 16-24 GB (~12-16 tok/s). No se incluyen resultados de evaluación en held-out en el extracto disponible.

## Requisitos de hardware

- VRAM para Q4_K_M (7,38 GB de pesos): 10-12 GB recomendados para contexto de 16K-32K; 16 GB de Apple Silicon si se usa memoria unificada.
- VRAM para Q8_0 (12,67 GB de pesos): 16-24 GB recomendados; 24 GB o más de Apple Silicon para sesiones RAG largas.
- Cabe en GPU de consumo: RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 5060 Ti de 16 GB, RTX 3090 de 24 GB, Quadro RTX 5000 de 16 GB y Apple Silicon de 16 GB o más.
- Opciones de despliegue: Ollama, LM Studio y `llama.cpp` (formato GGUF); también mencionado como compatible con endpoints estándar de chat.
- Rendimiento medido: 43,2 tok/s de generación y 1.005,8 tok/s de preprocesamiento de prompt en Q4_K_M con 16K de contexto sobre una Quadro RTX 5000 de 16 GB; 10,2 GB de VRAM ocupada y 6,2 GB libres.
- Para Q8_0 en RTX 3090 de 24 GB el autor estima 70-85 tok/s y contexto de 32K-64K sin problemas.
- Modelo 100 % local: no requiere conexión a la nube ni envío de datos a terceros.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada. A continuación se compara con alternativas por tamaño y base, usando únicamente datos disponibles o indicando su ausencia.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ops-coach-gemma-4-12b-GGUF` | ≈11,9 B | 262.144 nativos (Q4_K_M a 16-32K en hardware modesto) | 43,2 tok/s en Quadro RTX 5000 16 GB (Q4_K_M, 16K) | No disponible | GGUF en Hugging Face, Ollama, LM Studio, `llama.cpp` |
| `google/gemma-4-12B-it` (modelo base) | ≈12 B | 262.144 nativos | No disponible | No disponible | Hugging Face |
| Otros asesores laborales u operativos trilingües nb/sv/en del mismo tamaño | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo de alucinación en referencias legales: el modelo conoce terminología y marcos noruegos y suecos, pero puede citar artículos, plazos o nombres institucionales incorrectos; toda decisión laboral con efectos jurídicos debe validarse con asesoría legal o con las autoridades competentes (Datatilsynet, NAV, Försäkringskassan, IMY).
- Sesgos: el entrenamiento se centra en el contexto nórdico (Noruega y Suecia); fuera de ese marco cultural y legislativo, las recomendaciones pueden ser inadecuadas.
- Limitación idiomática: solo se garantiza noruego bokmål, sueco e inglés; el soporte de otros idiomas (castellano, danés, finés) no está documentado.
- Licencia no disponible: no consta en la información pública de esta ficha, ni la del ajuste ni la del modelo base `google/gemma-4-12B-it`, por lo que no puede confirmarse la legalidad del uso comercial sin consultar los términos originales antes de producción.
- Contexto reducido en la práctica: aunque el modelo base soporta 262.144 tokens, las pruebas y recomendaciones del autor se sitúan en 16K-32K; con cuantización Q4_K_M en 12 GB de VRAM habrá que limitar el contexto o aceptar derrame a CPU.
- Calidad de cuantización: Q4_K_M introduce pérdida, descrita por el autor como «casi sin pérdida» en fluidez nórdica; para usos normativos o de auditoría conviene Q8_0.
- Uso responsable de datos de empleados: aun siendo local, el modelo procesa información laboral sensible (bajas médicas, expedientes disciplinarios, notas de contratación) y puede producir resoluciones contrarias a la normativa de protección de datos si no existen controles humanos.
- No hay evidencia publicada de evaluación en held-out ni de benchmarks reproducibles en el extracto disponible; el rendimiento en dominios distintos del coaching operativo es incierto.
- No se documenta soporte de tool calling, agentes o multimodalidad, por lo que no debe asumirse su uso en pipelines que requieran esas capacidades.
- Repositorio de 47,5 GB con 35 descargas y 0 likes en la fecha de creación; modelo de publicación reciente y sin validación independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-GGUF
- Sitio del publicador: https://unifiedanalytics.no
- Demo en vivo: https://coach.unifiedanalytics.no
- Modelo base: `google/gemma-4-12B-it` (referenciado en la model card; enlace directo no disponible en la información proporcionada)
