# webbrain-one/WebBrain-LingLoop-8B-A1.3B-MLX-4bit

## Resumen

WebBrain-LingLoop-8B-A1.3B-MLX-4bit es la conversion a formato MLX con cuantizacion de 4 bits del modelo WebBrain-LingLoop-8B-A1.3B, un transformer con mezcla de expertos (MoE) y arquitectura de capas reutilizadas (looped transformer) construido sobre los pesos base de inclusionAI/Ling-3.0-tiny. Lo desarrolla el usuario webbrain-one y esta empaquetado especificamente para ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo totaliza 7.905.987.712 parametros y ocupa 5,2 GB en el repositorio.

La innovacion principal es el esquema de reutilizacion de capas: en lugar de ejecutar cada capa una sola vez, el modelo reutiliza los pesos de las capas centrales 4 a 19 en una segunda pasada, alcanzando 40 ejecuciones de capa por token. Un adaptador entrenado de 12,63 millones de parametros lee las activaciones de la primera pasada y controla las entradas a atencion y MoE en la segunda. Cada pasada mantiene su propio estado recurrente KDA y su propia cache KV de MLA.

Es relevante porque combina tres tendencias recientes (MoE, looped transformers y cuantizacion de 4 bits para hardware de Apple) en un paquete listo para ejecutar en local con mlx-lm 0.32.2. La validacion publicada es limitada: coincidencia del token superior en 14 de 16 posiciones frente a la referencia PyTorch, y pruebas cortas de aritmetica, chat con streaming y una llamada a herramienta estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas reutilizadas (looped transformer); atencion MLA y estado recurrente KDA |
| Parametros totales | 7.905.987.712 |
| Parametros activos | 1,3B (segun el nombre del modelo; no se detalla el reparto por experto) |
| Longitud de contexto | 32.768 tokens (segun la configuracion del servidor en la validacion) |
| Tipos de cuantizacion | 4-bit MLX affine con group size 64; embedding y cabeza de salida en precision original; adaptador de bucle en FP32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible (se incluye el aviso MIT de inclusionAI como LICENSE.inclusionAI) |
| Formato de pesos | safetensors (MLX), 5,2 GB en el repositorio |

## Arquitectura y entrenamiento

Ling-3.0-tiny ejecuta cada una de sus 24 capas una sola vez. LingLoop reutiliza los pesos de las capas centrales 4 a 19 en una segunda pasada, lo que produce 40 ejecuciones de capa por token. Ambas pasadas parten de la misma salida del preludio. Un adaptador de 12,63 millones de parametros lee las activaciones de la primera pasada y controla las entradas a atencion y MoE en la segunda. Cada pasada mantiene su propio estado recurrente KDA y su propia cache KV de MLA, de modo que el estado no se comparte entre pasadas.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card solo documenta el proceso de conversion: la cuantizacion de 4 bits se aplica a las matrices elegibles, mientras que embedding, cabeza de salida y adaptador de bucle conservan mayor precision. La conversion parte de los pesos originales del publicador, no de un GGUF previamente cuantizado, y el conversor verifica los digests SHA256 de los ficheros de origen antes de convertir.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento aritmetico basico: la validacion incluye una prueba de calculo (17 x 23).
- Llamada a herramientas estructurada (structured tool call), verificada en LingLoop Engine con contexto de 32.768 tokens.
- Chat con streaming, validado en LingLoop Engine.
- Modo thinking configurable mediante la plantilla de chat (`enable_thinking`), desactivado por defecto en el ejemplo de ejecucion.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el paquete MLX 4-bit permite ejecutar el modelo en equipos de sobremesa y portatiles Apple sin GPU dedicada, usando mlx-lm 0.32.2 o LingLoop Engine.
- Prototipado de agentes con tool calling: la validacion confirma una llamada a herramienta estructurada sobre un servidor configurado con 32.768 tokens, adecuado para flujos de agente con contexto moderado.
- Asistente conversacional con streaming: el soporte de chat con streaming en LingLoop Engine lo hace util para interfaces de chat interactivas en local.
- Experimentacion con arquitecturas looped: sirve como banco de pruebas para investigar reutilizacion de capas, adaptadores entre pasadas y el coste de mantener estado KDA y MLA separado por pasada.
- Tareas de calculo y razonamiento corto: la prueba de aritmetica incluida en la validacion sugiere uso en consultas puntuales de calculo, aunque sin benchmarks formales que respalden su fiabilidad.
- Evaluacion comparativa de cuantizacion: al existir una version sin cuantizar del mismo modelo, permite medir el impacto de la cuantizacion 4-bit en la calidad de salida (14 de 16 coincidencias frente a 16 de 16 del puerto sin cuantizar).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es la siguiente:

| Prueba | Resultado |
|---|---|
| Coincidencia del token superior frente a la referencia PyTorch (puerto sin cuantizar, runtime CPU de MLX) | 16 de 16 posiciones muestreadas en cuatro prompts |
| Coincidencia del token superior frente a la referencia PyTorch (export 4-bit) | 14 de 16 posiciones |
| LingLoop Engine: listado de modelo, aritmetica, chat con streaming, tool call estructurada | superadas (peticiones cortas, contexto de 32.768 tokens) |
| Rendimiento en Apple Metal | no medido |

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio pesa 5,2 GB en 4-bit; se recomienda al menos 8 GB de memoria unificada disponible para cargar pesos y cache KV.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra), ya que el formato es MLX.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este export, que depende de MLX.
- Despliegue: mlx-lm 0.32.2 con mlx 0.32.5, o LingLoop Engine (https://github.com/esokullu/lingloop-engine). Requiere `--trust-remote-code` con mlx-lm.
- Latencia y throughput: no disponibles; el rendimiento en Metal no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WebBrain-LingLoop-8B-A1.3B-MLX-4bit | 7,9B totales, 1,3B activos | 32.768 | 4-bit MLX | no disponible | Hugging Face (webbrain-one) |
| WebBrain-LingLoop-8B-A1.3B (base) | 7,9B totales, 1,3B activos | no disponible | sin cuantizar | no disponible | Hugging Face (webbrain-one) |
| inclusionAI/Ling-3.0-tiny | no disponible | no disponible | no disponible | MIT (aviso incluido) | Hugging Face (inclusionAI) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La validacion 4-bit solo coincide con la referencia en 14 de 16 posiciones muestreadas; la cuantizacion introduce divergencias medibles en la generacion.
- El rendimiento en Apple Metal no se ha medido; solo hay datos del runtime CPU de MLX.
- Las pruebas funcionales (aritmetica, chat, tool call) fueron peticiones cortas, no evaluaciones exhaustivas.
- La licencia del modelo no esta declarada. Solo se incluye el aviso MIT de inclusionAI para los pesos base; el uso comercial del checkpoint looped y del adaptador no esta cubierto explicitamente.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion mas alla de lo esperable en un modelo de este tamano.
- Depende de `--trust-remote-code` con mlx-lm, lo que implica ejecutar codigo del repositorio (`lingloop_mlx_model.py`); conviene revisarlo antes de usarlo en produccion.
- Requiere versiones concretas de dependencias (mlx 0.32.5, mlx-lm 0.32.2); otras versiones pueden no ser compatibles.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B-MLX-4bit
- Modelo base looped: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B
- Pesos base originales: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- LingLoop Engine: https://github.com/esokullu/lingloop-engine
- MLX-LM: https://github.com/ml-explore/mlx-lm
- Fichero de validacion: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B-MLX-4bit/blob/main/VALIDATION.json
