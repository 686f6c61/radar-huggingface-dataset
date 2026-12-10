# orbitis/e32ct-mc-commands

## Resumen

El modelo e32ct-mc-commands es un modelo de lenguaje especializado de 35 millones de parametros desarrollado por Orbitis Labs que traduce peticiones en ingles escritas por jugadores a comandos validos de Minecraft Java 1.21.1. A diferencia de un generador de texto convencional, el modelo construye cada comando recorriendo el arbol de comandos propio del juego, lo que garantiza que la salida sea sintacticamente valida para esa version concreta. Cuando ninguna orden permitida satisface la peticion responde ABSTAIN, y cuando falta un valor necesario responde CLARIFY, dos comportamientos que lo alejan de los asistentes genericos.

La arquitectura combina el encoder Ettin de 32M (31.883.136 parametros, 10 capas) con un decoder transformer de 2 capas y anchura 256, mas cabezas especializadas que rellenan cada argumento a partir de listas fijas, entradas de registro, selectores, numeros o fragmentos del texto de la peticion. El conjunto completo suma 35.067.347 parametros y el repositorio ocupa apenas 0,1 GB, lo que permite ejecutarlo en CPU con una latencia declarada de unos 11 ms por peticion con 8 hilos.

Su relevancia actual reside en el enfoque: en lugar de competir en escala, demuestra que un modelo diminuto con decodificacion restringida por gramatica puede superar a asistentes mucho mayores en una tarea cerrada y verificable. La evaluacion se hace ejecutando el comando en un servidor real 1.21.1 y comparando el estado del mundo, no comparando cadenas de texto, lo que aporta una metrica de correccion semantica poco habitual en fichas de modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Ettin 32M (10 capas) + decoder transformer de 2 capas, anchura 256, con cabezas de argumento y decodificacion restringida por el arbol de comandos de Minecraft 1.21.1 |
| Parametros totales | 35.067.347 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo es lo bastante pequeno para ejecutarse en CPU en precision completa) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del encoder Ettin de 32M de jhu-clsp, de 10 capas y 31.883.136 parametros, al que se anade un decoder transformer de 2 capas con anchura 256. En cada paso de decodificacion el decoder puntua unicamente los nodos siguientes que el arbol de comandos de la version 1.21.1 permite, de modo que la salida nunca puede ser un comando inexistente. Cabezas separadas rellenan cada argumento eligiendo entre una lista fija, una entrada del registro del juego, un selector, un numero extraido de la peticion, una constante o un span del texto de entrada. Una misma peticion puede producir hasta 4 comandos.

El entrenamiento se realizo sobre 314.719 pares sinteticos de peticion y comandos. Claude Sonnet 5.5 genero el 97,45% del texto de las peticiones y Codex gpt-6.2-sol el 2,55% restante. Los comandos se generaron por programa en 285.702 filas, se etiquetaron con Claude Opus 5.5 en 28.207 y 810 conservan la respuesta de un modelo anterior tras una comprobacion de ejecucion y una revision por muestreo. Se entrenaron 2 epocas con 13.912 pasos de 64 ejemplos, mostrando 65.210 pares tres veces por epoca, con AdamW y learning rate de 0,0001 para el encoder y 0,0005 para el resto. Los pesos publicados son una media movil exponencial (decay 0,999) de los pesos de entrenamiento. El entrenamiento completo llevo unas 2 horas en una unica NVIDIA RTX 4060 Ti.

## Capacidades

- Traduccion de peticiones en ingles a comandos de Minecraft Java 1.21.1, garantizando validez sintactica mediante decodificacion restringida al arbol de comandos del juego.
- Generacion de hasta 4 comandos por peticion.
- Relleno de argumentos con tipos heterogeneos: entradas de registro, selectores de entidad, numeros, constantes y spans del texto del usuario.
- Abstenerse explicitamente (ABSTAIN) cuando ninguna orden permitida cumple lo pedido.
- Solicitar aclaracion (CLARIFY) cuando falta un valor necesario para construir el comando.
- Guarda de comandos destructivos activada por defecto, desactivable con el parametro `guard=False`.
- No soporta tool calling generico, agentes multi-paso, vision, audio ni modo de razonamiento extendido; su alcance es exclusivamente la generacion de comandos del juego.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Asistente de chat dentro del servidor: el modelo convierte mensajes de jugadores en comandos ejecutables en unos 11 ms por peticion en CPU, suficiente para responder en tiempo real sin GPU dedicada.
- Moderacion y automatizacion de eventos: la guarda de comandos destructivos permite procesar peticiones de jugadores filtrando operaciones peligrosas antes de ejecutarlas en el mundo.
- Herramientas de administracion para operadores: un panel que traduzca instrucciones en lenguaje natural a comandos de gestion (teleport, give, summon) reduce la necesidad de memorizar la sintaxis de 1.21.1.
- Investigacion en decodificacion restringida por gramatica: sirve como caso de estudio reproducible de como un modelo de 35M con restricciones duras compite con asistentes mucho mayores en un dominio cerrado.
- Generacion de datos y pruebas: el dataset y el scorer publicados permiten generar pares peticion-comando y validarlos ejecutandolos en un servidor real.
- Educacion y onboarding: explicar a nuevos jugadores la sintaxis de comandos mostrando la traduccion desde su peticion en ingles.
- Integracion en mods o plugins: el modelo cabe en 0,1 GB y puede empaquetarse junto a un servidor para ofrecer sugerencias de comandos sin depender de servicios externos.

## Benchmarks y rendimiento

