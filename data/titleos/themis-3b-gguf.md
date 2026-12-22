# TitleOS/Themis-3B-GGUF

## Resumen

Themis-3B-GGUF es la version cuantizada en formato GGUF del modelo Themis-3B-FP32, desarrollado por TitleOS. Se trata de un modelo de 3.000 millones de parametros afinado a partir de Hermes y orientado a tareas auxiliares dentro de un agente: resumen de titulos y aprobacion de comandos. La model card lo etiqueta explicitamente como "auxiliary", lo que indica que no esta pensado como modelo principal de conversacion, sino como componente de soporte en un pipeline agentico.

El repositorio distribuye el modelo en varias precisiones (FP32, FP16, Q8, Q6 y Q2) en formato GGUF, lo que facilita su despliegue en entornos con recursos limitados mediante llama.cpp y runtimes compatibles. El modelo base es TitleOS/Themis-3B-FP32 y la libreria declarada es `hermes`, lo que sugiere una integracion con el ecosistema Hermes Agent.

La relevancia actual del modelo radica en su enfoque especializado: en lugar de competir como modelo generalista, cubre funciones concretas de un agente (decidir si un comando requiere aprobacion, generar titulos de sesion) con un tamano reducido que permite ejecutarlo en local junto al modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Hermes; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 3B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, FP16, Q8, Q6, Q2 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (repositorio de cuantizaciones); modelo base en FP32 |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna en la informacion disponible. El modelo se presenta como un finetune de Themis-3B-FP32, que a su vez pertenece al ecosistema Hermes, lo que apunta a una arquitectura transformer decoder-only propia de la familia Hermes. El tamano nominal es de 3.000 millones de parametros.

Tampoco se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Las etiquetas del repositorio (`hermes-agent`, `auxiliary`, `title-summarization`, `command-approval`) indican que el ajuste fino se ha orientado a dos tareas concretas de soporte agentico: la generacion de titulos de sesion y la evaluacion de comandos para su aprobacion.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Resumen de titulos de sesion o conversacion (`title-summarization`).
- Aprobacion o evaluacion de comandos dentro de un flujo agentico (`command-approval`).
- Integracion como modelo auxiliar en Hermes Agent (`hermes-agent`, `auxiliary`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling generico ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion automatica de titulos de sesion: el modelo recibe el historial o los primeros turnos de una conversacion y produce un titulo corto y descriptivo. Su tamano de 3B permite ejecutarlo en la misma maquina que el modelo principal sin competir por VRAM.
- Aprobacion de comandos en agentes de codigo: antes de ejecutar una orden de shell, el agente consulta a Themis-3B para clasificar si el comando es seguro, requiere confirmacion del usuario o debe bloquearse. La cuantizacion Q6 o Q8 ofrece latencia baja para esta comprobacion previa.
- Filtro de seguridad en pipelines de automatizacion: integrado como paso previo en un runner de CI/CD o en un bot de operaciones, evalua comandos candidatos y evita ejecuciones destructivas sin intervencion humana.
- Componente auxiliar en asistentes multi-agente: actua como "router" o clasificador ligero que decide que tarea secundaria aplicar (titular, aprobar, resumir) antes de delegar en el modelo grande.
- Despliegue en local para desarrolladores: al distribuirse en GGUF con cuantizaciones Q2 a Q8, puede ejecutarse en portatiles y estaciones de trabajo sin GPU dedicada mediante llama.cpp, sirviendo como utilidad de linea de comandos para tareas de resumen y validacion.
- Prototipado de agentes Hermes: permite probar el flujo completo de Hermes Agent en entornos de desarrollo con un modelo auxiliar realista y de bajo coste antes de pasar a produccion.
- Evaluacion de politicas de comandos: en entornos de investigacion sobre seguridad de agentes, sirve como baseline para medir la tasa de acierto en la clasificacion de comandos peligrosos frente a comandos benignos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamano nominal de 3B y las cuantizaciones incluidas, Q2 ocuparia del orden de 1-1,5 GB, Q6 del orden de 2,5-3 GB, Q8 del orden de 3-3,5 GB y FP16 del orden de 6-7 GB; estas cifras son estimaciones no verificadas y deben confirmarse con los archivos reales del repositorio.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria esperar ejecucion comoda en GPU consumer (RTX 3060 12 GB, RTX 4070, RTX 4090) en cuantizaciones Q6/Q8, y en A100/H100 sin problema en FP16.
- Cabe en GPU consumer: si, previsiblemente en cuantizaciones Q2 a Q8; no confirmado por el autor.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF (Ollama, LM Studio, entre otros). El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI, aunque no se detalla.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Themis-3B-GGUF | 3B (nominal) | no disponible | Auxiliar de agente (titulos, aprobacion de comandos) | other | GGUF en Hugging Face |
| Hermes 3 3B (NousResearch) | 3B | no disponible en esta ficha | Generalista conversacional | no disponible en esta ficha | Pesos abiertos |
| Qwen2.5-3B-Instruct | 3B | no disponible en esta ficha | Generalista, multilingue | no disponible en esta ficha | Pesos abiertos |

La comparativa es orientativa: Themis-3B se diferencia de los modelos generalistas de 3B por su especializacion en tareas auxiliares de agente, no por rendimiento general. No se dispone de datos de benchmarks que permitan comparar rendimiento numerico.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Hermes, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinacion: no evaluado en la informacion disponible. En tareas de aprobacion de comandos, un falso negativo (aprobar un comando peligroso) tiene consecuencias de seguridad, por lo que no deberia usarse como unico mecanismo de control.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan publicados; no se recomienda asumir multilingue sin verificacion.
- Restricciones de licencia: la licencia es "other", sin texto de licencia incluido en la informacion disponible; es imprescindible revisar los terminos del repositorio antes de cualquier uso comercial.
- Caveats para produccion: el modelo esta marcado como "auxiliary" y no como modelo principal; el recuento de parametros no esta verificado; el repositorio ocupa 35,0 GB por incluir multiples cuantizaciones, lo que puede complicar la descarga en entornos con ancho de banda limitado; la cuantizacion Q2 puede degradar significativamente la calidad en tareas de clasificacion.
- La fecha de creacion indicada (2026-12-21) es posterior a la fecha actual en el momento de redactar esta ficha; conviene verificar la autenticidad y procedencia del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TitleOS/Themis-3B-GGUF
- Modelo base: https://huggingface.co/TitleOS/Themis-3B-FP32
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
