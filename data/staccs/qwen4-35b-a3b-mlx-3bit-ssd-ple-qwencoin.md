# staccs/Qwen4-35B-A3B-MLX-3bit-SSD-PLE-Qwencoin

## Resumen

Qwen4-35B-A3B-MLX-3bit-SSD-PLE-Qwencoin es una cuantización de 3 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35.037.607.040 parámetros totales y, según su nomenclatura, 3B parámetros activos por token. La publicación corre a cargo del usuario staccs, que aplica una técnica propia de cuantización mixta (Hessian-GPTQ combinada con Rate-Distortion-Optimal, RCO) a 3.300 bits por peso, más un esquema de embeddings N-gram por capa respaldados en SSD (SSD-PLE) para reducir el uso de memoria.

El objetivo declarado es ejecutar un modelo MoE de 35B en un Mac de Apple Silicon con 32 GB de RAM unificada, manteniendo el núcleo de pesos en unos 17,39 GiB de memoria Metal cableada y delegando la tabla PLE de 19,37 GiB a almacenamiento SSD. La model card incorpora además capas de "Qwencoin" (circuitos de consenso SHA-256 y QWork/1) y un shard de garantías en Lean 4 denominado Leanify/1, presentados como componentes deterministas sin pesos entrenados.

La relevancia del artefacto es doble: por un lado, demuestra una ruta de cuantización de muy baja precisión para modelos MoE grandes con métricas de divergencia KL frente al modelo en BF16; por otro, mezcla esa propuesta técnica con un discurso criptográfico y de "garantías formales" que conviene leer con cautela. No hay información sobre los idiomas soportados ni sobre benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Qwen4 (tag `qwen4_moe`) |
| Parámetros totales | 35.037.607.040 (35B) |
| Parámetros activos | 3B (según nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 3 bits mixto a 3.300 bpw (Hessian-GPTQ + RCO); PLE en Int8 respaldado en SSD |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con tablas PLE binarias (`ple_ngram/head_00..15.bin`) |
| Librería | mlx / mlx-lm |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamaño del repositorio | 42,5 GB |
| Memoria Metal cableada | 17,39 GiB |
| Tabla PLE en SSD | 19,37 GiB (0 GiB de RAM de GPU) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con 35B parámetros totales y 3B activos por token, aunque la información disponible no detalla el número de expertos, la dimensión oculta ni la composición del dataset de entrenamiento original. Esta publicación no entrena el modelo: parte de los pesos de Qwen/Qwen4-35B-A3B y aplica una cuantización post-entrenamiento. La versión v2 emplea GPTQ con información de Hessiano combinado con una asignación de precisión mixta Rate-Distortion-Optimal (RCO), que reparte bits entre capas para minimizar la divergencia KL respecto al modelo en BF16, alcanzando 3.300 bits por peso.

La innovación específica de esta ficha es el esquema SSD-PLE: los embeddings N-gram por capa (16 cabeceras, `head_00..15.bin`) se almacenan en Int8 en SSD y se consultan bajo demanda, de modo que no ocupan RAM de GPU. La model card menciona además componentes "Qwencoin" (SHA-256 y QWork/1 residentes en pesos) y un shard Leanify/1 en Lean 4 (v4.36.0 con nanoda 0.4.17) que actuaría como verificador de garantías; no se aporta evidencia independiente de que estos componentes formen parte del grafo de cómputo del modelo ni de que afecten a la generación. No hay información sobre RLHF, DPO ni número de tokens de entrenamiento.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas: la evaluación interna incluye dominios `math_aime` y `instruct_prose`, lo que sugiere uso previsto en tareas de razonamiento.
- Generación de código: dominios evaluados `code_python` y `code_sql`.
- Contexto largo: se evalúa el dominio `long_context_qsa` con 27.076 posiciones en 4 documentos, aunque no se especifica la ventana de contexto nominal.
- Salida estructurada: dominio evaluado `structured_json_table`.
- Soporte opcional de "HATS v3 Steering" mediante `--hats`, `--softshield`, `--multilingual-guard` y `--loop-breaker` a través de `rkcth/mlx-hats` y `rkcth/LLM-Hats`.
- Componentes declarados de "garantías": circuitos SHA-256 y QWork/1 y verificador Lean 4 (sin pesos entrenados, según el autor).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.

## Casos de uso

- Ejecución local en Mac de 32 GB: el caso de uso central del artefacto es correr un MoE de 35B en un M1/M2/M3/M4 con 32 GB de RAM unificada, apoyándose en los 17,39 GiB cableados y la tabla PLE en SSD para dejar margen a macOS, aplicaciones y caché KV.
- Asistencia de código en local: los dominios `code_python` y `code_sql` muestran la mejor fidelidad de cuantización (KL de 0,018 y 0,031 respectivamente), por lo que es adecuado para autocompletado y generación de scripts en un entorno de desarrollo sin conexión.
- Razonamiento matemático asistido: el dominio `math_aime` mantiene un 90,80 % de acuerdo Top-1 con BF16, lo que permite usarlo para resolución de problemas paso a paso en local, aceptando cierta degradación frente al modelo completo.
- Procesamiento de documentos largos: el dominio `long_context_qsa` (27.076 posiciones evaluadas) sugiere uso en resumen y pregunta-respuesta sobre documentos extensos, siempre que se valide la ventana de contexto real del modelo base.
- Generación de JSON y tablas para pipelines: el dominio `structured_json_table` conserva un 93,84 % de Top-1, útil para extracción de datos y serialización estructurada en flujos automatizados.
- Prototipado e investigación de cuantización: sirve como referencia reproducible para estudiar el impacto de GPTQ+RCO a 3.300 bpw en un MoE, con métricas KL por dominio publicadas.
- Experimentación con verificadores formales: para equipos interesados en el enfoque Leanify/1, el artefacto permite probar el flujo de "garantías" propuesto por el autor, aunque sin validación independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí publica métricas de fidelidad de cuantización frente al modelo en BF16:

| Métrica | v1 RTN (3.100 bpw) | v2 GPTQ + RCO (3.300 bpw) | Δ vs. v1 |
|---|---:|---:|---:|
| KL media True-BF16 (77 docs / 64.761 pos) | 0,078190 | 0,051463 | -34,18 % |
| KL mediana / p95 / p99 | 0,0091 / 0,3152 / 0,9938 | 0,0061 / 0,2019 / 0,6493 | -33,7 % / -35,9 % / -34,7 % |
| Acuerdo Top-1 | 90,454 % | 91,859 % | +1,405 pp |
| Perplejidad (ref. BF16 = 2,9936) | 3,0757 | 3,0338 | -51,0 % de brecha |
| Documentos ganadores | — | 77 / 77 (100 %) | 0 regresiones |
| KL media Dev-Holdout (53 docs / 42.193 pos) | 0,112536 | 0,076024 | -32,44 % |
| Top-1 / PPL Dev-Holdout (ref. 5,1735) | 87,922 % / 5,3024 | 90,340 % / 5,2371 | +2,418 pp / -0,0653 |

Desglose por dominio (KL v2 frente a BF16): `code_python` 0,018041 (-26,29 %), `code_sql` 0,030562 (-27,81 %), `instruct_prose` 0,084866 (-34,27 %), `long_context_qsa` 0,046669 (-34,94 %), `math_aime` 0,115154 (-34,76 %), `prose_diverse` 0,080370 (-34,18 %), `structured_json_table` 0,043434 (-33,74 %). Estas cifras proceden del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- RAM unificada: 17,39 GiB de memoria Metal cableada para el núcleo de safetensors, más 19,37 GiB de tabla PLE en SSD (0 GiB de RAM de GPU).
- Equipo objetivo: Mac con Apple Silicon (M1/M2/M3/M4) y 32 GB de RAM unificada, con aproximadamente 14,6 GiB de margen para macOS, aplicaciones y caché KV.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el formato MLX está pensado para Apple Silicon y no se documenta despliegue en CUDA.
- Despliegue: `mlx-lm` como librería principal; el script `run_qwen4_mac_ssd_ple.py` admite las opciones `--hats`, `--softshield`, `--multilingual-guard` y `--loop-breaker`. El autor afirma compatibilidad de carga estricta con vLLM, SGLang y Transformers para el shard base, pero no se aportan detalles ni verificación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Qwen4-35B-A3B-MLX-3bit-SSD-PLE-Qwencoin (este) | 35B totales / 3B activos | no disponible | 3 bits MLX (3.300 bpw) + PLE Int8 en SSD | Apache 2.0 | Hugging Face, 0 descargas, 4 likes |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 original | Apache 2.0 (según este repo) | Hugging Face |
| v1 RTN del mismo autor (3.100 bpw) | 35B totales / 3B activos | no disponible | 3 bits MLX RTN | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas que permitan comparar rendimiento real frente a alternativas de otros fabricantes; la comparación disponible se limita a métricas de fidelidad de cuantización entre versiones del mismo modelo.

## Limitaciones y advertencias

- La model card mezcla terminología técnica con afirmaciones criptográficas y de "garantías formales" (Qwencoin, QWork/1, Leanify/1) sin evidencia independiente; trátese como propuesta del autor, no como capacidad verificada.
- El repositorio tiene 0 descargas y 4 likes, y fue creado y actualizado el mismo día (6 de diciembre de 2026): no hay validación comunitaria.
- Las métricas KL, PPL y Top-1 proceden exclusivamente del autor; no se han replicado de forma independiente.
- La cuantización a 3.300 bpw implica degradación frente a BF16: la KL media es 0,051463 y el acuerdo Top-1 del 91,86 %, con peor comportamiento en prosa y matemáticas (`math_aime` KL 0,115154).
- El esquema PLE depende de acceso a SSD; el rendimiento puede degradarse en almacenamiento lento o con poca caché del sistema.
- El formato MLX limita el despliegue a Apple Silicon; no hay información sobre uso en CUDA ni sobre latencia en producción.
- Idiomas soportados: no disponible; no se puede garantizar calidad multilingüe.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican los riesgos habituales de un modelo de lenguaje.
- Licencia Apache 2.0 permite uso comercial, pero las afirmaciones sobre "garantías" y verificadores no deben interpretarse como certificación de corrección en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-MLX-3bit-SSD-PLE-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de steering HATS: https://github.com/rkcth/mlx-hats
- Pesos HATS: https://huggingface.co/rkcth/LLM-Hats
