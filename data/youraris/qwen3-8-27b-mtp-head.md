# YourAris/Qwen3.8-27B-MTP-Head

## Resumen

Qwen3.8-27B-MTP-Head es un artefacto de pesos publicado por el usuario YourAris que contiene, aislada en un único fichero, la cabeza de predicción multi-token (MTP, multi-token prediction) del modelo Qwen3.8-27B del equipo Qwen (Alibaba Cloud). No es un modelo independiente: es una capa adicional de 15 tensores en bf16 (0,85 GB) extraída del último shard de Qwen3.8-27B y empaquetada sin modificar, destinada a habilitar decodificación especulativa en servidores de inferencia compatibles, en concreto Aris Server.

Su relevancia práctica es de rendimiento: la cabeza propone varios tokens futuros por ronda y el modelo base los verifica en una sola pasada, aceptando únicamente los que coinciden con su propia distribución. El autor reporta aceleraciones de 1,6x a 3,3x en decodificación sobre Apple Silicon (M4 Pro, 48 GB) con el modelo Aris 3.8-27B en 8 bits, según el tipo de prompt. El repo tiene 0 descargas y 0 likes en el momento de la consulta y está orientado exclusivamente al ecosistema MLX de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de prediccion multi-token (MTP) acoplada a un transformer Qwen3.8-27B; 15 tensores en bf16 |
| Parametros totales | No disponible (el repo pesa 0,85 GB en bf16; el numero exacto de parametros de la cabeza no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para la cabeza; el modelo base Qwen3.8-27B no se detalla en la informacion proporcionada |
| Tipos de cuantizacion | La cabeza se distribuye en bf16; el autor menciona copias de la capa de salida en 4 bits usadas por el servidor para el borrador |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`mtp.safetensors`), libreria MLX |

## Arquitectura y entrenamiento

La cabeza MTP es una capa extra que Qwen entrenó junto a Qwen3.8-27B para predecir el token siguiente al siguiente. El fichero contiene los tensores bajo el prefijo `mtp.` copiados tal cual desde `model-00018-of-00018.safetensors` de Qwen/Qwen3.8-27B (revision `37561816e6`, sha256 `1d3479509e21…`), con sha256 `0568cdf46332…` para el fichero resultante. Los pesos de normalización de la cabeza están almacenados con centrado en cero, de modo que la capa aplica `1 + w`; el empaquetador los conserva así y es el servidor (Aris Server) quien suma 1 al cargarlos.

El mecanismo de decodificación especulativa funciona por rondas: la cabeza propone los próximos tokens, el modelo base verifica todas las propuestas en una pasada cuyo coste equivale aproximadamente al de generar un token, y se conservan las propuestas aceptadas, de forma que el texto final sigue proviniendo del modelo base. Aris Server ajusta dinámicamente el número de borradores por ronda (hasta 5 por defecto) según el tipo de texto: más en código y en ediciones que copian contenido previo, menos en prosa. No se dispone de información sobre el dataset de entrenamiento de la cabeza, el número de tokens vistos ni si hubo etapas de RLHF o DPO.

## Capacidades

- Decodificación especulativa: acelera la generación del modelo base Qwen3.8-27B y de fine-tunes construidos sobre él (por ejemplo, Aris 3.8-27B) sin alterar la distribución de salida del modelo.
- Predicción multi-token: propone varios tokens futuros por ronda, verificados en una sola pasada del modelo base.
- Adaptación dinámica del número de borradores según el tipo de prompt (código, edición de ficheros, prosa, respuesta sobre contexto largo).
- Integración con Aris Server 0.3.0 o superior, donde se usa por defecto para `aris-3.8-27b` y se desactiva con `--no-mtp`.
- Configuración manual en `models.toml` para otros modelos derivados de Qwen3.8-27B.
- No es un modelo generativo por sí mismo: no tiene capacidades propias de chat, tool calling, agentes, visión ni multilingüismo; estas dependen del modelo base al que acompaña.

## Casos de uso

- Aceleración de generación de código en local: en un M4 Pro con 48 GB y el modelo en 8 bits, la decodificación pasa de 8,7 a 23,9 tokens/s en prompts de escritura de código (2,75x), lo que hace viable el uso interactivo de un modelo de 27B en hardware de consumo Apple.
- Edición de ficheros grandes: con un fichero de 11k tokens, la velocidad sube de 8,4 a 27,3 tokens/s (3,27x), el mejor caso reportado, porque las ediciones que copian texto previo tienen una tasa de aceptación de borradores cercana al 100 %.
- Tareas de agente de codificación (por ejemplo, Claude Code): el autor reporta una tarea completa en 150 s con la cabeza frente a 241 s sin ella, una reducción de aproximadamente el 38 % en tiempo total.
- Respuestas sobre contextos largos: con 20k tokens de contexto, la velocidad pasa de 8,2 a 18,3 tokens/s (2,24x), útil en resumen y QA sobre documentos extensos en local.
- Razonamiento con modo thinking: en prompts de código con razonamiento previo, la mejora es de 8,7 a 16,9 tokens/s (1,95x), menor que en código directo porque la prosa del razonamiento acepta menos borradores.
- Despliegue en Mac con 32 GB: con el modelo en 4 bits y la cabeza, quedan unos 50k tokens de contexto disponibles (63k sin la cabeza), lo que permite asistentes locales con ventanas de contexto amplias en equipos de gama media.
- Integración en pipelines de Aris Code / Aris Local: la instalación se automatiza con `uv tool install aris-server` y `aris-server pull aris-3.8-27b`, sin configuración manual de la cabeza.