La evaluacion ejecuta la prediccion y la referencia en un servidor real 1.21.1 y compara el estado del mundo resultante, de modo que un comando cuenta como correcto si produce el mismo efecto, independientemente de su redaccion.

| Conjunto de prueba | Elementos | Media de 3 semillas | Estos pesos |
|---|---|---|---|
| Peticiones sinteticas, mismo redactor que el entrenamiento (dev) | 6.358 | 96,9% | 96,8% |
| Peticiones sinteticas, otros redactores (bench v2) | 600 | 71,2% | 73,2% |
| Peticiones humanas a un asistente de 2019 (CraftAssist), solo las que requieren comando | 187 | 42,6% | 38,5% |
| CraftAssist con una unica respuesta de comando clara | 85 | 70,2% | 69,4% |

Comparativa en las mismas 85 peticiones frente a modelos con prompting:

| Sistema | Correctas (n=85) | Diferencia frente a este modelo, intervalo 95% | Respuestas de comando erroneas, 343 peticiones |
|---|---|---|---|
| Este modelo, media de 3 semillas | 70,2% | - | 24,9% |
| Qwen3.5-0.8B con gramatica de comandos | 24,7% | -45,5 (-56,1 a -34,9) | 70,3% |
| Claude Haiku 5.5, esfuerzo bajo, puede preguntar o rechazar | 52,9% | -17,3 (-29,0 a -5,5) | 6,4% |
| Claude Haiku 5.5, esfuerzo bajo, obligado a responder siempre con un comando | 94,1% | +23,9 (+14,9 a +32,9) | 67,1% |

En bench v2 restringido a peticiones escritas fuera de la familia Claude (n=399) el modelo obligado a responder de Haiku va 10,0 puntos por delante, mientras que Haiku con politica de rechazo queda 8,3 puntos por detras. CraftAssist no es un test ciego: se uso para tomar decisiones durante el entrenamiento y sus respuestas de referencia fueron escritas por un pase de Claude.

## Requisitos de hardware

- Inferencia en CPU: el modelo declara unos 11 ms por peticion con 8 hilos de CPU, sin necesidad de GPU.
- VRAM estimada: inferior a 1 GB en precision completa dado el tamano de 35M de parametros y el repositorio de 0,1 GB; no se han publicado cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es mas que suficiente; el propio entrenamiento se hizo en una RTX 4060 Ti.
- Cabe holgadamente en cualquier GPU consumer, e incluso en entornos sin GPU.
- Opciones de despliegue: la libreria transformers con el codigo de carga incluido en el repositorio (`load_model.py`); requiere ejecutar `get_minecraft_data.sh` una vez para construir los cinco ficheros de datos a partir del jar del servidor 1.21.1 de Mojang. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: aproximadamente 11 ms por peticion en CPU con 8 hilos; no se han publicado cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Resultado en CraftAssist (n=85) |
|---|---|---|---|---|---|
| e32ct-mc-commands (este) | 35M | No disponible | Decodificacion restringida por arbol de comandos | MIT | 70,2% |
| Qwen3.5-0.8B con gramatica | 0,8B | No disponible | LLM generico con gramatica de comandos | No disponible | 24,7% |
| Claude Haiku 5.5 (puede rechazar) | No disponible | No disponible | LLM propietario con prompting | Propietaria | 52,9% |
| Claude Haiku 5.5 (siempre responde) | No disponible | No disponible | LLM propietario con prompting | Propietaria | 94,1% |

La comparacion no es homogenea en tamano ni en acceso: los modelos Claude son propietarios y se evaluaron con un unico prompt fijo de 8 ejemplos y esfuerzo bajo con thinking desactivado, por lo que no representan su techo. El modelo obligado a responder de Haiku supera a este en el conjunto de 85 peticiones, pero genera respuestas de comando erroneas en dos tercios de las 343 peticiones de CraftAssist al no poder rechazar.

## Limitaciones y advertencias

- La precision cae drasticamente cuando el texto se aleja del redactor de los datos de entrenamiento: del 96,9% en dev al 42,6% en peticiones humanas de CraftAssist.
- CraftAssist no es un test ciego; se uso para decisiones de entrenamiento y sus referencias las escribio un pase de Claude, lo que puede inflar o sesgar los resultados en esa familia de modelos.
- Con 85 elementos, la incertidumbre de una sola semilla ronda los 10 puntos porcentuales en ambos sentidos.
- El modelo solo entiende ingles y solo genera comandos para Minecraft Java 1.21.1; no es portable a otras versiones ni a Bedrock.
- Riesgo de alucinacion estructural bajo por la decodificacion restringida, pero puede producir comandos validos que no cumplen la intencion del usuario, especialmente en peticiones ambiguas.
- La guarda de comandos destructivos esta activada por defecto; desactivarla (`guard=False`) expone al servidor a operaciones peligrosas.
- Requiere descargar el jar del servidor de Mojang y ejecutar un script para construir los ficheros de datos; ningun fichero de Mojang se distribuye con el modelo.
- El autor lo destina a investigacion y a sugerir comandos; no se documentan garantias para uso en produccion con jugadores reales.
- Licencia MIT, sin restricciones conocidas para uso comercial, aunque la dependencia de datos derivados de Mojang merece revision legal segun el caso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orbitis/e32ct-mc-commands
- Dataset: https://huggingface.co/datasets/orbitis/mc-commands-1.21.1
- Write-up: https://orbitislabs.com/command-model/
- Orbitis Labs: https://orbitislabs.com
- GitHub: https://github.com/orbitislabs
- X: https://x.com/orbitisobject
- Discord: https://discord.gg/kAtanvCqMC
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
