# NukeTorch/Muse-Glimmer-1.5-30B-INT4

## Resumen

NukeTorch/Muse-Glimmer-1.5-30B-INT4 es un paquete de despliegue local para Apple silicon que sirve los pesos INT4 (4 bits) del modelo Muse Glimmer 1.5 30B de Meta. No se trata de un modelo entrenado por NukeTorch, sino de una edicion (Glimmer Edition 1.0) que incluye un servidor de inferencia nativo para macOS con backend Metal, compatible con las APIs de OpenAI y Anthropic, y orientado a agentes de programacion como Claude Code u OpenCode.

El modelo base es un transformer de 30.000 millones de parametros en cuantizacion INT4 de 4 bits, con una ventana de contexto declarada de hasta 1 millon de tokens (limitada por la memoria disponible en la maquina). Incorpora un modelo auxiliar de borrador (draft model) que emplea el metodo DFlash-2 de Inco, lo que sugiere decodificacion especulativa para acelerar la generacion. El autor reporta entre 128 y 275 tokens por segundo en un M5 Max con GPU de 40 nucleos y 64 GB de memoria unificada.

La relevancia actual del paquete es practica: permite ejecutar un modelo de 30B en cuantizacion 4 bits de forma privada en un Mac con Apple silicon, con soporte de tool calling, streaming, peticiones concurrentes y niveles de esfuerzo de razonamiento. El repositorio de Hugging Face no contiene pesos (tamano 0.0 GB); los pesos se descargan de los repositorios de Meta y el motor se obtiene desde GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles); el paquete incluye un modelo draft con metodo DFlash-2 para decodificacion especulativa |
| Parametros totales | 30B (segun el nombre del modelo); parametros activos no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.000.000 de tokens, limitada por la memoria disponible del equipo |
| Tipos de cuantizacion | INT4 (4 bits), pesos oficiales de Meta |
| Idiomas soportados | no disponible |
| Licencia | Motor: NukeTorch License, Glimmer Edition (uso gratuito personal, educativo y para organizaciones con menos de 10 millones de USD de ingresos y menos de 250 personas; evaluacion de 30 dias para el resto). Servidor y cliente: Apache 2.0. Modelo base Muse Glimmer 1.5: Apache 2.0 (Meta) |
| Formato de pesos | Pesos INT4 de Meta descargados via `hf download` (formato exacto no disponible) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo Muse Glimmer 1.5 30B mas alla de que es un transformer de 30B parametros en cuantizacion INT4. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable del paquete es el uso de un modelo borrador (`Muse-Glimmer-1.5-30B-INT4-assistant`) basado en el metodo DFlash-2 de Inco, que habilita decodificacion especulativa para aumentar el throughput en Apple silicon. El servidor implementa reutilizacion de prefijos en conversaciones largas ("remembers earlier prompts: a long conversation is not read again at every turn"), niveles de esfuerzo de razonamiento (`reasoning_effort` con valores low, medium, high y xhigh, siendo xhigh el predeterminado) y los parametros de muestreo recomendados por Meta: temperature 1.0, top_p 0.95 y top_k 64.

## Capacidades

- Generacion de texto y codigo en un servidor local para macOS con Apple silicon.
- Tool calling / function calling, con streaming y gestion de varias peticiones concurrentes (8 por defecto, configurable con `--lanes`).
- Integracion con agentes de programacion: compatibilidad con Claude Code (via API de Anthropic en `/v1/messages`) y OpenCode (via API compatible con OpenAI).
- Niveles de razonamiento configurables mediante `reasoning_effort` (low, medium, high, xhigh).
- Contexto extenso de hasta 1M tokens, sujeto a la memoria disponible.
- Reutilizacion de prefijos para conversaciones multi-turno largas.
- Ejecucion completamente local y privada en el Mac del usuario.
- API compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/responses`, `/v1/models`) y con Anthropic (`/v1/messages`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de programacion local con Claude Code: el servidor expone `/v1/messages` y se conecta configurando `ANTHROPIC_BASE_URL` y `ANTHROPIC_MODEL=Muse-Glimmer-1.5-30B`. El modelo maneja tool calling y contexto largo, adecuado para tareas de edicion de codigo en repositorios.
- Agente de codigo con OpenCode: la configuracion de `opencode.json` con `@ai-sdk/openai-compatible` apuntando a `http://127.0.0.1:8080/v1` permite usar el modelo como backend de un agente de programacion en la maquina local.
- Generacion de codigo en pipelines de desarrollo: la API compatible con OpenAI permite sustituir llamadas a la nube por el endpoint local en scripts de generacion de tests, revisión o refactorizacion, con privacidad total del codigo.
- Atencion al cliente o chat multi-turno con contexto largo: la reutilizacion de prefijos y la ventana de hasta 1M tokens permiten mantener conversaciones extensas sin releer todo el historial en cada turno.
- Servidor de inferencia compartido en red local: con `--lanes 16` y `--port`, el servidor puede atender hasta 16 peticiones simultaneas desde otros equipos de la red local, util en entornos de desarrollo en equipo.
- Evaluacion y prototipado de agentes con tool calling: el soporte de `reasoning_effort` (low a xhigh) permite ajustar el coste computacional frente a la calidad del razonamiento en tareas de varios pasos.
- Procesamiento de documentos extensos: el contexto de hasta 1M tokens, limitado por la memoria (se recomienda 48 GB o mas), permite analizar codigo o documentacion de gran tamano en una sola peticion.

