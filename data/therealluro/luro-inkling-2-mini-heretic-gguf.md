# therealluro/Luro-Inkling-2-Mini-Heretic-GGUF

## Resumen

Luro-Inkling-2-Mini-Heretic-GGUF es una cuantizacion hibrida en formato GGUF del modelo DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI, un derivado "abliterated" (sin censura) del modelo base thinkingmachines/Inkling-2-Mini. Lo publica el usuario therealluro bajo licencia Apache-2.0 y esta marcado explicitamente como trabajo en curso. El objetivo declarado es preservar el comportamiento del modelo original (modos de razonamiento, plantilla de chat, comportamiento sin censura) en un empaquetado que quepa en una GPU de 12 GB.

La innovacion principal es el esquema de cuantizacion: la mayor parte de los pesos se almacena en el NVFP4 nativo de Inkling (4 bits de coma flotante, aproximadamente 5,9 bits por peso en total), mientras que las partes editadas por el ajuste Heretic y las mas sensibles al redondeo se conservan en mayor precision. Ademas, se distribuye un fichero LoRA (luro.lora.gguf) que transporta la edicion del Heretic sobre 262 expertos y que debe cargarse obligatoriamente con `--lora`.

El modelo tiene 26.070.390.272 parametros (unos 26 mil millones) y una arquitectura de mezcla de expertos (MoE) con capas intermedias "looped" (las capas 6-17 se ejecutan tres veces por token). El autor reporta una fidelidad del 97,7 % en el siguiente token respecto al modelo completo en BF16, con una divergencia KL de 0,0044, y unos 34 tokens por segundo en una RTX 5070 de 12 GB. Solo declara soporte para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con capas intermedias repetidas (inkling2_loop) |
| Parametros totales | 26.070.390.272 (unos 26B) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configuracion de ejemplo del autor con `-c 65536`) |
| Tipos de cuantizacion | NVFP4 hibrido, aproximadamente 5,9 bits por peso; fichero LoRA separado en GGUF |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo principal) + GGUF (LoRA) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Inkling-2-Mini de Thinking Machines: un transformer de mezcla de expertos con un patron de capas repetidas (el build de llama.cpp se denomina `inkling2_loop`), en el que las capas 6 a 17 se ejecutan tres veces por token. El modelo base de DavidAU aplica un ajuste "Heretic" de tipo abliterated/uncensored sobre el modelo original, con modos de razonamiento e instruccion adicionales y "constructos" de comportamiento definidos en la plantilla de chat. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La aportacion tecnica de esta ficha es la cuantizacion: se conserva el NVFP4 nativo del modelo Inkling para la mayor parte de los pesos (usando los codigos originales), se mantiene en mayor precision lo que el ajuste Heretic modifico y las partes mas sensibles al redondeo, y se separa la edicion de 262 expertos en un fichero LoRA que debe cargarse con `--lora`. El autor indica que, en tarjetas NVIDIA Blackwell (serie RTX 50), conviene fijar `GGML_CUDA_MMQ_PREC=q8` para evitar que llama.cpp redondee las activaciones a 4 bits al leer prompts a traves de pesos NVFP4.

## Capacidades

- Generacion de texto conversacional y creativa: relatos, ficcion, guiones y roleplaying en todos los generos, segun la model card.
- Razonamiento con modo "thinking" obligatorio: la plantilla de chat da error si se desactiva el razonamiento desde el servidor; el comando `{REASON:help}` lista los modos disponibles.
- Multiples modos de razonamiento e instruccion (la model card menciona 27 modos de razonamiento, 27 de instruccion y 9 modos "Xhigh").
- Constructos de comportamiento predefinidos: Agent, Coder, Brainstorm, Brainstorm Business y Universal Teacher, entre otros.
- Generacion de codigo y explicaciones tecnicas (los prompts de prueba incluyen codigo y documentacion tecnica).
- Comportamiento sin censura (abliterated): el autor reporta cero rechazos en 6 prompts de prueba.
- Compatibilidad con API OpenAI (`endpoints_compatible`) a traves de llama-server.
- Capacidades multilingues limitadas a ingles y chino.
- No se declaran capacidades de vision, audio ni tool calling explicito en la informacion disponible.

## Casos de uso

- Asistente de programacion local: con 65.536 tokens de contexto y compatibilidad con la API de OpenAI, puede conectarse a clientes como opencode apuntando a `http://127.0.0.1:8080/v1` con un limite de contexto de 65536, util para autocompletado y explicacion de codigo sin enviar datos a la nube.
- Escritura creativa y ficcion: los modos de razonamiento y los constructos de brainstorming permiten generar relatos, tramas y dialogos en distintos generos con una sola instancia en una GPU de consumo.
- Roleplaying y narrativa interactiva: el ajuste sin censura y los modos de instruccion lo hacen adecuado para personajes y escenarios que otros modelos rechazarian.
- Prototipado de agentes: el constructo Agent y la API compatible con OpenAI permiten montar pipelines multi-paso locales para pruebas de concepto.
- Educacion y explicaciones tecnicas: el constructo Universal Teacher y el modo de razonamiento extendido sirven para desglosar conceptos paso a paso en ingles o chino.
- Despliegue en hardware modesto: con el esquema de offload del autor (expertos de las capas 0-5 y 18-23 en RAM del sistema, capas 6-17 en GPU) el modelo funciona en una GPU de 12 GB, lo que habilita estaciones de trabajo de gama media.
- Experimentacion con cuantizacion: util como referencia para estudiar el impacto de NVFP4 hibrido frente a cuantizaciones GGUF convencionales en terminos de divergencia KL.

