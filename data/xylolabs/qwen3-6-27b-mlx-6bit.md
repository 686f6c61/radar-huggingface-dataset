# Xylolabs/Qwen3.6-27B-MLX-6bit

## Resumen

Xylolabs/Qwen3.6-27B-MLX-6bit es una cuantizacion en 6 bits del modelo Qwen/Qwen3.6-27B, publicada por Xylolabs en formato MLX (safetensors) para su ejecucion en hardware Apple Silicon. Se trata de un modelo de lenguaje causal de 27.000 millones de parametros con arquitectura hibrida que combina capas de atencion lineal Gated DeltaNet con capas de atencion completa Gated Attention, disenado para generacion de texto, razonamiento y codigo.

La cuantizacion se ha realizado con OBS/GPTQ con un tamano de grupo de 64 y un promedio de 6,51 bits efectivos por peso, lo que reduce el peso total a 22,357 GB frente a los aproximadamente 54 GB de la version BF16. El modelo base Qwen3.6-27B destaca por su enfoque en programacion agentica, con soporte para razonamiento en multiples pasos y preservacion del contexto de razonamiento entre turnos.

Es relevante ahora porque permite ejecutar un modelo de 27B con ventana de contexto nativa de 262.144 tokens (extensible hasta 1.010.000) en equipos Apple Silicon con memoria unificada, manteniendo una fidelidad respecto al modelo BF16 muy alta (97,56 % de coincidencia top-1 en WikiText-2 y 98,25 % en chat).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 27B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | 6-bit affine (group_size 64), 6,51 bits efectivos por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 5 shards |
| Tamano del repo | 22,4 GB (22,357 GB en pesos) |
| Libreria | mlx / mlx-lm |
| Modelo base | Qwen/Qwen3.6-27B (revision 1cda14dd71a3) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura causal de 64 capas con dimension oculta de 5120, embedding de 248.320 tokens (con padding) y FFN de dimension intermedia 17.408. La disposicion de capas combina 48 cabezas de atencion lineal (16 para QK y 48 para V, dimension 128) en el bloque Gated DeltaNet con 24 cabezas de consulta y 4 de clave-valor (dimension 256, RoPE de 64) en el bloque Gated Attention. Incluye MTP (multi-token prediction) entrenado con multiples pasos, lo que habilita decodificacion especulativa nativa.

El modelo base fue preentrenado y postentrenado por Qwen (Alibaba), priorizando estabilidad y utilidad real segun la model card. La cuantizacion de Xylolabs aplica OBS/GPTQ con group_size=64: los modulos embed_tokens y lm_head se mantienen en 8 bits affine, las 64 capas de linear_attn, self_attn y mlp en 6 bits affine, y las normas en bfloat16. La evaluacion frente a la referencia BF16 reporta una KL de 0,005205 en WikiText-2 (97,56 % top-1) y 0,002666 en chat (98,25 % top-1), con 7/7 aciertos en la comprobacion de respuestas.

## Capacidades

- Generacion de texto y razonamiento en multiples pasos.
- Programacion agentica: flujos de frontend y razonamiento a nivel de repositorio.
- Preservacion del contexto de razonamiento entre mensajes historicos (thinking preservation).
- Decodificacion especulativa mediante MTP (multi-token prediction).
- Ventana de contexto larga: 262.144 tokens nativos, extensible hasta 1.010.000.
- Modelo base con Vision Encoder (segun la model card de Qwen3.6-27B); esta cuantizacion se distribuye como text-only.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Programacion asistida en repositorios: el modelo puede razonar sobre codebases completos aprovechando la ventana de 262.144 tokens y la preservacion del contexto de razonamiento, reduciendo la necesidad de repetir contexto en iteraciones de desarrollo.
- Agentes de codigo en pipelines de CI/CD: la decodificacion especulativa via MTP acelera la generacion, y la fidelidad del 98 % top-1 frente a BF16 permite usarlo en tareas de generacion de parches y revision de codigo.
- Asistente de desarrollo en equipos Apple Silicon: al estar en formato MLX 6-bit (22,357 GB), puede ejecutarse localmente en Mac con memoria unificada suficiente, sin depender de la nube.
- Analisis de documentos extensos: con contexto de 262.144 tokens, admite el procesamiento de libros tecnicos, contratos o informes completos en una sola pasada.
- Generacion de texto conversacional de largo alcance: la evaluacion en chat (KL 0,002666, top-1 98,25 %) indica que la cuantizacion preserva el comportamiento conversacional del modelo BF16.
- Prototipado rapido en investigacion: permite comparar el comportamiento del modelo Qwen3.6-27B en local con un coste de memoria muy inferior al BF16, manteniendo alta fidelidad.
- Despliegue en entornos con memoria limitada: la variante 6-bit ofrece un equilibrio entre tamano (22,357 GB) y precision, adecuada para estaciones de trabajo con 32-64 GB de memoria unificada.

