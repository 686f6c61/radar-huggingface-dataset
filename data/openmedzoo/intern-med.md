# OpenMedZoo/intern-med

## Resumen

Intern-Med es un modelo multimodal de tipo image-text-to-text especializado en dominio medico, desarrollado por OpenMedZoo sobre el modelo base Intern-S2-Preview. Su objetivo es reforzar el conocimiento clinico y el razonamiento medico mediante un modo de pensamiento que genera trazas de razonamiento estructuradas en varias etapas (estilo lista de comprobacion), preservando a la vez las capacidades generales y matematicas del modelo original. Es relevante porque aborda una de las areas donde los modelos generalistas fallan con mas frecuencia: la coherencia logica en cadenas de decision clinica a partir de texto e imagenes medicas.

El modelo cuenta con 36.098.254.656 parametros (aproximadamente 36.100 millones) en precision bfloat16, con un repositorio de 72,2 GB. Se distribuye con licencia Apache 2.0, aunque al derivar de Intern-S2-Preview debe cumplirse tambien la licencia del modelo base. Incluye codigo personalizado, por lo que requiere `trust_remote_code=True` tanto en Transformers como en vLLM.

La propuesta tecnica central, segun el paper asociado (arXiv:2611.37274), es la asignacion de credito a nivel de paso (step-level credit assignment) para el razonamiento medico, lo que sugiere un entrenamiento orientado a mejorar la calidad de cada etapa intermedia del razonamiento y no solo la respuesta final. El modelo esta pensado como modelo de investigacion, no como herramienta clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Intern-S2-Preview; codigo personalizado |
| Parametros totales | 36.098.254.656 (aprox. 36,1 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio en vLLM usa `--max-model-len 8192` |
| Tipos de cuantizacion | pesos en bfloat16; no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta ademas a la licencia del modelo base Intern-S2-Preview) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

Intern-Med se construye sobre Intern-S2-Preview, un modelo multimodal que acepta entradas de texto e imagen y las procesa mediante un pipeline image-text-to-text. La arquitectura concreta (composicion de encoder visual y decoder de lenguaje, numero de capas, dimension oculta, mecanismo de atencion) no se detalla en la informacion disponible; la model card solo confirma que se trata de un transformer multimodal con codigo personalizado y pesos en bfloat16. No se especifica si emplea mezcla de expertos, atencion lineal u otras variantes.

En cuanto al entrenamiento, el titulo del paper ("Step-Level Credit Assignment for Medical Reasoning") indica que la innovacion principal es una estrategia de asignacion de credito por paso aplicada al razonamiento medico, orientada a producir trazas de razonamiento explicitas y estructuradas en modo de pensamiento. No se dispone del numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificacion especulativa; la model card recomienda decodificacion greedy o de baja temperatura y el uso de un parser de razonamiento (`--reasoning-parser qwen3` en vLLM) para separar la traza de pensamiento de la respuesta final.

## Capacidades

