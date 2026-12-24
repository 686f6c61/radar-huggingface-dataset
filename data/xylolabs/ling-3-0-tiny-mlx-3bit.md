# Xylolabs/Ling-3.0-tiny-MLX-3bit

## Resumen

Ling-3.0-tiny-MLX-3bit es una cuantizacion en 3 bits para el framework MLX de Apple del modelo inclusionAI/Ling-3.0-tiny, publicada por Xylolabs. Se trata de un modelo MoE hibrido con razonamiento que combina atencion lineal KDA y atencion latente multicabeza (MLA), disenado para despliegue local y en dispositivos con recursos limitados. El modelo original tiene 7,9 mil millones de parametros totales, de los que solo se activan 1,3 mil millones por token.

La relevancia de esta version cuantizada radica en que reduce el peso del repositorio a unos 4,1 GB, lo que permite ejecutar un modelo de razonamiento y capacidades agenticas en Apple Silicon (MacBook, Mac mini) sin depender de GPUs de centro de datos. Xylolabs aplica cuantizacion GPTQ con precision mixta: capas de atencion y proyecciones sensibles se mantienen en BF16/FP32 sin perdida, mientras que las proyecciones del MLP disperso se comprimen a 3 bits afinos con group_size 64.

El modelo base soporta modo de razonamiento configurable por peticion mediante el parametro `enable_thinking`, lo que permite alternar entre respuestas rapidas y razonamiento multi-paso. Esta ficha describe la version cuantizada MLX 3-bit y referencia los datos del modelo base cuando estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal KDA y MLA (3:1) y FFN MoE disperso |
| Parametros totales | 7,9 mil millones |
| Parametros activos | 1,3 mil millones por token |
| Longitud de contexto | no disponible (el modelo base esta optimizado para contexto largo) |
| Tipos de cuantizacion | 3 bits afinos (group_size=64) en capas MLP dispersas; 8 bits afinos en embeddings y resto de atencion; BF16/FP32 sin perdida en proyecciones criticas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-tiny emplea una arquitectura hibrida lineal que alterna bloques de atencion: por cada bloque de 4 capas, 3 son KDA (Kimi Delta Attention) y 1 es MLA (Multi-Head Latent Attention). El FFN es un MoE disperso con 128 expertos enrutados, de los que se activan 8 expertos enrutados y 1 experto compartido por token, lo que permite mantener 7,9 mil millones de parametros totales con solo 1,3 mil millones activos.

La cuantizacion de Xylolabs aplica un mapa de precision por grupos de capas: las capas `model.layers.{3,7,11,15,19,23}.attention.{embed_q,unembed_out}` y las normas/convoluciones se mantienen en BF16/FP32 sin perdida para compatibilidad con mlx-lm estandar; `word_embeddings`, `lm_head`, `layers.0.mlp.*`, la atencion no critica y `shared_experts.*` se cuantizan a 8 bits afinos; y las 23 capas `mlp.switch_mlp.{gate,up,down}_proj` se cuantizan a 3 bits afinos. El metodo de cuantizacion es GPTQ de OBS.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF/DPO en la informacion proporcionada. El modelo base declara soporte de razonamiento hibrido nativo con modo `enable_thinking` configurable por peticion.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento multi-paso con modo de pensamiento configurable mediante `enable_thinking`.
- Capacidades agenticas y de seguimiento de instrucciones.
- Codigo, razonamiento matematico y cientifico (segun las capacidades declaradas del modelo base).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidad de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Apple Silicon: el modelo puede ejecutarse en MacBook y Mac mini con MLX, ofreciendo razonamiento y conversacion sin conexion a la nube ni GPUs dedicadas, con un peso de 4,1 GB.
- Razonamiento en recursos limitados: gracias a solo 1,3 mil millones de parametros activos por token y a la cuantizacion de 3 bits, es adecuado para tareas de razonamiento en equipos con poca memoria (8 GB o menos), donde modelos densos de tamano comparable no caben.
- Automatizacion de agentes en el borde: el modo `enable_thinking` permite alternar respuestas rapidas para tareas rutinarias con razonamiento multi-paso en el mismo servidor, sin cambiar de modelo.
- Generacion de codigo asistida en local: el modelo base declara rendimiento en tareas de programacion; en su version MLX 3-bit puede usarse para autocompletado y revision de codigo en editores sobre macOS.
- Prototipado de asistentes conversacionales: su formato safetensors MLX y la libreria `mlx_lm` (comando `mlx_lm.generate`) permiten integrarlo rapidamente en prototipos de chat con el pipeline text-generation.
- Investigacion reproducibilidad de cuantizaciones: el repositorio publica divergencia KL y tasa de acierto top-1 frente a BF16 en WikiText-2, chat y prosa, útil para analizar el impacto de la cuantizacion de 3 bits en tareas de razonamiento.