## Benchmarks y rendimiento

Resultados de la cuantizacion frente a la referencia BF16 de Qwen/Qwen3.6-27B (step=1024), segun la model card:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 29,080 | 0,002949 | 98,00 | no disponible | no disponible | 0,001016 | 98,56 | 7/7 |
| Xylolabs MLX 6-bit | 22,357 | 0,005205 | 97,56 | 0,002666 | 98,25 | 0,003258 | 98,03 | 7/7 |
| Xylolabs MLX 4-bit | 15,995 | 0,028544 | 93,56 | no disponible | no disponible | 0,036375 | 94,11 | 7/7 |
| Xylolabs MLX 3-bit | 13,901 | 0,081288 | 88,78 | 0,115968 | 88,80 | 0,114786 | 88,72 | 6/7 |

La model card del modelo base menciona resultados de benchmarks de lenguaje (comparando con Qwen3.5-27B, Qwen3.5-397B-A17B, Gemma4-31B, Claude 4.5 Opus y Qwen3.6-35B-A3B), pero la tabla aparece truncada en la informacion proporcionada, por lo que no se incluyen cifras concretas.

## Requisitos de hardware

- Memoria necesaria para inferencia: aproximadamente 22,4 GB de pesos en 6 bits; con overhead de contexto y KV cache, se recomienda al menos 32 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (MLX), tipicamente Mac con chip M-series y 32 GB o mas de memoria unificada.
- GPU dedicadas (NVIDIA): este formato MLX no esta pensado para CUDA; para A100, H100 o RTX 4090 habria que usar el modelo base en formato Transformers/vLLM.
- Cabe en GPU consumer: si, en equipos Apple Silicon con 32 GB o mas de memoria unificada; en NVIDIA consumer (RTX 4090, 24 GB) el margen es muy ajustado para 22,4 GB de pesos mas KV cache.
- Opciones de despliegue: mlx-lm (CLI y API), oMLX >= 0.8.6rc1 con MTP especulativo activado (mtp_enabled = true).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3.6-27B-MLX-6bit | 27B | 262.144 (ext. 1.010.000) | Apache 2.0 | MLX safetensors 6-bit | Cuantizacion GPTQ, 22,357 GB |
| Qwen/Qwen3.6-27B (BF16) | 27B | 262.144 (ext. 1.010.000) | Apache 2.0 | Transformers safetensors | Referencia sin cuantizar |
| Xylolabs/Qwen3.6-27B-MLX-4-bit | 27B | 262.144 (ext. 1.010.000) | Apache 2.0 | MLX safetensors 4-bit | 15,995 GB, top-1 93,56 % |
| Xylolabs/Qwen3.6-27B-MLX-8-bit | 27B | 262.144 (ext. 1.010.000) | Apache 2.0 | MLX safetensors 8-bit | 29,080 GB, top-1 98,00 % |

## Limitaciones y advertencias

- La cuantizacion 6-bit introduce una perdida medible de fidelidad frente a BF16 (KL 0,005205 en WikiText-2), aunque menor que la de las variantes 4-bit y 3-bit.
- El formato MLX esta orientado a Apple Silicon; no es directamente desplegable en vLLM, TGI o llama.cpp sin conversion.
- La model card de esta cuantizacion indica que los pesos son text-only, aunque el modelo base Qwen3.6-27B incluye Vision Encoder; las capacidades de vision no estan garantizadas en esta version.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen/Qwen3.6-27B.
- El contexto extendido hasta 1.010.000 tokens no ha sido validado en esta cuantizacion segun la informacion disponible.
- La decodificacion especulativa MTP requiere oMLX >= 0.8.6rc1; en versiones anteriores no estara disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Blog de Qwen3.6-27B: https://qwen.ai/blog?id=qwen3.6-27b
- Qwen Chat: https://chat.qwen.ai
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit/blob/main/BENCHMARKS.md
