# richardyoung/Qwen2.5-32B-Instruct-heretic1x-code-GGUF

## Resumen

Qwen2.5-32B-Instruct-heretic1x-code-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Qwen2.5-32B-Instruct-heretic1x-code, a su vez derivado de Qwen2.5-32B-Instruct de Alibaba. La intervencion "heretic" (abliteration) elimina o atenua los mecanismos de rechazo aprendidos por RLHF en el modelo original, mientras que el sufijo "code" indica un ajuste fino adicional orientado a generacion de codigo. El resultado es un modelo conversacional de 32.763.876.352 parametros (aproximadamente 32,8 mil millones) sin filtros de seguridad efectivos, empaquetado para su uso con llama.cpp y Ollama.

El interes practico de esta publicacion reside en tres factores: el tamano de 32B, que se situa en el punto dulce entre calidad y requisitos de hardware; la cuantizacion con imatrix, que optimiza la asignacion de bits por capa para preservar la perplejidad; y la disponibilidad en GGUF, que permite ejecucion en GPU de consumo y en CPU con offloading parcial. Al tratarse de un modelo abliterado, no es apto para despliegues comerciales que requieran moderacion de contenido, pero si resulta util para investigacion sobre alineacion, evaluacion de sesgos y generacion de codigo sin rechazos espurios.

La ficha se basa exclusivamente en los metadatos disponibles en Hugging Face. No se han publicado resultados de benchmarks ni detalles del proceso de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-32B-Instruct) |
| Parametros totales | 32.763.876.352 (~32,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-32B-Instruct soporta 131.072 tokens nativos, pero no se confirma en esta publicacion) |
| Tipos de cuantizacion | GGUF con imatrix; niveles concretos no disponibles en los metadatos |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

Otros datos: repositorio de 54,7 GB, acceso restringido (gated), 152 descargas y 0 likes en el momento de la consulta. Tags adicionales: heretic, abliterated, uncensored, research, conversational, endpoints_compatible.

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-32B-Instruct: un transformer decoder-only con atencion por cabezas agrupadas (GQA), RoPE y normalizacion RMSNorm, entrenado por Alibaba sobre un corpus multilingue de varios billones de tokens (los detalles exactos del preentrenamiento de Qwen2.5 no se reproducen en la informacion disponible de esta ficha). Sobre ese modelo se aplico una tecnica de abliteration etiquetada como "heretic", que identifica la direccion de rechazo en el espacio de activaciones y la proyecta fuera de los pesos para reducir la tasa de negativas del modelo ante peticiones que el RLHF original bloqueaba.

Posteriormente se realizo un ajuste fino orientado a codigo (sufijo "code"), cuyos datos, volumen y metodologia no se detallan en los metadatos. La publicacion final es una cuantizacion GGUF con imatrix, un esquema de calibracion que asigna precision de forma no uniforme por tensor en funcion de su importancia, mejorando la relacion calidad/tamano frente a cuantizaciones uniformes. No hay informacion sobre si se empleo DPO, RLHF adicional o decodificacion especulativa en este derivado.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Generacion y completion de codigo, reforzada por el ajuste fino "code".
- Razonamiento de proposito general heredado de Qwen2.5-32B-Instruct (matematicas, logica, comprension lectora).
- Respuestas sin rechazos ante contenido que el modelo original filtraria (abliterated/uncensored), lo que incluye potencialmente contenido sensible.
- Soporte de tool calling y function calling: no confirmado en esta publicacion; el modelo base Qwen2.5-Instruct lo soporta, pero no hay evidencia de que el ajuste fino lo preserve.
- Capacidades de agente multi-paso: no confirmadas.
- Capacidades multilingues: limitadas al ingles segun la model card, aunque el base Qwen2.5 es multilingue.
- Modo thinking explicito: no disponible.
- Vision y audio: no soportados.

## Casos de uso

