# sebast242/Agent-Venus-35BA3B-Q5-K-M-STRATA

## Resumen

Agent-Venus-35BA3B-Q5-K-M-STRATA es un paquete de despliegue local (kit) publicado por el usuario sebast242 que empaqueta el modelo Agent-Venus-35BA3B de inclusionAI en cuantizacion Q5_K_M (GGUF, conversion de bartowski) y lo adapta al runtime Strata 0.2.44 para Windows. El modelo base es un MoE de 35.000 millones de parametros totales con 3.000 millones activos por token, orientado a agentes, uso de herramientas (tool calling) y conversaciones largas, con una ventana de contexto de partida de 133.120 tokens y KV cache en int8 en el perfil del kit.

La relevancia de esta ficha es practica: documenta una ruta concreta para ejecutar un modelo de 35B MoE en una GPU de consumo (RTX 5070 Ti de 16 GB) en Windows 11, con un servidor local compatible con la API OpenAI en `http://127.0.0.1:8199/v1`. El autor reporta en una captura de sesion real 65,7 tok/s de media de generacion, 103.190 tokens de contexto en uso y 15,2 GiB de VRAM.

Conviene subrayar que el kit es un artefacto de terceros, experimental y text-only: no incluye el proyector de vision ni las herramientas de control de escritorio del modelo upstream, y aplica una reconversion con perdida de doce proyecciones de expertos a Q8_0 para encajar en Strata. No es una publicacion oficial del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), tronco de 40 capas; bloque MTP excluido en la conversion del kit |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 133.120 tokens en el perfil de arranque del kit (KV cache int8); no se detalla la ventana maxima del modelo base |
| Tipos de cuantizacion | Q5_K_M (GGUF, conversion de bartowski); doce proyecciones de expertos reconvertidas a Q8_0 por el kit |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (pesos originales Q5_K_M de 41.774.162.080 bytes; la distribucion ZIP del kit no incluye los pesos) |

## Arquitectura y entrenamiento

El modelo base Agent-Venus-35BA3B, de inclusionAI, es una arquitectura de mezcla de expertos (MoE) con 35B de parametros totales y 3B activos por token. El kit de Strata normaliza las dimensiones singleton, prepara el tronco de 40 capas, excluye el bloque MTP y extrae la tabla PLE con verificacion a nivel de byte. Como Strata exige tipos coincidentes en las tensores gate/up, doce proyecciones de expertos se reconvierten a Q8_0; el autor advierte explicitamente de que esta adaptacion es con perdida y no equivale a la cuantizacion original sin cambios. El perfil de expertos parte de un estado neutro y aprende localmente.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El modelo upstream está entrenado para uso de ordenador basado en capturas de pantalla (computer use agent, CUA) y es multimodal; el kit de Strata para Windows, en cambio, es estrictamente text-only, no instala proyector de vision y recomienda mantener la opcion "Read images" desactivada. Tampoco se documentan innovaciones tecnicas adicionales del tronco, mas alla de la existencia de un bloque MTP que el kit descarta.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (perfil de arranque en High reasoning effort; el autor cita sesiones en XHigh).
- Uso de herramientas y function calling: el servidor Strata expone una API local compatible con `http://127.0.0.1:8199/v1`, pensada para integraciones con herramientas de agente.
- Conversaciones largas: ventana de arranque de 133.120 tokens con KV cache cuantizado a int8 y reutilizacion de prompt cache (en la captura de referencia se usaron 103.190 tokens de contexto).
- Escenarios de agente y razonamiento multi-paso, etiquetados por el autor como ai-agents y tool-use.
- Capacidades multilingues: no disponibles (el modelo card del kit esta en ingles y no lista idiomas del modelo base).
- Vision y control de escritorio: son capacidades del modelo upstream Agent-Venus, **no** del kit de Strata v1.0, que no instala el proyector multimodelo (existen proyectores F16 y BF16 en el repositorio GGUF de bartowski) ni expone las 19 definiciones de herramientas de escritorio de la skill oficial CUA.
- Etiquetas think de razonamiento: el autor indica que la sesion de referencia se ejecuto con XHigh reasoning, pero el kit no documenta el formato de esas etiquetas.

## Casos de uso

