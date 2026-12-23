# superbird-labs/a-01-function-caller

## Resumen

Deputy (publicado como `superbird-labs/a-01-function-caller`) es un adaptador LoRA de 0,8B de parametros construido sobre `Qwen/Qwen3.5-0.8B` por superbird labs. Su tarea es convertir una peticion en lenguaje natural procedente de un telefono ("enciende la linterna y muestrame la biblioteca en el mapa") en la secuencia exacta de llamadas a funciones, con nombres y argumentos en orden, sobre un conjunto cerrado de siete herramientas: linterna, ajustes de wifi, calendario, mapa, correo, contactos y creacion de eventos.

El modelo se entrena con GRPO (aprendizaje por refuerzo con politica de grupo) sobre el dataset `google/mobile-actions` (licencia CC-BY-4.0, 8.693 peticiones de entrenamiento) y se evalua sobre las 961 peticiones del split de evaluacion. El resultado declarado es un 85,3 % de exact match frente al 74,2 % del modelo base, con una mejora centrada en completar comandos de varios pasos, que es donde los modelos pequenos suelen truncar la salida.

Su relevancia practica es que demuestra que un adaptador de menos de mil millones de parametros, entrenado en una sola GPU L40S durante unos 60 minutos, puede resolver function calling con precision suficiente para ejecutarse en dispositivo, sin ida y vuelta al servidor. Los pesos, la receta completa (configuraciones, entorno, recompensa y walkthrough) y el prompt exacto son publicos bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3.5 hybrid: 24 capas en ritmo 3:1 (18 gated DeltaNet + 6 atencion completa), anchura 1024 |
| Parametros totales | 0,8B (modelo base Qwen3.5-0.8B); parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base admite cuantizacion estandar, pero no se documenta en la ficha) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 (`r16`) sobre `Qwen/Qwen3.5-0.8B`, un transformer hibrido de 24 capas y anchura 1024 que alterna 18 capas de gated DeltaNet (memoria de ejecucion rapida) con 6 capas de atencion completa. El entrenamiento se realiza con GRPO en 20 pasos sobre una L40S, con 32 peticiones por paso y 8 rollouts por peticion, respuestas de hasta 256 tokens y el modo de razonamiento desactivado (`thinking off`).

La recompensa es la regla de exact match del propio dataset: todos los nombres de funcion y todos los argumentos deben coincidir y aparecer en orden, o la recompensa es cero. No hay credito parcial. El checkpoint publicado es el paso 20; el paso 40 se evaluo y rindio peor (83,8 %), por lo que el autor recomienda no entrenar mas. La evaluacion se hizo con decodificacion greedy y el mismo prompt y presupuesto de tokens usados en entrenamiento. En una comprobacion externa con `transformers` + `peft` sobre las primeras 48 peticiones del conjunto de evaluacion, el resultado pasa de 72,9 % (base) a 89,6 %, sin fallos de formato.

## Capacidades

- Generacion de llamadas a funciones para un conjunto cerrado de siete herramientas: `turn_off_flashlight`, `open_wifi_settings`, `create_calendar_event`, `show_map`, `send_email`, `turn_on_flashlight` y `create_contact`.
- Resolucion de comandos compuestos de varios pasos ("haz x y luego y"), que es la mejora principal frente al modelo base.
- Extraccion de argumentos con contexto: el modelo incorpora la ubicacion mencionada en la consulta dentro del argumento `query` en lugar de descartarla.
- Soporte de tool calling mediante el parametro `tools=` de `apply_chat_template`, con el prompt de sistema exacto usado en entrenamiento.
- Modo de razonamiento desactivado (`enable_thinking=False`) de forma obligatoria en la receta.
- Capacidades multilingues: solo ingles.
- No dispone de vision, audio ni generacion de codigo general; su ambito es el function calling sobre el esquema de herramientas del dataset.

## Casos de uso

- Capa de comandos de voz en dispositivo: el modelo recibe la transcripcion de voz-a-texto y devuelve las llamadas a funciones sin conexion al servidor. Con 0,8B de parametros es viable ejecutarlo en un telefono y evita la latencia de red.
- Automatizacion del hogar y app intents: el mismo esquema se reentrena con la lista de funciones propia y unos miles de peticiones; el kit de entrenamiento (configuraciones, recompensa y walkthrough) es publico.
- Asistentes con comandos multi-paso: el modelo completa las dos mitades de una instruccion compuesta, algo que los callers pequenos suelen truncar. Sirve para flujos como "activa el wifi y crea un evento en el calendario".
- Enrutado de peticiones a APIs internas: dado un esquema de herramientas fijo, el modelo genera la llamada concreta con argumentos ordenados, util como primera capa de un pipeline de agentes con validacion posterior.
- Creacion de eventos y contactos desde texto libre: extrae fecha, asunto y destinatario de una frase en ingles y los coloca en los argumentos de `create_calendar_event` o `create_contact`.
- Busqueda en mapas a partir de lenguaje natural: construye el argumento `query` de `show_map` conservando la ubicacion mencionada en la peticion.
- Prototipado rapido de function calling: al ser un adaptador LoRA sobre un modelo base pequeno, permite iterar sobre el esquema de herramientas y la recompensa con una sola GPU en menos de una hora.

