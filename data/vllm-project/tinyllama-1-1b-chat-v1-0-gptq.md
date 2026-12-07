# vllm-project/TinyLlama-1.1B-Chat-v1.0-GPTQ

## Resumen

TinyLlama-1.1B-Chat-v1.0-GPTQ es una cuantizacion GPTQ de 8 bits del modelo TinyLlama-1.1B-Chat-v1.0, un transformer decoder-only de tipo Llama de 1.100.442.624 parametros entrenado por el proyecto TinyLlama. Esta copia concreta la mantiene la organizacion vllm-project como checkpoint de CI para pruebas de vLLM, a partir de la cuantizacion original de TheBloke (commit `157f501`), con el objetivo de reducir el riesgo de cadena de suministro al no depender de una cuenta personal.

El modelo base TinyLlama se entreno sobre 3 billones de tokens segun la literatura publica del proyecto (SlimPajama-627B, starcoderdata y oasst_top1_2023-08-25 figuran como datasets en la model card), y esta version Chat incorpora un ajuste conversacional con plantilla de prompt estilo Zephyr. Su interes practico radica en que ocupa unos 2 GB en el repositorio y puede ejecutarse en GPUs de consumo muy modestas, lo que lo convierte en una pieza util para validar pipelines de inferencia, pruebas de integracion y entornos con recursos limitados.

La relevancia de esta ficha no esta en el rendimiento bruto del modelo, sino en su papel como artefacto de infraestructura: es un checkpoint pequeno, con licencia Apache 2.0, pensado para verificar que vLLM carga correctamente pesos GPTQ. Para produccion real conviene evaluar el modelo base sin cuantizar o alternativas de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, `model_type: tinyllama`) |
| Parametros totales | 1.100.442.624 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GPTQ de 8 bits (multiples permutaciones de parametros GPTQ en ramas; tambien existen AWQ y GGUF de 2 a 8 bits en repos de TheBloke) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (GPTQ) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Llama con 1.100.442.624 parametros, disenado por TinyLlama para ser entrenado desde cero sobre aproximadamente 3 billones de tokens (dato de la literatura publica del proyecto; la model card de esta copia no lo explicita). Los datasets declarados son cerebras/SlimPajama-627B, bigcode/starcoderdata y OpenAssistant/oasst_top1_2023-08-25, lo que sugiere una mezcla de texto general, codigo y datos conversacionales. La version Chat incorpora un ajuste supervisado orientado a dialogo con plantilla de prompt tipo Zephyr.

Esta copia concreta no introduce cambios arquitectonicos: es una cuantizacion GPTQ de 8 bits generada con AutoGPTQ (segun la convencion de TheBloke) sobre el checkpoint fp16 original. La model card documenta los parametros tipicos de GPTQ (bits, group size, act order/`desc_act`, damp %, dataset de calibracion y longitud de secuencia), aunque los valores exactos de esta rama de 8 bits no se detallan en la informacion disponible. No se documentan innovaciones como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles con plantilla de prompt Zephyr (`<|system|>`, `<|user|`, `<|assistant|>`).
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano del modelo.
- Generacion de codigo basica, favorecida por la inclusion de starcoderdata en el entrenamiento.
- Aritmetica simple y tareas de sentido comun de baja complejidad.
- No se documenta soporte nativo de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado.
- Capacidad multilingue limitada al ingles declarado.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode).
- Inferencia compatible con text-generation-webui, KoboldAI United, LoLLMS Web UI y TGI; el repositorio esta pensado ademas para CI de vLLM.

## Casos de uso

- Pruebas de integracion y CI de vLLM: el checkpoint sirve para verificar que el motor de inferencia carga correctamente pesos GPTQ de 8 bits en cada release, sin coste de GPU significativo.
- Prototipado rapido de chatbots: permite montar un asistente conversacional en ingles en una GPU de consumo en minutos, gracias a sus 2 GB de pesos y a la plantilla Zephyr.
- Educacion y experimentacion: util para estudiar el efecto de la cuantizacion GPTQ comparando esta version con el modelo fp16 original en tareas controladas.
- Generacion de texto en entornos con VRAM muy limitada: cabe en GPUs de gama baja y en CPUs via conversiones GGUF, lo que facilita demos locales sin infraestructura dedicada.
- Filtrado y clasificacion de texto simple: para tareas de etiquetado o resumen corto en ingles donde la latencia prima sobre la calidad, el modelo es adecuado por su bajo coste por token.
- Benchmarking de servidores de inferencia: al ser pequeno, permite medir throughput y latencia de vLLM, TGI u otros servidores sin saturar el hardware, aislando el rendimiento del software del rendimiento del modelo.
- Base para fine-tuning ligero: su licencia Apache 2.0 y su tamano permiten experimentar con LoRA en una sola GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta copia no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB en GPTQ de 8 bits (pesos de ~1,1 GB mas overhead de activaciones y cache KV), segun calculo a partir del numero de parametros; no confirmado por el autor.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en RTX 3060, RTX 4060, GTX 1660 y similares.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: vLLM (uso previsto de este repositorio), TGI, text-generation-webui, KoboldAI United, LoLLMS Web UI; para CPU o macOS conviene usar las versiones GGUF de TheBloke.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TinyLlama-1.1B-Chat-v1.0-GPTQ (este) | 1,1 B | no disponible | Apache 2.0 | Hugging Face (vllm-project y TheBloke) | Cuantizado GPTQ 8 bits, orientado a CI y despliegue ligero |
| TinyLlama-1.1B-Chat-v1.0 (fp16) | 1,1 B | no disponible | Apache 2.0 | Hugging Face (TinyLlama) | Modelo original sin cuantizar, mayor fidelidad numerica |
| TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF | 1,1 B | no disponible | Apache 2.0 | Hugging Face (TheBloke) | Variantes de 2 a 8 bits para CPU y GPU |
| TheBloke/TinyLlama-1.1B-Chat-v1.0-AWQ | 1,1 B | no disponible | Apache 2.0 | Hugging Face (TheBloke) | Cuantizacion AWQ para GPU |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas sera previsiblemente pobre.
- Con 1,1 B de parametros, la tasa de alucinacion es alta y el razonamiento complejo, las matematicas y el codigo avanzado quedan fuera de su alcance fiable.
- La cuantizacion GPTQ de 8 bits puede introducir degradacion adicional respecto al fp16 original, especialmente en tareas sensibles.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse en produccion.
- La model card de esta copia no detalla los parametros exactos de cuantizacion (group size, act order, dataset de calibracion), lo que dificulta reproducir la cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets de entrenamiento.
- Esta pensado como checkpoint de CI; para cargas de produccion serias se recomienda evaluar modelos de mayor tamano y validar el comportamiento antes de desplegar.
- GPTQ requiere Linux (NVIDIA/AMD) o Windows (solo NVIDIA); en macOS hay que usar GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vllm-project/TinyLlama-1.1B-Chat-v1.0-GPTQ
- Cuantizacion original de TheBloke: https://huggingface.co/TheBloke/TinyLlama-1.1B-Chat-v1.0-GPTQ
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Variante AWQ: https://huggingface.co/TheBloke/TinyLlama-1.1B-Chat-v1.0-AWQ
- Variantes GGUF: https://huggingface.co/TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Discord de TheBloke: https://discord.gg/theblokeai
- Patreon de TheBloke: https://www.patreon.com/TheBlokeAI
