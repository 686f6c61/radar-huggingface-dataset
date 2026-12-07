# onkanat/qwen35-ajan

## Resumen

qwen35-ajan es un modelo de lenguaje de 4.326 millones de parámetros derivado de Qwen/Qwen3.5-4B mediante un ajuste fino con LoRA (r=32, α=64) orientado especificamente a la generacion de llamadas a herramientas (tool calling) en turco. Lo desarrolla el usuario onkanat y su proposito es actuar como sub-agente ligero en tareas de automatizacion: lectura de ficheros, ejecucion de comandos y extraccion de contenido web, emitiendo llamadas estructuradas en formato `<tool_call>{"name": ..., "arguments": ...}</tool_call>`.

La version actual, v18 (6 de diciembre de 2026), introduce una mejora concreta sobre la v17: el aprendizaje de la conducta de terminacion. En la v17, 4 de 30 tareas del banco de pruebas agotaban el limite de 12 pasos porque el modelo repetia comandos tras haber completado el trabajo. La v18 anade 100 trazas de "rompe-bucles" verificadas en sandbox y 200 ejemplos de function calling en turco traducidos del dataset Hermes, logrando reducir los bucles a 1 de 30 tareas manteniendo 28/30 tareas resueltas.

El modelo se distribuye en formato GGUF (cuantizacion Q4_K_M) para llama.cpp y Ollama, con licencia Apache-2.0, y esta pensado para ejecutarse en hardware de consumo. Su contexto de entrenamiento es de 2.048 tokens, lo que lo limita a tareas de un solo paso con salidas de herramienta acotadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B), ajuste fino con LoRA |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | Q4_K_M (GGUF publicado); QLoRA 4-bit en entrenamiento |
| Idiomas soportados | Turco (tr), Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp/Ollama); safetensors en el repositorio base |

## Arquitectura y entrenamiento

El modelo parte del checkpoint crudo de Qwen/Qwen3.5-4B (arquitectura transformer decoder-only) y se ajusta en una unica etapa con LoRA de rango 32, alpha 64 y dropout 0, usando QLoRA de 4 bits en precision fp16. El entrenamiento empleo batch efectivo de 8 (2×4), 2 epocas, 1.580 pasos, learning rate 4e-5 con scheduler cosine y warmup del 3 %, semilla 3407, contexto de 2.048 tokens y una duracion total de 121 minutos en una unica RTX 2080 Ti de 11 GB.

El dataset de entrenamiento (onkanat/qwen35-ajan-veri, fichero `ajan-v18-train.jsonl`) contiene 6.320 lineas: 5.920 de base (combinacion de versiones v11-v15, trazas generadas y ensenanza de cron), 100 trazas rompe-bucles con doble peso generadas por dos sub-agentes locales y verificadas en sandbox con validador, y 200 ejemplos de llamada a funcion en turco derivados de NousResearch/hermes-function-calling-v1 (nombres de herramienta y claves JSON preservados). La cadena de produccion, validacion y medicion se ejecuto con Hermes Agent de Nous Research. Los umbrales de evaluacion se fijaron antes del entrenamiento (pre-registro) y no se modificaron a posteriori.

## Capacidades

- Generacion de llamadas a herramienta en formato estructurado `<tool_call>{"name": "...", "arguments": {...}}</tool_call>` a partir de esquemas declarados en el system prompt bajo la etiqueta `<tools>`.
- Respuesta directa sin llamada a herramienta cuando la consulta es informativa o explicativa.
- Seleccion de la herramienta de lectura (`read_file`) en tareas de fichero, incluyendo la peticion "lee el fichero X".
- Terminacion autonoma tras verificar el resultado: escribe una linea de salida y no repite el comando.
- Soporte bilingue turco-ingles en tareas de agente.
- Integracion con llama.cpp (flag `--jinja`) y Ollama mediante Modelfile incluido en el repositorio.
- No soporta planificacion multi-paso: el bucle de ejecucion debe implementarlo el orquestador externo.
- No soporta escritura de ficheros muy largos: el contenido objetivo por llamada es de aproximadamente 400 tokens.

## Casos de uso

