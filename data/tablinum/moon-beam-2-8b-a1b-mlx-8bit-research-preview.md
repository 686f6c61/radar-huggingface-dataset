# tablinum/Moon-Beam-2-8B-A1B-MLX-8bit-Research-Preview

## Resumen

Moon-Beam 2 · 8B-A1B · Research MLX 8-bit es una build experimental de cuantización en 8 bits para MLX, el framework de Apple para Apple silicon, del modelo MoE Moon-Beam 2 (8B de parámetros totales, ~1B activos) desarrollado por tablinum. El paquete ocupa 8,87 GB en dos ficheros safetensors y expone una ventana de contexto de 131.072 tokens.

No se trata de la release final, sino de la primera fase del experimento Moon-Beam 2: un adaptador pequeño (0,29 % de los parámetros) entrenado sobre Moon-Beam 1 durante 14M de tokens para que las capas intermedias se ejecutasen dos veces. El resultado mostró cambios mínimos, y por eso esta build ejecuta esas capas una sola vez. El autor recomienda usar la build MLX 8-bit terminada (misma huella de memoria, 3,1M tokens de contexto) para uso diario, y mantiene esta página para reproducir el experimento.

Su relevancia es acotada pero concreta: es un caso de estudio reproducible sobre inferencia MoE en Apple silicon con decodificación de "thinking" activada por defecto, y sirve como referencia de cómo se empaquetan pesos MLX 8-bit con cuantización afín de grupo 64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `bailing_hybrid`), capas intermedias ejecutadas una vez en esta build |
| Parametros totales | 8B (nomenclatura 8B-A1B; recuento sin verificar, no inferir tamaño de pesos) |
| Parametros activos | ~1B (según nomenclatura A1B del autor) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | 8-bit afín (affine) con group size 64; existe variante MLX 4-bit en otro repo |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | MLX (safetensors en dos shards, 8,87 GB), librería `mlx` |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) etiquetada como `bailing_hybrid` en los metadatos de Hugging Face, con 8B de parámetros totales y aproximadamente 1B activos por token. Esta build concreta corresponde al primer experimento de la familia Moon-Beam 2: se entrenó un adaptador que representa el 0,29 % de los parámetros de Moon-Beam 1 sobre 14M de tokens, con el objetivo de que las capas intermedias se ejecutasen dos veces (dos pasadas por el mismo bloque). Los pesos resultantes se cuantizaron después a 8 bits afín con grupo de 64 para MLX.

El experimento no prosperó: ejecutar dos veces las capas intermedias apenas movió las métricas, de modo que esta build las ejecuta una vez. La evolución posterior de la familia pasó por un checkpoint completo (entrenamiento de los 8B parámetros con el bucle activo durante 2.278 pasos, ~300M tokens) y una fase final de contexto largo entrenada con secuencias de 384K tokens que alcanza 3,1M de tokens de ventana. No se detallan en la información disponible la composición exacta del dataset, ni si hubo RLHF/DPO, ni innovaciones técnicas más allá del bucle de capas y la plantilla de chat con modo "thinking".

## Capacidades

- Generación de texto en inglés con modo "thinking" activado por defecto (etiquetas think), desactivable mediante `chat_template_kwargs` o `--chat-template-args`.
- Conversación multi-turno mediante `chat_template.jinja`; el pipeline declarado es `text-generation` y el tag incluye `conversational`.
- Aritmética básica y tareas de razonamiento de tipo ARC-Challenge, MMLU y GSM8K (medidas sobre el adaptador, no sobre esta build).
- Ventana de contexto de 131.072 tokens para entradas largas.
- Inferencia local en Apple silicon mediante Metal/MLX, con servidor compatible con la API de OpenAI (`mlx_lm.server`).
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Reproducción del experimento de bucle de capas: cargar esta build con `mlx_lm` y comparar con Moon-Beam 1 para validar que la doble pasada apenas altera resultados; es el propósito explícito de la página.
- Benchmark de cuantización 8-bit en Apple silicon: medir perplejidad y calidad de generación frente a los pesos completos o a la variante MLX 4-bit del mismo experimento.
- Prototipado de asistentes conversacionales en local en un Mac: levantar `mlx_lm.server` en `127.0.0.1:8000/v1` y consumirlo desde un cliente compatible con OpenAI.
- Experimentos de razonamiento con modo "thinking": comparar respuestas con y sin `enable_thinking` en problemas tipo GSM8K o ARC-Challenge para estudiar el coste/beneficio del modo razonamiento.
- Evaluación de prompts largos de hasta 131K tokens en un equipo de sobremesa Apple: resumen o pregunta-respuesta sobre documentos extensos, asumiendo la limitación de idioma inglés.
- Docencia e investigación sobre arquitecturas MoE híbridas: inspeccionar `config.json` y la plantilla de chat para entender el enrutado de expertos y el formato MLX de pesos cuantizados.
- Base para pipelines de evaluación comparativa de modelos pequeños en Mac: integrar esta build en un arnés de evaluación junto a la build final MLX 8-bit y la versión GGUF.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden al adaptador de investigación (Moon-Beam 1 frente a la build con una y dos pasadas), no a esta build MLX 8-bit:

| Modelo | ARC-Challenge | MMLU | GSM8K |
|---|---:|---:|---:|
| Moon-Beam 1 | 90,7 % | 66,6 % | 89,0 % |
| Research build, 1 pasada | 90,7 % | 67,8 % | 87,0 % |
| Research build, 2 pasadas | 91,3 % | 66,6 % | 87,0 % |

El autor indica explícitamente que estas cifras se midieron sobre el adaptador y no sobre este fichero, y que no ha medido ni la velocidad en Apple silicon ni la fidelidad de esta cuantización respecto a los pesos completos.

## Requisitos de hardware

- Memoria: los pesos ocupan 8,87 GB; el consumo real de inferencia será superior por KV cache y overhead de MLX (no medido por el autor).
- Hardware objetivo: exclusivamente Macs con Apple silicon (Metal/MLX). No hay soporte para CUDA ni ROCm en este formato.
- No cabe en GPUs consumer de NVIDIA por formato incompatible (MLX), aunque el tamaño sí sería manejable en una tarjeta de 12-16 GB si se usase la versión GGUF.
- Despliegue: `mlx-lm>=0.32` (`mlx_lm.generate` y `mlx_lm.server` con endpoint compatible OpenAI). Existen alternativas de la misma familia en GGUF, NVFP4 y NPU.
- Latencia y throughput: no disponibles; el autor declara no haber medido la velocidad de esta build en Apple silicon.
- Ajustes obligatorios de muestreo (`--temp 1.0 --top-p 0.95 --top-k 20 --max-tokens 32768`) para evitar bucles de repetición con decodificación greedy y los límites por defecto de 100 y 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Moon-Beam 2 Research MLX 8-bit (este) | 8B totales / ~1B activos | 131.072 | ARC 90,7 / MMLU 67,8 / GSM8K 87,0 (medido en el adaptador) | MIT | MLX 8-bit en HF |
| Moon-Beam 2 MLX 8-bit (build final) | 8B / ~1B activos | 3,1M | no disponible en la información | MIT | MLX 8-bit en HF |
| Moon-Beam 2 GGUF (build final) | 8B / ~1B activos | 3,1M | no disponible en la información | MIT | GGUF en HF |
| Moon-Beam 2 NVFP4 / NPU (research) | 8B / ~1B activos | 131.072 | no disponible | MIT | NVFP4 y NPU en HF |

No se dispone de datos de modelos de terceros comparables (misma categoría MoE ~8B/1B activos) en la información proporcionada.

## Limitaciones y advertencias

- Build de investigación sin medir: no hay cifras de velocidad en Apple silicon ni de fidelidad respecto a los pesos completos.
- No supera a Moon-Beam 1 en los benchmarks publicados; el bucle de doble pasada no aportó ganancias.
- Contexto limitado a 131K tokens frente a los 3,1M de la build final; para producción conviene usar la release terminada.
- Solo inglés; no se documentan otros idiomas.
- Riesgo de bucles de repetición con decodificación greedy; exige los parámetros de muestreo y longitud recomendados.
- Modo "thinking" activado por defecto, lo que incrementa el consumo de tokens si no se desactiva.
- Cuantización 8-bit afín de grupo 64: posible degradación de calidad frente a los pesos originales, no cuantificada por el autor.
- Licencia MIT, permisiva para uso comercial, pero al ser pesos derivados de Moon-Beam 1 conviene revisar la licencia del modelo base antes de un uso comercial en serio.
- No hay soporte de tool calling, agentes ni visión documentado.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit-Research-Preview
- Modelo base (adaptador de investigación): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- Build MLX 8-bit terminada: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit
- Moon-Beam 2 GGUF (release final): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Pesos completos Moon-Beam 2: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- GGUF de investigación: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research
- NPU research preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NPU-Research-Preview
- NVFP4 research preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4-Research-Preview
- MLX 4-bit research preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-Research-Preview
- GGUF checkpoint 1: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Moon-Beam 1 GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