## Benchmarks y rendimiento

Datos de precision de la cuantizacion publicados por Xylolabs (medidos con mlx-lm 0.32.2, arquitectura `bailing_hybrid`, frente a la referencia BF16; ventanas de 80x512 en WikiText-2, 37x512 en chat y 40x512 en prosa):

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit (esta version) | 4,062 | 0,189333 | 81,98% | 0,090432 | 87,89% | 0,130691 | 83,74% | 6/7 |
| MLX 4-bit | 5,521 | 0,061203 | 89,65% | 0,027711 | 93,25% | 0,038613 | 90,60% | 6/7 |
| MLX 6-bit | 6,607 | 0,016817 | 94,14% | 0,008599 | 96,29% | 0,012662 | 94,72% | 6/7 |
| MLX 8-bit | 8,868 | 0,011073 | 95,44% | 0,005724 | 96,97% | 0,008039 | 95,87% | 6/7 |

La referencia BF16 obtiene 6/7 en el answer check con decodificacion voraz. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4,1 GB; la cuantizacion de 3 bits esta orientada a memoria limitada, por debajo de 4,5 bits por peso. El modelo base, con FP8, alcanza un consumo maximo de aproximadamente 8,34 GiB a 8K de contexto en un DGX Spark.
- GPU recomendadas: no disponible para esta version cuantizada. El modelo base se ha validado en NVIDIA DGX Spark, Apple Silicon MacBook y Mac mini.
- Cabe en GPU de consumo: si, en Apple Silicon; el original con FP8 reporta 86-90 tokens/s en un M4 Pro MacBook y 100-105 tokens/s en un DGX Spark.
- Opciones de despliegue: MLX (`mlx_lm.generate --model Xylolabs/Ling-3.0-tiny-MLX-3bit`), con mlx-lm 0.32.2 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta version MLX.
- Latencia y throughput estimados: no disponibles especificamente para la version 3-bit; los datos del modelo base con FP8 se indican arriba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.0-tiny-MLX-3bit (esta version) | 7,9B totales / 1,3B activos | no disponible | MIT | HF, MLX safetensors, 4,1 GB |
| Ling-3.0-tiny-MLX-4bit (Xylolabs) | 7,9B totales / 1,3B activos | no disponible | MIT | HF, MLX safetensors, 5,5 GB |
| Ling-3.0-tiny-MLX-8bit (Xylolabs) | 7,9B totales / 1,3B activos | no disponible | MIT | HF, MLX safetensors, 8,9 GB |
| inclusionAI/Ling-3.0-tiny (BF16/FP8/INT4) | 7,9B totales / 1,3B activos | no disponible | no disponible en la informacion | HF |

La diferencia entre variantes es el compromiso entre memoria y fidelidad: la 4-bit mejora la tasa top-1 en WikiText-2 de 81,98% a 89,65% y reduce la KL de 0,189 a 0,061 a cambio de 1,46 GB adicionales; la 8-bit alcanza 95,44% top-1 con 8,87 GB. Todas las variantes mantienen 6/7 en el answer check.

## Limitaciones y advertencias

- La cuantizacion de 3 bits degrada la fidelidad de forma notable: la divergencia KL en WikiText-2 es de 0,189 frente a 0,011 en 8-bit, y la tasa top-1 cae al 81,98%. Para tareas sensibles a la precision conviene usar 4-bit o superior.
- El modo de razonamiento (`enable_thinking`) y las capacidades agenticas del modelo base pueden verse afectados por la cuantizacion de las proyecciones MLP; no hay evaluaciones especificas publicadas de este efecto.
- Riesgo de alucinacion: al ser el modelo base un modelo de razonamiento de 1,3B parametros activos, la precision en matematicas y hechos puede ser limitada; no hay datos de benchmarks que lo cuantifiquen.
- El repositorio duplica el modelo base y su licencia MIT aplica a esta conversion; conviene revisar las condiciones del modelo original inclusionAI/Ling-3.0-tiny para uso comercial.
- Requiere mlx-lm (version 0.32.2 u superior) para cargar la arquitectura `bailing_hybrid`; no es directamente compatible con llama.cpp, vLLM ni Ollama.
- La metrica de parametros del repositorio figura como "alcance del recuento de parametros sin verificar"; las cifras de parametros provienen del modelo base.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos ni contextos maximos para esta version cuantizada.

## Enlaces

- Repositorio de la version 3-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-3bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Variante 4-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Repositorio de herramientas de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Organizacion inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- ModelScope: https://modelscope.cn/organization/inclusionAI
- OpenRouter (acceso gratuito al modelo base): https://openrouter.ai/inclusionai/ling-3.0-tiny:free
