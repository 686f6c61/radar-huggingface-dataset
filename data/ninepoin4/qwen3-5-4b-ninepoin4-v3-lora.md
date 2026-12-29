# ninepoin4/qwen3.5-4b-ninepoin4-v3-lora

## Resumen

qwen3.5-4b-ninepoin4-v3-lora es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3.5-4B, un modelo de lenguaje de 4.000 millones de parametros desarrollado por el equipo Qwen (Alibaba). El adaptador lo publica el usuario ninepoin4 y esta orientado a conversacion casual en chino con un estilo muy especifico: replicar el registro de mensajes cortos de WeChat, sin las muletillas tipicas de asistente (listas numeradas, negritas, tono corporativo).

El problema que aborda es el de la "voz" del asistente: los modelos base suelen responder con estructuras formales que rompen la ilusion de una conversacion natural en mensajeria instantanea. Este adaptador se ha afinado con SFT y DPO sobre datos de chat chino para producir respuestas breves, coloquiales y en multiples burbujas, incluyendo cierto tono cotidiano y alguna expresion coloquial leve.

Es relevante para desarrolladores que construyan bots conversacionales en chino o que quieran un ejemplo reproducible de pipeline QLoRA (SFT + DPO) sobre un modelo de 4B con arquitectura hibrida que incluye Gated DeltaNet, y que soporte un interruptor nativo de razonamiento (`enable_thinking`) para alternar entre respuestas instantaneas y razonamiento en chino adaptado a la longitud del prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3_5ForCausalLM; el backbone combina capas de atencion completa, Gated DeltaNet y MLP |
| Parametros totales | no disponible (el modelo base Qwen3.5-4B tiene aproximadamente 4.000 millones; el adaptador LoRA tiene r=16) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (BitsAndBytes) en el entrenamiento QLoRA; el adaptador se distribuye en safetensors de precision completa |
| Idiomas soportados | chino (principal); el resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); el modelo base se carga aparte |

## Arquitectura y entrenamiento

El adaptador se ha entrenado mediante QLoRA en 4 bits sobre el modelo base Qwen/Qwen3.5-4B, cuyo backbone combina atencion estandar con capas Gated DeltaNet (una variante de atencion lineal/SSM hibrida) y MLP. La configuracion del adaptador es r=16, lora_alpha=32 y dropout de 0,05, aplicada a 10 tipos de capas lineales que cubren atencion, Gated DeltaNet y MLP. El entrenamiento combina dos fases: SFT y DPO (optimizacion directa de preferencias), lo que explica el ajuste de estilo hacia respuestas coloquiales y breves.

La pieza diferencial es el dataset, publicado en el repositorio `ninepoin4/qwen3.5-4b-ninepoin4-v3-dataset`: conversaciones chinas de estilo mensajeria instantanea con respuestas cortas en varias burbujas, sin formato markdown ni tono de asistente. El modelo conserva el interruptor nativo `enable_thinking`: con el desactivado responde en frases cortas; con el activado genera notas de razonamiento en chino cuya longitud se adapta al prompt (del orden de 10 a 45 caracteres en mensajes cortos y de 120 a 250 caracteres en monologos largos). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni los hiperparametros de DPO.

## Capacidades

- Generacion de texto conversacional en chino con estilo de chat movil (respuestas breves y en varias burbujas).
- Modo dual de razonamiento mediante `enable_thinking`: respuestas directas o razonamiento intermedio en chino con longitud adaptada al prompt.
- Eliminacion de artefactos de asistente: sin listas numeradas, sin negritas, sin formato markdown, sin tono corporativo.
- Registro coloquial cotidiano, incluyendo algun comentario o expresion coloquial leve y sin malicia.
- Soporte de plantillas de chat (`apply_chat_template`) con el token de fin `|im_end|`.
- Capacidades de codigo, matematicas, tool calling, agentes y vision: no disponibles en la informacion proporcionada (el backbone es de texto y el adaptador esta afinado para chat).

