# xeditai/xeditai-ctx-GGUF

## Resumen

xeditai-ctx-GGUF es la distribucion en formato GGUF del adaptador LoRA del modelo xeditai-ctx, un "curador de contexto" (context curator) disenado para filtrar, comprimir y seleccionar el contexto que se envia a un modelo de razonamiento principal. El adaptador se aplica sobre el modelo base prism-ml/Ternary-Bonsai-2.5-27B-GGUF, que a su vez deriva de Qwen/Qwen3.8-27B. Lo desarrolla xeditai (repositorio raycollabs/xeditai-ctx) y se publica bajo licencia Apache 2.0.

La propuesta es de arquitectura "System-1": un modelo pequeno y rapido que decide que fragmentos de contexto son relevantes antes de invocar al modelo grande, reduciendo coste y latencia en pipelines de agentes. El adaptador en si pesa 1,31 MB y se aplica en tiempo de inferencia sobre el modelo base ternario de 27B, por lo que no anade parametros propios significativos al modelo subyacente.

Es relevante para equipos que construyen agentes de codigo y necesitan gestionar ventanas de contexto largas sin enviar todo el historial al modelo principal. El adaptador se integra con llama.cpp y llama-server mediante el flag `--lora`, y se acompana de un paquete Python para orquestar la curacion del contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter (GGUF) sobre transformer denso ternario (Ternary-Bonsai-2.5-27B, derivado de Qwen3.8-27B) |
| Parametros totales | 655.360 (adaptador LoRA); modelo base 27B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens en el ejemplo de llama-server (`-c 16384`); maximo del modelo base no disponible |
| Tipos de cuantizacion | ternaria (modelo base Ternary-Bonsai); adaptador LoRA en GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA); modelo base en GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango (655.360 parametros, 1,31 MB en GGUF) que se superpone al modelo base ternario Ternary-Bonsai-2.5-27B, derivado de Qwen3.8-27B. La cuantizacion ternaria del modelo base reduce drasticamente el peso en memoria del modelo de 27B, lo que permite ejecutarlo en hardware mas modesto. El adaptador modifica el comportamiento del modelo base para especializarlo en la tarea de curacion de contexto (seleccion, filtrado y compresion de fragmentos de historial de agente).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card remite a la model card del modelo padre y al blog tecnico para detalles de entrenamiento, que no estan incluidos en la informacion proporcionada. La etiqueta "system-1" sugiere un enfoque de decision rapida e intuitiva (frente a razonamiento deliberativo), coherente con la funcion de curador previo al modelo principal.

## Capacidades

- Curacion de contexto: selecciona, filtra y comprime fragmentos del historial de un agente antes de enviarlos al modelo de razonamiento principal.
- Orientado a agentes de codigo (tag `coding-agents`): pensado para pipelines de agentes que trabajan con repositorios y sesiones largas.
- Inferencia rapida tipo System-1: decisiones de seleccion de contexto de baja latencia.
- Integracion con llama.cpp y llama-server mediante `--lora`.
- Uso conjunto con el paquete Python xeditai-ctx para orquestacion.
- Generacion de texto (pipeline text-generation).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision, audio o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Curacion de contexto en agentes de codigo: el adaptador filtra el historial de una sesion de agente (archivos leidos, comandos ejecutados, mensajes) y envia solo los fragmentos relevantes al modelo principal, reduciendo tokens de entrada y coste por llamada.
- Reduccion de coste en pipelines multi-turno: al comprimir el contexto antes de invocar al modelo grande, disminuye el numero de tokens facturados en cada paso del agente.
- Despliegue local con llama.cpp: al ejecutarse sobre un modelo base ternario de 27B, permite montar el curador en una maquina con GPU de consumo o incluso CPU, sin depender de APIs externas.
- Preprocesado en sistemas RAG: selecciona los pasajes recuperados mas relevantes antes de pasarlos al modelo generador, mejorando la relacion senal-ruido del prompt.
- Agentes de larga duracion: con una ventana de 16.384 tokens configurada en llama-server, gestiona sesiones que superan ese limite descartando contexto irrelevante.
- Prototipado de arquitecturas System-1/System-2: sirve como componente de bajo coste para experimentar con separacion entre curador rapido y razonador lento en investigacion aplicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del modelo padre (xeditai/xeditai-ctx) y al blog tecnico para resultados, que no se incluyen en los datos proporcionados.

## Requisitos de hardware

- El adaptador LoRA pesa 1,31 MB; el requisito real lo marca el modelo base Ternary-Bonsai-2.5-27B en cuantizacion ternaria.
- VRAM estimada para el modelo base: no disponible con precision en la informacion proporcionada; la cuantizacion ternaria reduce el peso respecto a un 27B en FP16 (que requeriria ~54 GB).
- GPU recomendadas: no disponible. Por el tamano del modelo base, se espera que requiera GPU de gama alta o profesional (A100, H100) si se ejecuta en precision alta; la version ternaria podria caber en GPUs de consumo con suficiente VRAM.
- Despliegue: llama.cpp / llama-server con `--lora`; el paquete Python xeditai-ctx para orquestacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de curacion de contexto con adaptadores LoRA sobre bases ternarias.

## Limitaciones y advertencias

- El adaptador depende del modelo base exacto (Ternary-Bonsai-2.5-27B-GGUF); no es util sin descargar dicho modelo.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluacion de alucinacion.
- La ventana de contexto del ejemplo es de 16.384 tokens; superarla requiere estrategias adicionales de gestion.
- El modelo base es una cuantizacion ternaria, lo que puede implicar perdida de calidad frente al modelo original en FP16; no se han publicado comparativas.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara el software "AS IS", sin garantias ni responsabilidad sobre resultados.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion externa muy limitados.
- No se han publicado benchmarks propios en la informacion disponible.

## Enlaces

- Hugging Face (adaptador GGUF): https://huggingface.co/xeditai/xeditai-ctx-GGUF
- Modelo padre: https://huggingface.co/xeditai/xeditai-ctx
- Modelo base ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Repositorio GitHub: https://github.com/raycollabs/xeditai-ctx
- Blog tecnico: https://xeditai.com/blog/xeditai-ctx-system-one-curator