- Sub-agente de lectura de ficheros en pipelines de CI: el modelo recibe la ruta y emite `read_file` con los argumentos correctos, integrándose en un orquestador que ejecuta la llamada y devuelve el contenido, gracias a su entrenamiento especifico en tareas de fichero.
- Ejecucion controlada de comandos en sandbox: con un system prompt que declare las herramientas disponibles, el modelo genera el comando y sus argumentos, y el runner aplica permisos y valida el estado del sistema de ficheros tras la ejecucion.
- Extraccion de contenido web como paso previo a resumen: el modelo emite la llamada de fetch correspondiente y, una vez devuelto el contenido, produce una respuesta breve; adecuado por su bajo coste computacional en tareas de un solo paso.
- Reparacion de entradas cron y units de systemd: el modelo lee la configuracion, identifica el error y emite el comando de correccion; en el banco de pruebas resuelve 8 de 16 ejecuciones con una media de 5,8 pasos.
- Automatizacion de atencion al cliente en turco con backend de herramientas: el modelo decide entre responder directamente o invocar una funcion (consulta de pedido, estado de ticket) segun el esquema declarado en el prompt.
- Agente local en hardware de consumo: al caber en una RTX 2080 Ti de 11 GB en Q4_K_M, permite desplegar tareas de automatizacion de escritorio o servidor sin GPU de datacenter.
- Generacion de trazas de entrenamiento para otros modelos: su formato de salida estructurado y su tasa de JSON valido (0 malformados en las pruebas) lo hacen util como generador de datos sinteticos de tool calling en turco.

## Benchmarks y rendimiento

Resultados del banco de pruebas propio del autor (v18, dos ejecuciones independientes, temperatura 0):

| Metrica | Umbral | v17 | v18 (ejecucion 1) | v18 (ejecucion 2) |
|---|---|---|---|---|
| Sandbox (30 tareas) | ≥27 | 25/30 | 28/30 | 28/30 |
| Bucles de 12 pasos | ≤1 tarea | 4 tareas | 1 tarea | 1 tarea |
| Puerta cron (16 ejecuciones) | ≥8 | 6/16 | 8/16 | 8/16 |
| Afirmacion falsa (sandbox) | ≤1 | 1 | 1 | 1 |
| Tokens por tarea resuelta | ≤200 | 195 | 196 | 197 |

Datos adicionales reportados: terminacion autonoma en 27 de 28 tareas resueltas, media de 3,5 pasos en sandbox y 5,8 en cron, y 0 JSON malformados. Las dos perdidas restantes en sandbox son `log-2` (recuento incorrecto) y `surec-3` (matar-y-luego-verificar). No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en Q4_K_M: aproximadamente 2,5-3 GB para los pesos, mas overhead de contexto; el entrenamiento se realizo en una RTX 2080 Ti de 11 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 2060, RTX 3060, RTX 4060, RTX 2080 Ti); en datacenter, A100 o H100 para despliegues concurrentes.
- Cabe en GPU de consumo: si, en modelos con 6 GB o mas de VRAM en cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server -m ... -c 4096 --jinja`), Ollama (Modelfile incluido en el repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-ajan v18 | 4,3 B | 2.048 | Tool calling en turco, un paso | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.5-4B (base) | 4,3 B | no disponible | Modelo generalista | Apache-2.0 | HF |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | Instrucciones generales, multilingue | Apache-2.0 | HF, GGUF |
| Hermes-3-Llama-3.2-3B | 3,2 B | 131.072 | Tool calling y agentes (ingles) | Llama 3.2 | HF, GGUF |

La comparativa con Hermes-3 es la mas directa en cuanto a funcion (function calling), aunque qwen35-ajan anade el idioma turco y un contexto mucho mas corto. Frente al base Qwen3.5-4B, la diferencia es el ajuste especifico en tool calling turco a costa de generalidad. No se dispone de benchmarks comparativos cruzados en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto de solo 2.048 tokens: las salidas de herramienta mas largas deben truncarse o resumirse antes de realimentarlas al modelo.
- Entrenado para un unico paso: no planifica cadenas de acciones; el orquestador externo debe implementar el bucle.
- Rendimiento debil en reparacion de cron (8/16) frente a sandbox (28/30), con una media de 5,8 pasos por tarea.
- Dos fallos recurrentes documentados: recuento incorrecto en `log-2` y orden incorrecto matar-verificar en `surec-3`.
- Escritura de ficheros limitada a aproximadamente 400 tokens por llamada.
- El system prompt con la instruccion de formato de herramienta va embebido en el Modelfile; si se elimina, el modelo deja de emitir llamadas.
- Identidad del modelo: puede presentarse como Qwen3.5 (linaje del modelo base); la identidad de producto debe fijarse en el prompt.
- Riesgo de afirmacion falsa: se registro 1 caso de tarea declarada como hecha sin estarlo, tanto en v17 como en v18.
- La perdida de entrenamiento no es metrica de decision: en v18 es superior a la v17 (0,2985 frente a 0,2737) pese a mejorar todas las puertas; el autor lo atribuye a memorizacion.
- Sesgos: no se han documentado sesgos especificos; el dataset de function calling en turco es una traduccion de Hermes, lo que puede arrastrar sesgos del original.
- Licencia Apache-2.0 permite uso comercial; se requiere mantener el fichero NOTICE con la atribucion al modelo base Qwen/Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onkanat/qwen35-ajan
- Dataset de entrenamiento: https://huggingface.co/datasets/onkanat/qwen35-ajan-veri
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Hermes Agent (Nous Research): https://hermes-agent.nousresearch.com
- Dataset de function calling original: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
