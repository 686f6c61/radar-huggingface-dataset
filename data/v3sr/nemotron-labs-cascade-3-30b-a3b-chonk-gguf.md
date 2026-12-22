# V3sr/Nemotron-Labs-Cascade-3-30B-A3B-chonk-GGUF

## Resumen

Repositorio de cuantizaciones GGUF calibradas del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B (31,6 B de parámetros totales, 3 B activos), un transformer híbrido con capas Mamba 2 y mezcla de expertos (MoE) desarrollado por NVIDIA Labs. Lo publica el usuario V3sr bajo el nombre Nemotron-Labs-Cascade-3-30B-A3B-chonk-GGUF y está pensado para ejecutarse en llama.cpp, LM Studio, Ollama y en el runtime chonk.cpp del mismo autor.

El interés técnico del paquete es que documenta por qué las cuantizaciones de 4 bits estándar degradan en este modelo: las filas de los expertos MoE miden 2.688 y 1.856 elementos, valores que no son múltiplos del bloque de 256 de Q4_K o IQ4_XS, por lo que el cuantizador cae a formatos sin calibrar y daña las proyecciones SSM de Mamba y las de atención. Este repo mantiene esas capas críticas en F16, los pesos del router en FP32 y calibra los expertos enrutados con una matriz de importancia de WikiText 2 de 65.536 tokens, publicando tres niveles verificados con divergencia KL media inferior a 0,050 frente a BF16.

Es relevante porque permite desplegar un modelo MoE híbrido de 31,6 B con 3 B activos en GPU de 24 GB y 32 GB, con métricas de calidad verificables (KLD, perplejidad y coincidencia top-1) y sumas de comprobación SHA-256, algo poco habitual en repositorios de cuantización de terceros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Mamba 2 + MoE (tipo nemotron_h_moe) |
| Parámetros totales | 31.577.940.288 (~31,6 B) |
| Parámetros activos | 3 B (según descripción del repositorio) |
| Longitud de contexto | No disponible en la información proporcionada (los ejemplos de lanzamiento usan 16.384 tokens) |
| Tipos de cuantización | Q5_1 con tronco F16, Q5_1/Q8_0 mixto con tronco F16, Q8_0 con tronco F16; calibración imatrix |
| Idiomas soportados | No disponibles |
| Licencia | OpenMDW 1.1 (modelo base); runtime chonk.cpp bajo MIT |
| Formato de pesos | GGUF (llama.cpp, chonk.cpp, LM Studio, Ollama) |
| Tamaño del repo | 93,2 GB (tres ficheros GGUF) |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B (revisión 69f8b672dd1512d2c3025183798d2276ef400c52) |
| Ficheros publicados | Q5_1-F16p (24,65 GiB), Q5_1-Q8_0-F16p (28,92 GiB), Q8_0 (33,20 GiB) |

## Arquitectura y entrenamiento

El modelo base es un híbrido que combina capas de espacio de estados Mamba 2 con capas de atención y una mezcla de expertos de tipo nemotron_h_moe. Las proyecciones SSM (ssm_in, ssm_out, ssm_alpha, ssm_beta), las proyecciones de atención (attn_q, attn_k, attn_v, attn_output), los expertos compartidos (ffn_up_shexp, ffn_down_shexp), los embeddings y la cabeza del modelo se mantienen en F16 en todas las variantes del repo; los pesos del router van en FP32. Los expertos enrutados se cuantizan con una matriz de importancia de WikiText 2 generada con 128 fragmentos (65.536 tokens).

La calibración es el punto diferencial: el autor rechaza explícitamente una variante Q8_0-MXFP4 de 18,66 GiB por medir 0,113518 de KLD media frente a BF16, por encima del umbral de 0,050 que aplica como puerta de calidad. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO, ya que la información proporcionada solo cubre el repositorio de cuantización.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational en el Hub).
- Razonamiento y generación de código: capacidades esperables en un modelo de esta familia, aunque no se documentan evaluaciones específicas en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Uso como agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el Hub no lista idiomas.
- Eficiencia de inferencia por arquitectura MoE: solo 3 B de parámetros activos por token, lo que reduce el coste de cómputo frente a un denso de 31,6 B.
- Ejecución con caché dinámica de expertos en VRAM (llama-moe-cache de chonk.cpp) para GPU de 16 GB y 24 GB.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de 24 GB: usar la variante Q5_1-F16p (24,65 GiB) con llama-server y caché de expertos MoE de 12.288 MiB, manteniendo calientes los expertos activos y transmitiendo los fallos por PCIe. Es el escenario para el que el autor publica los comandos de arranque.
- Servicio de chat con contexto de 16.384 tokens en GPU de 32 GB: la variante Q5_1-Q8_0-F16p (28,92 GiB) cabe residente en VRAM en RTX 5090, A6000 o PRO 6000 sin offload a CPU, con KLD media de 0,022101 frente a BF16.
- Evaluación de calidad de cuantizaciones en pipelines de ML: los recibos cascade3_receipt.json y las sumas SHA-256 permiten reproducir la comparación KLD/perplejidad frente a BF16 y auditar qué variante usar antes de pasar a producción.
- Sustitución directa de llama.cpp en infraestructura existente: los GGUF cargan en llama.cpp estándar, LM Studio y Ollama, de modo que se puede integrar el modelo sin cambiar de runtime ni de formato.
- Prototipado de aplicaciones MoE en hardware limitado: con 3 B activos y caché de expertos, un equipo con GPU de 16 GB puede experimentar con un modelo de 31,6 B totales que de otro modo requeriría 48 GB o más.
- Generación de texto en entornos con requisitos de licencia permisiva: el modelo base se distribuye bajo OpenMDW 1.1 y el runtime chonk.cpp bajo MIT, lo que facilita su incorporación a productos internos siempre que se respeten los términos de OpenMDW.