- Asistente de desarrollo local en Windows: con un servidor compatible con la API OpenAI en localhost, se puede conectar un editor o un asistente tipo CLI para generar y revisar codigo sin salir de la maquina, aprovechando que el MoE solo activa 3B de parametros por token.
- Agentes de automatizacion de tareas con tool calling: el modelo puede orquestar llamadas a herramientas definidas por el usuario (lectura de ficheros, consultas a APIs locales) en pasos encadenados; el propio kit sugiere usar un Workspace de pruebas separado para comandos de agente.
- Conversaciones de muy largo alcance con analisis de documentacion extensa: la ventana de 133.120 tokens permite cargar repositorios, manuales tecnicos o transcripciones completas en una sola sesion, con KV int8 para contener el consumo de VRAM.
- Evaluacion de modelos MoE en hardware de consumo: sirve como banco de pruebas para quien quiera medir latencia y throughput reales de un 35B/3B activos en una GPU de 16 GB antes de invertir en hardware de servidor.
- Razonamiento iterativo con esfuerzo configurable: al poder alternar entre High y XHigh reasoning effort, encaja en tareas de analisis de codigo, depuracion o planificacion multi-paso donde se acepta un coste mayor de tokens de razonamiento.
- Copiloto interno de documentacion tecnica: generacion de resumenes, changelogs y explicaciones de errores a partir de ficheros locales del proyecto, con la ventaja de que no hay trafico hacia servicios externos.
- Base para experimentos de personalizacion (expert profile): el kit aprende localmente un perfil de expertos que parte de un estado neutro, util para experimentar con adaptacion a dominios concretos sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es una captura de sesion real en una maquina de referencia, que el autor califica explicitamente de no ser un benchmark estandarizado ni una garantia para otras maquinas:

| Metrica observada (RTX 5070 Ti 16 GB, Windows 11) | Valor |
|---|---|
| Media de generacion por ejecucion del motor | 65,7 tok/s |
| Ultimas cinco peticiones (generacion) | 50,6 - 64,7 tok/s |
| Contexto de la ultima peticion | 103.190 / 133.120 tokens |
| VRAM en uso | 15,2 / 15,9 GiB |
| RAM del sistema en uso | 28,1 / 31,9 GiB |
| Ajuste de razonamiento en la captura | XHigh reasoning (perfil de arranque en High) |

## Requisitos de hardware

