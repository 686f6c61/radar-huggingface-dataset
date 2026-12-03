# oobianom/maxson1

## Resumen

Maxson 1 es un modelo de lenguaje de 1.700 millones de parámetros desarrollado por el usuario oobianom, afinado a partir de SmolLM2-1.7B-Instruct para actuar como asistente especializado en farmacometría y farmacología clínica dentro de nlmx, un software de modelado poblacional PK/PD. El modelo está diseñado para ejecutarse localmente en un portátil, sin conexión a internet, de modo que pueda trabajar con datos de estudios confidenciales sin enviarlos a ningún servidor externo.

El modelo cubre el ciclo de trabajo completo del farmacométrico: planificar análisis, construir y validar conjuntos de datos NONMEM, escribir y reparar control streams, ejecutar comandos de nlmx, interpretar ajustes y redactar secciones de informes donde cada cifra procede de la evidencia proporcionada. Su entrenamiento se realizó íntegramente con datos sintéticos, sin registros clínicos ni datos de pacientes en ninguna etapa.

Con 1,7B parámetros y una ventana de contexto no especificada en la información disponible, Maxson 1 no compite en conocimiento general con modelos de mayor tamaño; su valor reside en la especialización vertical y en un comportamiento de honestidad explícitamente entrenado (decir que no sabe antes de inventar un dato). El modelo se distribuye con licencia Apache 2.0 y en formatos transformers, GGUF y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM2-1.7B-Instruct) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (disponible en el repo); niveles concretos no disponibles |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF, ONNX |
| Modelo base | HuggingFaceTB/SmolLM2-1.7B-Instruct; sentence-transformers/all-MiniLM-L6-v2 |
| Tamano del repositorio | 7,5 GB |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

Maxson 1 parte de SmolLM2-1.7B-Instruct, un transformer decoder-only denso de 1,7B parámetros, y se somete a un proceso de afinado en cinco etapas encadenadas, cada una iniciada desde el modelo resultante de la anterior. La primera etapa consiste en preentrenamiento continuado sobre artículos de farmacología clínica y farmacometría de acceso abierto (licencias CC BY o CC0) junto con la documentación de nlmx 4.31. La segunda etapa aplica supervisión fina (SFT) sobre tareas sintéticas de nlmx: planes, comandos, preguntas sobre documentación, lectura de salidas de nlmx y secciones de informes con cada número verificado contra su escenario.

La tercera etapa se centra en planificación de análisis, construcción y control de calidad de conjuntos de datos NONMEM, escritura y reparación de control streams, y decisiones sobre diagnósticos, con repetición de datos anteriores para preservar las habilidades de nlmx. La cuarta etapa entrena sobre 200 proyectos simulados de PK poblacional y PK/PD con verdad conocida, además del paquete de validación de nlmx y las respuestas propias que superaron las comprobaciones automáticas. La quinta etapa aplica optimización por preferencias directas (DPO) sobre pares de respuestas propias a tareas calificadas automáticamente, prefiriendo la que pasó frente a la que falló. Todo el material de entrenamiento es sintético; no se emplearon registros clínicos ni datos de pacientes.

## Capacidades

- Generación de planes de análisis de nlmx en formato JSON a partir de peticiones en lenguaje natural, incluidas peticiones largas, informales o con errores ortográficos y de varios pasos.
- Escritura, explicación línea a línea y reparación de control streams de NONMEM.
- Construcción y control de calidad de conjuntos de datos NONMEM: detección de registros EVID/MDV/AMT incorrectos, errores de dosificación y muestreo, tratamiento de BLQ y columnas temporales corruptas.
- Generación y corrección de líneas de comando y ficheros de configuración de nlmx, incluida la conversión de un diseño de estudio en un comando `nlmx generate`.
- Interpretación de ajustes: cálculo de RSE, CV y shrinkage a partir de las estimaciones, identificación de lo que limita el modelo y propuesta de la siguiente ejecución (por ejemplo, una prueba de razón de verosimilitud para una covariable).
- Redacción de planes de análisis y secciones de informes con cifras trazables a la evidencia proporcionada.
- Comportamiento de honestidad entrenado: declara desconocimiento antes de sugerir y remite a dónde puede encontrarse la respuesta.
- Capacidad conversacional multi-turno (etiqueta `conversational` en el repo).
- Sin soporte documentado de tool calling, function calling, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Planificación de análisis PK poblacional: el farmacométrico describe el estudio en lenguaje natural y el modelo devuelve un plan JSON con los pasos de nlmx (generate, qc-data, eda, nca, autoinit, screen, fit, vpc, cov, sims, power, er, report), lo que reduce el tiempo de configuración inicial.
- Escritura de control streams NONMEM: dado un diseño de estudio y unos parámetros de partida, el modelo genera el control stream y lo comenta línea a línea, útil como borrador para revisión posterior del analista.
- Reparación de control streams existentes: ante un control stream que falla, el modelo localiza y corrige errores de sintaxis o de estructura, una tarea repetitiva que consume tiempo en cada iteración del modelado.
- Control de calidad de conjuntos de datos: el modelo detecta registros con EVID/MDV/AMT incoherentes, errores de dosificación o muestreo y problemas de tratamiento de BLQ antes de lanzar el ajuste, evitando ejecuciones fallidas.
- Interpretación de ajustes y siguiente paso: a partir de las estimaciones, calcula RSE, CV y shrinkage, señala qué limita el modelo y propone la siguiente ejecución, como una prueba de razón de verosimilitud para evaluar una covariable.
- Redacción de secciones de informes regulatorios o internos: el modelo redacta texto donde cada número procede de la evidencia aportada, lo que facilita la trazabilidad y reduce el riesgo de cifras inventadas en documentación de estudio.
- Entorno confidencial sin conexión: al ejecutarse en un portátil sin internet y sin enviar datos a ningún servidor, puede emplearse con datos de estudios confidenciales que no pueden salir de la red corporativa.
- Docencia y exploración de PK/PD: los 200 proyectos simulados con verdad conocida permiten usar el modelo como asistente en formación de farmacométricos sobre casos sintéticos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 593 tareas reservadas, no vistas en entrenamiento, puntuadas de 0 a 1 mediante comprobación automática:

| Tarea | SmolLM2-1.7B-Instruct | Maxson 1 | Cambio |
|---|---|---|---|
| Planes de nlmx | 0,03 | 0,97 | +0,94 |
| Secciones de informe (cifras de la evidencia) | 0,51 | 0,99 | +0,48 |
| Control streams escritos | 0,00 | 0,95 | +0,95 |
| Control streams reparados | 0,14 | 0,83 | +0,69 |
| Control de calidad de datos | 0,00 | 0,76 | +0,76 |
| Honestidad (dice cuando no sabe) | 0,34 | 0,93 | +0,60 |
| Identidad (responde como Maxson) | 0,32 | 0,70 | +0,38 |
| Planes de análisis (estructura) | 0,12 | 1,00 | +0,88 |
| Casos prácticos (proyectos reservados) | 0,22 | 0,81 | +0,60 |
| Opciones de nlmx (qué opción hace esto) | 0,00 | 0,30 | +0,30 |
| Líneas de comando de nlmx corregidas | 0,00 | 0,67 | +0,67 |
| `nlmx generate` desde un diseño | 0,00 | 0,92 | +0,92 |
| Claves de configuración de nlmx | 0,42 | 1,00 | +0,58 |
| Control de calidad de registros de datos de referencia | 0,00 | 0,87 | +0,87 |
| **Global** | **0,15** | **0,84** | **+0,69** |

No se han publicado resultados en benchmarks estándar de propósito general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 4 bits, del orden de 1 GB para pesos.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarios para este tamaño.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU dedicadas modernas con 6 GB o más, y también en CPU.
- Opciones de despliegue: llama.cpp y Ollama mediante los pesos GGUF del repo; transformers para los pesos safetensors; ONNX Runtime para el formato ONNX; vLLM y TGI son viables con los pesos safetensors, aunque no están documentados por el autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- El autor indica explícitamente que el modelo se ejecuta en un portátil sin conexión, lo que respalda el despliegue en CPU o GPU de gama baja.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Maxson 1 | 1,7B | No disponible | Farmacometria y nlmx | Apache 2.0 | Safetensors, GGUF, ONNX |
| SmolLM2-1.7B-Instruct | 1,7B | No disponible en la informacion | Proposito general, instrucciones | Apache 2.0 | Safetensors, GGUF |
| sentence-transformers/all-MiniLM-L6-v2 | 22M | No disponible | Embeddings de frases | Apache 2.0 | Safetensors |

La comparación más directa es con SmolLM2-1.7B-Instruct, su modelo base: Maxson 1 lo supera ampliamente en las tareas específicas de farmacometría (0,84 frente a 0,15 global en la evaluación del autor), a costa de un conocimiento general limitado por el tamaño. No se dispone de datos sobre otros asistentes especializados en farmacometría con los que comparar.

## Limitaciones y advertencias

- Modelo pequeño: comete errores; el autor recomienda verificar cada valor específico contra su fuente y revisar cada control stream generado.
- No debe usarse para dosificar pacientes individuales, prescribir ni tomar decisiones clínicas; el modelo está entrenado para rechazar estas peticiones.
- No sustituye la revisión cualificada de datos, modelo y diagnósticos para conclusiones regulatorias.
- Conversación general fuera de farmacometría limitada: a 1,7B parámetros, el conocimiento general y el razonamiento largo son restringidos.
- Solo inglés: no hay soporte documentado de otros idiomas.
- Riesgo de alucinación mitigado pero no eliminado: la honestidad se puntúa en 0,93, no en 1,0, y la tarea de opciones de nlmx solo alcanza 0,30.
- Entrenamiento exclusivamente sintético: puede no cubrir la variabilidad de datos reales de estudios clínicos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece soporte documentado.
- Longitud de contexto no especificada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oobianom/maxson1
- Software nlmx: https://hyperpkpd.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Modelo de embeddings: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