## Benchmarks y rendimiento

El repositorio publica métricas de fidelidad de cuantización medidas en WikiText 2 test (8 x 512 tokens) frente a la conversión exacta a BF16 de la revisión 69f8b672dd1512d2c3025183798d2276ef400c52:

| Fichero | Tamaño | KLD media vs BF16 | PPL WikiText 2 | Coincidencia top-1 | Objetivo recomendado |
|---|---:|---:|---:|---:|---|
| Q5_1-F16p | 24,65 GiB | 0,026284 +/- 0,001394 | 9,4568 (base 9,4040) | 93,48 % | GPU de 32 GB o 24 GB con caché |
| Q5_1-Q8_0-F16p | 28,92 GiB | 0,022101 +/- 0,001158 | 9,4694 (base 9,4040) | 93,63 % | GPU de 32 GB o 24 GB con caché |
| Q8_0 | 33,20 GiB | 0,017355 +/- 0,001041 | 9,4993 (base 9,4040) | 94,66 % | 48 GB+ o 24 GB con caché |

Variante rechazada: Q8_0-MXFP4 (18,66 GiB) con 0,113518 de KLD media, excluida del repositorio por superar el umbral de 0,050. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: entre 24,65 GiB (Q5_1-F16p) y 33,20 GiB (Q8_0) para carga completa en VRAM; en GPU de 16 GB y 24 GB se usa caché de expertos con offload parcial a CPU.
- GPU recomendadas: RTX 5090, A6000 o PRO 6000 (32 GB o más) para ejecución totalmente residente; RTX 4090/3090 (24 GB) con --moe-cache-mib 12288; GPU de 16 GB mediante chonk.cpp con llama-moe-cache.
- Cabe en GPU de consumo: sí, en 24 GB con la variante Q5_1-F16p y caché de expertos; en 16 GB solo con el esquema de caché de chonk.cpp.
- Opciones de despliegue: llama.cpp (llama-server con --jinja), chonk.cpp v2.0 (releases Linux y Windows CUDA), LM Studio y Ollama.
- Parámetros de servidor documentados: -c 16384, -ngl 99, -cmoe, --moe-cache-mib 12288, -fa on, -ctk q8_0, -ctv q8_0.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-chonk-GGUF (este) | 31,6 B totales / 3 B activos | No disponible (ejemplos a 16.384) | GGUF calibrado, tronco F16 | OpenMDW 1.1 | Hugging Face, llama.cpp, chonk.cpp |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 31,6 B totales / 3 B activos | No disponible | Pesos originales (BF16) | OpenMDW 1.1 | Hugging Face |
| NemoChonk-Nano-95B-A7B-chonk-GGUF | 95 B totales / 7 B activos | No disponible | GGUF calibrado | No disponible | Hugging Face (V3sr) |
| Qwen4-35B-A3B-chonk-GGUF | 35 B totales / 3 B activos | No disponible | GGUF calibrado | No disponible | Hugging Face (V3sr) |

La comparación se limita a los paquetes del mismo autor citados en la model card; no hay datos de benchmarks de tareas que permitan contrastar rendimiento frente a alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; el modelo base no incluye ficha de sesgos en este repositorio.
- Riesgo de alucinación: no evaluado; no hay benchmarks de tareas que permitan estimarlo.
- Idiomas: el Hub no lista idiomas soportados, por lo que no se puede garantizar cobertura multilingüe.
- Contexto: la longitud máxima no está documentada; los ejemplos usan 16.384 tokens y valores superiores no están verificados.
- Licencia: OpenMDW 1.1 no es una licencia permisiva tipo MIT o Apache; conviene revisar sus términos antes de uso comercial. El runtime chonk.cpp sí es MIT.
- Repositorio de terceros: las cuantizaciones las produce V3sr, no NVIDIA; la fidelidad se limita a la puerta KLD <= 0,050 y a la coincidencia top-1 publicada (93,48 % a 94,66 %), no a una equivalencia exacta con BF16.
- En GPU de 16 GB y 24 GB con offload de expertos, el rendimiento depende del ancho de banda PCIe y de la tasa de aciertos de la caché; no se publican cifras de latencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.
- Las etiquetas del Hub incluyen 24gb-gpu y 16gb-gpu, pero no se detalla el consumo real de VRAM en cada configuración.

## Enlaces

- Repositorio GGUF: https://huggingface.co/V3sr/Nemotron-Labs-Cascade-3-30B-A3B-chonk-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Runtime chonk.cpp: https://github.com/V3sr/chonk.cpp
- Releases de chonk.cpp: https://github.com/V3sr/chonk.cpp/releases
- Licencia de chonk.cpp: https://github.com/V3sr/chonk.cpp/blob/main/LICENSE
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Catálogo del autor: https://huggingface.co/V3sr
- Paquete NemoChonk 95B: https://huggingface.co/V3sr/NemoChonk-Nano-95B-A7B-chonk-GGUF
- Paquete Qwen4 35B: https://huggingface.co/V3sr/Qwen4-35B-A3B-chonk-GGUF