- Generacion de texto y razonamiento clinico con trazas estructuradas en modo de pensamiento (chain-of-thought por etapas, estilo lista de comprobacion).
- Entrada multimodal: procesa imagenes junto con texto (pipeline image-text-to-text), lo que permite analizar imagenes medicas acompanadas de preguntas.
- Razonamiento matematico y capacidades generales heredadas del modelo base Intern-S2-Preview.
- Conversacion multi-turno mediante plantilla de chat compatible con la API de OpenAI a traves de vLLM.
- Separacion explicita entre razonamiento y respuesta final mediante parser de razonamiento en el servidor de inferencia.
- Soporte de decodificacion determinista (greedy o temperatura baja) recomendado para tareas de benchmark y razonamiento estructurado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso autonomo: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Apoyo a la anamnesis clinica: el modelo puede mantener conversaciones multi-turno con un profesional que introduce sintomas, antecedentes y resultados de pruebas, y generar una traza de razonamiento estructurada que ayude a ordenar hipotesis diagnosticas. Es adecuado por su entrenamiento especifico en razonamiento clinico por etapas.
- Analisis de imagenes medicas con contexto textual: al aceptar entradas image-text-to-text, permite adjuntar una radiografia o una imagen de laboratorio junto con una pregunta y obtener una interpretacion razonada. Util para prototipos de investigacion en educacion medica.
- Formacion y simulacion clinica: generacion de casos de estudio con razonamiento paso a paso para estudiantes de medicina, aprovechando el modo de pensamiento para mostrar el proceso y no solo la conclusion.
- Revision de literatura y resumenes de casos: el modelo puede procesar textos clinicos largos y producir resumenes estructurados con justificacion, util en flujos de investigacion secundaria.
- Asistencia en triaje documental: clasificacion y priorizacion de informes clinicos con explicacion de los criterios empleados, gracias a la salida de razonamiento explicita que facilita la auditoria humana.
- Evaluacion comparativa de modelos medicos: su modo de pensamiento estructurado y la decodificacion determinista recomendada lo hacen adecuado como sujeto de pruebas en benchmarks de razonamiento clinico.
- Prototipos de segunda opinion asistida: integrado via vLLM con la API compatible de OpenAI, puede desplegarse como servicio interno para generar borradores de razonamiento que un clinico revisa, nunca como decision autonoma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: los 36,1 mil millones de parametros requieren aproximadamente 72 GB solo para pesos, mas la memoria del encoder visual, la cache KV y el overhead del runtime; en la practica se necesitan del orden de 80 GB o mas para contexto moderado.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o configuraciones multi-GPU (por ejemplo, 2 x A100 40 GB con tensor parallelism). Para contexto largo conviene priorizar GPU con 80 GB o mas.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en bfloat16; seria necesario cuantizar a 4 bits (aproximadamente 18-20 GB de pesos) y aun asi el margen para cache KV y encoder visual es muy ajustado. No se documentan cuantizaciones oficiales GGUF o AWQ.
- Opciones de despliegue: vLLM es la opcion recomendada por el autor (`vllm serve` con `--trust-remote-code`, `--reasoning-parser qwen3` y `--max-model-len 8192`); tambien es compatible con Transformers mediante `AutoModelForImageTextToText` y `AutoProcessor` con `trust_remote_code=True`. No se confirma soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Intern-Med | 36,1 mil millones | no disponible (ejemplo a 8192) | Texto e imagen | Apache 2.0 | Modelo de investigacion medica sobre Intern-S2-Preview |
| Intern-S2-Preview (base) | no disponible | no disponible | Texto e imagen | la del modelo base | Modelo generalista del que deriva Intern-Med |
| Alternativas medicas open source | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria sin inventar datos.

## Limitaciones y advertencias

- Modelo de investigacion: el autor declara explicitamente que las salidas son solo informativas y no constituyen consejo medico, diagnostico ni tratamiento.
- Riesgo de alucinacion: como todo modelo generativo en dominio clinico, puede producir razonamientos plausibles pero incorrectos; la traza estructurada no garantiza correccion factual.
- Sesgos: no se documentan sesgos conocidos, pero el modelo hereda los del corpus del modelo base, no descrito en la informacion disponible.
- Idiomas: no se especifica la cobertura linguistica; no debe asumirse un rendimiento uniforme fuera del ingles.
- Contexto: la longitud de contexto no se declara en la model card; el ejemplo de vLLM limita a 8192 tokens, por lo que no debe asumirse una ventana mayor sin verificacion.
- Licencia: Apache 2.0, pero al derivar de Intern-S2-Preview deben cumplirse tambien los terminos del modelo base; conviene revisarlos antes de un uso comercial.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; debe auditarse en entornos de produccion.
- Despliegue exigente: 36,1 mil millones de parametros en bfloat16 no caben en GPU de consumo sin cuantizacion no oficial.
- Madurez: 67 descargas y 2 likes en el momento de la consulta, lo que indica adopcion muy limitada y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/OpenMedZoo/intern-med
- GitHub: https://github.com/OpenMedZoo/intern-med
- Paper: https://arxiv.org/abs/2611.37274
- Modelo base: https://huggingface.co/internlm/Intern-S2-Preview
