# sii-research/InnoSpark3.3-27B-1230

## Resumen

InnoSpark3.3-27B-1230 es un modelo especializado en educacion desarrollado por sii-research, construido mediante ajuste fino sobre Qwen/Qwen3.8-27B. Responde preguntas de asignaturas concretas, ofrece tutoria personalizada y genera materiales didacticos, incluyendo preguntas con diagramas SVG. La version 3.3 anade la generacion de preguntas con ilustraciones SVG, y cuando se integra con InnoAgent (un agente de tutoria personalizada) utiliza el historial de conversacion y herramientas para explicar conceptos, identificar lagunas de aprendizaje y elaborar planes de estudio.

El modelo tiene 27.000 millones de parametros, una ventana de contexto no disponible en la informacion proporcionada, y se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors. Su relevancia actual radica en que demuestra que el ajuste fino con RL multi-etapa y destilacion on-policy (OPD) puede mejorar de forma medible tanto tareas pedagogicas como capacidades generales de razonamiento, superando al modelo base en benchmarks educativos y de razonamiento matematico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basada en Qwen3.8-27B, clase Qwen3_5ForConditionalGeneration) |
| Parametros totales | 27B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 55,7 GB |
| Modelo base | Qwen/Qwen3.8-27B |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal de 27.000 millones de parametros, y se somete a tres fases de post-entrenamiento. Primero, un ajuste fino supervisado (SFT) sobre datos de razonamiento de alta calidad para mejorar el razonamiento multi-paso y la resolucion de problemas. Despues, un aprendizaje por refuerzo (RL) multi-etapa en tres areas: respuesta de preguntas y tutoria por asignatura, ensenanza multi-turno dentro de InnoAgent (uso de historial y herramientas para explicar, diagnosticar lagunas, reutilizar ejercicios y planificar), y generacion de preguntas con diagramas SVG centrada en la consistencia entre texto e ilustracion. Finalmente, una destilacion on-policy (OPD) consolida las habilidades desarrolladas durante el RL en un unico checkpoint que cubre las tres areas.

Entre las innovaciones destacables figuran la generacion de preguntas con diagramas SVG, la integracion con un agente de tutoria que emplea herramientas y estado de conversacion, y el uso de destilacion on-policy para fusionar capacidades adquiridas en distintas etapas de RL sin perder rendimiento en ninguna de ellas.

## Capacidades

- Generacion de texto y razonamiento multi-paso en asignaturas de matematicas, fisica, quimica y biologia.
- Tutoria personalizada: explicacion de conceptos, guia paso a paso y adaptacion al nivel de comprension del estudiante.
- Generacion de preguntas con diagramas SVG, con enfasis en la alineacion texto-imagen.
- Generacion de materiales didacticos y planes de estudio.
- Soporte de tool calling y uso de herramientas en el contexto de InnoAgent.
- Razonamiento agente multi-paso: diagnostico de lagunas, reutilizacion de ejercicios y archivado de conocimiento.
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text).
- Soporte multilingue limitado a chino (zh) e ingles (en).

## Casos de uso

- Tutoria personalizada por asignatura: el modelo explica conceptos de matematicas, fisica, quimica o biologia adaptando la explicacion al nivel del estudiante, gracias al entrenamiento especifico en tutoria y a su capacidad de razonamiento multi-paso.
- Generacion de examenes con diagramas SVG: produce preguntas de ciencias con ilustraciones vectoriales coherentes con el enunciado, lo que resulta adecuado para plataformas de evaluacion que necesitan contenido visual generado automaticamente.
- Agente de tutoria multi-turno (InnoAgent): integrado en un agente que usa historial de conversacion y herramientas para diagnosticar lagunas de aprendizaje, reutilizar ejercicios y planificar actividades, con tasas de exito estrictas del 100% en explicacion de conocimiento y archivado.
- Generacion de materiales didacticos: crea explicaciones, ejercicios y guias de estudio para profesores y plataformas educativas, aprovechando la mejora en calidad instruccional medida en EduBench (9,31 sobre 10).
- Resolucion de problemas matematicos complejos: con un 95,83 en AIME-2026 (Avg@8) y 66,10 de precision en PolyMath, es adecuado para asistentes de resolucion de problemas de nivel avanzado.
- Evaluacion y feedback diagnostico: el modelo puede analizar respuestas de estudiantes y generar feedback estructurado, aunque la tasa de exito estricta en feedback diagnostico es del 50%, por lo que requiere supervision humana en produccion.
- Integracion en pipelines de CI/CD para generacion de contenido educativo: mediante tool calling y despliegue con vLLM, puede automatizar la creacion de bancos de preguntas con diagramas.

## Benchmarks y rendimiento

Los resultados comparan el checkpoint final con el modelo base Qwen3.8-27B.

### Generacion de preguntas SVG (478 preguntas comunes)

