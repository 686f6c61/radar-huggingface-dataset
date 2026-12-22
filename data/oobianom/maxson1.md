# oobianom/maxson1

## Resumen

Maxson 1 es un modelo de lenguaje de 1.700 millones de parametros (1.711.376.384 pesos segun metadatos del Hub) desarrollado por el usuario oobianom, afinado a partir de SmolLM2-1.7B-Instruct para actuar como asistente especializado en farmacometria y farmacologia clinica, concretamente para el software de PK/PD poblacional nlmx. Su proposito es cubrir el ciclo de trabajo de un farmacometrico: planificar el analisis, construir y validar el dataset NONMEM, escribir y reparar el control stream, ejecutar en nlmx, interpretar los ajustes y decidir el siguiente paso.

El modelo se distribuye bajo licencia Apache 2.0, con soporte solo para ingles, y se ofrece en formatos transformers, GGUF y ONNX, ademas de un modelo base complementario sentence-transformers/all-MiniLM-L6-v2 para tareas de recuperacion. Su relevancia radica en que es un asistente pequeno, ejecutable en un portatil y totalmente offline, lo que permite trabajar con datos de estudio confidenciales sin enviar informacion a servicios externos, y en que incorpora un comportamiento explicito de honestidad: declara desconocer compuestos o datos que no ha visto en lugar de inventar valores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-1.7B-Instruct); no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 1.711.376.384 (1,7 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones no especificadas en la informacion disponible); ONNX |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers), GGUF, ONNX |

## Arquitectura y entrenamiento

Maxson 1 parte de SmolLM2-1.7B-Instruct, un transformer decoder-only denso de 1,7 B de parametros, y se entrena mediante un pipeline de cinco etapas encadenadas, cada una partiendo del modelo producido por la anterior. La primera etapa es preentrenamiento continuado sobre articulos de farmacologia clinica y farmacometria de acceso abierto con licencias CC BY o CC0, junto con la documentacion de nlmx 4.31. La segunda aplica ajuste supervisado (SFT) sobre tareas sinteticas de nlmx: planes, comandos, preguntas de documentacion, lectura de salidas de nlmx, ejemplos farmacometricos calculados y secciones de informe, verificando cada numero contra su escenario.

La tercera etapa afina en planificacion de analisis, construccion y control de calidad de datasets NONMEM, escritura y reparacion de control streams, juicios sobre diagnosticos y una base de conocimiento farmacometrica, con repeticion de datos anteriores para conservar las habilidades de nlmx. La cuarta etapa ("casework") usa 200 proyectos simulados de PK poblacional y PK/PD con verdad conocida, el paquete de validacion de nlmx y las propias respuestas previas que superaron las comprobaciones automaticas. La quinta etapa es entrenamiento por preferencias con DPO sobre pares de respuestas propias a tareas calificadas automaticamente, prefiriendo la respuesta que paso frente a la que fallo. Todos los datos de ajuste son sinteticos; no se usaron registros clinicos ni datos de pacientes en ninguna etapa.

## Capacidades

- Planificacion de analisis nlmx: convierte peticiones en lenguaje natural (incluidas peticiones largas, informales o con errores tipograficos y de varios pasos) en un plan JSON de pasos del flujo nlmx (generate, qc-data, eda, nca, autoinit, screen, fit, vpc, cov, sims, power, er, report, entre otros).
- Escritura y reparacion de control streams NONMEM, con explicacion y comentado linea a linea.
- Construccion y revision de datasets NONMEM: deteccion de registros EVID/MDV/AMT incorrectos, errores de dosificacion y muestreo, tratamiento de BLQ y columnas de tiempo rotas.
- Escritura y correccion de lineas de comando y ficheros de configuracion de nlmx, y traduccion de un diseno de estudio a un comando `nlmx generate`.
- Interpretacion de ajustes: calculo de RSE, CV y shrinkage a partir de las estimaciones, identificacion de lo que limita el modelo y propuesta de la siguiente ejecucion (por ejemplo, un test de razon de verosimilitud para una covariable).
- Redaccion de planes de analisis y secciones de informe en las que cada numero procede de la evidencia proporcionada.
- Comportamiento de honestidad: declara cuando no conoce un compuesto o un dato y senala donde puede encontrarse la respuesta.
- Generacion de texto conversacional en ingles; no se documentan capacidades de vision, audio, tool calling generico ni modo de razonamiento explicito.

## Casos de uso

