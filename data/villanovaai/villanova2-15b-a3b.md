# VillanovaAI/Villanova2-15B-A3B

## Resumen

Villanova2-15B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) dispersa con ajuste de instrucciones, desarrollado por VillanovaAI. Se presenta como el modelo europeo de pesos y datos abiertos mas capaz de su escala, con soporte para cinco idiomas (ingles, italiano, aleman, espanol y frances) y una ventana de contexto de 131.072 tokens. Su relevancia radica en combinar un coste de inferencia bajo (3,94B de parametros activos sobre 15,5B totales) con un contexto muy largo y un entrenamiento documentado fuente por fuente.

El modelo parte de un backbone hibrido de tipo Qwen3-Next, con 28 capas: 21 capas Gated DeltaNet de estado fijo y 7 capas de atencion completa. Esta arquitectura reduce drasticamente el coste de memoria en conversaciones largas, ya que solo 7 de las 28 capas mantienen cache KV. El modelo base se preentreno desde cero sobre 4,7 billones de tokens y esta disponible bajo licencia Apache 2.0, tanto en pesos como en documentacion de datos.

Incluye modo de razonamiento (thinking) activable mediante la plantilla de chat, soporte de tool calling y una version cuantizada en GGUF para inferencia en el borde. Los metadatos del Hub muestran 15.496.409.024 parametros totales y un tamano de repositorio de 31,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa de decodificador, backbone hibrido Qwen3-Next (21 capas Gated DeltaNet + 7 capas de atencion completa) |
| Parametros totales | 15.496.409.024 (15,496B) |
| Parametros activos | 3.935.858.624 (3,936B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | No disponible en la model card principal; existe version GGUF (Q8_0 citado como ejemplo) |
| Idiomas soportados | Ingles, italiano, aleman, espanol y frances (soporte parcial fuera de estos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers); GGUF en el repositorio Villanova2-15B-A3B-GGUF |
| Capas / tamano oculto | 28 / 2.560 |
| Expertos | 64 enrutados (top-8) + 1 compartido |
| Modos | Thinking off / thinking on, seleccionados por la plantilla de chat |
| Tool calling | Si, herramientas declaradas en el turno de sistema; llamadas emitidas como bloques tool_call |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida Qwen3-Next: 28 capas en total, de las cuales 21 son Gated DeltaNet con estado de tamano fijo y 7 son capas de atencion completa. Solo estas 7 capas mantienen cache KV, lo que reduce la memoria necesaria en conversaciones largas comparado con un transformer denso de parametros equivalentes. La capa MoE dispone de 64 expertos enrutados con top-8 activacion mas un experto compartido, con un ancho de experto de 960 (dato relevante para el backend MoE de vLLM en GPUs Blackwell).

El modelo base se preentreno desde cero sobre 4,7 billones de tokens, segun declara el autor. Los datos de entrenamiento estan documentados fuente por fuente, cada conjunto de datos bajo sus propios terminos, y segun la model card no se incluyen salidas de modelos propietarios en los datos de entrenamiento. No se especifica en la informacion disponible si se emplearon tecnicas de RLHF o DPO durante el ajuste de instrucciones, ni la composicion detallada del dataset. El ajuste de instrucciones soporta dos modos seleccionables por plantilla (thinking on/off); en modo thinking el modelo genera su razonamiento en un bloque delimitado por etiquetas think antes de la respuesta, y la plantilla elimina el razonamiento de turnos anteriores del contexto.

## Capacidades

- Generacion de texto multilingue en ingles, italiano, aleman, espanol y frances, orientada a chat y asistencia conversacional.
- Seguimiento de instrucciones y generacion de salida estructurada y con formato.
- Tool calling y function calling: las herramientas se declaran en el turno de sistema como JSON y el modelo responde con bloques tool_call; los resultados se devuelven como bloques tool_response.
- Modo de razonamiento activable (thinking on) y modo directo (thinking off), controlado mediante la plantilla de chat o con etiquetas de control en el prompt de sistema.
- Razonamiento matematico desde nivel escolar hasta estilo de competicion.
- Ventana de contexto larga (131.072 tokens) con coste de memoria reducido por la arquitectura hibrida.

## Casos de uso

- Asistentes y chat multilingue en el mercado europeo: el modelo cubre EN, IT, DE, ES y FR en un unico artefacto, lo que permite un unico despliegue para atencion al cliente en varios paises sin modelos separados por idioma.
- Atencion al cliente automatizada con conversaciones multi-turno: la ventana de 131.072 tokens y la cache KV limitada a 7 capas permiten mantener historiales largos sin disparar el consumo de memoria.
- Integracion en pipelines con tool calling: el formato de llamadas a herramientas y respuestas permite conectar el modelo a APIs internas (consultas de estado, busquedas, operaciones) en flujos tipo agente.
- Generacion de salida estructurada: util para extraccion de datos, clasificacion con formato fijo y transformacion de documentos en entornos donde se requiere una salida parseable.
- Tutoria y asistencia matematica de nivel escolar y de competicion: el modelo esta orientado a este rango de problemas y puede combinarse con el modo thinking para trazar razonamientos paso a paso.
- Inferencia en el borde o entornos con recursos limitados: la version GGUF (por ejemplo Q8_0 con llama.cpp) permite ejecutar el modelo fuera de servidores con GPU dedicada.
- Resumen y analisis de documentos largos: los 131.072 tokens de contexto admiten documentos extensos en una sola pasada, con menor coste de mecanismo de atencion gracias a las capas DeltaNet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la informacion proporcionada. La model card afirma que el modelo compite con modelos cinco veces mayores, como Apertus-v1.5-70B y Kolibri-1 (78B, solo aleman e ingles), pero no se incluyen cifras de MMLU, HumanEval, GSM8K ni de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia, un modelo de 15,5B parametros en bfloat16 ocupa del orden de 31 GB de pesos; con la cuantizacion GGUF Q8_0 el peso seria aproximadamente la mitad. Solo 7 de las 28 capas mantienen cache KV, lo que reduce el coste de contexto largo.
- GPUs recomendadas: no se especifica una lista oficial. La model card menciona NVIDIA Blackwell (B200, GB200) y la necesidad de emplear `--moe-backend triton` en vLLM para ese hardware, dado que el ancho de experto (960) no es multiplo de 128 y los kernels FlashInfer por defecto fallan al arrancar.
- GPU de consumo: no disponible de forma explicita. Un modelo de 15,5B en cuantizaciones GGUF de baja precision puede caber en GPUs consumer de gama alta con suficiente VRAM, pero no se proporcionan cifras verificadas en la informacion disponible.
- Opciones de despliegue: transformers (`AutoModelForCausalLM` con `device_map="auto"` y `dtype=torch.bfloat16`), vLLM (`vllm serve` con `--max-model-len 131072` y `--moe-backend triton`) y llama.cpp mediante el repositorio GGUF (`llama cli -hf ...`).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Villanova2-15B-A3B | 15,496B totales / 3,936B activos | 131.072 | Afirmado competitivo frente a modelos 5x mayores; cifras no publicadas en la informacion disponible | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Apertus-v1.5-70B | 70B (segun model card, no detallado) | No disponible | Referido como comparable por el autor; cifras no disponibles | No disponible | No disponible |
| Kolibri-1 | 78B (segun model card) | No disponible | Referido como comparable por el autor; solo aleman e ingles | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos especificos en la informacion disponible; como en cualquier modelo preentrenado sobre datos web, cabe esperar sesgos heredados de los datos de entrenamiento.
- Riesgo de alucinacion: la model card indica explicitamente que las respuestas factuales sin recuperacion (RAG) no son un buen encaje sin trabajo adicional.
- Restricciones de uso: el modelo no esta recomendado para decisiones criticas o de alto riesgo sin revision humana.
- Programacion: no es adecuado para programacion competitiva ni generacion de codigo multi-paso compleja sin trabajo adicional.
- Idiomas: el soporte oficial se limita a EN, IT, DE, ES y FR; fuera de estos el soporte es solo parcial.
- Licencia: Apache 2.0 permite uso comercial, pero cada conjunto de datos de entrenamiento queda bajo sus propios terminos, segun la model card.
- Nota tecnica de despliegue: en GPUs Blackwell es necesario forzar el backend Triton en vLLM por el tamano de experto de 960 (no multiplo de 128); de lo contrario el servidor no arranca.
- Plantilla de chat: el modo thinking esta activado por defecto; si no se desactiva con `enable_thinking=False` o las etiquetas de control, el modelo genera razonamiento antes de la respuesta.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/VillanovaAI/Villanova2-15B-A3B
- Modelo base: https://huggingface.co/VillanovaAI/Villanova2-15B-A3B-Base
- Version cuantizada GGUF: https://huggingface.co/VillanovaAI/Villanova2-15B-A3B-GGUF
- Informe tecnico: https://arxiv.org/abs/2612.35911
- Referencias adicionales citadas en los tags: arxiv:2610.22086, arxiv:2610.37058 (sin descripcion en la informacion disponible)
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Espacio del autor: https://huggingface.co/spaces/VillanovaAI/README
