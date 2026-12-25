# raymerjacque/Electra-Mini-Q4_K_L-GGUF

## Resumen

Electra-Mini (version V7, cuantizacion Q4_K_L en GGUF) es un modelo de lenguaje afinado por MakuluLinux para su sistema operativo orientado a IA, AI-OS (con nombre en clave Rift). Se distribuye como una cuantizacion GGUF de 10,0 GB en el repositorio de Hugging Face `raymerjacque/Electra-Mini-Q4_K_L-GGUF`, con 7.893.392.800 parametros totales segun los metadatos del Hub, y declara como modelo base `inclusionAI/Ling-3.0-tiny`.

El modelo esta especializado en tres frentes: control conversacional del sistema operativo mediante un stack de 11 herramientas de voz (Rift Voice OS, "modo Jarvis"), enrutado disciplinado de busquedas web en vivo y tareas de razonamiento, codigo y administracion de Linux. La model card indica que es un modelo MoE dedicado a texto, razonamiento, codigo y tool calling, y que delega las peticiones de imagen, capturas de pantalla y OCR al AI Gateway de AI-OS en lugar de intentar describir contenido visual.

Su relevancia practica radica en que combina tool calling de sistema con licencia MIT y un formato GGUF ejecutable localmente, lo que permite integrarlo en escritorios Linux sin depender de APIs en la nube. El repositorio es de reciente creacion (diciembre de 2026) y su adopcion publica es muy limitada (273 descargas y 1 like en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun la model card; detalles internos no disponibles |
| Parametros totales | 7.893.392.800 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_L (formato K-quant de llama.cpp) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Modelo base | inclusionAI/Ling-3.0-tiny |
| Tamano del repositorio | 10,0 GB |
| Autoestima/ajuste declarado | SFT y DPO (version V7) |

## Arquitectura y entrenamiento

La model card describe Electra-Mini como un modelo MoE dedicado a texto, razonamiento, codigo y tool calling, distribuido en cuantizacion Q4_K_L. El modelo deriva de `inclusionAI/Ling-3.0-tiny`, sobre el que MakuluLinux aplica un ajuste propietario en su version V7. No se publican datos sobre el numero de expertos, la dimension oculta, el regimen de atencion ni la longitud de contexto entrenada.

El proceso de alineamiento declarado combina SFT (supervised fine-tuning) y DPO (direct preference optimization) sobre cuatro ambitos: habilidades de AI-OS, administracion de sistemas Linux, programacion ejecutable en Python y recuperacion agentica ante errores (menciona explicitamente la recuperacion cuando el codigo de salida es distinto de cero). Ademas, el modelo esta entrenado sobre el stack completo de 11 herramientas de Rift Voice OS (`window_control`, `launch_app`, `find_files`, `run_rift_action`, inspeccion y clic/escritura de widgets via AT-SPI2, `keyboard_input`, `system_control`, `screen_visual_action` y `run_shell_command` con proteccion frente a comandos destructivos), con narraciones habladas de progreso mediante `say` y respuestas de una o dos frases.

La model card tambien menciona un enrutado "disciplinado" de `web_search(query)` para hechos en vivo cuando hay conectividad, con negativa explicita cuando se esta sin conexion, y una delegacion limpia de imagenes, capturas y OCR al AI Gateway de AI-OS. No se especifican volumen de tokens de entrenamiento, composicion del corpus ni detalles de la funcion de perdida.

## Capacidades

- Generacion de texto, razonamiento y programacion (Python ejecutable) segun la model card.
- Tool calling nativo en el stack de Voice OS: control de ventanas, lanzamiento de aplicaciones, busqueda de archivos, acciones Rift, interaccion con widgets via AT-SPI2, entrada de teclado, control del sistema y acciones visuales de pantalla.
- Ejecucion de comandos de shell con proteccion declarada frente a comandos destructivos.
- Enrutado de busqueda web en vivo con `web_search(query)` y negativa cuando se esta sin conexion.
- Narracion hablada de progreso mediante `say` y respuestas concisas de 1-2 frases para uso por voz.
- Razonamiento agentico multi-paso con recuperacion ante codigos de salida distintos de cero.
- Auto-comprobacion de aritmetica de varios pasos (declarado en la model card).
- Administracion de sistemas Linux dentro del contexto de AI-OS.
- Delegacion de vision y OCR al AI Gateway de AI-OS (el modelo no procesa imagenes por si mismo, segun la model card).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de escritorio por voz ("modo Jarvis"): el modelo gestiona peticiones habladas de control del escritorio Linux (abrir aplicaciones, mover ventanas, introducir texto) gracias a su ajuste especifico sobre las 11 herramientas de Rift Voice OS y a sus respuestas breves de 1-2 frases, adecuadas para sintesis de voz.
- Automatizacion de tareas administrativas en Linux: invocar comandos de shell y acciones del sistema con proteccion frente a comandos destructivos, util en escritorios gestionados donde se quiere limitar el radio de dano de acciones agenticas.
- Integracion de busqueda web en asistentes offline-first: cuando hay conexion, el modelo enruta las consultas de hechos actuales a `web_search`, y cuando no la hay rechaza la peticion en lugar de alucinar, un comportamiento adecuado para entornos con conectividad intermitente.
- Generacion y ejecucion de scripts Python en flujos agenticos: con soporte de salida ejecutable y bucle de recuperacion ante codigos de salida distintos de cero, encaja en tareas donde el modelo lanza codigo, comprueba el resultado y corrige.
- Orquestacion de acciones visuales sin carga de vision local: el modelo delega las peticiones de captura, OCR o descripcion de pantalla al AI Gateway, por lo que puede actuar como capa de enrutado en clientes ligeros que no quieren cargar un VLM en local.
- Prototipado de agentes de escritorio con tool calling: al estar bajo licencia MIT y en formato GGUF, permite a desarrolladores probar stacks de herramientas propias inspirados en el esquema de Rift Voice OS sin coste de licencia.
- Enrutado de peticiones mixtas texto/imagen en un entorno de escritorio: el modelo decide cuando una peticion corresponde a una accion local y cuando debe enviarse al AI Gateway, comportamiento declarado en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye metricas numericas (MMLU, HumanEval, GSM8K ni equivalentes) ni comparativas cuantitativas frente a modelos base o de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 10,0 GB en cuantizacion Q4_K_L, por lo que la carga completa del archivo ronda los 10 GB de VRAM o memoria unificada, mas margen para la cache KV (la longitud de contexto no esta disponible).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, encajaria en GPUs con al menos 12-16 GB de VRAM, aunque el autor no publica requisitos especificos ni datos de latencia.
- Viabilidad en GPU de consumo: razonable en GPUs de gama alta con >=12 GB de VRAM por el tamano de la cuantizacion, sin confirmacion del autor.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp y con servidores que cargan GGUF (por ejemplo, Ollama y variantes de llama-server); vLLM y TGI no estan confirmados por el autor para este artefacto. Los tags del repositorio incluyen `endpoints_compatible`, lo que sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo (benchmarks, contexto, parametros activos) ni de comparativas publicadas por el autor. La tabla siguiente recoge solo los datos verificables del artefacto y del modelo base declarado, marcando como "no disponible" los campos sin informacion.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmark |
|---|---|---|---|---|---|
| Electra-Mini V7 Q4_K_L (este modelo) | 7.893.392.800 totales (activos no disponibles) | no disponible | MIT | GGUF (Q4_K_L) | no disponible |
| inclusionAI/Ling-3.0-tiny (modelo base) | no disponible en la informacion proporcionada | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible |
| Alternativa A de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa B de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no publica analisis de sesgo ni evaluaciones de seguridad.
- Riesgo de alucinacion: la model card afirma que el modelo delega imagenes y OCR al AI Gateway sin inventar contenido, pero no se aportan evaluaciones independientes. En tareas de hechos actuales fuera de `web_search` el riesgo no esta medido.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada y los idiomas soportados figuran como "no disponibles" en los metadatos; la especializacion de las herramientas y la narracion hablada estan orientadas a un stack propio de MakuluLinux.
- Dependencia del ecosistema AI-OS/Rift: las capacidades de tool calling de sistema presuponen la existencia de las 11 herramientas, AT-SPI2 y el AI Gateway; fuera de ese entorno el modelo pierde buena parte de su valor diferencial.
- Licencia: MIT, permisiva para uso comercial y modificacion segun la propia etiqueta de licencia del repositorio; no obstante, la model card no detalla obligaciones adicionales sobre el modelo base `inclusionAI/Ling-3.0-tiny`, cuya licencia no aparece en la informacion proporcionada.
- Ejecucion de comandos de shell: aunque la model card menciona proteccion frente a comandos destructivos, cualquier despliegue en produccion deberia aplicar permisos minimos, contenedores o listas de comandos permitidos como segunda capa de defensa.
- Madurez del artefacto: 273 descargas y 1 like; la version actual es V7, lo que indica iteraciones frecuentes y posibles cambios de comportamiento entre versiones sin changelog publico.
- Datos incompletos para evaluacion: sin benchmarks, sin parametros activos, sin contexto y sin requisitos de hardware publicados, no es posible una comparativa rigurosa frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/raymerjacque/Electra-Mini-Q4_K_L-GGUF
- Modelo base (referenciado por el autor): https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Sitio de MakuluLinux: https://www.makululinux.com
- Patreon: https://www.patreon.com/makululinux
- Discord: https://discord.gg/makululinux
- YouTube: https://www.youtube.com/c/MakuluLinux
- Telegram: https://t.me/makululinux
