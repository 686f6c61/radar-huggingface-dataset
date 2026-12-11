# Xylolabs/Qwen3-8B-Base-MLX-6bit

## Resumen

Xylolabs/Qwen3-8B-Base-MLX-6bit es una cuantizacion de 6 bits del modelo base Qwen3-8B-Base de Alibaba Qwen, empaquetada en formato MLX para inferencia nativa en Apple Silicon. No es un modelo nuevo: es una conversion de pesos que aplica una tecnica propietaria de cuantizacion (Full-Hessian Block-OBS combinada con GPTQ intra-bloque) sobre el checkpoint BF16 original, con el objetivo de reducir el espacio en disco y la memoria unificada necesaria sin degradar de forma apreciable la fidelidad respecto al modelo de referencia.

El modelo subyacente, Qwen3-8B-Base, es un transformer causal denso de 8.190.735.360 parametros (6.950 millones sin contar embeddings), 36 capas, atencion GQA con 32 cabezas de consulta y 8 de clave/valor, y una ventana de contexto de 32.768 tokens. Fue preentrenado sobre 36 billones de tokens en 119 idiomas y constituye la generacion Qwen3, sucesora de Qwen2.5. Al ser un modelo *base* (no instruct), no incorpora ajuste por instrucciones ni preferencias humanas.

La relevancia de esta ficha es doble: por un lado, documenta una receta de cuantizacion que reporta divergencias KL muy bajas (0,004402 en WikiText-2 y 0,002395 en prosa retenida) y una concordancia top-1 del 96,67% y 97,52% respectivamente frente al BF16 de referencia; por otro, ofrece una via practica para ejecutar un modelo de 8B en equipos Apple con memoria unificada limitada, usando `mlx-lm` como runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), GQA 32Q/8KV, 36 capas, qk layernorm |
| Parametros totales | 8.190.735.360 (6,95B sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 6 bits affine con group_size=64 en proyecciones; 8 bits affine en embeddings y lm_head; RMSNorm en BF16 |
| Idiomas soportados | No disponible en la model card de la cuantizacion; el modelo base declara 119 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 7,0 GB |
| Libreria | mlx |
| Modelo base | Qwen/Qwen3-8B-Base (commit 49e3418fbbbc) |
| Fecha de publicacion | 2026-12-11 |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-8B-Base: un transformer decoder-only denso con 36 capas, normalizacion RMSNorm aplicada tambien a las consultas y claves (qk layernorm), atencion con grouped-query attention (32 cabezas Q, 8 KV) y embeddings de tokens y cabeza de salida no atados. El preentrenamiento se realizo en tres etapas: la primera orientada a modelado de lenguaje general y conocimiento amplio, la segunda centrada en razonamiento STEM, codigo y logica, y la tercera dedicada a extender la longitud de secuencia hasta 32k tokens para mejorar la comprension de contexto largo. El corpus total asciende a 36 billones de tokens en 119 idiomas, con mezcla de datos de codigo, STEM, razonamiento, libros, multilingue y sintetico, y ajuste de hiperparametros guiado por estudios de scaling law diferenciados para modelos densos y MoE.

Sobre esa base, Xylolabs aplica una cuantizacion post-entrenamiento en dos pasadas: Full-Hessian Block-OBS con reconstruccion por bloques, combinada con GPTQ intra-bloque. La asignacion de precision es mixta: embeddings y lm_head en 8 bits affine (group_size=64), proyecciones de atencion (q, k, v, o) y de MLP (gate, up, down) en 6 bits affine (group_size=64), y todos los pesos de RMSNorm (layernorm, q_norm, k_norm, norm) en BF16. La model card indica que las metricas de fidelidad se midieron contra una referencia PyTorch BF16 exacta, con control de auto-KL nulo y evaluacion del 8 bits en fp16 para evitar truncamiento de escalas BF16.

## Capacidades

- Generacion de texto autoregresiva y modelado de lenguaje general, al ser un modelo base sin ajuste instruct.
- Razonamiento STEM y matematicas, reforzado en la segunda etapa de preentrenamiento.
- Generacion y comprension de codigo en multiples lenguajes.
- Comprension de contexto largo hasta 32.768 tokens.
- Cobertura multilingue amplia heredada del modelo base (119 idiomas declarados por Qwen).
- No dispone de tool calling ni function calling nativo, al no ser un modelo instruct ni haber sido entrenado para ello.
- No dispone de modo thinking ni de capacidades de vision o audio.
- No incorpora soporte nativo de agentes ni de razonamiento multi-paso guiado por instrucciones.

## Casos de uso

- Fine-tuning sobre dominio especifico: al ser un modelo base, es un punto de partida adecuado para ajuste supervisado o LoRA en tareas verticales (legal, medico, financiero) sin los sesgos de un modelo ya alineado.
- Generacion de texto asistida en local sobre Apple Silicon: con 7,0 GB de pesos en 6 bits, cabe en equipos con 16 GB de memoria unificada y permite prototipado offline sin GPU dedicada.
- Evaluacion de recetas de cuantizacion: sirve como referencia para comparar la fidelidad de la cuantizacion 6 bits de Xylolabs frente a las variantes 4 y 8 bits del mismo autor, con metricas KL y top-1 ya publicadas.
- Completado de codigo y generacion de fragmentos en pipelines de desarrollo: el modelo base tiene buena cobertura de codigo por el entrenamiento de la etapa 2, y puede integrarse via `mlx_lm.generate` o mediante la API de `mlx-lm` en scripts.
- Investigacion en interpretabilidad y analisis de representaciones: un checkpoint base cuantizado a 6 bits con divergencia KL baja frente al BF16 permite estudiar activaciones y atencion con un coste de memoria reducido.
- Generacion de datos sinteticos y aumento de corpus: util para producir texto diverso en 119 idiomas que luego se filtra y se usa para entrenar modelos mas pequenos.
- Despliegue en entornos con restricciones de memoria: escenarios de edge computing o estaciones de trabajo Apple donde no es viable cargar el BF16 de 16 GB.

## Benchmarks y rendimiento

La model card de la cuantizacion reporta metricas de fidelidad frente al BF16 de referencia (WikiText-2 con 80x512 y prosa retenida con 40x512). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantizacion concreta; los del modelo base estan en el blog de Qwen.

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,967 | 0,004402 | 96,67% | 0,002395 | 97,52% | 7/7 |
| Xylolabs MLX 8-bit | 8,703 | 0,003066 | 95,96% | 0,001345 | 97,83% | no disponible |
| Xylolabs MLX 4-bit | 4,997 | 0,028978 | 92,09% | 0,018921 | 93,77% | 7/7 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 7,0 GB solo para pesos; con cache KV para 32k tokens y overhead de runtime, prever 9-11 GB en total.
- GPU recomendadas: no aplica GPU dedicada; el runtime es MLX, disenado para Apple Silicon (series M1, M2, M3, M4 y superiores).
- Cabe en GPU de consumo Apple: si, en equipos con 16 GB de memoria unificada o superior; en 8 GB es ajustado y limita la longitud de contexto efectiva.
- No es compatible de forma nativa con CUDA; para GPU NVIDIA habria que recurrir a otras cuantizaciones del mismo modelo base en formato GGUF o AWQ.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y API Python), y servidores compatibles con MLX como `mlx_lm.server`. No soporta vLLM, TGI ni llama.cpp directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-8B-Base-MLX-6bit | 8,19B | 32.768 | MLX safetensors 6-bit | Apache 2.0 | Hugging Face (0 descargas) |
| Xylolabs Qwen3-8B-Base-MLX-8bit | 8,19B | 32.768 | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| Xylolabs Qwen3-8B-Base-MLX-4bit | 8,19B | 32.768 | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B-Base (BF16) | 8,19B | 32.768 | safetensors BF16 | Apache 2.0 | Hugging Face |