| Asignatura | Qwen3.8-27B | InnoSpark3.3-27B-1230 |
|---|---:|---:|
| Todas las asignaturas | 82,04 | **82,93** |
| Matematicas | 81,43 | **82,37** |
| Fisica | 81,39 | **82,42** |
| Quimica | 81,82 | **83,78** |
| Biologia | 83,44 | **83,50** |

### Dimensiones de evaluacion SVG

| Dimension | Qwen3.8-27B | InnoSpark3.3-27B-1230 |
|---|---:|---:|
| Precision | **79,71** | **79,71** |
| Alineacion texto-imagen | 77,62 | **79,33** |
| Atractivo visual | 76,65 | **78,12** |
| Contexto | 90,50 | **91,63** |
| Valor diagnostico | 85,73 | **86,07** |
| Localizacion | 82,34 | **83,05** |
| Alineacion con el plan de prueba | 81,84 | **82,43** |

### EduBench (escala de 10 puntos)

| Dimension | Qwen3.8-27B | InnoSpark3.3-27B-1230 |
|---|---:|---:|
| Global | 8,96 | **9,31** |
| Seguimiento de instrucciones y completado de tareas | 9,64 | **9,72** |
| Precision factual basica | **9,64** | 9,58 |
| Precision de conocimiento de dominio | 9,00 | **9,59** |
| Claridad, simplicidad e inspiracion | 8,45 | **8,56** |
| Pensamiento de orden superior y desarrollo de habilidades | 7,47 | **9,04** |
| Integracion de elementos de escenario | 7,40 | **7,73** |
| Personalizacion, adaptacion y soporte de aprendizaje | 9,51 | **9,99** |
| Rigor del proceso de razonamiento | 9,18 | **9,72** |

### InnoBench (tasas de exito estrictas en tareas de agente)

| Tarea | Qwen3.8-27B | InnoSpark3.3-27B-1230 |
|---|---:|---:|
| Explicacion de conocimiento | 33,33% | **100,00%** |
| Feedback diagnostico | 33,33% | **50,00%** |
| Clarificacion y planificacion | 0,00% | **38,10%** |
| Reutilizacion de ejercicios | 20,00% | **73,33%** |
| Archivado de conocimiento | 44,44% | **100,00%** |

### Capacidades generales

| Metrica | Qwen3.8-27B | InnoSpark3.3-27B-1230 |
|---|---:|---:|
| AIME-2026 (Avg@8) | 90,83 | **95,83** |
| GPQA-Diamond | **88,89** | 88,38 |
| PolyMath Accuracy | 62,70 | **66,10** |
| PolyMath DW-ACC | 44,40 | **49,14** |
| τ³-bench pass¹ | 54,40 | **65,33** |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 55,7 GB en safetensors, lo que orienta sobre el orden de magnitud en precision nativa, pero no se han publicado cifras de VRAM por cuantizacion.
- GPU recomendadas: no disponible. Por el tamano de 27B, se situa en la categoria de modelos que requieren GPUs de centro de datos (A100, H100) o configuraciones multi-GPU para precision completa; la informacion no confirma configuraciones concretas.
- Cabe en GPU de consumo: no disponible. No se han publicado datos sobre cuantizacion ni requisitos para RTX 4090 u otras GPUs consumer.
- Opciones de despliegue: la model card menciona Transformers y vLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InnoSpark3.3-27B-1230 | 27B | no disponible | EduBench 9,31; AIME-2026 95,83; InnoBench hasta 100% | apache-2.0 | Hugging Face (sii-research) |
| Qwen3.8-27B (base) | 27B | no disponible | EduBench 8,96; AIME-2026 90,83; InnoBench 0-44% | no disponible en la informacion | Hugging Face (Qwen) |
| Otros modelos educativos de ~27B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa disponible es contra el modelo base Qwen3.8-27B, sobre el que InnoSpark3.3 mejora en la mayoria de metricas educativas y de agente, con ligeras perdidas en precision factual basica (9,58 frente a 9,64) y GPQA-Diamond (88,38 frente a 88,89).

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la informacion proporcionada; al estar entrenado principalmente con datos en chino e ingles, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: el modelo presenta un 9,58 en precision factual basica en EduBench, ligeramente inferior al modelo base (9,64), por lo que puede generar afirmaciones incorrectas en contenidos de dominio.
- Limitaciones de contexto o idioma: solo se declaran chino (zh) e ingles (en); la longitud de contexto no esta disponible, lo que impide evaluar su idoneidad para conversaciones muy largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3.8-27B, cuya licencia no se detalla en la informacion proporcionada.
- Caveats para produccion: las tasas de exito estrictas en tareas de agente como feedback diagnostico (50,00%) y clarificacion y planificacion (38,10%) son bajas, por lo que estas funciones requieren supervision humana o validacion adicional. El modelo esta disenado para integrarse con InnoAgent; su comportamiento fuera de ese ecosistema no esta documentado. No se han publicado datos de cuantizacion ni requisitos de hardware, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/sii-research/InnoSpark3.3-27B-1230
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- README en chino: ./README.zh-CN.md (referenciado en la model card)