- VRAM estimada: con el Q5_K_M original y la reconversion parcial a Q8_0, el perfil de referencia consume 15,2 GiB de VRAM sobre una GPU de 16 GB, con KV int8 y 133.120 tokens de ventana configurados.
- GPU recomendadas: el kit esta validado por el autor en una RTX 5070 Ti de 16 GB; no hay datos publicados para A100, H100 u otras GPUs de datacenter. La configuracion de referencia exige una GPU consumer de gama alta con 16 GB o mas.
- RAM del sistema: 32 GB en la referencia (28,1 GiB en uso), por lo que se recomienda como minimo 32 GB para evitar intercambio a disco.
- Almacenamiento: unos 42,4 GB de descarga y 115 GiB de SSD libre durante la instalacion.
- Opciones de despliegue: el kit usa Strata 0.2.44 con Control 0.1.96 y un motor q4-lite CUDA 13 (0.1.94) en Windows 11; alternativamente se puede reutilizar el GGUF Q5_K_M original de bartowski con runtimes que admitan GGUF, aunque el kit no lo documenta. El arranque se hace con `START.cmd` o desde la UI de ShaetherLm (Settings, Connection, Strata), y existe `START.cmd --check` para validar el plan de arranque sin cargar la GPU.
- API local: `http://127.0.0.1:8199/v1`, con identificador de modelo `agent-venus-35ba3b-q5-k-m`.
- Latencia y throughput: 65,7 tok/s de media con reutilizacion sustancial de prompt cache; entre 50,6 y 64,7 tok/s en las cinco ultimas peticiones de la sesion de referencia. No hay datos de latencia por token ni de throughput en otras configuraciones de cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B (inclusionAI) | 35B totales / 3B activos, MoE | no disponible en la informacion | no disponible | no disponible | Hugging Face (modelo original) |
| Agent-Venus-35BA3B-GGUF (bartowski) | 35B totales / 3B activos, MoE | no disponible | no disponible | no disponible | Hugging Face, incluye proyectores F16/BF16 |
| Agent-Venus-35BA3B-Q5-K-M-STRATA (este kit) | 35B totales / 3B activos, MoE, Q5_K_M con 12 expertos en Q8_0 | 133.120 tokens en perfiles del kit | 65,7 tok/s en captura de sesion (RTX 5070 Ti) | no disponible | Paquete Windows en GitHub y espacio de verdad en Hugging Face |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto no oficial: es un kit experimental de la comunidad (sebast242) que modifica el Q5_K_M original; el autor declara que la reconversion de doce proyecciones de expertos a Q8_0 tiene perdida y que no es una publicacion oficial ni una cuantizacion sin cambios.
- Restricciones de vision y control de escritorio: el kit v1.0 es text-only; no instala proyector multimodal ni herramientas de escritorio, y el autor indica que estas capacidades del modelo upstream no se han validado en el kit. Debe mantenerse "Read images" desactivado.
- Licencia no disponible: no se indica la licencia del modelo base ni de la distribucion, por lo que no se puede confirmar el permiso de uso comercial.
- Idiomas no disponibles: no se documenta el soporte multilingue del modelo; el kit y su guia estan solo en ingles y frances.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad, tasas de alucinacion ni benchmarks estandarizados para este modelo.
- Rendimiento no extrapolable: las cifras de 65,7 tok/s provienen de una unica sesion con XHigh reasoning y reutilizacion alta de prompt cache en una maquina concreta; no son una garantia para otro hardware.
- Requisitos de instalacion elevados: 42,4 GB de descarga y 115 GiB de SSD libre; la instalacion no arranca la inferencia y precisa verificar sumas SHA-256.
- Integridad de los pesos: el GGUF original esperado mide 41.774.162.080 bytes y tiene SHA-256 `8850629d285f40015131b6c8365755263384cda1481cb8ad1a88c086b0b1c46f`; conviene comprobarlo antes de instalar.
- Conflictos de puerto y servidores: hay que elegir un solo metodo de arranque y detener otros servidores Strata locales antes de iniciar el kit.
- Datos del perfil de expertos: el perfil parte de un estado neutro y aprende localmente, lo que introduce variabilidad entre instalaciones y no esta documentado ni evaluado.
- Uso de agentes: el propio autor recomienda un Workspace de pruebas separado para comandos de agente, por el riesgo de ejecucion de acciones no deseadas.

## Enlaces

- Hugging Face del kit: https://huggingface.co/sebast242/Agent-Venus-35BA3B-Q5-K-M-STRATA
- Guia de instalacion del kit para Windows (GitHub): https://github.com/sebast242-creator/Agent-Venus-35BA3B-Q5-K-M-Strata-for-Windows
- Release de ShaetherLm 1.7.0 y kit: https://github.com/sebast242-creator/ShaetherLm/releases/tag/1.7.0
- Suma SHA-256 del ZIP del kit: https://github.com/sebast242-creator/ShaetherLm/releases/download/1.7.0/ShaetherLm_Strata_Agent-Venus-35BA3B-Q5_K_M_Windows_Kit_v1.0.zip.sha
- Workspace de demostracion: https://huggingface.co/spaces/sebast242/ShaetherLm
- Modelo original Agent-Venus-35BA3B (inclusionAI): https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- GGUF de bartowski, proyector de vision F16: https://huggingface.co/bartowski/Agent-Venus-35BA3B-GGUF/blob/c851f85043b1b617f42638578c31ad9e7c210896/mmproj-Agent-Venus-35BA3B-f16.gguf
- GGUF de bartowski, proyector de vision BF16: https://huggingface.co/bartowski/Agent-Venus-35BA3B-GGUF/blob/c851f85043b1b617f42638578c31ad9e7c210896/mmproj-Agent-Venus-35BA3B-bf16.gguf
- Skill CUA oficial del modelo upstream: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Definiciones de herramientas de escritorio (osworld-verified): https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/osworld-verified/tools.json
- Guia ilustrada en ingles de ShaetherLm: https://github.com/sebast242-creator/ShaetherLm/blob/main/ShaetherLm_V1.7.0_Guide_EN.pdf
- Guia en frances de ShaetherLm: https://github.com/sebast242-creator/ShaetherLm/blob/main/ShaetherLm_V1.7.0_Guide_FR.pdf