## Casos de uso

- Bot de mensajeria tipo WeChat: integrar el adaptador en un backend que reciba mensajes de usuario y devuelva respuestas cortas en varias burbujas, aprovechando el estilo entrenado para evitar el tono de asistente que delata a un bot.
- Proyecto de investigacion sobre estilizacion de LLM: sirve como ejemplo reproducible de pipeline QLoRA (SFT + DPO) sobre un modelo de 4B con arquitectura hibrida, con dataset y configuracion de LoRA publicados.
- Cliente de chat en chino con razonamiento opcional: activar `enable_thinking=False` para chat rapido y `enable_thinking=True` cuando el usuario plantee un monologo o problema que requiera una nota de razonamiento breve en chino.
- Evaluacion de "alignment tax" en modelos pequenos: el propio autor documenta ligeras perdidas de sentido comun por el 4-bit + 4B, lo que convierte al adaptador en un caso de estudio para medir el coste de alineacion en modelos pequenos.
- Demo interactiva de bajo coste: el adaptador cabe en GPU de consumo (alrededor de 0,1 GB de repo) y se puede cargar en 4 bits sobre una RTX 4090 o similar para demos de conversacion.
- Base para fine-tuning posterior en otros dominios coloquiales: el adaptador y el dataset proporcionan un punto de partida para especializar en jerga de soporte informal, foros o comunidades en chino.
- Investigacion sobre modos de thinking en modelos hibridos: permite comparar la longitud y calidad del razonamiento activado frente al modo directo con el mismo backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa aproximadamente 0,1 GB; con el backbone Qwen3.5-4B en 4 bits NF4, la inferencia se puede ejecutar en el entorno de 4 a 6 GB de VRAM, y en bfloat16 en torno a 8 a 10 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para 4 bits; una RTX 4090, A6000, A100 o H100 permiten mayor margen y velocidad. Cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070 o superiores segun la cuantizacion.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `bitsandbytes` + `peft`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un adaptador LoRA sobre un backbone safetensors, seria necesario fusionar el adaptador o usar soporte de adaptadores en el servidor de inferencia (no verificado en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-4b-ninepoin4-v3-lora | ~4B (base) + LoRA r=16 | no disponible | Chat casual en chino, SFT+DPO, thinking adaptativo | apache-2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Modelo generalista de texto | no disponible en la informacion | Hugging Face |
| Alternativas de chat chino de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de benchmarks ni de otros adaptadores comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- "Alignment tax" reconocido por el autor: al combinar un modelo de 4B con QLoRA de 4 bits, el adaptador puede fallar ocasionalmente en juicios de sentido comun o "seguir la corriente" al usuario cuando este le lleva la contraria.
- Entrenado sobre datos de chat corto: puede degradarse en tareas de razonamiento largo, codigo o matematicas fuera del dominio conversacional.
- Estilo intencionalmente informal: incluye expresiones coloquiales leves y algun taco benigno, lo que puede no ser apropiado para todos los productos o marcas.
- Idioma: orientado al chino; el rendimiento en castellano u otros idiomas no esta documentado.
- El adaptador no es un modelo autonomo: requiere descargar el backbone Qwen/Qwen3.5-4B y cargarlo con PEFT; el ejemplo de la model card referencia un `adapter_id` distinto (`gggandggg/qwen3.5-4b-ninepoin4-v3-lora`) del repositorio publicado, lo que conviene verificar antes de usarlo en produccion.
- Licencia Apache 2.0 en el adaptador, pero la licencia y terminos del modelo base deben consultarse por separado.
- No se han publicado evaluaciones cuantitativas, por lo que no hay garantia de rendimiento en produccion; se recomienda validar con pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/ninepoin4/qwen3.5-4b-ninepoin4-v3-lora
- Dataset: https://github.com/ninepoin4/qwen3.5-4b-ninepoin4-v3-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
