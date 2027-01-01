# temaq-org/Tema_Q-X10-Thinking

## Resumen
Tema_Q-X10-Thinking es un modelo de lenguaje de tipo instructivo en la arquitectura Nemotron-H, desarrollado por temaq-org como una adaptación de Nvidia/Nemotron-Labs-Cascade-3-30B-A3B. Se combina el nombre con la etiqueta "Thinking" y con una orientación a agentes y gestión de prompts difíciles; el modelo se autodefine como "uncensored" (sin filtros de censura). El tamaño declarado en la model card es de 30B parámetros y el repo ocupa 63,2 GB aunque el conteo de parámetros no está verificado oficialmente.

El modelo está etiquetado para text-generation, conversacional, instrucción, multilingüe y uso agéntico, con soporte declarado para japonés, inglés y chino. Su relevancia inmediata reside en el interés por adaptaciones no restringidas de modelos Nvidia y por la compatibilidad con la familia Nemotron-H, pero hay información crítica ausente (licencia, cuantizaciones, longitud de contexto, benchmarks) que un evaluador técnico debe tener en cuenta antes de plantear un uso en producción.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (clasificada como transformer / híbrida en los tags; no se detalla la composición interna) |
| Parametros totales | 30 mil millones (según model card; recuento no verificado) |
| Parametros activos | 3000 millones (indicado por el sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japonés (ja), inglés (en), chino (zh) |
| Licencia | no disponible (la model card remite a la licencia de Nvidia) |
| Formato de pesos | safetensors, con código personalizado (custom_code) |

Notas de la tabla: el identificador del repo y el tamaño del repo (63,2 GB) indican pesos en safetensors; el campo de licencia de la ficha de Hugging Face aparece como no disponible, aunque la model card afirma que sigue la licencia de Nvidia. No hay información sobre GGUF ni sobre cuantizaciones publicadas por el autor.

## Arquitectura y entrenamiento
La ficha no aporta detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento. Los metadatos indican la familia Nemotron-H, un transformer con componentes híbridos (hybrid) en la nomenclatura de Nvidia, y el nombre del modelo base (Cascade-3-30B-A3B) implica una configuración de tipo mezcla de expertos (MoE) con aproximadamente 30B parámetros totales y 3B activos. No se declara ninguna innovación técnica específica, ni datos de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF o DPO.

Tampoco se detalla si las adaptaciones "thinking" se implementaron mediante fine-tuning, destilación del modo de razonamiento del modelo base o ajuste con datos adicionales. Como el modelo está etiquetado como uncensored, es previsible que se haya realizado algún tipo de fine-tuning de alineación suave, pero se trata de una inferencia no confirmada por la model card.

## Capacidades
- Generación de texto y conversación multi-turno señala la model card.
- Orientación a tareas de agente (tag "agent").
- Capacidad declarada "Thinking": no se especifica si es un modo de razonamiento explícito ni las etiquetas concretas; la model card no documenta instrucciones de activación.
- Multilingüe en japonés, inglés y chino.
- Estilo "uncensored" o "unfiltered": el modelo se presenta como menos restrictivo ante prompts difíciles, sin detallar mecanismos.
- Soporte de instrucciones ("instruction-tuned").
- No se menciona soporte documentado de tool calling, function calling, visión, audio ni capacidad de razonamiento matemático verificado.

## Casos de uso
- Atención al cliente multilingüe en japonés, inglés y chino: el modelo puede cubrir conversaciones de varios turnos con tres idiomas declarados; como no se publica la longitud de contexto, deberá validarse empíricamente el tamaño de ventana antes de asignar sesiones largas.
- Investigación sobre modelos sin filtros de contenido: útil como caso de estudio en evaluación de riesgo y en comparación de comportamientos entre versiones con y sin alineación, dado el tag "uncensored".
- Generación de contenidos en japonés y chino para nichos editoriales: el comportamiento multilingüe declarado permite redacción de borradores y resúmenes; la falta de licencia y benchmarks obliga a validar calidad.
- Prototipos de agentes: el tag "agent" sugiere uso en flujos autónomos; no obstante, la ausencia documentada de tool calling obliga a implementar el bucle de herramientas externo y a integrarlo mediante prompting.
- Evaluación comparativa de adaptaciones sobre Nemotron-H: investigadores que necesiten contrastar una versión "base" de Nvidia con una re-ajustada por la comunidad, sin pretensión de producción.
- Pipelines de razonamiento con prompts ofensivos o sensibles (red teaming): el modelo etiquetado como no censurado puede emplearse en tareas de pruebas de seguridad y detección de sesgos, siempre que no se distribuya el output.
- Generación de código en contextos donde se toleren respuestas no filtradas: no obstante, no se documenta rendimiento en código ni tool calling, por lo que requiere validación antes de integrarlo en CI/CD.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial; con 30B parámetros (configuración MoE con 3B activos) y un repo de 63,2 GB en safetensors, la inferencia en FP16 requiere aproximadamente 60-70 GB de VRAM, aunque esta cifra es una estimación práctica no publicada por el autor.
- Cuantizaciones: no disponibles; solo se ofrecen pesos safetensors. Para FP8, INT8 o INT4 habría que convertir los pesos el usuario.
- GPU recomendadas: no disponibles oficialmente. Por tamaño, encajaría en H100 80GB / A100 80GB en FP16; en RTX 4090 24GB entraría únicamente tras cuantizar a INT4 o inferior. No hay validación del autor.
- Opciones de despliegue: no documentadas; al usar custom_code y Nemotron-H, es probable que requiera vLLM/TGI con soporte de la arquitectura o Transformers con confianza remota habilitada. llama.cpp u Ollama no tienen soporte declarado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tema_Q-X10-Thinking | 30B (3B activos, MoE) | no disponible | no publicado | no disponible en la ficha (remite a licencia Nvidia) | Hugging Face, 63,2 GB, safetensors, 91 descargas |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 30B (3B activos, MoE) | no disponible | no disponible | Nvidia (no se especifica en la ficha) | Hugging Face (modelo base) |
| Nemotron-H (familia Nvidia) | varios tamaños | variable | no disponible | Nvidia | Hugging Face |
| Otros modelos similares de 30B abiertos (p. ej. Qwen, Llama de rango similar) | 30B-32B | 8k-128k según modelo | benchmarks públicos habituales | Apache 2.0 / Llama Community License | Hugging Face |

La comparación cuantitativa no es posible: el autor no publica benchmarks ni ficha técnica completa, y el modelo base es un Nemotron reciente con datos también ausentes en la información disponible.

## Limitaciones y advertencias
- El campo de licencia de Hugging Face aparece como no disponible; la model card indica que sigue la licencia de Nvidia, pero no se concreta cuál ni si permite uso comercial, por lo que debe verificarse antes de cualquier despliegue más allá de investigación.
- Los tags "uncensored", "non-censored" y "unfiltered" implican que el ajuste de seguridad se ha relajado deliberadamente. Riesgo elevado de generar contenido sensible, ofensivo o no conforme a normativa si se usa en producción sin filtros externos.
- No hay benchmarks publicados; toda estimación de calidad es especulativa.
- No se documenta longitud de contexto ni tipo de atención, un dato crítico para tareas de código y documentos largos.
- No se documenta soporte verificado de tool calling ni function calling, pese al tag "agent".
- El conteo de parámetros del repo no está verificado oficialmente; las cifras de 30B y 3B activos provienen de la model card y del nombre del modelo base.
- Solo tres idiomas: la generalización a otros idiomas (incluido el castellano) no está documentada.
- La necesidad de custom_code en Transformers puede introducir riesgos de seguridad al cargar el modelo; se recomienda revisar el código antes de ejecutarlo con `trust_remote_code=True`.
- Modelo poco descargado (91 descargas, 1 like en el momento de la consulta), lo que reduce la validación comunitaria y el soporte ante fallos.

## Enlaces
- Hugging Face: https://huggingface.co/temaq-org/Tema_Q-X10-Thinking
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Logo del proyecto: https://huggingface.co/temaq-org/Tema_Q-X10-Thinking/resolve/main/Tema_Q-X-Logo.jpg
- No se encontraron papers, blogs, repositorios de código ni demos adicionales en la información disponible.
