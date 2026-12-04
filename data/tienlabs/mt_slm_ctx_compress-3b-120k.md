# TienLabs/mt_slm_ctx_compress-3b-120k

## Resumen

TienLabs/mt_slm_ctx_compress-3b-120k es un ajuste fino del modelo ibm-granite/granite-4.0-h-micro (revision d5f01a3ea75f088947be3aae039f4ad52837dfde) especializado en una unica tarea: la compactacion de sesiones de agentes de programacion. El modelo lee una sesion completa de un agente de codigo de hasta 120.000 tokens y genera un resumen en Markdown estructurado con nueve encabezados, segun el formato que exige la "arena" de evaluacion para la que fue entrenado. Lo desarrolla TienLabs y se distribuye bajo los terminos de licencia propia de Microtensor.

El modelo parte de la arquitectura GraniteMoHybrid de IBM (un hibrido transformer-Mamba con mezcla de expertos) y conserva sus aproximadamente 3.190 millones de parametros totales. El ajuste se realizo mediante supervised fine tuning con LoRA cuyos adaptadores se fusionaron posteriormente en los pesos, dando como resultado un unico checkpoint en bf16 servido sin modificaciones por el motor vLLM de la arena.

Su relevancia es acotada pero concreta: cubre el problema practico de la ventana de contexto en agentes de codigo de larga duracion, donde el historial de la sesion crece hasta desbordar el contexto del modelo principal. En lugar de truncar, este especialista condensa la sesion en un resumen estructurado que puede reinyectarse como contexto. Es un modelo de nicho, con solo 7 descargas y 0 likes en el momento de la consulta, pensado para un entorno de evaluacion especifico mas que para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoHybrid (hibrido transformer-Mamba con mezcla de expertos), segun tag del repo |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 120.000 tokens de entrada (segun model card) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other), enlace a https://www.microtensor.cloud/terms |
| Formato de pesos | safetensors (bf16, LoRA fusionada) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base ibm-granite/granite-4.0-h-micro, que segun el tag del repositorio corresponde a GraniteMoHybrid: una combinacion de capas transformer y capas de espacio de estados (Mamba) con mezcla de expertos. No se detalla en la informacion disponible el numero de parametros activos por token ni la configuracion concreta de expertos. El checkpoint publicado pesa 6,4 GB en el repositorio, coherente con 3.190 millones de parametros en bf16.

El entrenamiento consistio en supervised fine tuning con LoRA, posteriormente fusionada en los pesos. El proceso tuvo dos fases: primero se entreno sobre sesiones generadas con objetivos verificados por un grader automatico, y despues sobre sesiones reales de agentes procedentes del conjunto de estudio de la arena, con objetivos redactados a partir de las etiquetas propias de cada fila. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO. La innovacion tecnica principal no esta en la arquitectura sino en la especializacion: un modelo de 3B dedicado exclusivamente a comprimir sesiones de agente en un resumen de nueve encabezados.

## Capacidades

- Generacion de resumenes estructurados en Markdown de sesiones de agentes de codigo, con un formato fijo de nueve encabezados.
- Procesamiento de entradas de hasta 120.000 tokens, lo que permite leer sesiones de agente de larga duracion sin truncar.
- Compactacion de contexto para agentes: convierte un historial extenso en un resumen reutilizable.
- Comprension de trazas de agente de programacion (comandos, ediciones, resultados de herramientas) segun el formato del conjunto de estudio de la arena.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso general, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponible.

## Casos de uso

- Compactacion de contexto en agentes de codigo de larga duracion: cuando el historial de una sesion de agente supera la ventana del modelo principal, este especialista lee hasta 120.000 tokens y produce un resumen de nueve encabezados que se reinyecta como contexto comprimido.
- Handoff entre sesiones de agente: al cerrar una sesion, el modelo genera un resumen estructurado que una sesion posterior puede consumir para retomar el trabajo sin arrastrar todo el historial.
- Reduccion de coste de inferencia en pipelines de agente: sustituir el historial completo por el resumen reduce los tokens de entrada en cada llamada al modelo principal, con el consiguiente ahorro de computo.
- Evaluacion de agentes: el modelo produce resumenes en el formato exacto que exige la arena de Microtensor, por lo que encaja como componente de los pipelines de evaluacion de esa plataforma.
- Auditoria y trazabilidad de sesiones: el resumen estructurado sirve como registro legible de lo que hizo un agente en una sesion, util para revision humana posterior.
- Prototipado de sistemas de memoria para agentes: al ser un modelo de 3B en bf16, puede desplegarse en una GPU unica para experimentar con estrategias de compresion de memoria sin depender de modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para los pesos, mas memoria para el cache KV; con 120.000 tokens de contexto el cache KV puede ser el factor dominante y exigir decenas de GB adicionales segun la configuracion.
- Cuantizacion: no se publican versiones GGUF ni cuantizadas; habria que generarlas a partir del checkpoint safetensors.
- GPU recomendadas: para contexto completo de 120.000 tokens se recomienda A100 (40/80 GB) o H100; para contextos mas cortos, una RTX 4090 (24 GB) puede ser suficiente en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas para contextos moderados; el contexto maximo de 120.000 tokens requiere memoria adicional para el cache KV.
- Opciones de despliegue: el autor indica que se sirve con vLLM sin modificaciones; llama.cpp u Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TienLabs/mt_slm_ctx_compress-3b-120k | 3,19B | 120k | Compresion de sesiones de agente | microtensor-submission | Hugging Face |
| ibm-granite/granite-4.0-h-micro (base) | ~3B | no disponible en la informacion | Proposito general | licencia de IBM (no verificada aqui) | Hugging Face |
| Modelos generalistas de ~3B para resumen | ~3B | Variable | Resumen generico | Variable | Multiples |

No se dispone de datos de rendimiento del modelo ni de alternativas especializadas equivalentes en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Modelo de nicho: solo realiza la tarea de compactacion de sesiones en el formato de nueve encabezados de la arena; no es un modelo de proposito general.
- Riesgo de alucinacion: al ser un modelo de resumen, puede omitir detalles o introducir contenido no presente en la sesion original; conviene validar los resumenes en flujos criticos.
- Sesgos: no se documentan sesgos conocidos, pero al entrenarse sobre sesiones de agentes de codigo puede heredar los sesgos de ese dominio y de los datos generados.
- Idiomas: no se especifican los idiomas soportados; el entrenamiento parece orientado a sesiones de agente en el formato de la arena, presumiblemente en ingles.
- Licencia: la licencia microtensor-submission remite a los terminos de Microtensor.cloud; es imprescindible revisarlos antes de cualquier uso comercial, ya que no es una licencia open source estandar.
- Escasa adopcion: 7 descargas y 0 likes en el momento de la consulta, sin senales de validacion externa.
- Sin benchmarks publicados ni informacion sobre cuantizaciones, lo que limita la evaluacion previa a produccion.
- Fecha de creacion del repositorio (2026-12-01) posterior a la fecha habitual de consulta; verificar la vigencia de los enlaces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TienLabs/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Terminos de licencia Microtensor: https://www.microtensor.cloud/terms
