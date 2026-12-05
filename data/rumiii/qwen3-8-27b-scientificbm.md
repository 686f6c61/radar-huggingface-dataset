# Rumiii/Qwen3.8-27B-ScientificBM

## Resumen

Qwen3.8-27B-ScientificBM es un ajuste fino del modelo denso Qwen/Qwen3.8-27B (27.781 millones de parametros) desarrollado por el usuario Rumiii. Su proposito es actuar como capa de seleccion de herramientas (tool calling) en asistentes biomedicos: recibe una pregunta en lenguaje natural junto con un conjunto de esquemas de herramientas y devuelve una unica llamada de funcion bien formada contra APIs de NCBI, UniProt o Ensembl.

El modelo se distribuye como pesos completos fusionados en 16 bits en formato safetensors, es compatible con Transformers v5 o superior y se publica bajo licencia Apache-2.0. Esta entrenado exclusivamente en modo no-thinking, de modo que responde con una llamada estructurada corta en lugar de una traza de razonamiento larga.

Su relevancia reside en que aborda un problema concreto y medible: la seleccion de la API correcta y el rellenado de argumentos en dominios bioinformaticos, un paso critico en cualquier pipeline de agentes cientificos. El autor reporta resultados en el split de test de BioTool (1.408 preguntas) que superan a varios modelos frontera evaluados sin ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B, tag qwen3_5) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el entrenamiento excluyo muestras de mas de 3.072 tokens) |
| Tipos de cuantizacion | no disponible en la model card; el autor menciona una carga informal en 4 bits |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (16 bits fusionados, formato Transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27.781 millones de parametros. El ajuste fino se realizo sobre el dataset gxx27/BioTool y produce pesos completos fusionados en 16 bits, sin adaptadores separados. La tarea entrenada es la seleccion de herramienta y generacion de argumentos: dada una pregunta y una lista de esquemas, el modelo emite una sola llamada de funcion.

El entrenamiento se limita al modo no-thinking (con `enable_thinking=False`), y el autor indica que no se entreno capacidad de razonamiento, por lo que no se espera mejora sobre el modelo base en esa dimension. Las muestras de entrenamiento se truncaron a 3.072 tokens, lo que condiciona el comportamiento con esquemas de herramientas muy largos. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Seleccion de herramienta biomedica: elige la API adecuada entre las definidas en el prompt (NCBI, UniProt, Ensembl) y genera los argumentos correspondientes.
- Cobertura funcional de NCBI: busqueda, recuperacion, enlace y resumen via E-utilities, ademas de BLAST.
- Cobertura funcional de UniProt: entradas de proteinas, proteomas, taxonomia, enfermedades, palabras clave y referencias cruzadas.
- Cobertura funcional de Ensembl: busqueda de genes y transcritos, secuencias, variacion, VEP, mapeo de coordenadas, genomica comparativa y regulacion.
- Tool calling / function calling en formato estructurado, con una unica llamada por peticion.
- Capacidad multimodal declarada por el pipeline image-text-to-text, heredada de la configuracion del modelo base.
- Modo no-thinking exclusivamente; no se entreno razonamiento multi-paso ni lectura de resultados de herramientas.
- Multilingue: solo ingles declarado.

## Casos de uso

- Planificacion en pipelines de bioinformatica: el modelo recibe la pregunta del investigador y emite la llamada a NCBI, UniProt o Ensembl; el codigo propio ejecuta la llamada y procesa los resultados. Encaja porque su tarea entrenada es exactamente ese paso de planificacion.
- Interfaz en lenguaje natural sobre bases de datos publicas: prototipar un front-end conversacional que traduzca preguntas sobre genes, proteinas o variantes en consultas ejecutables contra las APIs reales.
- Enrutado de consultas en asistentes cientificos: usar el modelo como clasificador y generador de argumentos antes de un ejecutor, filtrando previamente las preguntas fuera de alcance dado que el modelo no se abstiene.
- Evaluacion comparativa de tool calling biomedico: emplearlo como referencia ajustada en experimentos que comparen estrategias de seleccion de herramientas, gracias a sus puntuaciones publicadas en el split de test de BioTool.
- Automatizacion de busquedas bibliograficas y de secuencias: generar llamadas a E-utilities para recuperar resumenes o registros a partir de preguntas formuladas en lenguaje natural.
- Extraccion de parametros en formularios cientificos: dado un esquema de herramienta, rellenar argumentos como identificadores de gen, organismo o rango de coordenadas a partir de texto libre.
- Soporte a investigacion sobre agentes: estudiar el comportamiento de un modelo de 27B ajustado especificamente para una unica llamada por turno, como base para arquitecturas de un solo paso.

## Benchmarks y rendimiento

Resultados en el split de test de BioTool (1.408 preguntas), con el codigo oficial de evaluacion:

| Score (%) | NCBI | UniProt | Ensembl | Overall |
|---|---|---|---|---|
| Exact Match | 44,3 | 8,5 | 42,3 | 31,7 |
| API Success | 91,6 | 100,0 | 97,6 | 96,4 |
| BioTool Score | 89,5 | 90,8 | 94,6 | 91,6 |

Comparativa con los modelos del paper de BioTool citados en la model card (BioTool Score overall):

| Modelo | BioTool Score (%) |
|---|---|
| Qwen3.8-27B-ScientificBM | 91,6 |
| Claude 4.5 Sonnet | 81,4 |
| Gemini 3 Pro | 79,2 |
| GPT-5.1-Codex | 56,3 |
| GPT-5.1 | 55,4 |

El autor indica que el modelo selecciono la herramienta correcta en las 1.408 preguntas del test y que supera a 11 de los 12 modelos del paper; el unico que no supera es un Qwen3-4 ajustado (el texto de la model card queda truncado en ese punto). Quince preguntas no se puntuaron en vivo. Ademas se realizo una prueba informal con nueve consultas escritas a mano cargadas en 4 bits, con acierto en las nueve, que el propio autor califica como smoke test y no como benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 55,6 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 64-80 GB.
- VRAM estimada en 8 bits: alrededor de 28 GB de pesos, viable en una GPU de 40-48 GB.
- VRAM estimada en 4 bits: alrededor de 14-16 GB de pesos, con overhead adicional; el autor reporta haber cargado el modelo en 4 bits para su prueba informal.
- GPU recomendadas: A100 80 GB o H100 80 GB para 16 bits; A100 40 GB o L40S 48 GB para 8 bits; RTX 4090 24 GB o RTX 3090 24 GB para 4 bits, con margen ajustado.
- Cabe en GPU de consumo en cuantizacion de 4 bits; en 16 bits no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: Transformers v5 o superior (requisito explicito de la model card); vLLM, TGI, llama.cpp u Ollama no se mencionan en la informacion disponible, aunque el formato safetensors es compatible con los servidores basados en Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BioTool Score | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-ScientificBM | 27,8B denso | no disponible | 91,6 | Apache-2.0 | Hugging Face |
| Claude 4.5 Sonnet | no disponible | no disponible | 81,4 | propietaria | API |
| Gemini 3 Pro | no disponible | no disponible | 79,2 | propietaria | API |
| GPT-5.1 | no disponible | no disponible | 55,4 | propietaria | API |
| Qwen3-4 ajustado en BioTool | ~4B | no disponible | superior a 91,6 segun la model card | no disponible | no disponible |

Los datos de los modelos frontera proceden del paper de BioTool y corresponden a uso sin ajuste fino. La comparacion con el Qwen3-4 ajustado queda incompleta porque el texto de la model card esta truncado en ese punto.

## Limitaciones y advertencias

- No es un dispositivo medico: no debe usarse para diagnostico, tratamiento ni decisiones clinicas.
- Una sola llamada por peticion: no esta entrenado para cadenas multi-paso ni para leer la salida de la herramienta y redactar una respuesta final.
- Sin abtencion: todos los ejemplos de entrenamiento terminan en una llamada, por lo que tiende a invocar una herramienta incluso ante preguntas fuera de alcance; es necesario filtrar previamente.
- Limitado a las herramientas vistas: el comportamiento con esquemas nuevos u otras bases de datos no esta garantizado.
- Argumentos imperfectos: puede anadir parametros opcionales no solicitados o emitir valores de relleno como la cadena "null"; toda llamada debe validarse contra el esquema antes de ejecutarse.
- Esquemas largos: el entrenamiento excluyo muestras de mas de 3.072 tokens, lo que reduce la fiabilidad con prompts extensos.
- Solo modo no-thinking: no se entreno razonamiento y no se espera mejora sobre el modelo base en esa capacidad.
- Solo ingles declarado, lo que limita su uso en castellano sin traduccion previa.
- Riesgo de alucinacion en argumentos: identificadores, coordenadas o nombres de organismo pueden ser plausibles pero incorrectos; la validacion contra la API es imprescindible.
- Licencia Apache-2.0 permite uso comercial, pero la model card restringe explicitamente el uso a investigacion y prohibe el uso clinico.
- Modelo con muy poca adopcion (109 descargas, 1 like en el momento de la consulta); no hay validacion independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumiii/Qwen3.8-27B-ScientificBM
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de ajuste fino: https://huggingface.co/datasets/gxx27/BioTool
- Paper de BioTool: https://arxiv.org/abs/2605.05758
- Imagen de resultados comparativos: https://cdn-uploads.huggingface.co/production/uploads/66e00ba55e4fd4bfead4a97c/L0lCTdq1baUUXWoi51pmv.png
