# Xylolabs/Nanbeige4.3-3B-Tenstorrent-Tensix

## Resumen

Nanbeige4.3-3B-Tenstorrent-Tensix es una exportación cuantizada en formato BFP8 y BFP4 con empaquetado en tiles para el hardware Tensix de Tenstorrent del modelo base Nanbeige/Nanbeige4.3-3B. Lo publica Xylolabs, un proyecto comunitario no afiliado a Tenstorrent, y va dirigido a ejecutar inferencia de un transformer de 3B de parámetros sobre aceleradores Blackhole y Wormhole mediante el runner propio tensix-runner.

El repositorio ofrece dos variantes de precisión (bfp8-packed y bfp4-packed) que se empaquetan como ficheros de 5,406 GB y 4,316 GB respectivamente, junto con métricas de fidelidad frente al modelo original y tasas de decodificación medidas en un QuietBox 2 con chips Blackhole p300c. Es relevante porque permite desplegar un LLM de 3B en silicio de Tenstorrent sin GPU convencional, con consumo de entre 77 y 233 W según el número de chips, y porque la licencia Apache 2.0 del modelo base facilita su uso comercial.

No se dispone de información en la model card sobre el entrenamiento, el contexto máximo, los idiomas soportados ni las capacidades del modelo original; todos esos datos se marcan como no disponibles a continuación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con capas looped (`num_loops=2` en tensix-runner); detalles del modelo base no disponibles |
| Parametros totales | 3B (según el nombre del modelo base; recuento exacto no disponible) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP8-packed (5,406 GB) y BFP4-packed (4,316 GB); cuantización GPTQ sobre formato BFP de Tensix |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (carpetas `bfp8-packed/` y `bfp4-packed/`), compatibles con la librería transformers y con tensix-runner |

## Arquitectura y entrenamiento

El repositorio no contiene el entrenamiento del modelo, sino una cuantización posterior del modelo base Nanbeige/Nanbeige4.3-3B (revisión upstream 2840e39d). La model card indica que se trata de un decoder looped con `num_loops=2`, una técnica de transformers con bucles que reutiliza bloques para reducir el número de parámetros efectivos. Los pesos se cuantizan con un flujo GPTQ (repositorio tensix-bfp-gptq de Xylolabs) y se empaquetan en tiles con formato BFP8 o BFP4 propios del acelerador Tensix de Tenstorrent.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La fidelidad de la cuantización sí está documentada: BFP8 alcanza un KL medio de 0,006692 con un 97,10 % de top-1 en WikiText-2 y un 97,91 % en el conjunto de chat; BFP4 baja a un KL medio de 0,110068 con un 85,30 % de top-1 en WikiText-2 y un 89,56 % en chat. En la prueba de respuestas, BFP8 acierta 24/33 + 6/7 y BFP4 27/33 + 6/7.

## Capacidades

- Generación de texto autoregresiva en inglés y otros idiomas no confirmados (idiomas soportados no disponibles).
- Inferencia en hardware Tensix de Tenstorrent (Blackhole p300c) con soporte de tensor parallelism (TP2 y TP4).
- Decodificación trazada con kernels personalizados (`--trace --kernels` en tensix-runner).
- Modo greedy de 32 tokens con concordancia prácticamente total frente al modelo de referencia (32/32 en BFP8 con 1 chip; 31+1/32 en BFP4 con 1 chip).
- Capacidades de razonamiento, código, matemáticas, tool calling o agentes: no disponibles en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Inferencia en servidores con aceleradores Tenstorrent: desplegar un LLM de 3B en un QuietBox 2 con Blackhole p300c usando bfp4-packed o bfp8-packed, sin depender de GPUs NVIDIA o AMD, con un consumo medido de 77 a 233 W según el número de chips.
- Prototipado de pipelines de generación de texto en entornos de bajo consumo: con un solo chip Blackhole p300c y BFP4 se obtienen 67,1 tokens/s en decodificación (batch 1) y 56,7 tokens/s con contexto de 4096 tokens, suficiente para asistentes interactivos de un solo usuario.
- Evaluación de fidelidad de cuantizaciones BFP: usar las métricas KL y top-1 publicadas para decidir entre BFP8 (mayor calidad, 5,406 GB) y BFP4 (menor tamaño, 4,316 GB) según la tolerancia a pérdida de precisión.
- Investigación sobre transformers con bucles (looped transformers): el modelo permite ejecutar en hardware Tensix un decoder de 3B con `num_loops=2`, útil para estudiar el equilibrio entre parámetros reutilizados y calidad.
- Benchmarking de tensor parallelism en Tensix: comparar TP1, TP2 y TP4 con los datos de pp512 y tg128 publicados para dimensionar despliegues multi-chip.
- Integración con la librería transformers: al declararse `library_name: transformers` y usar safetensors, el repositorio encaja en flujos estándar de carga de modelos, con la advertencia de que los pesos están empaquetados en tiles Tensix.
- Generación de texto por lotes en entornos de laboratorio: la métrica pp512 (hasta 6.373 tokens/s con BFP4 y TP4) permite estimar el coste de prefill en tareas de resumen o clasificación de documentos cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de fidelidad de cuantización y de rendimiento en hardware:

| Build | Carpeta | Tamano empaquetado | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | KL medio | Respuestas |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs BFP8-packed | `bfp8-packed/` | 5,406 GB | 0,008688 | 97,10 % | 0,003542 | 97,91 % | 0,007847 | 97,07 % | 0,006692 | 24/33 + 6/7 |
| Xylolabs BFP4-packed | `bfp4-packed/` | 4,316 GB | 0,130402 | 85,30 % | 0,072286 | 89,56 % | 0,127517 | 85,68 % | 0,110068 | 27/33 + 6/7 |

Rendimiento en QuietBox 2 (Blackhole p300c, batch 1, decodificación trazada con ttNN 0,83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | d4096 (tok/s) | Potencia (W) | J/tok | Greedy-32 | PCC mínimo de capa |
|---|---:|---:|---:|---:|---:|---:|---|---:|
| `bfp4-packed` | 1 | 3.297 | 67,1 | 56,7 | 78,1 | 1,11 | 32/32 | 0,99999 |
| `bfp4-packed` | 2 (TP2) | 3.934 | 86,8 | 70,5 | 140,5 | 1,35 | 31+1/32 | 0,99999 |
| `bfp4-packed` | 4 (TP4) | 6.373 | 104,9 | 89,3 | 229,0 | 1,99 | 30+2/32 | 0,99999 |
| `bfp8-packed` | 1 | 2.813 | 54,2 | 47,5 | 76,9 | 1,38 | 31+1/32 | 0,99998 |
| `bfp8-packed` | 2 (TP2) | 4.717 | 85,2 | 73,1 | 140,4 | 1,59 | 32/32 | 0,99999 |
| `bfp8-packed` | 4 (TP4) | 4.477 | 87,8 | 77,1 | 233,0 | 2,34 | 32/32 | 0,99999 |

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con núcleos Tensix (Blackhole p300c como referencia; Wormhole aparece en los avisos de marca, sin datos de rendimiento).
- VRAM: no aplica; se ejecuta sobre memoria de los chips Tensix. Los paquetes ocupan 5,406 GB (BFP8) y 4,316 GB (BFP4) en disco.
- Configuraciones probadas: 1 chip, 2 chips (TP2) y 4 chips (TP4), con consumos de 76,9 a 233,0 W.
- GPU de consumo (RTX, etc.): no soportadas por este formato; para ese entorno hay exportaciones alternativas del mismo modelo (GGUF, NVFP4, MLX 8/6/4 bits).
- Despliegue: tensix-runner (comando `tensix-runner run ... --trace --kernels`) sobre ttNN 0,83.0; también etiquetado como compatible con transformers.
- Latencia y throughput: hasta 104,9 tokens/s en tg128 d0 con BFP4 y TP4; 67,1 tokens/s con un solo chip BFP4; coste de 1,11 J/tok (BFP4, 1 chip) a 2,34 J/tok (BFP8, TP4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs Nanbeige4.3-3B-Tenstorrent-Tensix | 3B (base) | No disponible | Apache 2.0 | Hugging Face |
| Nanbeige/Nanbeige4.3-3B (modelo base) | 3B (base) | No disponible | Apache 2.0 | Hugging Face |
| Xylolabs Nanbeige4.3-3B-GGUF | 3B (base) | No disponible | Apache 2.0 | Hugging Face |
| Xylolabs Nanbeige4.3-3B-NVFP4 | 3B (base) | No disponible | Apache 2.0 | Hugging Face |
| Xylolabs Nanbeige4.3-3B-MLX-8bit / 6bit / 4bit | 3B (base) | No disponible | Apache 2.0 | Hugging Face |

Las alternativas comparables son las distintas exportaciones del mismo modelo base para otros formatos y hardware; no se han encontrado en la información proporcionada otros modelos de 3B cuantizados específicamente para Tensix.

## Limitaciones y advertencias

- Los pesos están empaquetados en tiles Tensix; no son directamente cargables en GPU convencionales ni en llama.cpp sin la exportación GGUF correspondiente.
- BFP4 introduce una pérdida notable de fidelidad: 0,110068 de KL medio y 85,30 % de top-1 en WikiText-2 frente a 0,006692 y 97,10 % de BFP8; en tareas sensibles a la precisión se recomienda BFP8.
- No hay datos sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto del modelo base; deben consultarse en la model card upstream Nanbeige/Nanbeige4.3-3B.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Los rendimientos publicados corresponden a un entorno concreto (QuietBox 2, Blackhole p300c, ttNN 0,83.0, kernels proporcionados); otros entornos pueden variar.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar los ficheros LICENSE y NOTICE del repositorio.
- El repositorio no tiene descargas ni «likes» en el momento de la consulta y fue creado en diciembre de 2026; la madurez del ecosistema de herramientas es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revisión upstream: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-tenstorrent-tensix/
- Repositorio de cuantización GPTQ para BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Exportación GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Exportación NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Exportación MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Exportación MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Exportación MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
