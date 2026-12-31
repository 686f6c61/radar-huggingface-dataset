# rafw007/GPT-OSS-120B-SysAdmin

## Resumen
GPT-OSS-120B-SysAdmin es una especializacion de prompt sobre GPT-OSS-120B, el modelo de mezcla de expertos (MoE) de OpenAI, publicada por el usuario rafw007 en formato MLX de 4 bits para Apple Silicon. No es un fine-tune: los pesos son exactamente los de mlx-community/gpt-oss-120b-4bit y la unica modificacion real es la plantilla de chat (Harmony SysAdmin v1.1), que incrusta en la seccion de sistema reglas de comportamiento orientadas a administracion de sistemas y DevOps.

El problema que aborda es el de los agentes locales que explican tareas en lugar de ejecutarlas, inventan salidas de comandos o dan por exitosa una operacion sin verificarla. La plantilla impone reglas como "sin inspeccion no hay diagnostico", "sin lectura del fichero no hay correccion de codigo" y "sin evidencia no hay conclusion", y ademas fija un esfuerzo de razonamiento bajo por defecto para trafico de agente.

Con 117 000 millones de parametros totales y 5 100 millones activos por token, ventana configurada de 131 072 tokens y distribucion en 65,8 GB en 4 bits, esta pensado para ejecutarse en local en equipos Apple con memoria unificada muy grande y para integrarse con clientes de agente que implementen llamadas a herramientas compatibles con el formato Harmony.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) |
| Parametros totales | 117B |
| Parametros activos | 5.1B por token |
| Longitud de contexto | 131 072 tokens configurados |
| Tipos de cuantizacion | 4 bits (formato MLX) |
| Idiomas soportados | Ingles (en) y polaco (pl), segun metadatos del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx-lm), 65.8 GB de descarga |

Otros datos tecnicos relevantes:

| Parametro | Valor |
|---|---|
| Modelo base | mlx-community/gpt-oss-120b-4bit |
| Modelo original | openai/gpt-oss-120b |
| Plantilla de chat | Harmony SysAdmin v1.1 personalizada (`chat_template.jinja`) |
| Temperatura por defecto del servidor de pruebas | 0.3 |
| Esfuerzo de razonamiento por defecto | Bajo |
| Limite de salida del cliente de agente | 16 384 tokens (benchmark limitado a 350 por turno) |
| Conversor MLX usado | mlx-lm 0.26.3 |
| Entrenamiento adicional | Ninguno (sin fine-tune, LoRA ni edicion de pesos) |

## Arquitectura y entrenamiento
La arquitectura subyacente es la del GPT-OSS-120B de OpenAI: un transformer de mezcla de expertos con 117B de parametros totales y 5.1B activos por token. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento; esos datos corresponden a la model card del modelo original, que no se incluye en la documentacion proporcionada.

Lo especifico de esta version es exclusivamente el postprocesado de la plantilla de chat. El autor traslada a la seccion de sistema de la plantilla nativa Harmony un conjunto de ocho reglas operativas para agentes: actuar con herramientas antes de pedir al usuario que las ejecute, descubrir herramientas disponibles, no diagnosticar sin inspeccionar, no corregir codigo sin leer la fuente, separar observaciones de hipotesis, verificar el resultado de cada operacion, aplicar el cambio minimo necesario y tratar la evidencia fabricada como tarea fallida. La plantilla fija por defecto un esfuerzo de razonamiento bajo para reducir la verbosidad del trafico de agente.

El adaptador de servidor distribuido que el autor uso en sus pruebas (que separa razonamiento de respuesta final, traduce las llamadas a funciones de Harmony a `tool_calls` de OpenAI, valida nombres de herramienta y argumentos obligatorios y detiene la generacion al detectar una llamada) no se distribuye en el repositorio. La conversacion con el modelo queda, por tanto, a cargo del backend compatible con Harmony que use el lector.

