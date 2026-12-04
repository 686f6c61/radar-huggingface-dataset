# yuhangzang/Sage-SciPerception

## Resumen

Sage-SciPerception (书生·元征) es un conjunto de proyectores multimodales desarrollado por el equipo InternLM para conectar representaciones cientificas (estructuras cristalinas, espectros, secuencias biologicas y biosenales) con el espacio de entrada de modelos de lenguaje. No es un modelo de lenguaje autonomo, sino una coleccion de componentes de percepcion que se acoplan a un LLM compatible (en la version publicada, glm-5.3-flash) para permitir analisis en lenguaje natural y respuestas cientificas estructuradas.

El repositorio, de 0.4 GB, contiene pesos en formato safetensors organizados por modalidad, tarea y version del modelo de lenguaje. Cada checkpoint incluye un `config.json` que registra el LLM emparejado y la representacion de entrada. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

El proyecto se describe en el informe tecnico Sage S2.1 Flash (arXiv:2611.21072) y esta pensado como una interfaz modular y en expansion continua: se iran anadiendo modalidades, tareas y versiones de LLM compatibles. Su relevancia radica en cubrir dominios cientificos que los LLM generalistas no procesan de forma nativa (espectros IR/Raman/UV-Vis, geometrias atomicas, secuencias de proteinas y RNA, senales ECG) mediante proyectores entrenados especificamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyectores multimodales que mapean representaciones cientificas al espacio de entrada de un LLM (arquitectura interna del proyector no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del LLM emparejado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con config.json por checkpoint) |

## Arquitectura y entrenamiento

Sage-SciPerception no es un transformer completo sino una familia de proyectores que transforman representaciones cientificas en embeddings compatibles con el espacio de entrada de un modelo de lenguaje. Los checkpoints publicados estan emparejados con glm-5.3-flash y se organizan por modalidad y tarea: estructuras cristalinas en formato CIF (JARVIS-DFT), secuencias de proteinas (MPBind), espectros (QM9S) y senales ECG (SciTS PHU01). El detalle arquitectonico interno de cada proyector no se especifica en la informacion disponible.

El entrenamiento se apoya en el dataset publicado en Hugging Face (`internlm/Sage-SciPerception-Training`), aunque no se detalla en la informacion proporcionada el numero de tokens, la composicion exacta del corpus ni si se emplearon tecnicas de RLHF o DPO. La documentacion del proyecto remite a guias de entrenamiento y evaluacion en el sitio web oficial. La innovacion principal es el enfoque modular: un mismo LLM puede recibir distintas modalidades cientificas mediante proyectores intercambiables, lo que facilita extender el sistema a nuevas tareas sin reentrenar el modelo base.

## Capacidades

- Prediccion de propiedades de materiales: estimacion de energia de formacion a partir de geometrias cristalinas (formato CIF).
- Identificacion de estructura molecular a partir de espectros IR, Raman y UV-Vis combinados.
- Etiquetado de sitios de interfaz proteina-proteina a nivel de residuo.
- Clasificacion de biosenales, incluyendo electrocardiogramas (ECG).
- Refinamiento de interfaces de RNA guiado por retroalimentacion experimental (segun los ejemplos de la model card).
- Analisis en lenguaje natural de entradas cientificas y generacion de respuestas estructuradas.
- Soporte multilingue limitado a ingles y chino.
- Integracion con un LLM compatible (glm-5.3-flash en la version publicada) mediante configuracion declarativa en `config.json`.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Descubrimiento de materiales: dado un archivo CIF de una estructura cristalina, el proyector JARVIS-DFT permite al LLM estimar la energia de formacion (MAE de 15.03 en la evaluacion publicada) y razonar sobre la estabilidad del material en lenguaje natural.
- Elucidacion estructural en quimica analitica: a partir de espectros IR, Raman y UV-Vis de una muestra desconocida, el proyector QM9S permite al LLM proponer estructuras moleculares candidatas (Acc@1 de 49.75 %), agilizando el flujo de identificacion frente a la inspeccion manual.
- Anotacion funcional de proteinas: el proyector MPBind identifica sitios de interfaz proteina-proteina a nivel de residuo (F1 por proteina de 61.12 %), util para priorizar mutaciones en estudios de interaccion o para anotar estructuras en pipelines de biologia estructural.
- Monitorizacion cardiologica asistida: el proyector SciTS PHU01 clasifica senales ECG (Macro-F1 de 71.53 %), lo que permite integrar la interpretacion de trazas en un asistente clinico que explique los hallazgos en lenguaje natural.
- Diseno de RNA guiado por experimentos: el flujo de refinamiento de interfaces de RNA mostrado en la model card permite iterar disenos a partir de retroalimentacion experimental, con el LLM sintetizando las revisiones.
- Investigacion asistida por LLM en laboratorio: al conectar instrumentos o datasets cientificos al LLM mediante estos proyectores, un investigador puede consultar resultados experimentales en lenguaje natural sin escribir codigo especifico por modalidad.
- Prototipado de interfaces cientificas: gracias a la licencia Apache 2.0 y al formato safetensors con configuracion declarativa, es viable construir demos y validaciones internas que enlacen flujos cientificos con un LLM servido.

