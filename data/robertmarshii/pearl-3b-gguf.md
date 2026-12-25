# robertmarshii/pearl-3b-gguf

## Resumen

Pearl 3B es un ajuste fino de tipo "voz interior" para agentes de IA, construido sobre SmolLM3-3B de Hugging Face. Publicado por el usuario robertmarshii junto con un articulo titulado *Pearl: Selective Non-Directive Reflection in an Autonomous AI Agent* (v6.2, enviado a Preprints.org), el modelo recibe los hechos disponibles por un agente (FACTS) y el borrador de accion o mensaje (DRAFT), y responde con una unica pregunta breve sobre el punto mas debil del borrador, o con la palabra SILENT si los hechos ya lo resuelven.

El objetivo es introducir reflexion selectiva y no directiva en pipelines agenticos sin que el modelo auxiliar reescriba ni sustituya el razonamiento del agente principal. La distribucion se realiza unicamente en GGUF Q4_K_M, con un contexto declarado de 4.096 tokens, temperatura 0, un maximo de 80 tokens nuevos y el modo de pensamiento desactivado.

La relevancia practica reside en su tamano reducido (3.000 millones de parametros) y su licencia Apache 2.0, que facilitan su despliegue local como capa de control en agentes autonomos sin costes de API ni dependencias externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de SmolLM3-3B (ajuste fino LoRA fusionado) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens; no se admiten entradas mas largas |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, una arquitectura transformer de 3.000 millones de parametros, y se ha adaptado mediante LoRA que posteriormente se fusiono con los pesos base. La cuantizacion aplicada es Q4_K_M en formato GGUF, lo que reduce el repositorio a 1,9 GB. La ficha del modelo no detalla el volumen de tokens de entrenamiento ni la composicion del dataset, y tampoco confirma el uso de RLHF o DPO.

La innovacion tecnica destacable es el procedimiento de reflexion selectiva: el modelo se entrena para emitir una unica pregunta especifica dirigida al agente, o la palabra SILENT cuando no existe duda relevante, evitando la tendencia de los modelos criticos habituales a fabricar objeciones. El prompt de sistema recomienda direccion directa con "you", prohibe dar respuestas, consejos o reescrituras y fija el formato de salida a una pregunta o SILENT. Las etiquetas think de SmolLM3 estan desactivadas.

## Capacidades

- Generacion de texto breve y controlada: una pregunta de reflexion o la palabra SILENT, con un maximo de 80 tokens nuevos.
- Analisis critico de borradores de acciones o mensajes a partir de un bloque de hechos.
- Reflexion selectiva: solo plantea objeciones si los hechos no resuelven la duda.
- Integracion en agentes autonomos como capa de verificacion antes de que el agente ejecute o envie sus acciones.
- Compatible con la plantilla de chat de SmolLM3 con el modo de pensamiento desactivado.
- Soporte de tool calling: no disponible.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Capacidades de vision o audio: no disponibles.
- Modo de pensamiento (etiquetas think): desactivado en el uso recomendado.

## Casos de uso

- Revision previa de acciones de agentes: antes de que un agente ejecute una llamada a herramienta o envie una respuesta al usuario, se le pasa el borrador y los hechos disponibles; Pearl devuelve una pregunta sobre el supuesto mas debil o SILENT si el mango ya es suficiente.
- Control de calidad en pipelines de automatizacion: el modelo actua como filtro barato entre la planificacion del agente principal y la ejecucion, sin consumir tokens de un modelo grande en cada paso.
- Modalidad "inner voice" en asistentes conversacionales: el agente usa a Pearl para detectar posibles alucinaciones o conclusiones no respaldadas por los hechos antes de responder, sin interferir con el tono ni la estructura de la respuesta final.
- Despliegue en entornos con recursos limitados: al ser un GGUF Q4_K_M de 3.000 millones de parametros, puede ejecutarse en portatiles o servidores modestos como capa de verificacion local para agentes que corren en la misma maquina.
- Experimentacion academica sobre reflexion en agentes: el repo GitHub y el paper asociado permiten reproducir experimentos de reflexion no directiva con un modelo abierto y ligero.
- Simulacion de debate o revision entre agentes: Pearl puede actuar como critico independiente en un bucle donde otro modelo propone y Pearl pregunta, facilitando razonamiento multi-paso supervisado.
- Evaluacion rapida de borradores en entornos de desarrollo: los desarrolladores pueden alimentar borradores de documentacion tecnicos o de codigo junto con hechos conocidos para detectar supuestos no verificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio GGUF Q4_K_M ocupa 1,9 GB, por lo que la inferencia cabe sobradamente en GPUs de consumo con 4 GB o mas de VRAM, como GTX 1660, RTX 3050 o superiores.
- En GPU de consumo, RTX 3060 12 GB, RTX 4060 8 GB y RTX 4090 24 GB pueden ejecutar el modelo con margen amplio.
- En GPUs de datacenter como A100 o H100, el modelo resulta sobredimensionado en hardware pero funciona sin problemas.
- Puede ejecutarse en CPU (llama.cpp y Ollama), aunque la model card no ofrece datos de latencia o throughput.
- Opciones de despliegue: Ollama (`ollama run robertmarshii/pearl:3b-q4`), llama.cpp y cualquier runtime compatible con GGUF, usando la plantilla de chat de SmolLM3 con el modo de pensamiento desactivado.
- Configuracion recomendada: temperatura 0, un maximo de 80 tokens nuevos, contexto limitado a 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Pearl 3B | 3.000 millones | 4.096 | GGUF Q4_K_M | Apache 2.0 | Ajuste fino de SmolLM3-3B para reflexion selectiva; solo disponible en GGUF |
| SmolLM3-3B | 3.000 millones | no disponible en esta ficha | safetensors, GGUF | Apache 2.0 | Modelo base del que deriva Pearl; no especializado en reflexion |
| Modelos criticos genericos de similar tamano | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativa cuantitativa en la informacion proporcionada |

## Limitaciones y advertencias

- Contexto limitado a 4.096 tokens; las entradas mas largas no estan soportadas y pueden truncarse o fallar.
- El modelo no esta pensado para producir respuestas, consejos ni reescrituras; usarlo fuera de su formato FACTS/DRAFT puede degradar la calidad de salida.
- El cumplimiento exacto del formato de salida (una pregunta o SILENT) no esta garantizado al 100%; debe validarse en produccion.
- Al estar cuantizado solo en Q4_K_M, no se han publicado GPUs ni perdidas de calidad respecto al modelo sin cuantizar.
- No se declaran idiomas soportados; se desconoce el rendimiento en castellano y en idiomas distintos del ingles.
- Riesgo de alucinacion: aunque su tarea se limita a una pregunta breve, puede generar objeciones irrelevantes si los hechos de entrada son ambiguos; el prompt instruye a emitir SILENT en ese caso.
- La ficha no detalla el proceso de entrenamiento (tokens, dataset, si hubo DPO o RLHF), lo que dificulta evaluar sesgos.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de licencia del modelo base SmolLM3-3B.
- El paper asociado se presenta como enviado a Preprints.org y con DOI pendiente, por lo que no se ha publicado una revision por pares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robertmarshii/pearl-3b-gguf
- Repositorio en GitHub: https://github.com/robertmarshii/pearl
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Paper (v6.2, enviado a Preprints.org; DOI pendiente): no disponible
- Demo: no disponible