## Benchmarks y rendimiento

La model card publica un benchmark de velocidad (no de calidad) sobre 40 tareas de programacion en un M5 Max (GPU de 40 nucleos, 64 GB), un usuario, con thinking activado y temperature 1.0, midiendo tokens por segundo desde el primer al ultimo token:

| Tarea (tokens/s promedio) | NukeTorch Glimmer Edition 1.0 | Splash 1.9.1 | oMLX 0.8.8 | muse-inference 0.1.0rc7 |
|---|---:|---:|---:|---:|
| Tareas cortas de codigo | 160,8 | 133,4 | 97,7 | 84,1 |
| Correccion de codigo | 185,4 | 156,5 | 107,0 | 76,1 |
| Trabajo de agente con herramientas | 204,0 | 157,2 | 102,1 | 91,1 |
| Programas largos | 159,0 | 131,2 | 90,1 | 64,4 |
| Media de las 40 tareas | 177,3 | 144,6 | 99,2 | 78,9 |

Notas del benchmark: todos los motores resolvieron todas las tareas; NukeTorch, Splash y oMLX ejecutaron cada tarea dos veces y muse-inference una vez; oMLX uso sus propios pesos oQ4e. El rango declarado en el texto es de 128 a 275 tokens por segundo en M5 Max. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: minimo 36 GB de memoria unificada para conversaciones cortas; se recomienda 48 GB o mas.
- Disco: aproximadamente 18 GB para el modelo (mas el modelo borrador `Muse-Glimmer-1.5-30B-INT4-assistant`).
- Sistema: Mac con Apple silicon y macOS 27.2 o posterior; probado en M5 Max y M4 Max.
- GPU recomendadas: Apple M5 Max (GPU de 40 nucleos, 64 GB) y M4 Max; no se documentan requisitos para otros chips.
- No es compatible con GPU NVIDIA ni AMD: el backend es Metal y el paquete esta disenado exclusivamente para Apple silicon.
- Despliegue: servidor propio `nuketorch-server` (incluido en el paquete, con cliente Python via SDK de OpenAI); no consta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Opciones del servidor: `--port`, `--max-context`, `--lanes` (peticiones concurrentes, 8 por defecto) y `--max-memory` (limite en GB para impedir el arranque si el modelo cargado lo supera).
- Latencia y throughput: 177,3 tokens/s de media en las 40 tareas del benchmark en M5 Max; rango de 128 a 275 tokens/s segun la tarea.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de 30B en cuantizacion INT4 para Apple silicon en la informacion proporcionada. La unica comparativa disponible es entre motores de inferencia ejecutando el mismo modelo (ver tabla de la seccion de benchmarks):

| Aspecto | NukeTorch Glimmer Edition 1.0 | Splash 1.9.1 | oMLX 0.8.8 | muse-inference 0.1.0rc7 |
|---|---|---|---|---|
| Media de tokens/s (40 tareas) | 177,3 | 144,6 | 99,2 | 78,9 |
| Pesos usados | INT4 de Meta | INT4 de Meta | oQ4e propios | INT4 de Meta |
| Licencia del motor | NukeTorch Glimmer Edition | no disponible | no disponible | Meta (muse-inference) |

No se han encontrado comparativas con modelos alternativos de la misma categoria (mismo tamano o misma tarea) en la informacion disponible.

## Limitaciones y advertencias

- El repositorio de Hugging Face tiene 0.0 GB: no contiene pesos, solo la model card y enlaces. Los pesos deben descargarse de los repositorios de Meta y el motor desde GitHub.
- La licencia del motor (NukeTorch License, Glimmer Edition) restringe el uso comercial a organizaciones con menos de 10 millones de USD de ingresos y menos de 250 personas; el resto solo dispone de 30 dias de evaluacion. Para uso comercial es necesario contactar con NukeTorch.
- El paquete solo funciona en Apple silicon con macOS 27.2 o posterior; no hay soporte para Linux, Windows ni GPUs NVIDIA.
- El contexto de 1M tokens es teorico: el limite real depende de la memoria disponible y de `--max-context`.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion del modelo base.
- No se han publicado benchmarks de calidad (razonamiento, codigo, matematicas) en la informacion disponible; solo datos de velocidad.
- El modelo borrador DFlash-2 es de Inco y su licencia no se detalla en la model card.
- NukeTorch no esta afiliada a Meta; el modelo base Muse Glimmer 1.5 es de Meta bajo Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/NukeTorch/Muse-Glimmer-1.5-30B-INT4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo borrador: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Repositorio GitHub del motor: https://github.com/NukeTorch/Muse-Glimmer-1.5-30B-INT4
- Informe completo del benchmark: benchmark/glimmer15_30b_M5.pdf (en el repositorio)
- Prompts del benchmark: benchmark/standard_bench_40_prompts.md (en el repositorio)
- Metodo DFlash-2 de Inco: https://inco.ai/blog/dflash2
- Contacto para licencia comercial: contact@nuketorch.ai