Las tres variantes de Xylolabs comparten arquitectura y contexto; difieren en tamano (4,997 / 6,967 / 8,703 GB) y fidelidad. La 6 bits ocupa un punto intermedio: reduce un 20% el tamano frente a la 8 bits con un incremento de KL de aproximadamente 0,0013 en WikiText-2, y mejora sustancialmente la fidelidad de la 4 bits (KL 0,028978 frente a 0,004402).

## Limitaciones y advertencias

- Modelo base sin alineacion: no sigue instrucciones de forma fiable, no rechaza peticiones daninas y puede producir contenido inapropiado; no debe desplegarse en atencion al cliente sin ajuste previo.
- Riesgo de alucinacion propio de un modelo de lenguaje preentrenado, agravado por la cuantizacion a 6 bits en las proyecciones.
- La cuantizacion introduce divergencia respecto al BF16 (KL 0,004402 en WikiText-2); aceptable para la mayoria de usos, pero a validar en tareas sensibles a la precision.
- Solo ejecutable en Apple Silicon via MLX; no hay soporte para CUDA, ROCm ni CPU x86 con este formato.
- Sin datos de benchmarks de tareas publicados para esta variante; el rendimiento real en MMLU, HumanEval o GSM8K debe medirse localmente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion comunitaria independiente de las metricas declaradas.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base Qwen3-8B-Base por si hubiera restricciones adicionales de uso aceptable.
- La ventana de 32k tokens es la del modelo base; la cuantizacion no la amplia y el rendimiento en contextos muy largos puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Paper tecnico Qwen3: https://arxiv.org/abs/2505.09388
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
