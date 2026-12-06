# RUC-AIBOX/AutoMaster-doc2repo-9b

## Resumen
AutoMaster-doc2repo-9b es un ajuste fino de Qwen3.5-9B desarrollado por el grupo RUC-AIBOX (Renmin University of China) especializado en una tarea concreta de ingenieria del software: construir repositorios de codigo funcionales a partir de documentacion tecnica (benchmark Doc2Repo). El modelo no es un asistente generalista, sino un estudiante entrenado mediante Skill-Guided Fine-Tuning (Skill-FT), una metodologia en la que un profesor (el mismo modelo actuando como agente) analiza trayectorias de resolucion, sintetiza "habilidades" en lenguaje natural y selecciona las demostraciones mas instructivas para el ajuste supervisado.

Con 9.409.813.744 parametros totales y pesos completos en formato safetensors, el checkpoint se distribuye como modelo denso compatible con transformers y con el stack de inferencia AweAgent que publica el propio equipo. Su relevancia actual radica en que demuestra que el post-entrenamiento guiado por habilidades derivadas de trayectorias mejora de forma medible la calidad del codigo generado en tareas de construccion de repositorios: pasa de un 33,42 % de tasa de exito base a un 40,79 % en Doc2Repo, superando tambien al SFT vanilla (36,05 %).

La ficha se basa exclusivamente en la model card y los datos publicos del repositorio; los campos no documentados por el autor se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B); pipeline image-text-to-text |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo publica pesos completos en safetensors; no se documentan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (pesos completos) |
| Modelo base | Qwen/Qwen3.5-9B |
| Framework de inferencia | AweAgent (recipes/inference del repo AutoMaster) |
| Tamano del repositorio | 18,8 GB |
| Benchmark objetivo | Doc2Repo |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Qwen3.5-9B, un transformer denso de aproximadamente 9,4 mil millones de parametros, y se entrena con ajuste fino supervisado de parametros completos (full-parameter SFT) durante tres epocas sobre 512 trayectorias de entrenamiento. La innovacion no esta en la arquitectura sino en el procedimiento de generacion de datos: Skill-FT opera con dos bucles. En el bucle interno, un agente LLM estudia trayectorias exitosas, detecta habitos debiles (suposiciones no respaldadas, verificacion superficial) y disena habilidades en lenguaje natural que se incorporan al contexto del profesor. En el bucle externo, se ajusta al estudiante con las demostraciones curadas y la retroalimentacion de evaluacion guia la siguiente ronda.

Las instrucciones de habilidad permanecen en el contexto durante el entrenamiento, pero se eliminan en la evaluacion del estudiante, de modo que el modelo aprende a internalizar el comportamiento en lugar de depender del prompt de habilidades. La comparacion controlada con Vanilla SFT usa el mismo profesor, el mismo pool de tareas, el mismo tamano de conjunto y la misma receta de SFT, lo que aisla el efecto de la seleccion de demostraciones guiada por habilidades.

## Capacidades
- Generacion de codigo orientada a la construccion de repositorios completos a partir de documentacion (tarea Doc2Repo).
- Razonamiento multi-paso y planificacion de tareas de ingenieria del software dentro de un bucle de agente.
- Uso de herramientas (tool-use) y ejecucion en entornos con sandbox mediante AweAgent.
- Generacion de texto conversacional (pipeline_tag: text-generation) y soporte declarado de image-text-to-text en los tags del repositorio.
- Capacidad multilingue limitada: la model card declara unicamente ingles.
- No se documentan modo de razonamiento explicito, vision operativa ni audio; cualquier capacidad de este tipo debe validarse empiricamente.

## Casos de uso
- Generacion de esqueletos de repositorio a partir de documentacion: dado un README o una especificacion tecnica, el modelo produce la estructura de ficheros, modulos y pruebas iniciales; es su tarea de entrenamiento directa y donde muestra la mejora medida en Doc2Repo.
- Migracion de documentacion legacy a proyectos ejecutables: util para equipos que heredan especificaciones en texto y necesitan un punto de partida compilable que luego se revisa manualmente.
- Automatizacion de tareas de scaffolding en pipelines internos: integrado en AweAgent con sandbox, puede ejecutar y verificar el codigo generado antes de abrir una pull request.
- Evaluacion comparativa de metodologias de post-entrenamiento: sirve como referencia reproducible (mismo profesor, misma receta) para investigar Skill-FT frente a SFT clasico.
- Agente de reparacion guiado por tests: el modelo puede iterar sobre fallos de test en un repositorio generado, aprovechando su entrenamiento en trayectorias con verificacion.
- Prototipado rapido de librerias pequenas en entornos de investigacion donde se prioriza la cobertura funcional sobre el estilo.