## Benchmarks y rendimiento

Rendimiento de decodificación de Aris 3.8-27B en 8 bits sobre M4 Pro Mac mini con 48 GB, 400 tokens en modo greedy, medido con `bench/speed_served.py`:

| Prompt | Sin la cabeza (tokens/s) | Con la cabeza (tokens/s) | Mejora |
|---|---|---|---|
| Escribir codigo | 8,7 | 23,9 | 2,75x |
| Escribir codigo con razonamiento previo | 8,7 | 16,9 | 1,95x |
| Explicar algo en prosa | 8,6 | 18,4 | 2,16x |
| Editar un fichero de 11k tokens | 8,4 | 27,3 | 3,27x |
| Responder desde un contexto de 20k tokens | 8,2 | 18,3 | 2,24x |

Con la build de 4 bits de Aris 3.8-27B, el mismo benchmark da 22,6 a 30,2 tokens/s con la cabeza, frente a 13,9 a 15,7 tokens/s sin ella (1,62x a 2,09x). En una tarea de codificacion con Claude Code, el tiempo total fue de 150 s con la cabeza y 241 s sin ella.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- La cabeza ocupa unos 0,45 GB en memoria con el modelo en 8 bits; en la build de 8 bits se suma además una copia en 4 bits de la capa de salida del modelo, de 0,72 GB.
- El modelo base Qwen3.8-27B en 8 bits requiere aproximadamente 27 GB de pesos; en 4 bits, alrededor de 14 GB.
- En un Mac de 32 GB con la build de 4 bits y la cabeza quedan unos 50k tokens de contexto (63k sin la cabeza).
- Hardware validado por el autor: Mac mini M4 Pro con 48 GB. No hay datos de rendimiento en GPUs NVIDIA ni en otros equipos.
- Despliegue: Aris Server (instalable con `uv tool install aris-server`), librería MLX. `mlx-lm` descarta los tensores `mtp.*` al cargar un modelo, por lo que no sirve para ejecutar la cabeza.
- Latencia y throughput estimados: los valores de la tabla de benchmarks (8,2 a 27,3 tokens/s según prompt y cuantización en M4 Pro de 48 GB).

## Comparativa con modelos similares

No hay modelos comparables directos en la informacion disponible: la cabeza MTP es un artefacto auxiliar específico de Qwen3.8-27B, no un modelo de propósito general. La comparación relevante es entre ejecutar Qwen3.8-27B con y sin la cabeza, cubierta en la tabla de benchmarks.

| Aspecto | Qwen3.8-27B con MTP head | Qwen3.8-27B sin MTP head | Cabeza MTP aislada (este repo) |
|---|---|---|---|
| Funcion | Modelo generativo con decodificacion especulativa | Modelo generativo estandar | Capa auxiliar de prediccion multi-token |
| Tamano en disco | Modelo base + 0,85 GB | Modelo base | 0,85 GB |
| Velocidad (8 bits, M4 Pro) | 16,9 a 27,3 tokens/s | 8,2 a 8,7 tokens/s | No aplica por si sola |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Disponibilidad | Qwen/Qwen3.8-27B + este repo | Qwen/Qwen3.8-27B | YourAris/Qwen3.8-27B-MTP-Head |

## Limitaciones y advertencias

- La ganancia depende del texto: alrededor de la mitad de los borradores se aceptan en prosa, y casi todos cuando una edición copia contenido previo. Donde la especulación no compensa, Aris Server decodifica sin ella.
- Fine-tunes: la cabeza se entrenó con Qwen3.8-27B; la tasa de aceptación con un fine-tune depende de cuánto se haya alejado del modelo original. Los números publicados corresponden a Aris 3.8-27B.
- La salida greedy puede diferir ligeramente: el modelo verifica cada borrador, pero una pasada sobre varios tokens redondea de forma algo distinta a una pasada sobre uno solo, por lo que en empates casi exactos puede elegirse otro token.
- Una sola petición a la vez: la especulación solo actúa cuando una petición decodifica en solitario; con varias concurrentes se decodifica como antes.
- Consumo de memoria adicional: 0,45 GB para la cabeza en 8 bits más 0,72 GB para la copia en 4 bits de la capa de salida en la build de 8 bits.
- No es utilizable con `mlx-lm` (descarta los tensores `mtp.*`); requiere un servidor que ejecute la cabeza, como Aris Server.
- Licencia Apache-2.0, igual que Qwen3.8-27B, sin restricciones adicionales para uso comercial. El empaquetador declara no estar afiliado ni respaldado por Alibaba Cloud.
- El repositorio no tiene descargas ni likes registrados y no declara idiomas soportados ni pipeline; la madurez del artefacto depende del proyecto Aris.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/YourAris/Qwen3.8-27B-MTP-Head
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fine-tune asociado: https://huggingface.co/YourAris/Aris-3.8-27B-MLX-8bit
- Servidor de inferencia: https://github.com/kennysarnoski-jarvis/aris-server
- Sitio del empaquetador: https://youraris.com
