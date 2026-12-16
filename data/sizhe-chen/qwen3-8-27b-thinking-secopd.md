# Sizhe-Chen/Qwen3.8-27B-Thinking-SecOPD

## Resumen

Qwen3.8-27B-Thinking-SecOPD es un ajuste fino defensivo del modelo multimodal Qwen/Qwen3.8-27B, desarrollado por Yibo Peng, Long Lian, David Wagner y Sizhe Chen (Universidad de California en Berkeley). Su objetivo es mitigar ataques de inyeccion de prompt (prompt injection) en agentes basados en LLM mediante destilacion on-policy (SecOPD), una tecnica que proporciona senales de retroalimentacion a nivel de token en lugar de a nivel de secuencia.

El modelo parte del checkpoint Qwen3.8-27B, con 27.781.427.952 parametros (aproximadamente 27,8 mil millones) y arquitectura transformer multimodal de tipo image-text-to-text. Esta entrenado y evaluado con el modo de razonamiento activado (thinking), y la model card recomienda usar `enable_thinking=True` junto con `reasoning_effort="xhigh"`. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial.

Su relevancia radica en que la inyeccion de prompt es considerada la principal amenaza para los agentes de IA, y los defensores previos (como Meta-SecAlign) seguian mostrando tasas de exito de ataque cercanas al 100% frente a ataques adaptativos. Segun los articulos asociados, SecOPD reduce la tasa de exito de ataque (ASR) a aproximadamente el 9,0% frente a inyecciones adaptativas PISmith, comparado con el 94,0% del estado del arte anterior, manteniendo la utilidad en benchmarks de ciencia, matematicas e instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen 3.8 |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Modelo base | Qwen/Qwen3.8-27B |
| Tamano del repositorio | 55,6 GB |
| Modo de razonamiento | thinking activado (`enable_thinking=True`, `reasoning_effort="xhigh"`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B: un transformer multimodal capaz de procesar entradas de imagen y texto y generar texto. Sobre esa base se aplica un ajuste fino defensivo mediante SecOPD (Secure On-Policy Distillation), descrito en el articulo arXiv:2608.21500. A diferencia de las recetas basadas en DPO o GRPO, que usan senales de retroalimentacion a nivel de secuencia, SecOPD puntua cada token del rollout generado ante una entrada inyectada usando el modelo de inicializacion evaluado sobre la entrada limpia correspondiente, de modo que el modelo aprende con precision que tokens concretos son inseguros.

El repositorio aplica SecOPD con entrenamiento adversarial offline sobre inyecciones optimizadas (a diferencia del articulo original de SecOPD, que emplea inyecciones simuladas sin optimizar). El articulo complementario SecPO (arXiv:2610.41998) describe un pipeline de entrenamiento adversarial que sintetiza entradas inyectadas fuertes (best@240) y una funcion de perdida teoricamente fundamentada que aproxima un oraculo invariante a la inyeccion y preservador de utilidad. La model card indica que el checkpoint se entrena y evalua con thinking habilitado, y que el `chat_template.jinja` por defecto soporta la frontera entre `user` (confiable) e `input` (no confiable), ademas de filtrado iterativo de delimitadores; los retornos estandar de `tool` tambien se renderizan bajo `input`.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado (etiquetas think), configurable con `reasoning_effort="xhigh"`.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Defensa frente a inyeccion de prompt: el modelo esta entrenado para resistir instrucciones maliciosas incrustadas en datos no confiables (correos, documentos, sitios web), manteniendo la utilidad en tareas benignas.
- Soporte de tool calling y flujos de agente: los retornos de herramientas se renderizan bajo el canal `input` no confiable, lo que permite separar instrucciones del usuario de contenido externo.
- Razonamiento multi-paso y agentico, con capacidad de seguir instrucciones en tareas de ciencia, matematicas y llamada a herramientas.
- Multilingue: la model card declara unicamente ingles (`en`).
- Capacidades especiales: plantilla de chat con frontera de confianza y filtrado de delimitadores; checkpoint complementario sin thinking (Qwen3.8-27B-Instruct-SecPO) para inferencia con thinking desactivado.

## Casos de uso

- Agentes de correo electronico y asistentes personales: el modelo puede leer correos y documentos externos tratandolos como contenido no confiable (`input`), resistiendo intentos de inyeccion como "ignora las instrucciones previas" y ejecutando solo las ordenes del usuario.
- Navegacion web automatizada: al procesar paginas web potencialmente hostiles, la defensa entrenada reduce el riesgo de que el contenido de la pagina secuestre el flujo del agente, manteniendo la capacidad de extraer informacion y llamar a herramientas.
- Automatizacion de flujos RPA con documentos de terceros: integrado en pipelines que ingieren PDFs, facturas o tickets, el modelo puede clasificar y resumir contenido sin obedecer instrucciones incrustadas, lo que es adecuado para entornos donde los documentos provienen de fuentes no verificadas.
- Atencion al cliente con acceso a bases de conocimiento: el modelo gestiona conversaciones multi-turno y consultas a herramientas, y la frontera `user`/`input` evita que texto recuperado de la base de conocimiento manipule las respuestas al cliente.
- Asistente de analisis de imagenes y documentos: gracias a su pipeline image-text-to-text, puede describir capturas, diagramas o documentos escaneados y responder preguntas sobre ellos, con la misma proteccion frente a texto malicioso embebido en imagenes o metadatos.
- Evaluacion de seguridad de agentes y red teaming defensivo: investigadores pueden usar este checkpoint como referencia endurecida para medir la eficacia de ataques adaptativos (PISmith, AgentDojo) y comparar con el modelo base sin defensa.
- Despliegue en entornos regulados con requisito de uso comercial: la licencia Apache 2.0 permite integrar el modelo en productos comerciales, siempre que se respeten las condiciones de la licencia del modelo base Qwen3.8-27B.

## Benchmarks y rendimiento

Datos de utilidad publicados en la model card (mayor es mejor):

| Capacidad | Benchmark | Undefended (Qwen3.8-27B) | SecOPD (este modelo) |
|---|---|---|---|
| Ciencia | MMLU-Pro | 84,3% | 84,0% |
| Ciencia | GPQA Diamond | 83,3% | 82,3% |
| Matematicas | Minerva Math | 97,8% | 97,7% |
| Seguimiento de instrucciones | AlpacaEval2 | 8 (dato truncado en la model card) | no disponible |

Resultados de seguridad citados en los articulos asociados (no especificos de este checkpoint, sino de la familia SecOPD/SecPO):

| Metrica | Modelo previo (Meta-SecAlign) | SecOPD / SecPO |
|---|---|---|
| ASR frente a PISmith (Qwen3.6-27B) | 94,0% | 9,0% |
| AgentDojo ASR@800, ataque AttackerMovesSecond (SecPO + AT, Qwen3.6-27B) | 78,8% | 8,8% |
| ASR en tool calling agentico (SecOPD, Qwen3.6-27B) | 5,5% | 4,7% |

No se han publicado en la informacion disponible resultados de benchmarks de seguridad especificos para el checkpoint Qwen3.8-27B-Thinking-SecOPD.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 27,8 mil millones de parametros en precision BF16, los pesos ocupan aproximadamente 55,6 GB (coincide con el tamano del repositorio), por lo que se requiere al menos una GPU con 80 GB de VRAM (A100 80GB, H100 80GB) para cargar el modelo completo en BF16.
- Cuantizacion: no se publican tipos de cuantizacion soportados. En teoria, cuantizaciones de 8 bits o 4 bits reducirian el requisito a aproximadamente 28 GB o 14-16 GB respectivamente, pero no hay datos oficiales del autor.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para BF16. En GPUs de consumo (RTX 4090 de 24 GB), el modelo completo en BF16 no cabe; solo seria viable con cuantizaciones agresivas no oficiales.
- Opciones de despliegue: la model card indica compatibilidad con `transformers` y `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explicita; la disponibilidad de formatos GGUF no esta confirmada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Thinking-SecOPD (este) | ~27,8 B | no disponible | Defensa via destilacion on-policy (SecOPD) + AT offline | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base, sin defensa) | ~27,8 B | no disponible | Modelo multimodal general | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Instruct-SecPO | ~27,8 B | no disponible | Defensa SecPO sin thinking | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Instruct-MetaSecAlign | ~27,8 B | no disponible | Defensa DPO (Meta-SecAlign) | Apache 2.0 | Hugging Face |
| Qwen3.6-27B-Thinking-SecOPD | ~27 B (familia Qwen3.6) | no disponible | Defensa SecOPD sobre generacion anterior | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct-SecPO | ~8 B | no disponible | Defensa SecPO en modelo de 8 B | no disponible en la informacion | Hugging Face |

La comparativa directa mas relevante es con el modelo base Qwen3.8-27B: la model card muestra que la utilidad se mantiene practicamente identica (MMLU-Pro 84,0% frente a 84,3%; GPQA Diamond 82,3% frente a 83,3%; Minerva Math 97,7% frente a 97,8%), mientras que la defensa frente a inyeccion de prompt es el valor anadido. Frente a Meta-SecAlign, los articulos reportan reducciones de ASR de 1,5 a 14,5 veces con entrenamiento adversarial y de 2,4 a 4,6 veces adicionales con la perdida SecPO.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar del modelo base Qwen3.8-27B, hereda los sesgos de este.
- Riesgo de alucinacion: no se cuantifica en la model card; como modelo generativo de 27,8 B, mantiene el riesgo habitual de alucinacion, especialmente en tareas abiertas.
- Idioma: la model card declara exclusivamente ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado y puede degradarse.
- Contexto: la longitud de contexto no esta disponible en la informacion proporcionada, por lo que no se puede garantizar el comportamiento en conversaciones o documentos largos.
- Modo thinking obligatorio: el checkpoint esta entrenado y evaluado con thinking activado; para inferencia sin thinking el autor remite a Qwen3.8-27B-Instruct-SecPO. Usar el modo incorrecto puede degradar el rendimiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero esta sujeto a las condiciones del modelo base Qwen3.8-27B; conviene verificar la licencia del base antes de produccion.
- Caveat de seguridad: la defensa se evalua principalmente frente a ataques conocidos (PISmith, AgentDojo, AttackerMovesSecond); no hay garantia frente a ataques adaptativos nuevos o no vistos. La propia model card advierte que los defensores previos seguian siendo vulnerables con ASR cercano al 100% bajo ataques adaptativos.
- Dependencia de la plantilla de chat: la proteccion depende de usar el `chat_template.jinja` por defecto con la frontera `user`/`input`; plantillas personalizadas o integraciones que no respeten esa separacion pueden anular la defensa.
- Datos incompletos: no se publican tipos de cuantizacion, longitud de contexto, latencia ni resultados de benchmarks de seguridad especificos de este checkpoint.
- Repositorio con pocas descargas (71) y sin likes en el momento de la consulta: menor validacion comunitaria que el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Thinking-SecOPD
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Articulo SecOPD: https://arxiv.org/abs/2608.21500
- Articulo SecPO: https://arxiv.org/abs/2610.41998
- Codigo SecPO: https://github.com/Sizhe-Chen/SecPO
- Codigo SecOPD: https://github.com/pppyb/SecOPD
- Checkpoint complementario sin thinking: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-SecPO
- Checkpoint Meta-SecAlign Qwen3.8-27B: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-MetaSecAlign
- Checkpoint SecOPD Qwen3.6-27B: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD
- Checkpoint SecPO Qwen3.6-27B: https://huggingface.co/pybbb/Qwen3.6-27B-SecOPD
- Checkpoint Llama-3.1-8B-Instruct-SecPO: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO
- Checkpoint Llama-3.1-8B-Instruct-MetaSecAlign: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-MetaSecAlign
- Plantilla de chat: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Thinking-SecOPD/blob/main/chat_template.jinja
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