## Benchmarks y rendimiento

Resultados publicados en la model card para los proyectores emparejados con glm-5.3-flash:

| Tarea / benchmark | Metrica | Resultado |
|---|---|---|
| JARVIS-DFT (energia de formacion) | MAD/MAE | 15.03 |
| MPBind (sitios de interfaz PPI) | F1 por proteina (%) | 61.12 |
| QM9S (identificacion de estructura molecular) | Acc@1 (%) | 49.75 |
| SciTS PHU01 (clasificacion ECG) | Macro-F1 (%) | 71.53 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos ni cifras de benchmarks generales (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- El repositorio completo ocupa 0.4 GB, por lo que los pesos de los proyectores son ligeros y caben holgadamente en cualquier GPU consumer.
- El requisito dominante es el LLM emparejado (glm-5.3-flash), cuyas necesidades de VRAM no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible para el LLM base; los proyectores en si pueden ejecutarse en GPU modestas o incluso en CPU.
- Cabe en GPU consumer: si para los proyectores; para el LLM emparejado, no disponible.
- Opciones de despliegue: la model card remite a una guia de inferencia propia del proyecto; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Sage-SciPerception | Proyectores cientificos para LLM | no disponible | no disponible | Apache 2.0 | Multimodal cientifico (cristales, espectros, proteinas, ECG) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion sobre modelos equivalentes de proyectores cientificos en la documentacion proporcionada |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un LLM compatible (glm-5.3-flash en la version publicada) y su rendimiento depende del modelo emparejado.
- Cobertura cientifica acotada a las modalidades y tareas publicadas; el proyecto se declara en expansion continua, por lo que pueden faltar dominios relevantes.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado.
- Riesgo de alucinacion inherente al LLM subyacente al interpretar las representaciones proyectadas; los resultados cientificos deben validarse con metodos especializados.
- Las metricas publicadas (por ejemplo, Acc@1 de 49.75 % en QM9S) indican margen de error considerable en tareas de identificacion estructural.
- No se detallan sesgos conocidos ni el proceso de alineacion del modelo base en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del LLM emparejado deben verificarse por separado.
- El repositorio tiene muy pocas descargas y likes, lo que sugiere validacion externa limitada hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/yuhangzang/Sage-SciPerception
- Documentacion: https://internlm.github.io/Sage-SciPerception/
- GitHub: https://github.com/InternLM/Sage-SciPerception
- Dataset de entrenamiento: https://huggingface.co/datasets/internlm/Sage-SciPerception-Training
- Informe tecnico (arXiv): https://huggingface.co/papers/2611.21072
- Pagina del proyecto Sage S2.1 Flash: https://internlm.github.io/Sage-S2.1-Flash/
- README en chino: https://huggingface.co/internlm/Sage-SciPerception/blob/main/README_zh.md
