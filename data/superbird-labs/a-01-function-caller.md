# superbird-labs/a-01-function-caller

## Resumen

A-01 Function Caller es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por superbird-labs, especializado en convertir peticiones de voz o texto en lenguaje natural (orientadas a acciones de telefono movil) en llamadas a funciones exactas, con todos los nombres de funcion y argumentos en el orden correcto. El modelo resuelve un problema concreto: los modelos pequenos tienden a ejecutar solo la primera accion de un comando compuesto ("enciende la linterna y muestra el mapa"), mientras que este adaptador aprende a completar la totalidad de la peticion.

La relevancia del modelo radica en su orientacion a despliegue on-device: con solo 0.8B parametros y una arquitectura hibrida de 24 capas, esta pensado para ejecutarse en un telefono sin necesidad de ida y vuelta al servidor. El adaptador se entreno mediante GRPO (Group Relative Policy Optimization) con LoRA de rango 16 sobre el dataset google/mobile-actions, en 20 pasos de entrenamiento en una unica GPU L40S en aproximadamente 60 minutos.

El modelo mejora el exact match del 74.2% del base al 85.3% en el split de evaluacion completo de 961 peticiones. Es un modelo de un solo proposito: cubre siete herramientas (linterna, ajustes de wi-fi, calendario, mapa, correo, contactos y alguna mas) y esta disenado para integrarse como capa de comandos de voz en aplicaciones moviles o sistemas de hogar inteligente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Qwen3.5 (DA-24): 24 capas en ritmo 3:1, 18 capas gated DeltaNet + 6 capas de atencion completa, anchura 1024 |
| Parametros totales | 0.8B (modelo base Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3.5-0.8B |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura hibrida denominada DA-24, compuesta por 24 capas con un ritmo 3:1: 18 capas de gated DeltaNet (memoria de ejecucion rapida) y 6 capas de atencion completa (la "mirada profunda"). La anchura de las capas es de 1024. Esta combinacion busca eficiencia en inferencia manteniendo capacidad de atencion global en puntos clave.

El adaptador se entreno con GRPO (reinforcement learning) usando LoRA de rango 16, con 32 peticiones por paso y 8 rollouts por peticion, respuestas de hasta 256 tokens y modo thinking desactivado. El entrenamiento se realizo en 20 pasos sobre una unica GPU L40S durante aproximadamente 60 minutos. La funcion de recompensa es la regla de exact match de Google: cada nombre de funcion y cada argumento, en orden, o cero. El dataset de entrenamiento fue google/mobile-actions (cc-by-4.0) con 8.693 peticiones. El motor de entrenamiento fue surogate, de codigo abierto (Apache-2.0), y todo el kit (configuraciones, entorno, recompensa, tutorial) esta publicado.

## Capacidades

- Generacion de llamadas a funciones (function calling) a partir de peticiones en lenguaje natural, con nombres de funcion y argumentos exactos en orden.
- Ejecucion de comandos compuestos de multiples acciones ("haz x y luego y"), completando ambas partes.
- Cobertura de siete herramientas del dataset: linterna, ajustes de wi-fi, calendario, mapa, correo, contactos y otras.
- Extraccion de entidades y lugares en argumentos (por ejemplo, incluir la ubicacion "in Brooklyn" en una busqueda de mapa).
- Integracion con `apply_chat_template` pasando las herramientas mediante `tools=` y con `enable_thinking=False`.
- Capacidad de reentrenamiento sobre una lista de funciones propia (el kit de entrenamiento es abierto).
- Generacion de texto de proposito general (heredada del base), aunque el adaptador esta especializado en function calling.

## Casos de uso

- Capa de comandos de voz on-device: el modelo recibe la transcripcion de voz (speech-to-text) y emite las llamadas a funciones sin ida y vuelta al servidor. Su tamano de 0.8B y su arquitectura hibrida lo hacen apto para ejecutarse en un telefono.
- Hogar inteligente y automatizacion de intents: reentrenando el adaptador sobre la lista de funciones del dispositivo (luces, termostato, persianas), se obtiene un parser de comandos con la misma receta GRPO.
- Asistentes moviles multi-accion: gestion de peticiones compuestas como "enciende la linterna y muestra la biblioteca en el mapa", donde el base fallaba al ejecutar solo la primera accion.
- Integracion en pipelines de CI/CD para validacion de function calling: el adaptador sirve como referencia para comprobar que las llamadas generadas por otros modelos respetan nombres y argumentos exactos.
- Prototipado rapido de agentes de intenciones: al ser un adaptador PEFT sobre un base pequeno, permite iterar con bajo coste de computo (entrenamiento en una L40S en ~60 min).
- Evaluacion de robustez de parsers de comandos: el modelo y su split de 961 peticiones permiten medir exact match de forma estricta en sistemas de voz.
- Educacion e investigacion en RL para modelos pequenos: el kit abierto (configuraciones, entorno, recompensa) sirve para reproducir el entrenamiento y estudiar el efecto de GRPO en modelos de 0.8B.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Modelo / checkpoint | Exact match (961 peticiones held-out) |
|---|---|
| Base Qwen3.5-0.8B | 74.2% |
| A-01 (step 20) | 85.3% |
| Step 40 (entrenamiento mas largo) | 83.8% |

Comprobacion externa con `transformers` + `peft` sobre las primeras 48 peticiones held-out: base 72.9% → 89.6% (8 corregidas, 0 rotas). Decodificacion greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo de 0.8B en bfloat16, la huella de pesos es de aproximadamente 1.6 GB, mas overhead de activaciones y KV cache.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA L40S. Para inferencia, cualquier GPU con al menos ~2-4 GB de VRAM libre es suficiente en bfloat16; en cuantizacion de 4 bits cabe en GPUs consumer de gama baja.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, especialmente con cuantizacion.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador sobre el base), `surogate serve` con el adaptador cargado en runtime. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| A-01 Function Caller | 0.8B (base) + LoRA | No disponible | 85.3% exact match (mobile-actions) | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0.8B | No disponible | 74.2% exact match (mobile-actions) | No disponible en la informacion | Hugging Face |
| L-01 Document Extractor (superbird-labs) | No disponible | No disponible | 87.8% (tarea distinta: extraccion a JSON) | No disponible | Hugging Face |
| A-02 Database Agent (superbird-labs) | No disponible | No disponible | 81.5% (tarea distinta: consultas a BD via MCP) | No disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de la misma categoria (function calling en 0.8B) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre las siete herramientas del dataset google/mobile-actions; una herramienta nueva requiere nuevas filas de entrenamiento.
- Las fechas son relativas a la fecha del system prompt del dataset; fuera de ese contexto pueden ser incorrectas.
- El exact match es estricto: una palabra extra en un argumento cuenta como error, lo que puede infravalorar la calidad percibida en uso real.
- Resultados basados en una sola ejecucion y una sola semilla; no hay validacion multi-semilla.
- Entrenamiento mas largo no mejoro el resultado (step 40: 83.8% frente a step 20: 85.3%).
- Idioma limitado al ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion en argumentos no presentes en la peticion o en herramientas fuera del conjunto entrenado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- No se documentan sesgos especificos; al derivar de un base entrenado con datos web, puede heredar sesgos de este.
- El adaptador requiere cargar el modelo base; no es un modelo autonomo en safetensors unico.

## Enlaces

- Hugging Face: https://huggingface.co/superbird-labs/a-01-function-caller
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/google/mobile-actions
- Motor surogate: https://github.com/invergent-ai/surogate
- Kit de entrenamiento (phone): https://docs.surogate.ai/engine/examples/kits/phone/
- Publicacion alternativa: https://huggingface.co/cetusian/mantix-0.8b
- Unidad L-01: https://huggingface.co/superbird-labs/l-01-document-extractor
- Unidad L-02: https://huggingface.co/superbird-labs/l-02-policy-guard
- Unidad L-42: https://huggingface.co/superbird-labs/l-42-galaxy-guide
- Unidad A-02: https://huggingface.co/superbird-labs/a-02-database-agent
- Unidad A-03: https://huggingface.co/superbird-labs/a-03-solver
- Organizacion: https://huggingface.co/superbird-labs
