# sciencemj/Qwen4-35B-A3B-4bit-on-ssd

## Resumen

Qwen4-35B-A3B-4bit-on-ssd es una cuantizacion en 4 bits del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario sciencemj. Su particularidad no es la cuantizacion en si, sino el formato: los pesos de los expertos no residen en los ficheros safetensors, sino en un almacen en disco que el motor de inferencia lee bajo demanda. El resultado es un modelo de 35.000 millones de parametros totales (3.000 millones activos) que puede ejecutarse en un Mac con Apple Silicon y 16 GB de memoria unificada, con unos 7,2 GB de RAM en uso y una tasa de 40-50 tokens por segundo en modo turbo.

El modelo solo es utilizable con el motor propietario del autor, dotori (CLI) o Argos (aplicacion de escritorio para macOS). No es compatible con mlx-lm, mlx-vlm, LM Studio, Ollama ni transformers, ya que estos esperan los expertos dentro de los safetensors. La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 34,3 GB.

Su relevancia radica en demostrar una via practica para ejecutar modelos MoE de gran tamano en hardware de consumo con memoria limitada, sacrificando E/S de disco a cambio de no requerir 20 GB o mas de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 256 expertos por capa, 8 activos por token) |
| Parametros totales | 35B (aproximado, segun el nombre del modelo) |
| Parametros activos | 3B (aproximado, segun el nombre del modelo) |
| Longitud de contexto | Hasta 128.000 tokens en modo agente (pi); 64.000 en modo servidor |
| Tipos de cuantizacion | 4 bits (unica disponible en este repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio de dotori (expertos fuera de safetensors, en almacen en disco) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 40 capas y 256 expertos por capa. Cada token activa 8 expertos por capa, ademas de un experto compartido que usan todos los tokens. El repositorio no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde al modelo base Qwen/Qwen4-35B-A3B y no se reproduce aqui.

La innovacion tecnica de esta publicacion es el motor de ejecucion. Los 10.240 expertos (18 GB en 4 bits) permanecen en el SSD. El motor mantiene en memoria un pool de los expertos usados recientemente (unos 2.543 expertos, 4,5 GB) y, cuando un token elige 8 expertos por capa, lee del disco solo los que faltan en el pool. Mientras el SSD sirve esos expertos, la GPU ejecuta el experto compartido y especula que expertos elegira la capa siguiente, precargandolos en segundo plano. El modo turbo, activado por defecto, reduce las paradas entre capas; el modo extreme usa 5 expertos en lugar de 8 y acelera la generacion entre 1,9 y 2,5 veces, a costa de que el modelo tarde mas en cerrar sus razonamientos cuando hay etiquetas think.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento con etiquetas think (modo de pensamiento interno).
- Generacion de codigo, con integracion documentada para el agente de programacion pi, que lee, escribe y ejecuta codigo en el directorio de trabajo.
- Uso como agente con contexto de hasta 128.000 tokens en pi.
- Servidor local con limite de 64.000 tokens de contexto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de escritorio local en Mac de 16 GB: Argos 0.4.6 o posterior integra el modelo en una aplicacion de agendas, tareas, notas y agentes de IA, donde el modelo responde sin salir del equipo y sin consumir memoria que impida tener abiertas otras aplicaciones.
- Agente de programacion en terminal: con `uvx dotori pi` se lanza el agente pi sobre el modelo, que puede leer, modificar y ejecutar codigo en el proyecto con hasta 128.000 tokens de contexto, adecuado para tareas de refactorizacion o correccion de errores en repositorios medianos.
- Chat interactivo en terminal: `uvx dotori` descarga el modelo en el primer arranque y abre una conversacion en la terminal, util para consultas tecnicas y generacion de texto sin infraestructura adicional.
- Ejecucion en portatil con bateria: el modo turbo off usa 8 expertos por palabra y es el que probablemente consume menos energia, segun la model card, por lo que sirve para sesiones largas sin conexion a la red electrica.
- Servidor local de inferencia: el motor admite un limite de 64.000 tokens de contexto en modo servidor con unos 8,5 GB de memoria, util para exponer el modelo a otras herramientas locales del mismo Mac.
- Prototipado de aplicaciones con contexto largo: con 16.000 tokens de prompt el consumo es de 7,9 GB, lo que permite procesar documentos extensos o conversaciones largas en un equipo de consumo sin GPU dedicada.
- Evaluacion de arquitecturas MoE con descarga de expertos en disco: el repositorio y su motor sirven como referencia para investigadores que quieran medir el compromiso entre E/S de SSD, memoria y velocidad en modelos de este tipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son de inferencia: 40-50 tokens por segundo con turbo mode activado, medido en un MacBook Pro con M5 y 16 GB con dotori 0.5.2. El modo turbo multiplica la velocidad por 1,7-1,8 respecto a turbo off, y el modo extreme por 1,9-2,5. El consumo de memoria es de 7,2 GB para preguntas cortas, 7,7 GB tras un prompt de 2.600 tokens, 7,9 GB tras un prompt de 16.000 tokens y hasta 8,5 GB con 64.000 tokens desde dotori 0.5.2.

## Requisitos de hardware

- VRAM/memoria unificada: unos 7,2 GB para preguntas cortas y hasta 8,5 GB con 64.000 tokens de contexto, segun la model card.
- Almacenamiento: 35 GB de disco libre (el repositorio ocupa 34,3 GB).
- GPU: exclusivamente Apple Silicon; no hay soporte documentado para NVIDIA, AMD ni otras plataformas.
- Equipo minimo: Mac con Apple Silicon y 16 GB de memoria unificada, con uv instalado.
- Consumer GPU: si, en el sentido de que cabe en un Mac de 16 GB; no hay datos para GPUs de consumo convencionales.
- Opciones de despliegue: dotori (CLI, `uvx dotori`) y Argos 0.4.6 o posterior. No es compatible con vLLM, llama.cpp, Ollama, LM Studio, mlx-lm, mlx-vlm ni transformers.
- Latencia y throughput: 40-50 tokens por segundo con turbo mode en un MacBook Pro M5 de 16 GB; se espera menos con SSD o memoria mas lentos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sciencemj/Qwen4-35B-A3B-4bit-on-ssd | 35B totales, 3B activos | 64.000-128.000 | Propietario (dotori) | Apache 2.0 | Solo dotori y Argos |
| mlx-community/Qwen4-35B-A3B-4bit | 35B totales, 3B activos | No disponible | MLX (safetensors) | Apache 2.0 | mlx-lm, LM Studio y otros motores MLX |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | No disponible | Safetensors | Apache 2.0 | Ecosistema transformers y derivados |

La diferencia clave frente a la variante de mlx-community es el formato: aquella es compatible con los motores MLX estandar pero requiere cargar todos los pesos en memoria, mientras que esta descarga los expertos del SSD y reduce el consumo a unos 7,2 GB. No se dispone de datos de rendimiento comparativos entre ambas.

## Limitaciones y advertencias

- Dependencia total de dotori o Argos: los ficheros no se pueden abrir con mlx-lm, mlx-vlm, LM Studio, Ollama ni transformers, porque los expertos no estan en los safetensors.
- Exclusivo de Apple Silicon; no hay soporte para otras plataformas.
- El rendimiento depende de la velocidad del SSD: la model card advierte que en Macs con SSD o memoria mas lentos la tasa de tokens por segundo sera menor.
- El modo turbo extreme reduce los expertos activos de 8 a 5 y puede degradar la calidad de las respuestas; ademas, con etiquetas think el modelo tarda mas en cerrar sus razonamientos.
- El consumo de memoria crece con la longitud de la conversacion, hasta 8,5 GB con 64.000 tokens.
- Idiomas soportados, sesgos y tasa de alucinacion no estan documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento no se detallan en este repositorio.
- Repositorio con muy poca traccion (153 descargas, 1 like) y mantenido por un autor individual; el soporte y la continuidad del motor dotori no estan garantizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sciencemj/Qwen4-35B-A3B-4bit-on-ssd
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Motor dotori: https://github.com/sciencemj/dotori
- Aplicacion Argos: https://github.com/sciencemj/argos
- Variante compatible con motores MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- Agente pi: https://pi.dev
- Documentacion de uv: https://docs.astral.sh/uv/
