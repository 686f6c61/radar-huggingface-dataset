# samuli/juuei-0.8B-d3-lite

## Resumen

juuei-0.8B-d3-lite es un modelo de decisión finlandés de pequeno tamano (852.985.920 parametros) desarrollado por el autor samuli. No es un modelo generativo al uso: recibe un *estado* (un caso, documento o registro) y una o varias *preguntas tipadas* sobre el —`choice` (elegir entre opciones), `noul` (si/no) o `score` (nivel en una escala ordenada)— y devuelve una probabilidad para cada opcion sin generar texto. Esta disenado para clasificacion y extraccion de caracteristicas en el ambito de la administracion publica finlandesa.

El modelo parte de vLLM-SR d3-lite (a su vez basado en Qwen3.5-0.8B) y se ha afinado sobre decisiones tipadas finlandesas de disponibilidad publica. Su propuesta de valor es la ligereza y la servibilidad: funciona en vLLM y llama.cpp con un endpoint dedicado `POST /v1/systemone`, y tambien con `AutoModel` de transformers, sin necesidad de un runtime especial. Es el hermano ligero de juuei-E2B-gemma4, claramente menos preciso pero mucho mas facil de desplegar, incluso en CPU.

Es relevante porque ofrece un patron de "modelo de sistema uno" (respuesta rapida, sin cadena de razonamiento) para tareas de clasificacion estructurada con contexto largo (hasta 16.384 tokens segun los ejemplos de despliegue) y con salida probabilistica calibrada, algo poco comun en modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B via vLLM-SR d3-lite); requiere `trust_remote_code` |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (segun `--max-model-len 16384` y `-c 16384` en los ejemplos) |
| Tipos de cuantizacion | bf16; GGUF q8_0 (8 bits); otros no disponibles |
| Idiomas soportados | finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF (convertible con `convert_hf_to_gguf.py`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de vLLM-SR d3-lite, que a su vez se construye sobre Qwen3.5-0.8B. La arquitectura es un transformer de aproximadamente 0,85 mil millones de parametros con soporte de kernels de atencion lineal opcionales (`flash-linear-attention`). La innovacion principal no esta en la arquitectura sino en la interfaz: el modelo expone un metodo `system_one(state, questions)` que procesa preguntas tipadas y emite distribuciones de probabilidad por opcion, en lugar de tokens de texto.

El entrenamiento se realizo sobre decisiones tipadas finlandesas de disponibilidad publica, con relacion `base_model_relation: finetune`. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La evaluacion se hace sobre casos retenidos de tipos de decision entrenados (test, 25.641 filas en 116 familias) y sobre 50 tipos de decision nunca vistos (test_unseen, 11.201 filas).

## Capacidades

- Clasificacion zero-shot con preguntas tipadas: `choice` (una entre varias opciones), `noul` (si/no) y `score` (nivel en escala ordenada).
- Salida probabilistica por opcion con campo de confianza, sin generacion de texto libre.
- Procesamiento de estados largos (documentos, registros) dentro de la ventana de contexto.
- Multiples preguntas sobre el mismo estado en una sola peticion, con coste marginal menor por pregunta.
- Servible en vLLM (`/v1/systemone`), llama.cpp (GGUF) y transformers (`AutoModel` con `trust_remote_code`).
- Capacidad de vision heredada del modelo base (Qwen3.5), aunque no fue parte del fine-tune ni esta medida en finlandes; no debe asumirse su uso.
- No soporta tool calling, agentes ni razonamiento multi-paso en el sentido de los LLM generativos: es un modelo de sistema uno.

## Casos de uso

- Clasificacion de decisiones administrativas por sector: dado un texto de decision de una region de bienestar o un ayuntamiento, asignar el campo (`choice`) con probabilidad por opcion, como en el ejemplo de la model card con `toimiala`.
- Deteccion de condiciones binarias en documentos: preguntas `noul` del tipo "es esto una contratacion publica?" sobre pliegos y actas, utiles para triaje automatizado de expedientes.
- Enrutado de expedientes en back-office: usar la salida probabilistica para dirigir cada caso al departamento correcto y marcar los casos de baja confianza para revision humana.
- Extraccion de niveles en escalas ordenadas: preguntas `score` para graduar la relevancia o urgencia de un asunto dentro de un flujo de gestion documental.
- Procesamiento por lotes de alto rendimiento: con vLLM y varias preguntas por peticion se alcanzan aproximadamente 150 preguntas por segundo en una RTX 3090, adecuado para reetiquetar o clasificar corpus grandes.
- Despliegue en entornos sin GPU: con llama.cpp en CPU (16 hilos, 8 bits) responde en torno a 1,1 s por peticion, valido para validacion interactiva o servidores modestos.
- Clasificacion multi-etiqueta por composicion: encadenar varias preguntas tipadas sobre el mismo estado para obtener un perfil estructurado del documento en una sola llamada.

## Benchmarks y rendimiento

Evaluacion segun la model card (macro accuracy, media de aciertos por familia de decisiones):

| Conjunto | Filas | juuei-0.8B-d3-lite | Modelo base |
|---|---:|---:|---:|
| test (tipos entrenados, 116 familias) | 25.641 | 0,551 | 0,476 |
| test_unseen (50 tipos no entrenados) | 11.201 | 0,469 | 0,450 |

Rendimiento medido en una version anterior con la misma arquitectura, en una NVIDIA RTX 3090, con prompts de ~450 tokens y una pregunta por peticion:

| Servidor | Una peticion (mediana) | Throughput con 16-64 peticiones en vuelo |
|---|---:|---:|
| vLLM | 0,043 s | ~55-61 decisiones/s |
| llama.cpp, GPU, 8 bits | 0,023 s | ~37 decisiones/s |
| llama.cpp, CPU (16 hilos), 8 bits | 1,1 s | menos de 1 decision/s |

Con cinco preguntas por peticion, vLLM respondio unas 150 preguntas por segundo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,7 GB en bf16 y en torno a 1,1 GB en GGUF q8_0 (8 bits), segun la model card.
- Cabe en cualquier GPU de consumo moderna (RTX 3090, RTX 4090, e incluso GPUs con 4-6 GB de VRAM).
- Funciona en CPU: llama.cpp con 8 bits y 16 hilos da ~1,1 s por peticion.
- Opciones de despliegue: vLLM (`vllm serve ... --max-model-len 16384`), llama.cpp (`llama-server` con `-b` y `-ub` ajustados al prompt mas largo, `-ngl 99` en GPU), transformers con `AutoModel` y `trust_remote_code=True`. Ollama y TGI no se mencionan en la informacion disponible.
- Nota de llama.cpp: cada prompt debe caber en un batch fisico; con el valor por defecto de 512 tokens las peticiones largas fallan.
- Latencia y throughput: ver tabla de la seccion anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro accuracy (test / test_unseen) | Licencia | Despliegue |
|---|---|---:|---|---|---|
| juuei-0.8B-d3-lite | 0,85B | 16.384 | 0,551 / 0,469 | Apache 2.0 | vLLM, llama.cpp, transformers |
| juuei-E2B-gemma4 | no disponible (E2B) | no disponible | claramente superior (no se dan cifras en esta ficha) | no disponible | runtime especial |
| vLLM-SR d3-lite (base) | 0,85B | no disponible | 0,476 / 0,450 | no disponible | no disponible |

La model card indica que juuei-E2B-gemma4 es mas preciso pero requiere un runtime especial, mientras que este modelo prioriza ligereza y compatibilidad con servidores estandar. No se dispone de cifras detalladas de juuei-E2B-gemma4 en la informacion proporcionada.

## Limitaciones y advertencias

- Precision moderada: macro accuracy de 0,551 en tipos entrenados y 0,469 en tipos no vistos; no es adecuado para decisiones automatizadas sin supervision en casos criticos.
- Solo finlandes: fue entrenado y medido con prompts en finlandes; las preguntas y opciones deben redactarse en ese idioma.
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso.
- Capacidad de vision heredada del modelo base no medida en finlandes y fuera del alcance del fine-tune; no debe asumirse.
- Riesgo de calibracion: en el ejemplo de la contratacion publica la confianza en `noul` fue de 0,475 frente a 0,995 del modelo mayor, lo que muestra incertidumbre en algunos tipos de decision.
- Diferencias entre runtimes: en comprobaciones con una version anterior, vLLM, llama.cpp y transformers coincidieron en la respuesta top en el 97-99% de las filas, con discrepancias en empates cercanos.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/samuli/juuei-0.8B-d3-lite
- Modelo base: https://huggingface.co/vllm-sr/d3-lite
- Modelo hermano mayor: https://huggingface.co/samuli/juuei-E2B-gemma4