## Benchmarks y rendimiento
Resultados en Doc2Repo reportados en la Tabla 1 del paper (media ± desviacion estandar sobre tres ejecuciones por checkpoint):

| Modelo | Tasa de exito en test (%) |
|---|---:|
| Qwen3.5-9B (base) | 33,42 ± 1,60 |
| Qwen3.5-9B + Vanilla SFT | 36,05 ± 3,89 |
| AutoMaster-doc2repo-9b | 40,79 ± 3,21 |

La evaluacion usa la configuracion AweAgent especifica del dominio y no incluye los prompts de habilidad generados. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16/FP16: aproximadamente 19-20 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica se recomienda 24 GB o mas.
- En cuantizacion de 8 bits: en torno a 10-11 GB de pesos; en 4 bits, en torno a 5-6 GB, aunque el autor no publica versiones cuantizadas oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 con margen ajustado, y en RTX 3090/4080 mediante cuantizacion.
- Opciones de despliegue: backend compatible con Qwen3.5 (transformers, vLLM o TGI) y el script serve_qwen35.sh del repositorio AutoMaster; el agente se ejecuta con AweAgent.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Doc2Repo (pass rate) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoMaster-doc2repo-9b | 9,41 B | no disponible | 40,79 % | no disponible | Hugging Face (RUC-AIBOX) |
| Qwen3.5-9B | ~9 B | no disponible | 33,42 % | no disponible | Hugging Face (Qwen) |
| AutoMaster-doc2repo-4b | no disponible | no disponible | no disponible | no disponible | Hugging Face (RUC-AIBOX) |
| AutoMaster-bc-9b / tb21-9b | ~9 B (familia) | no disponible | no disponible (otros benchmarks) | no disponible | Hugging Face (RUC-AIBOX) |

No se dispone de datos publicos en la informacion proporcionada para comparar con modelos de otros laboratorios en la tarea Doc2Repo.

## Limitaciones y advertencias
- Especializacion estrecha: el modelo esta entrenado para Doc2Repo; su rendimiento en tareas generales de codigo o conversacion no esta documentado y puede degradarse respecto al base.
- Idioma: la model card declara solo ingles; el soporte de castellano no esta verificado.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor y a la licencia del modelo base Qwen3.5-9B.
- Riesgo de alucinacion: al generar repositorios a partir de documentacion, puede inventar APIs, dependencias o comportamientos no especificados; se recomienda verificacion con tests y revision humana.
- Dependencia del ecosistema AweAgent para reproducir los resultados; el uso fuera de ese stack puede no alcanzar las cifras del paper.
- Varianza alta en las metricas (± 3,21 puntos), por lo que diferencias pequenas frente a otros modelos deben interpretarse con cautela.
- No se documentan sesgos, contexto maximo ni comportamiento en produccion a gran escala.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/RUC-AIBOX/AutoMaster-doc2repo-9b
- Paper arXiv: https://arxiv.org/abs/2611.26510
- Version HTML del paper: https://arxiv.org/html/2611.26510v1
- Pagina del proyecto: https://aweai-team.github.io/AutoMaster/
- Repositorio de codigo: https://github.com/RUCAIBox/AutoMaster
- Guia de inferencia: https://github.com/RUCAIBox/AutoMaster/blob/main/recipes/inference/README.md
- Coleccion de modelos AutoMaster: https://huggingface.co/collections/RUC-AIBOX/automaster
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variantes relacionadas: https://huggingface.co/RUC-AIBOX/AutoMaster-bc-4b, https://huggingface.co/RUC-AIBOX/AutoMaster-bc-9b, https://huggingface.co/RUC-AIBOX/AutoMaster-doc2repo-4b, https://huggingface.co/RUC-AIBOX/AutoMaster-tb21-4b, https://huggingface.co/RUC-AIBOX/AutoMaster-tb21-9b
