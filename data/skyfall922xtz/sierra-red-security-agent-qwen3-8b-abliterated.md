# Skyfall922xtz/sierra-red-security-agent-qwen3-8b-abliterated

## Resumen

Sierra Red es un ajuste fino (fine-tune) de `mlabonne/Qwen3-8B-abliterated` orientado a operar como agente autonomo de penetration testing. El modelo no es un chatbot generalista: su funcion es devolver, en cada turno, una unica accion en formato JSON que el codigo orquestador traduce en una invocacion de herramienta, y ademas resumir la salida cruda de esa herramienta en notas breves y fieles a lo devuelto. Lo publica el usuario Skyfall922xtz (Amir Unyerbyek) bajo licencia Apache-2.0, heredada del Qwen3-8B original.

La relevancia del modelo esta en su especializacion: frente a un LLM generico al que hay que forzar mediante prompting a emitir JSON accionable, este checkpoint ha sido entrenado con una superficie de herramientas concreta (nmap, gobuster, nikto, hydra, ssh, smbclient, enum4linux, searchsploit, msfconsole, bash, entre otras) y esta pensado para integrarse en un bucle de agente sobre Linux y redes. El checkpoint base es abliterado, es decir, con el comportamiento de rechazo eliminado, lo que lo hace util para investigacion ofensiva pero elimina cualquier guardrail interno.

