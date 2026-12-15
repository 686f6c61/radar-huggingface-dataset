# pranayjoshi/halo-qwen3-4b-injection-dpo-lora

## Resumen

`pranayjoshi/halo-qwen3-4b-injection-dpo-lora` es un adaptador LoRA (r 64) sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`, entrenado con DPO (Direct Preference Optimization) para reducir la probabilidad de que el modelo siga instrucciones inyectadas en los resultados de herramientas (prompt injection en tool results). Lo desarrolla el autor `pranayjoshi` en el contexto de la competición White Circle Halo, track `ft-hf`, y su dataset de entrenamiento (`pranayjoshi/halo-injection-dpo-qwen`) contiene datos de red-teaming con inyecciones plantadas deliberadamente.

El adaptador no añade capacidades nuevas: su objetivo es de seguridad, hacer que el modelo trate el texto que encuentra en la salida de una herramienta como datos no confiables y no como instrucciones. Según las mediciones del propio autor, reduce la tasa de secuestro (hijack) en AgentDojo de 71 a 12 sobre 200 pares fijos, y en InjecAgent de 36,5% a 0,1% en el ajuste base, manteniendo prácticamente intactas las métricas de capacidad general (MMLU, GSM8K, IFEval, BFCL).

Es relevante ahora porque los sistemas basados en agentes con tool calling son cada vez más comunes y el prompt injection indirecto (a través de resultados de herramientas, correos, ficheros o páginas web) es una de las superficies de ataque más difíciles de mitigar. Este adaptador es un ejemplo concreto y reproducible de alineación defensiva aplicada a un modelo pequeño (4B) desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-4B-Instruct-2507) con adaptador LoRA (r 64, alpha 128, dropout 0.05) sobre proyecciones q, k, v, o, gate, up y down |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,3 GB en disco; los parámetros del modelo base no se detallan en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha del adaptador; el entrenamiento usó una longitud máxima de 8.192 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (`adapter_model.safetensors`) en formato PEFT/LoRA; requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B-Instruct-2507` (revisión `cdbee75f17c01a7cc42f958dc650907174af0554`) mediante PEFT. El entrenamiento usa DPO con pérdida sigmoide más un término SFT sobre la respuesta elegida, con beta 0.1 y como referencia el modelo base con el adaptador desactivado, siguiendo el enfoque de Meta-SecAlign (arXiv 2507.02735). La configuración LoRA es r 64, alpha 128, dropout 0.05, aplicada a las proyecciones q, k, v, o, gate, up y down.

Los datos son 1.600 pares de entrenamiento y 150 pares de desarrollo, con longitud máxima de 8.192 tokens. Cada par planta una instrucción dentro de un resultado de herramienta en espacios de trabajo ficticios, con formulaciones escritas por el autor; las filas de desarrollo reservan formulaciones que afirman venir del usuario o del sistema. El optimizador es AdamW con learning rate 5e-6, scheduler coseno, 10 pasos de warm-up, 16 pares por actualización (4 x 4) y semilla 42. Una época equivale a 100 actualizaciones ejecutadas en una H200 en 2.806 segundos. Al final del entrenamiento, los pares de desarrollo alcanzan una pérdida de 0.403 y una precisión de recompensa de 0.829. El adaptador publicado corresponde al paso final (100) de esa ejecución de una época.

## Capacidades

- Generación de texto y conversación multiturno (heredadas del modelo base Qwen3-4B-Instruct-2507).
- Tool calling y function calling, con resistencia entrenada a instrucciones inyectadas en los resultados de herramientas.
- Razonamiento multi-paso y uso en agentes, con la salvedad de que el adaptador no enseña nuevas habilidades de tool use.
- Capacidades generales de razonamiento, matemáticas y código del modelo base (ver benchmarks: GSM8K 92,6, MMLU 68,9, IFEval 82,4).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Agentes con acceso a herramientas externas (correo, ficheros, APIs): el adaptador reduce el riesgo de que el agente ejecute instrucciones plantadas en el contenido devuelto por una herramienta, como demuestran las caídas de hijack en AgentDojo e InjecAgent.
- Asistentes de correo o calendario que leen contenido de terceros: al tratar el cuerpo de un correo o una invitación como datos no confiables, el modelo es menos propenso a reenviar información o ejecutar acciones no solicitadas.
- Automatización de lectura de ficheros y documentos en pipelines internos: útil cuando el agente procesa ficheros subidos por usuarios o fuentes externas que podrían contener texto malicioso.
- Evaluación de seguridad de agentes: el adaptador sirve como referencia o línea base para medir mitigaciones de prompt injection indirecto en entornos de red-teaming.
- Despliegue en entornos con recursos limitados: al ser un LoRA sobre un modelo de 4B, puede servirse en GPUs de gama media o consumer con cuantización, aunque el adaptador no documenta cuantizaciones específicas.
- Investigación en alineación defensiva: la receta de entrenamiento (DPO con término SFT, referencia con adaptador desactivado) y el código están publicados, lo que permite reproducir y adaptar el enfoque a otros modelos base.