## Capacidades
- Generacion de texto conversacional con plantilla de chat Harmony personalizada que fuerza comportamiento orientado a herramientas.
- Llamada a funciones (`tool_calls` en formato compatible con OpenAI) cuando el backend y el cliente lo implementan y ejecutan.
- Establecimiento de esfuerzo de razonamiento configurable; el modo por defecto de la plantilla es bajo, pensado para turnos de agente acotados.
- Separacion de trazas de razonamiento y respuesta final, con etiquetas think en el formato Harmony.
- Soporte de streaming y API de Chat Completions compatible con OpenAI, segun el servidor de pruebas del autor.
- Capacidades de agente multi-paso: detencion al emitir una llamada, espera del resultado real y verificacion posterior.
- Asistencia de administracion de sistemas Linux y macOS: servicios, rendimiento, memoria y almacenamiento, logs, configuracion de servidor, redes y SSH autorizado.
- Programacion y soporte de DevOps orientado a entornos reales, con enfasis en leer la fuente antes de modificar.
- Multilingue limitado segun metadatos: ingles y polaco declarados; el resto de idiomas no esta acreditado.
- No se declaran capacidades de vision, audio ni otras modalidades.

## Casos de uso
- Inspeccion de estado de infraestructura desde un cliente de agente: el modelo puede emitir llamadas a herramientas como comprobaciones de disco, memoria o estado de servicios en lugar de responder de memoria, con la restriccion de no concluir sin evidencia observada.
- Diagnostico de incidencias de servicios: el agente lee logs y configuracion de la maquina afectada, diferencia observaciones de hipotesis y propone la siguiente comprobacion minima util si el acceso esta bloqueado.
- Administracion remota autorizada por SSH: integrado en un cliente que expone herramientas de ejecucion SSH, el modelo ejecuta cambios reversibles de alcance minimo y verifica el resultado en un paso posterior.
- Asistencia de correccion de codigo en produccion: antes de proponer un parche, la plantilla obliga a leer el fichero fuente o a usar el contenido actual facilitado por el usuario, reduciendo fijaciones erroneas de rutas o sintomas.
- Automatizacion con clientes de agente multiplataforma: al residir las reglas en la plantilla nativa del modelo, no hace falta configurar un prompt de sistema distinto por cada cliente o sistema operativo.
- Tareas DevOps con salida acotada: el limite de salida del cliente de 16 384 tokens y el esfuerzo de razonamiento bajo por defecto favorecen turnos breves en pipelines de diagnostico o runbooks automatizados.
- Exploracion de herramientas mediante descubrimiento: si el cliente ofrece `tool discovery`, el modelo busca capacidades ausentes antes de abandonar la tarea.
- Entornos con requisitos de residencia de datos: el despliegue es local en Apple Silicon, sin llamadas a API externas si el cliente y las herramientas corren en la misma maquina.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que las pruebas se realizaron con un adaptador Harmony propio no distribuido, con un limite de benchmark de 350 tokens por turno y un limite de salida del cliente de 16 384 tokens, sin reportar puntuaciones numericas.