- Planificacion de analisis PK poblacional: el farmacometrico describe en lenguaje natural el estudio y el modelo recibe un plan JSON con los pasos nlmx ordenados, lo que reduce el tiempo de configuracion inicial y estandariza flujos entre analistas.
- Construccion y control de calidad de datasets NONMEM: el modelo revisa registros EVID/MDV/AMT, errores de dosificacion y muestreo, BLQ y columnas de tiempo, y propone correcciones antes de lanzar el ajuste, evitando ejecuciones fallidas.
- Escritura y depuracion de control streams: genera el control stream a partir de la especificacion del modelo y repara errores de sintaxis o de estructura en streams existentes, explicando cada linea para revision del analista.
- Interpretacion de ajustes y decision del siguiente paso: a partir de las estimaciones calcula RSE, CV y shrinkage, identifica parametros mal estimados y sugiere la siguiente ejecucion (por ejemplo, un test de razon de verosimilitud para una covariable).
- Redaccion de secciones de informe y planes de analisis: produce texto trazable en el que cada cifra proviene de la evidencia suministrada, adecuado para borradores que luego revisa un farmacometrico cualificado.
- Uso con datos confidenciales de estudio: al ejecutarse offline en un portatil sin conexion, permite trabajar con datos de estudio que no pueden salir de la organizacion.
- Docencia y exploracion de PK/PD poblacional: con proyectos sinteticos y verdad conocida, sirve para ensenar el flujo de trabajo nlmx y comparar ajustes frente a la verdad simulada.
- Traduccion de disenos de estudio a comandos: convierte un diseno descrito en texto en un comando `nlmx generate` y corrige lineas de comando o claves de configuracion erroneas.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto fijo de 593 tareas held-out no vistas en entrenamiento, con comprobacion automatica y puntuaciones de 0 a 1:

| Tarea | SmolLM2-1.7B-Instruct | Maxson 1 | Cambio |
|---|---|---|---|
| Planes nlmx | 0,03 | 0,97 | +0,94 |
| Secciones de informe (numeros de la evidencia) | 0,51 | 0,99 | +0,48 |
| Control streams escritos | 0,00 | 0,95 | +0,95 |
| Control streams reparados | 0,14 | 0,83 | +0,69 |
| QC de datasets | 0,00 | 0,76 | +0,76 |
| Honestidad (dice cuando no sabe) | 0,34 | 0,93 | +0,60 |
| Identidad (responde como Maxson) | 0,32 | 0,70 | +0,38 |
| Planes de analisis (estructura) | 0,12 | 1,00 | +0,88 |
| Casework (proyectos benchmark held-out) | 0,22 | 0,81 | +0,60 |
| Opciones de nlmx (que opcion hace esto) | 0,00 | 0,30 | +0,30 |
| Lineas de comando nlmx corregidas | 0,00 | 0,67 | +0,67 |
| nlmx generate desde un diseno | 0,00 | 0,92 | +0,92 |
| Claves de configuracion de nlmx | 0,42 | 1,00 | +0,58 |
| QC de registros de dataset benchmark | 0,00 | 0,87 | +0,87 |
| **Global** | **0,15** | **0,84** | **+0,69** |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; para un modelo denso de 1,7 B en precision completa (FP16/BF16) se situa en torno a 3,4-4 GB de pesos, y con cuantizacion GGUF de 4 bits aproximadamente 1-1,5 GB, mas la memoria de la ventana de contexto.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, el modelo es apto para GPU de consumo como RTX 3060, RTX 4060 o superiores, y para aceleradores de datacenter (A100, H100) si se requiere throughput alto.
- Cabe en GPU de consumo: si, dado el tamano de 1,7 B y la disponibilidad de GGUF; tambien esta disenado para ejecutarse en un portatil, segun la model card.
- Opciones de despliegue: transformers (libreria declarada), GGUF (compatible con llama.cpp y Ollama), ONNX; vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maxson 1 | 1,7 B | No disponible | 0,84 global en 593 tareas de farmacometria | Apache 2.0 | Hugging Face (transformers, GGUF, ONNX) |
| SmolLM2-1.7B-Instruct | 1,7 B | No disponible en la informacion | 0,15 global en las mismas 593 tareas | Apache 2.0 | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base complementario para recuperacion) |

La comparativa directa con SmolLM2-1.7B-Instruct es la mas significativa, ya que es el modelo base y se evalua en el mismo conjunto: Maxson 1 mejora de 0,15 a 0,84 en la puntuacion global. No se dispone de datos de benchmarks frente a otros asistentes de farmacometria o modelos generalistas de tamano similar.

## Limitaciones y advertencias

- Es un modelo pequeno (1,7 B) y comete errores; la model card advierte de que debe comprobarse cada valor concreto que proporcione.
- Fuera de alcance: dosificacion de pacientes individuales, prescripcion y cualquier decision clinica; esta entrenado para rechazar estas peticiones.
- No debe usarse para conclusiones regulatorias sin revision cualificada de los datos, el modelo y los diagnosticos.
- Conversacion general fuera de farmacometria: con 1,7 B de parametros, el conocimiento general y el razonamiento largo son limitados.
- Idioma: solo ingles; no se documenta soporte multilingue.
- Longitud de contexto: no disponible, por lo que no puede evaluarse su idoneidad para documentos extensos.
- Datos de entrenamiento sinteticos: no se usaron registros clinicos ni datos de pacientes, lo que limita la exposicion a variabilidad real de datos clinicos.
- Riesgo de alucinacion: mitigado parcialmente por el entrenamiento en honestidad (0,93 en la tarea correspondiente), pero no eliminado; en tareas de opciones de nlmx la puntuacion es solo 0,30.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- No se documentan sesgos conocidos ni restricciones adicionales de uso comercial en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oobianom/maxson1
- Documentacion de nlmx: https://nlmx-docs.hyperpkpd.com/
- Software nlmx (HyperPKPD): https://hyperpkpd.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Modelo complementario de recuperacion: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