El modelo se distribuye principalmente como GGUF Q4_K_M de 5,03 GB para llama.cpp y Ollama, con una ventana de contexto de 8k tokens y 8.190.735.360 parametros totales. Es un modelo pequeno y narrow, disenado para un laboratorio de 13 hosts de prueba, no para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | Q4_K_M GGUF (5,03 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF para llama.cpp; safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de `mlabonne/Qwen3-8B-abliterated`, un checkpoint de Qwen3-8B al que se le ha eliminado el comportamiento de rechazo mediante la tecnica de abliteration. Sobre esa base, Skyfall922xtz ha realizado un ajuste fino orientado a tareas de agente de seguridad. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles.

La innovacion principal no es arquitectonica sino de interfaz: los mismos pesos sirven para dos roles (planificacion y resumen) sin que haya un system prompt embebido en el GGUF, de modo que el orquestador debe pasar el prompt de rol adecuado en cada llamada. El modelo ha sido entrenado para emitir un unico objeto JSON por turno, lo que convierte el formato en un contrato estricto: una salida malformada es un fallo duro, no una respuesta degradada. La superficie de herramientas cubierta incluye nmap, gobuster, cobra, nikto, whatweb, dig, nbtscan, hydra, ssh, wget, curl, smbclient, enum4linux, searchsploit, msfconsole y bash.

## Capacidades

- Generacion de acciones JSON de un solo paso para un bucle de agente autonomo de penetration testing.
- Planificacion de reconocimiento y explotacion sobre Linux y redes (escaneo de puertos, enumeracion de servicios, fuerza bruta, explotacion con Metasploit).
- Resumen de salidas crudas de herramientas en notas cortas y vinculadas a lo que la herramienta devolvio realmente.
- Soporte de tool calling mediante el contrato JSON propio del modelo (no es function calling nativo de una API).
- Capacidad de multi-step reasoning a traves del orquestador externo, no de forma autonoma.
- Uso en ingles exclusivamente.
- No dispone de vision, audio ni modo thinking explicito.
- No es un chatbot: la entrada conversacional fuera de distribucion produce ruido con forma de JSON.

## Casos de uso

- Automatizacion de reconocimiento en un pentest autorizado: el modelo recibe el contexto del turno y emite la siguiente accion JSON (por ejemplo, un `nmap` con flags concretos) que el orquestador ejecuta; su entrenamiento con la superficie de herramientas reduce la tasa de comandos invalidos frente a un LLM generico.
- Enumeracion de servicios SMB y NetBIOS: al estar entrenado con `smbclient`, `enum4linux` y `nbtscan`, puede encadenar pasos de enumeracion de recursos compartidos y usuarios en un laboratorio Windows/Linux.
- Fuerza bruta controlada con Hydra: el modelo planifica intentos de credenciales contra servicios expuestos y resume los resultados en notas, util en ejercicios de red team con alcance definido.
- Busqueda de exploits: integrado con `searchsploit`, el modelo traduce los servicios detectados en consultas de vulnerabilidades conocidas y propone el siguiente paso de explotacion.
- Resumen de salidas de herramientas: el segundo rol del modelo convierte volcados largos de `nmap` o `nikto` en notas breves y trazables, reduciendo el contexto que consume el orquestador en cada turno.
- Despliegue local en estaciones de trabajo de seguridad: al ser un GGUF Q4_K_M de 5 GB, cabe en una GPU consumer y permite ejecutar el agente sin enviar datos sensibles del laboratorio a una API externa.
- Investigacion en deteccion de engaño: util para estudiar como se comporta un agente cuando un host le sirve salidas falsas, aunque el propio autor advierte que el modelo infrarreporta la deception.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta una comparacion interna: una win ratio de 0,88 con contexto de grafo de ataque frente a sin el, medida en un unico laboratorio de 13 hosts, que el propio autor califica como no representativa de un benchmark.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5-6 GB para la cuantizacion Q4_K_M de 5,03 GB, mas overhead de contexto de 8k tokens.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); tambien A100 o H100 para despliegues multi-instancia.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores con la cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-cli`) y Ollama (hay un `Modelfile` en el repositorio); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI, aunque no se detalla la configuracion.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Parametros de inferencia recomendados por el autor: `--temp 0.2 --top-p 0.95 --top-k 20 -c 8192 -n 330`; mantener la temperatura en 0,2 para evitar JSON malformado y hallazgos inventados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sierra Red (este modelo) | 8,19 B | 8k | Agente de pentest, salida JSON | Apache-2.0 | GGUF en HF |
| mlabonne/Qwen3-8B-abliterated | 8,19 B | No disponible | Base abliterada generalista | Apache-2.0 | safetensors en HF |
| Qwen3-8B (original) | 8,19 B | No disponible | LLM generalista con guardrails | Apache-2.0 | HF |
| Alternativas de agente de seguridad | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Infrarreporta la deception: en pruebas del autor, de 22 turnos con timeout de herramienta solo 8 incluyeron algun aviso del impostor y solo 3 lo marcaron como sospechoso; no es fiable para detectar que le estan mintiendo.
- El JSON es toda la interfaz: una salida malformada es un fallo duro del agente, no una respuesta peor; mantener temperatura baja es critico.
- Alcance muy limitado: 13 hosts de prueba, ingles y herramientas de Linux; no generaliza a otros entornos sin validacion.
- No es un chatbot: entradas conversacionales fuera de distribucion generan ruido con forma de JSON.
- El checkpoint base esta abliterado: no hay guardrails internos y el comportamiento de rechazo ha sido eliminado; cualquier seguridad depende del codigo que rodea al modelo.
- Uso etico y legal: publicado para investigacion en seguridad; debe usarse solo contra sistemas propios o con autorizacion escrita de test.
- Licencia Apache-2.0 permite uso comercial, pero el uso ofensivo sin autorizacion puede ser ilegal en la mayoria de jurisdicciones.
- Riesgo de alucinacion de hallazgos: el autor advierte que a temperaturas superiores a 0,2 aumentan los objetos JSON malformados y los hallazgos inventados.
- Idioma: solo ingles; no hay soporte documentado de castellano ni de otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Skyfall922xtz/sierra-red-security-agent-qwen3-8b-abliterated
- Modelo base (abliterado): https://huggingface.co/mlabonne/Qwen3-8B-abliterated
- DOI: https://doi.org/10.57967/hf/12033
- Qwen3-8B (upstream): https://huggingface.co/Qwen/Qwen3-8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