## Benchmarks y rendimiento

El autor publica una comparacion de fidelidad frente al modelo Heretic completo en BF16 (referencia), no benchmarks estandar de tareas:

| Metrica | Luro | NVFP4 simple | Unsloth Q4 (aprox.) |
|---|---|---|---|
| Mismo siguiente token | 97,7 % | 96,9 % | ~92 % |
| Diferencia (KLD), menor es mejor | 0,0044 | 0,0073 | ~0,045 |
| Rechazos (de 6 prompts) | 0 | 0 | 2 |
| Tamano | 19,3 GB | 17,6 GB | 17,6 GB |

El autor indica ademas que la coincidencia literal con el modelo completo se mantiene una media de 355 caracteres, frente a 188 del NVFP4 simple. La prueba de texto cubre unos 41K tokens (20 x 2.048) de codigo y documentacion tecnica, evaluados con la herramienta de divergencia KL de llama.cpp. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo completo ocupa 19,3 GB en disco; con el esquema de offload del autor cabe en una GPU de 12 GB dejando parte de los expertos en RAM del sistema.
- GPU probada por el autor: RTX 5070 de 12 GB, con aproximadamente 34 tokens por segundo en escritura.
- Con 24 GB o mas de VRAM se puede prescindir de la linea `-ot` y mantener todos los expertos en GPU.
- En tarjetas Blackwell (RTX 50) se recomienda `GGML_CUDA_MMQ_PREC=q8`; en Windows hay que definir la variable con `set` antes de lanzar el servidor.
- Opciones de despliegue: llama.cpp (build con soporte de Inkling 2 e NVFP4; el autor probo el build de Unsloth `b12649-mix-c7059d6` con CUDA 13) mediante `llama-server`. No se mencionan vLLM, TGI ni Ollama.
- Parametros de muestreo sugeridos por el autor: `--temp 1.0 --top-p 0.95 --min-p 0.05 --top-k 64 --repeat-penalty 1.0`, cache KV en q8_0 con flash attention.
- Latencia y throughput: unos 34 tok/s en RTX 5070 12 GB; no hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Luro-Inkling-2-Mini-Heretic-GGUF | 26B | 65.536 | GGUF NVFP4 hibrido + LoRA | Apache-2.0 | Fidelidad del 97,7 % al Heretic completo; trabajo en curso |
| DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI | 26B | no disponible | safetensors (BF16) | no disponible en la informacion | Modelo de referencia; requiere mucha mas VRAM |
| NVFP4 simple del mismo modelo | 26B | no disponible | GGUF NVFP4 | Apache-2.0 (presumible) | 17,6 GB, KLD 0,0073, peor fidelidad |
| Unsloth Q4 del mismo modelo | 26B | no disponible | GGUF Q4 | no disponible | 17,6 GB, KLD ~0,045, 2 rechazos en las pruebas |

No se dispone de comparaciones con modelos de otros autores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Estado "work in progress": el propio autor advierte que es una version temprana en pruebas; puede contener fallos de empaquetado o de comportamiento.
- Requiere un build especifico de llama.cpp con soporte de `inkling2_loop` y NVFP4; no funcionara en versiones estandar ni en otros motores de inferencia sin adaptacion.
- El fichero LoRA es obligatorio: sin `--lora luro.lora.gguf` falta parte del ajuste Heretic (la edicion de 262 expertos).
- El modo thinking no se puede desactivar desde el servidor; intentarlo provoca un error en la plantilla.
- Modelo abliterated y sin censura: puede generar contenido ofensivo, explicito o inseguro; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones de veracidad en la informacion disponible.
- Soporte limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- Aunque la licencia declarada es Apache-2.0, conviene verificar las condiciones del modelo base y del ajuste Heretic antes de un uso comercial, ya que la cadena de derivaciones incluye varios autores.
- El rendimiento medido (34 tok/s) corresponde a una unica GPU de 12 GB con offload parcial; en configuraciones distintas puede variar considerablemente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/therealluro/Luro-Inkling-2-Mini-Heretic-GGUF
- Modelo base (DavidAU): https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI
- Modelo original de referencia: thinkingmachines/Inkling-2-Mini (referenciado en los tags; no se proporciona URL directa en la informacion disponible)
- llama.cpp: no se proporciona URL en la informacion disponible
- Build de Unsloth mencionado: `b12649-mix-c7059d6` (sin URL en la informacion disponible)
