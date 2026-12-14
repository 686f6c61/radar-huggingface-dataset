# Xylolabs/Qwen3.6-27B-MLX-8bit

## Resumen

Qwen3.6-27B-MLX-8bit es una conversión al formato MLX del modelo Qwen/Qwen3.6-27B, publicada por Xylolabs. Se trata de una cuantización de 8 bits en safetensors pensada para ejecutarse con la librería `mlx-lm` sobre hardware Apple Silicon (familias M5 Max y M5 Ultra). La conversión es solo de texto: se han eliminado la torre de visión y la capa MTP (multi-token prediction) del modelo original. El resultado es un checkpoint de 28,58 GB que preserva prácticamente el comportamiento del modelo en BF16, con una divergencia KL de 0,002949 en WikiText-2 y una coincidencia top-1 del 98,00 %.

El modelo base es un transformer denso de 27B parámetros de la familia Qwen3.6, distribuido bajo licencia Apache 2.0. La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo de 27B en memoria unificada de Macs de gama alta con contexto de hasta 256K tokens, algo difícil de conseguir con cuantizaciones más agresivas sin degradar la calidad. La cuantización se ha calibrado con OBS/GPTQ sobre las proyecciones sensibles, lo que explica la baja perplejidad adicional.

El modelo conserva el modo de razonamiento por defecto (etiquetas think) y puede desactivarse mediante configuración de plantilla de chat. No se dispone de información sobre idiomas soportados ni sobre benchmarks de tareas (MMLU, HumanEval, etc.) en la documentación proporcionada; los únicos datos de rendimiento son las métricas de fidelidad de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.6), conversión MLX; sin torre de visión ni capa MTP |
| Parametros totales | 27B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | Hasta 256K tokens en configuraciones de 64 GB o más de memoria unificada; 140K en 36 GB con la variante 4-bit; 80K en 48 GB con la variante 8-bit |
| Tipos de cuantizacion | 8 bits (esta release); el autor publica también variantes 3-bit, 4-bit (mixta 4/6-bit con OBS/GPTQ) y 6-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx-lm==0.32.2` |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B es un transformer denso de 27B parámetros. La conversión de Xylolabs elimina la torre de visión y la capa de multi-token prediction (MTP), por lo que el checkpoint resultante es estrictamente de texto. La cuantización a 8 bits se ha realizado con calibración OBS/GPTQ sobre las proyecciones más sensibles, aunque en esta variante de 8 bits todas las capas se mantienen a 8 bits (a diferencia de la 4-bit, que usa 6 bits en `mlp.down_proj` de las capas 0-7 y 56-63 y en `self_attn.v_proj` de las capas 3, 7, 59 y 63).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineamiento. Tampoco se documentan innovaciones de atención (linear attention, decodificación especulativa, etc.) en la información proporcionada. La model card solo detalla el proceso de conversión y cuantización, no el preentrenamiento del modelo original.

## Capacidades

- Generación de texto conversacional y de propósito general, con pipeline `text-generation`.
- Modo de razonamiento activado por defecto (etiquetas think); puede desactivarse con `--chat-template-config '{"enable_thinking": false}'` en `mlx_lm.generate`.
- Conversación multi-turno mediante `mlx_lm.chat`.
- Capacidad de contexto largo: hasta 256K tokens en configuraciones de memoria suficiente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Visión: no soportada (la torre de visión se ha eliminado en la conversión).
- Audio: no soportado.

## Casos de uso

- Asistente conversacional local en Mac: con `mlx_lm.chat` y 64 GB de memoria unificada se puede mantener una conversación multi-turno con hasta 256K tokens de contexto, adecuado para sesiones largas de análisis de documentos sin salir del equipo.
- Procesamiento de documentos extensos: la ventana de 256K permite resumir o extraer información de contratos, informes o libros completos en una sola pasada, con la fidelidad de un modelo de 27B en 8 bits (98 % de coincidencia top-1 frente a BF16).
- Razonamiento asistido con modo think: para tareas de análisis, planificación o resolución de problemas donde interesa que el modelo exponga su cadena de razonamiento antes de responder; se activa por defecto y se desactiva cuando se busca latencia baja.
- Generación de código en entornos sin GPU dedicada: al ejecutarse en Apple Silicon con `mlx-lm`, permite integrar el modelo en flujos de desarrollo locales (autocompletado, revisión de parches) sin depender de servicios en la nube.
- Prototipado de pipelines de NLP en investigación: la licencia Apache 2.0 y el formato MLX facilitan experimentar con un modelo de 27B en un portátil o estación Mac antes de escalar a infraestructura con GPU.
- Evaluación comparativa de cuantizaciones: el autor publica variantes 3/4/6/8 bits con métricas KL y top-1 frente a BF16, lo que permite elegir el equilibrio calidad/memoria adecuado para cada máquina (por ejemplo, 4-bit en 36 GB frente a 8-bit en 48 GB o más).
- Despliegue en estaciones Mac Studio M5 Ultra de 96-512 GB: para servir el modelo a un equipo pequeño con contexto completo de 256K y sin necesidad de GPUs NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de fidelidad de la cuantización frente al mismo modelo en BF16:

| Cuantización | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28,58 GB | 0,002949 | 98,00 % | 0,001016 | 98,56 % |
| Xylolabs MLX 6-bit | 21,86 GB | 0,005205 | 97,564 % | 0,003258 | 98,029 % |
| Xylolabs MLX 4-bit (mixta 4/6-bit OBS) | 15,49 GB | 0,028544 | 93,564 % | 0,036375 | 94,108 % |
| Xylolabs MLX 3-bit | 13,40 GB | 0,081288 | 88,784 % | 0,114786 | 88,716 % |

Medición: WikiText-2 con 80 fragmentos de 512 tokens; texto held-out con 40 fragmentos de 512 tokens.

## Requisitos de hardware

- VRAM/memoria estimada: 28,58 GB de pesos en 8 bits; requiere memoria unificada adicional para el contexto y el estado de inferencia.
- Hardware Apple Silicon soportado según la model card:
  - Mac Studio M5 Max, 40-core GPU, 48 GB: contexto de 80K.
  - Mac Studio M5 Max, 40-core GPU, 64 GB: contexto de 256K.
  - Mac Studio M5 Ultra, 96 GB: contexto de 256K.
  - Mac Studio M5 Max, 40-core GPU, 128 GB: contexto de 256K.
  - Mac Studio M5 Ultra, 256 GB y 512 GB (80-core GPU): contexto de 256K.
- Para 36 GB de memoria unificada se recomienda la variante 4-bit (15,5 GB), que permite 140K de contexto.
- GPUs NVIDIA (A100, H100, RTX 4090): no aplicable; el formato MLX está diseñado para Apple Silicon.
- Opciones de despliegue: `mlx-lm==0.32.2` (comandos `mlx_lm.generate` y `mlx_lm.chat`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / librería | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-MLX-8bit | 27B | Hasta 256K (según memoria) | MLX safetensors, `mlx-lm` | Apache 2.0 | Hugging Face, 116 descargas |
| Xylolabs/Qwen3.6-27B-MLX-4bit | 27B | 140K en 36 GB | MLX safetensors, `mlx-lm` | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.6-27B-MLX-6bit | 27B | No especificado en la información | MLX safetensors, `mlx-lm` | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.6-27B-MLX-3bit | 27B | No especificado en la información | MLX safetensors, `mlx-lm` | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-27B (base) | 27B | No disponible | Pesos originales (formato no indicado) | Apache 2.0 | Hugging Face |

No se dispone de información sobre modelos de otros fabricantes (Llama, Mistral, Gemma, etc.) en la documentación proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Solo texto: la torre de visión y la capa MTP se han eliminado, por lo que no hay capacidades multimodales ni decodificación multi-token especulativa.
- Requiere hardware Apple Silicon y la librería `mlx-lm`; no es desplegable en GPUs NVIDIA ni en stacks como vLLM o TGI sin conversión adicional.
- El contexto máximo efectivo depende de la memoria unificada disponible: 80K en 48 GB, 140K en 36 GB con la variante 4-bit y 256K solo a partir de 64 GB.
- El modo de razonamiento está activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explícitamente.
- No se documentan idiomas soportados; no se puede garantizar calidad multilingüe sin evaluación adicional.
- No se dispone de datos sobre sesgos, tasa de alucinación ni evaluaciones de seguridad del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que la conversión y cuantización son obra suya (ver `NOTICE`); conviene revisar dicho aviso antes de redistribuir.
- El recuento de parámetros no está verificado por Hugging Face; el tamaño de 27B procede del nombre del modelo base.
- Solo 116 descargas y 0 likes en el momento de la consulta: ecosistema pequeño, menor probabilidad de soporte comunitario o incidencias resueltas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del proyecto de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