## Benchmarks y rendimiento

Resultados declarados por el autor (exact match sobre las 961 peticiones del split de evaluacion de `google/mobile-actions`, decodificacion greedy):

| Modelo / checkpoint | Exact match (961 peticiones) |
|---|---|
| Qwen3.5-0.8B base | 74,2 % |
| Deputy, paso 20 (publicado) | 85,3 % |
| Deputy, paso 40 | 83,8 % |

Comprobacion externa con `transformers` + `peft` sobre las primeras 48 peticiones del conjunto de evaluacion: base 72,9 % frente a 89,6 % del adaptador, sin fallos de formato. El autor indica que es una unica ejecucion con una sola semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. Como referencia, un modelo de 0,8B en bfloat16 ocupa aproximadamente 1,6 GB de pesos, mas la sobrecarga de activaciones y del adaptador LoRA.
- GPU recomendadas: el entrenamiento se realizo en una unica NVIDIA L40S durante unos 60 minutos. Para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: si, por el tamano del modelo base (0,8B); no se documentan modelos concretos de GPU de consumo.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador sobre el modelo base), y `surogate serve Qwen/Qwen3.5-0.8B` con el adaptador cargado en tiempo de ejecucion. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

El autor publica otros modelos de la misma familia, entrenados con la misma metodologia y sobre el mismo tipo de tarea (transformar una entrada en una salida estructurada), aunque no son function callers:

| Modelo | Tarea | Antes -> despues |
|---|---|---|
| Deputy (`superbird-labs/a-01-function-caller`) | peticion de telefono -> llamadas a funciones | 74,2 % -> 85,3 % |
| Tracker (`superbird-labs/tracker`) | documento -> JSON segun esquema | 67,6 % -> 87,8 % |
| Sheriff (`superbird-labs/sheriff`) | politica escrita + mensaje -> seguro / no seguro | 54,4 % -> 78,1 % |

No se dispone en la informacion proporcionada de comparativas con otros modelos de function calling de tamano similar (por ejemplo, variantes de 0,5B-1B con soporte de tool calling). No disponible.

## Limitaciones y advertencias

- Ambito cerrado de siete herramientas: cualquier herramienta nueva requiere filas de entrenamiento nuevas; el modelo no generaliza a esquemas no vistos.
- Las fechas son relativas a la fecha fija que aparece en el prompt de sistema del dataset (`2024-09-15T17:35:19`); usar otra fecha puede degradar la salida.
- El exact match es estricto: una palabra extra en un argumento cuenta como error. En produccion conviene validar y normalizar la salida antes de ejecutarla.
- Evaluacion con una sola ejecucion y una sola semilla; el paso 40 rindio peor que el paso 20, lo que indica que el entrenamiento adicional no ayuda.
- Solo ingles: no hay soporte documentado para otros idiomas.
- El prompt de sistema debe usarse palabra por palabra; los modelos pequenos son sensibles a variaciones del prompt.
- Riesgo de alucinacion de nombres de funcion o argumentos no presentes en el esquema; no se documenta una tasa de error especifica.
- Licencia Apache-2.0 en los pesos y en la receta, sin restricciones de uso comercial documentadas en la ficha.
- El modelo base `Qwen/Qwen3.5-0.8B` tiene su propia licencia, que debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbird-labs/a-01-function-caller
- Publicacion alternativa: https://huggingface.co/cetusian/mantix-0.8b
- Dataset: https://huggingface.co/datasets/google/mobile-actions
- Demo / ejecuciones reales: https://huggingface.co/spaces/cetusian/model-hangar
- Documentacion y receta completa: https://docs.superbirdlabs.com/models/a-01/
- Ejecucion offline: https://docs.superbirdlabs.com/models/a-01/#run-it
- Todos los modelos del autor: https://superbirdlabs.com/releases
- Modelos a medida para empresas: https://superbirdlabs.com/business
- Motor de entrenamiento surogate: https://github.com/invergent-ai/surogate
- Kit de entrenamiento (ejemplo telefono): https://docs.surogate.ai/engine/examples/kits/phone/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Tracker: https://huggingface.co/superbird-labs/tracker
- Sheriff: https://huggingface.co/superbird-labs/sheriff