- Generacion de codigo en pipelines internos: el ajuste "code" y el tamano de 32B permiten completar funciones, escribir tests y refactorizar en ingles; se desplegaria con llama.cpp o Ollama en una estacion de trabajo con GPU de 24 GB usando cuantizaciones de 4-5 bits.
- Investigacion sobre alineacion y abliteration: permite comparar las respuestas del modelo heretic frente a Qwen2.5-32B-Instruct original para medir cuanto rechazo se ha eliminado y que capacidades se han degradado, en un entorno controlado y con acceso gated.
- Evaluacion de sesgos y robustez: al carecer de filtros de rechazo, es util para estudiar como responde el modelo a prompts adversarios y para construir clasificadores de seguridad que cubran ese hueco.
- Asistente de desarrollo offline: con la cuantizacion GGUF y Ollama se puede ejecutar localmente sin conexion, integrado en el IDE mediante API compatible con OpenAI (tag endpoints_compatible).
- Generacion de documentacion tecnica y comentarios de codigo en ingles para bases de codigo privadas, donde el contexto de 32B ofrece mejor coherencia que modelos de 7-14B.
- Prototipado de agentes de codigo en research: sirve como generador de borradores que luego se validan con tests, aceptando la ausencia de garantias de moderacion.
- Fine-tuning posterior: la licencia Apache 2.0 permite reentrenar o destilar sobre este derivado, siempre que se asuma la responsabilidad legal del contenido generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para 32,8B parametros, una cuantizacion Q4_K_M ocupa aproximadamente 19-20 GB de pesos; Q5_K_M en torno a 23-24 GB; Q8_0 cerca de 35 GB; FP16 alrededor de 65 GB. Hay que sumar 2-6 GB de KV cache segun contexto y batch.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 y contextos largos; RTX 4090 (24 GB) o RTX 3090 para Q4/Q5 con contexto moderado; multiples GPU consumer en tensor parallel para cuantizaciones altas.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o Q5_K_M y contexto limitado; en GPUs de 16 GB solo con cuantizaciones de 3-4 bits agresivas o con offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama (tag explicito), servidores compatibles con la API de OpenAI (endpoints_compatible), y potencialmente vLLM si se convierte el GGUF, aunque vLLM no consume GGUF de forma nativa.
- Latencia y throughput: no disponibles; dependeran del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| richardyoung/Qwen2.5-32B-Instruct-heretic1x-code-GGUF | 32,8B | no disponible | Apache 2.0 | Gated, GGUF | Abliterado + ajuste code, solo ingles declarado |
| Qwen/Qwen2.5-32B-Instruct | 32,8B | 131.072 tokens | Apache 2.0 | Abierto, safetensors/GGUF | Modelo original con alineacion RLHF intacta |
| Qwen/Qwen2.5-Coder-32B-Instruct | 32,8B | 131.072 tokens | Apache 2.0 | Abierto | Especializado en codigo, con moderacion |
| Meta Llama 3.3 70B Instruct | 70B | 128.000 tokens | Llama 3.3 Community License | Abierto | Mayor calidad pero requiere ~40 GB en Q4 |

La comparacion con Qwen2.5-32B-Instruct y Qwen2.5-Coder-32B-Instruct es la mas directa: comparten arquitectura y tamano, y la diferencia principal es la eliminacion de rechazos y el ajuste fino de codigo. No hay datos de rendimiento de este derivado para cuantificar la perdida o ganancia frente a ellos.

## Limitaciones y advertencias

- Modelo abliterado: no aplica los filtros de seguridad del Qwen2.5 original; puede generar contenido danino, ilegal o sexual sin restriccion. No apto para productos orientados a usuarios finales sin una capa de moderacion externa.
- Riesgo elevado de alucinacion, agravado por el ajuste fino sobre un modelo ya modificado; no se han publicado evaluaciones de fidelidad.
- Idiomas: la model card declara solo ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior al del base multilingue.
- Longitud de contexto: no confirmada en esta publicacion; asumir la del base (131.072) sin garantia puede provocar degradacion.
- Tool calling y modo agente: no confirmados tras el ajuste fino.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y el contenido generado sigue siendo responsabilidad del desplegador; conviene revisar las condiciones de acceso gated.
- Repositorio con pocas descargas (152) y sin likes: poca validacion comunitaria; tratar como experimental.
- Cuantizacion GGUF: perdida de calidad respecto a FP16 no medida; usar imatrix mitiga pero no elimina la degradacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-32B-Instruct-heretic1x-code-GGUF
- Modelo base del derivado: https://huggingface.co/richardyoung/Qwen2.5-32B-Instruct-heretic1x-code
- Modelo original Qwen2.5-32B-Instruct: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
