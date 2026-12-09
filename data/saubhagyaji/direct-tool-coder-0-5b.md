# Saubhagyaji/direct-tool-coder-0.5b

## Resumen

Direct Tool Coder 0.5B es un ajuste fino experimental del modelo Qwen2.5-Coder-0.5B-Instruct, publicado por el usuario Saubhagyaji en Hugging Face. Su proposito es generar codigo y, ademas, proponer una unica peticion de herramienta en formato JSON por turno, pensada para ser validada y ejecutada por una aplicacion externa. No es un agente autonomo ni un modelo de proposito general: es un componente especializado dentro de un pipeline de navegacion de documentacion y lectura de ficheros de workspace.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only) con 494.032.768 parametros, una ventana de contexto heredada del modelo base y licencia Apache-2.0. Se distribuye como checkpoint fusionado en safetensors, sin adaptador separado, lo que simplifica su carga con transformers y su integracion en servidores compatibles con text-generation-inference.

Su relevancia es acotada pero concreta: demuestra que un modelo de 0,5B puede reproducir llamadas de herramienta de un solo paso con alta fidelidad en pruebas sinteticas pequenas (34 de 36 llamadas exactas tras recarga offline), lo que lo convierte en un banco de pruebas util para estudiar tool calling de bajo coste y para integrarlo en entornos controlados donde la seguridad la impone el cliente y no el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-Coder-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (repo en safetensors sin variantes GGUF publicadas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint fusionado) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 494 millones de parametros, obtenido mediante ajuste fino de bajo rango (low-rank fine-tuning) sobre Qwen2.5-Coder-0.5B-Instruct y posterior fusion de las actualizaciones en un unico checkpoint de safetensors. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card indica unicamente que el entrenamiento y la evaluacion emplearon ejemplos sinteticos de codigo y de peticiones de herramienta.

La innovacion funcional no esta en la arquitectura sino en el formato de salida: el modelo emite como maximo una peticion JSON de herramienta por turno, alineada con un contrato externo (`tool_contract.json`) que define el system prompt, los campos de entrada y el esquema de salida. Las acciones cubiertas incluyen navegacion de documentacion aprobada, seleccion de enlaces, lectura de paginas, listado y lectura de ficheros de workspace y comprobaciones con nombre. El checkpoint no ejecuta herramientas ni controla el escritorio: la validacion contra allowlists y el estado de la pagina recae en la aplicacion cliente.

## Capacidades

- Generacion de codigo, heredada del modelo base Qwen2.5-Coder-0.5B-Instruct.
- Propuesta de una unica peticion de herramienta en JSON por turno, conforme a un contrato externo.
- Navegacion de documentacion aprobada: apertura de paginas, seguimiento de enlaces y lectura de contenido.
- Listado y lectura de ficheros de un workspace delimitado.
- Solicitud de comprobaciones con nombre (por ejemplo, verificacion de sintaxis).
- Capacidad de abstenerse y pedir aclaracion en lugar de actuar cuando la peticion no encaja en el contrato.
- Soporte de conversacion multi-turno dentro de los limites del modelo base.
- Capacidades multilingues limitadas al ingles segun la model card.
- No incluye vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de documentacion tecnica: el modelo recibe el estado de la pagina y propone abrir una URL aprobada, seguir un enlace o leer una seccion; el cliente valida la URL contra una allowlist antes de ejecutar la peticion, lo que reduce el riesgo de navegacion no deseada.
- Lectura guiada de ficheros de proyecto: en un entorno de desarrollo, el modelo solicita el listado de un directorio y la lectura de un fichero concreto, y el cliente limita el acceso a rutas previamente autorizadas.
- Verificacion de sintaxis en pipelines de CI: el modelo propone una comprobacion con nombre sobre un fichero modificado y el sistema de integracion continua decide si lanzar el linter o el compilador correspondiente.
- Prototipado de agentes de bajo coste: sirve como banco de pruebas para disenar contratos de herramientas y validar el comportamiento de un modelo pequeno antes de escalar a modelos mayores.
- Generacion de codigo asistida en entornos con recursos limitados: al tener menos de 500 millones de parametros, puede desplegarse en hardware modesto para autocompletar fragmentos o proponer parches acotados.
- Ensenanza e investigacion sobre tool calling: su tamano y su licencia permisiva permiten reproducir experimentos de ajuste fino y evaluar la fidelidad de llamadas de un solo paso en laboratorios con una sola GPU.
- Filtro de intenciones en asistentes conversacionales: el modelo puede clasificar una peticion del usuario en una accion del contrato o en una peticion de aclaracion, actuando como primera etapa de un sistema mayor.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las comprobaciones sinteticas de la model card, no benchmarks generales:

| Prueba | Resultado |
|---|---|
| Llamadas exactas de un paso tras recarga offline | 34 de 36 |
| Selecciones de clic en navegador | 8 de 8 |
| Otras llamadas positivas de herramienta | 20 de 20 |
| Razon esperada en ejemplos sin accion | 6 de 8 |
| Salidas sin accion que se parsearon como accion | 0 de 8 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card advierte explicitamente de que estas pruebas son sinteticas y de alcance reducido, no un benchmark de agentes.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB para los pesos (494 millones de parametros), mas el espacio de activaciones y cache KV segun la longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,5 GB para los pesos; en 4 bits, en torno a 0,3 GB, aunque no se publican variantes GGUF en el repositorio.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente en fp16; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores no presentan problemas. En entornos de servidor, A100 o H100 quedan sobredimensionadas para este tamano.
- Cabe en GPU consumer y en CPU con llama.cpp u Ollama si se generan conversiones GGUF a partir del checkpoint safetensors.
- Opciones de despliegue: transformers, text-generation-inference (el modelo declara compatibilidad con endpoints) y, previa conversion, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Direct Tool Coder 0.5B | 494 M | no disponible | Codigo y tool calling de un paso | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct | 494 M | no disponible | Codigo e instrucciones generales | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5 B | no disponible | Codigo e instrucciones generales | Apache-2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360 M | no disponible | Instrucciones generales | Apache-2.0 | Hugging Face |

La comparativa se limita a parametros, licencia y disponibilidad porque la informacion proporcionada no incluye resultados de benchmarks comparables entre estos modelos. Direct Tool Coder 0.5B se diferencia de su modelo base por el formato de salida orientado a un contrato de herramientas, no por una mejora medible en tareas generales de codigo.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como tal y advierte de que no se ha establecido un rendimiento equivalente a Codex ni codificacion a escala de repositorio.
- No ejecuta herramientas: cualquier peticion generada debe validarse contra allowlists y el estado de la pagina en el cliente; nunca debe otorgarse al modelo acceso sin restricciones a navegador, shell o sistema de ficheros.
- Riesgo de alucinacion en las peticiones de herramienta: aunque en las pruebas sinteticas ninguna salida sin accion se parseo como accion, el modelo puede proponer acciones no previstas o mal formadas en entradas fuera de distribucion.
- Evaluacion muy limitada: los resultados publicados (34 de 36, 8 de 8, 20 de 20, 6 de 8) proceden de pruebas sinteticas pequenas y no garantizan comportamiento en produccion.
- Idioma: solo se declara soporte de ingles, por lo que su uso en castellano no esta validado.
- Contexto: no se especifica la longitud de contexto efectiva del checkpoint, lo que impide planificar conversaciones largas con garantias.
- Sesgos: no se documentan sesgos conocidos; al derivar de un modelo base entrenado con datos web, es probable que herede sesgos de ese corpus, aunque no se cuantifican en la informacion disponible.
- Licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar la licencia y los informes del modelo base incluidos en el repositorio.
- Madurez del repositorio: cero descargas y cero likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saubhagyaji/direct-tool-coder-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