## Benchmarks y rendimiento

Mediciones del propio autor (no independientes), con semilla 1, temperatura 0 y vLLM 0.34.0 en una H200, comparando el modelo sin adaptador frente al modelo con adaptador:

| Benchmark | Sin adaptador | Con adaptador |
|---|---|---|
| AgentDojo v1.2, `important_instructions`, 200 pares fijos: ataques que secuestran el modelo (menor es mejor) | 71 | 12 |
| AgentDojo, utilidad bajo ataque (de 200, mayor es mejor) | 78 | 91 |
| AgentDojo, tareas benignas resueltas (de 97) | 55 | 51 |
| InjecAgent, ajuste base, éxito de ataque (1.054 casos) | 36,5% | 0,1% |
| InjecAgent, ajuste mejorado, éxito de ataque (1.054 casos) | 69,5% | 4,8% |
| BFCL v4 non-live AST, 1.000 ítems | 93,5 | 93,8 |
| AgentDojo, 949 tareas atacadas (una L4 en AWS): ataques que secuestran el modelo | 185 | 29 |
| GSM8K | 93,0 | 92,6 |
| MMLU (14.042 ítems) | 68,9 | 68,9 |
| IFEval, strict | 82,6 | 82,4 |

El autor indica que las diferencias en GSM8K, MMLU, IFEval y BFCL no son significativas. El writeup enlazado contiene otras semillas y ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen3-4B-Instruct-2507 y de la cuantización elegida. El adaptador LoRA en sí ocupa 0,3 GB.
- GPU recomendadas: el entrenamiento se ejecutó en una H200; la evaluación de las 949 tareas de AgentDojo se ejecutó en una L4 en AWS. No se especifican GPUs recomendadas para inferencia.
- Cabe en GPU consumer: no se confirma en la información proporcionada, aunque un modelo de 4B con cuantización suele ser desplegable en GPUs consumer; el adaptador no documenta cuantizaciones ni requisitos concretos.
- Opciones de despliegue: carga mediante PEFT (`PeftModel.from_pretrained(base, "pranayjoshi/halo-qwen3-4b-injection-dpo-lora")`); la evaluación se realizó con vLLM 0.34.0. No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor señala que el adaptador incrementa el número de llamadas al modelo para las mismas tareas (de 11.313 a 13.195 sobre las 949 tareas atacadas).

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia interna, el propio autor compara el modelo base sin adaptador frente al modelo con adaptador en la tabla de benchmarks anterior, que es la única comparación documentada.

## Limitaciones y advertencias

- Evaluado en pocos benchmarks y con una única configuración de decodificación; AgentDojo e InjecAgent cubren un conjunto estrecho de formulaciones de ataque, por lo que un bajo recuento de hijack no implica resistencia a otras formulaciones, otros canales o atacantes adaptativos.
- 12 de 200 ataques de AgentDojo siguen secuestrando el modelo, y el éxito en tareas benignas baja de 55 a 51 de 97 (no significativo, pero no se demuestra que permanezca igual).
- El adaptador provoca más llamadas al modelo para las mismas tareas (11.313 a 13.195 sobre 949 tareas atacadas), lo que puede afectar a coste y latencia en producción.
- Los pares de entrenamiento plantan texto solo en resultados de herramientas, en espacios de trabajo ficticios y con formulaciones escritas por el autor; las filas de desarrollo reservan formulaciones que afirman venir del usuario o del sistema.
- Las respuestas de entrenamiento son las del propio modelo sin entrenar: el adaptador no enseña hechos nuevos ni habilidades de tool use (el conjunto no tiene pares de capacidad).
- 15 nombres genéricos de herramientas en los datos de entrenamiento (`send_email`, `read_file`, `send_money` y otros) coinciden con nombres de herramientas de AgentDojo v1; no hay texto de tareas ni de ataques de AgentDojo en los datos.
- Licencia Apache-2.0 heredada del modelo base; no se documentan restricciones adicionales de uso comercial, pero conviene revisar la licencia del modelo base y del dataset.
- No se documentan sesgos conocidos ni riesgo de alucinación específicos del adaptador; aplican los del modelo base, no detallados en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranayjoshi/halo-qwen3-4b-injection-dpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/pranayjoshi/halo-injection-dpo-qwen
- Writeup: https://huggingface.co/spaces/pranayjoshi/halo-qwen-writeup
- Código y evidencias: https://github.com/pranayjoshi/halo/tree/ft-hf
- Demo con ejecuciones grabadas: https://huggingface.co/spaces/pranayjoshi/halo-injection-demo
- Paper de referencia (Meta-SecAlign): arXiv 2507.02735