## Requisitos de hardware
- Memoria: el repositorio ocupa 65.8 GB en formato MLX de 4 bits; el checkpoint debe caber integro en la memoria unificada junto con el runtime, el contexto KV y el propio sistema operativo. No se han publicado cifras de pico de memoria.
- Plataforma: Apple Silicon con memoria unificada, dado que la libreria es mlx y los pesos son formato MLX. No esta prevista su ejecucion en GPUs NVIDIA o AMD sin reconvertir los pesos a un formato alternativo.
- GPU de consumo: el autor indica que el modelo se ejecuta en local en un equipo Apple con memoria suficiente; no se publican resultados con GPUs de consumo tipo RTX 4090. No hay datos de un ejecutable GGUF u Ollama equivalentes en este repositorio.
- Opciones de despliegue: `mlx-lm` para carga directa y servidores de inferencia MLX; en las pruebas se uso un servidor local compatible con Chat Completions de OpenAI con un adaptador Harmony propio. No se documenta soporte en este repositorio para vLLM, TGI, llama.cpp u Ollama.
- Recomendaciones del autor: configurar explicitamente el backend para que use el `chat_template.jinja` del repositorio si este sobrescribe la plantilla por defecto, y probar primero con herramientas de solo lectura.
- Latencia y throughput: no se han publicado datos en la informacion disponible; dependen del chip Apple Silicon, la longitud de contexto y el numero de herramientas expuestas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GPT-OSS-120B-SysAdmin | 117B totales / 5.1B activos | 131 072 | MLX 4 bits | Apache 2.0 | Pesos sin modificar; plantilla Harmony SysAdmin v1.1 |
| mlx-community/gpt-oss-120b-4bit | 117B / 5.1B activos | no disponible en la informacion | MLX 4 bits | Apache 2.0 | Mismo checkpoint sin la plantilla especializada |
| openai/gpt-oss-120b | 117B / 5.1B activos | no disponible en la informacion | no disponible en la informacion | Apache 2.0 | Modelo original de OpenAI, referencia del proyecto |
| Gemma 4 E4B Claude Coder Admin (rafw007) | no disponible | no disponible | Ollama | no disponible | Proyecto anterior del mismo autor, de menor tamano |
| Qwen3.6 A3B Claude Coder (rafw007) | no disponible | no disponible | Ollama | no disponible | Proyecto anterior del mismo autor orientado a agente |

La comparativa con los proyectos previos del autor solo esta documentada por nombre y canal de distribucion; no se aportan parametros, contexto ni resultados comparativos.

## Limitaciones y advertencias
- Especializacion de prompt, no de pesos: las mejoras de comportamiento dependen de que el backend aplique realmente la plantilla del repositorio. Si la plantilla se sobrescribe, las reglas de agente no estan activas.
- El adaptador Harmony usado en las pruebas no se distribuye: la traduccion de llamadas a `tool_calls`, la validacion de nombres y argumentos, la detencion al detectar una llamada y la espera de resultados deben implementarse o elegirse por parte del lector.
- Las reglas de la plantilla son objetivos de comportamiento, no garantias de seguridad ni de validez; el autor lo advierte de forma explícita. Sigue existiendo riesgo de alucinacion, de evidencia fabricada y de acciones equivocadas sobre sistemas reales.
- Riesgo inherente de operar herramientas con privilegios: el autor recomienda empezar con herramientas de solo lectura y aplicar solo cambios reversibles y de alcance minimo.
- Restricciones de formato y plataforma: MLX de 4 bits para Apple Silicon; no hay pesos GGUF ni safetensors convertibles a otros runtimes dentro del repositorio.
- La cuantizacion de 4 bits introduce perdida de precision frente al modelo original en bf16; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- Idiomas: solo ingles y polaco declarados en los metadatos; el soporte del resto de idiomas no esta acreditado.
- Licencia: Apache 2.0 permite uso comercial, pero el autor remite tambien a la politica de uso upstream de OpenAI, que debe revisarse antes de un despliegue en produccion.
- Estado del proyecto: 0 descargas y 0 likes en el momento de la consulta y publicacion fechada el 31 de diciembre de 2026; no hay historial publico de mantenimiento ni evaluacion independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rafw007/GPT-OSS-120B-SysAdmin
- Modelo base cuantizado: https://huggingface.co/mlx-community/gpt-oss-120b-4bit
- Modelo original: https://huggingface.co/openai/gpt-oss-120b
- Plantilla de chat: https://huggingface.co/rafw007/GPT-OSS-120B-SysAdmin/blob/main/chat_template.jinja
- Licencia: https://huggingface.co/rafw007/GPT-OSS-120B-SysAdmin/blob/main/LICENSE
- Politica de uso upstream: https://huggingface.co/rafw007/GPT-OSS-120B-SysAdmin/blob/main/USAGE_POLICY
- Proyectos previos del autor:
  - https://ollama.com/rafw007/gemma4-e4b-claude-coder-admin
  - https://ollama.com/rafw007/gemma4-26b-claude-coder
  - https://ollama.com/rafw007/ornith-claude-coder
  - https://ollama.com/rafw007/qwen36-a3b-claude-coder
  - https://ollama.com/rafw007/glm-4.7-flash-opencode
