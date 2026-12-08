# ShamelesAbyss/Qwen2.5-Coder-14B-Instruct-QMF

## Resumen

Qwen2.5-Coder-14B-Instruct-QMF es un paquete de investigación publicado por el usuario ShamelesAbyss que contiene representaciones transformadas y cuantizadas del checkpoint oficial Qwen/Qwen2.5-Coder-14B-Instruct. No se trata de un modelo nuevo ni de un fine-tuning: es una redistribución del modelo base de 14.770 millones de parámetros en el formato propietario QMF-v1, generado con el runtime en Rust Quantum Morph Laboratory (PRISM / Q-Core / Q-Forge) en sus versiones COLOSSUS v0.6.5 y PROJECT TITAN v0.8.0. El objetivo declarado es la compresión extrema (por debajo de 2 bits por parámetro) manteniendo un comportamiento funcional aceptable en tareas objetivas.

El interés técnico reside en la metodología de cuantización: asignación ponderada por comportamiento (ResonanceMapB), corrección de errores (EchoCorrected), transformadas de Hadamard y una mezcla de precisión por bloque que combina ternario, int2, int3 y denso F32 para normas y sesgos. El paquete incluye seis artefactos con distintos regímenes de bits por parámetro (BPP), desde 3,25 bpp hasta 1,75 bpp, junto con ablaciones negativas conservadas por reproducibilidad científica.

Es relevante ahora porque explora el límite práctico de la cuantización sub-2-bit en un modelo de código de 14B, un régimen tradicionalmente dominado por esquemas uniformes que degradan severamente el razonamiento. Sin embargo, el modelo no es directamente utilizable con el ecosistema estándar: requiere el runtime propietario `qml` y no se distribuyen pesos en safetensors, GGUF ni ningún formato compatible con Transformers, vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (48 capas, 40 cabezas de consulta, 8 cabezas KV, GQA) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en configuracion de referencia; evaluado hasta 4096 en PROJECT TITAN |
| Tipos de cuantizacion | QMF-v1: int3_hadamard (3,25 bpp), int2_hadamard (2,25 bpp), QMR-200 (2,00 bpp), QMR-190 (1,90 bpp), QMR-175-v2 (1,75 bpp), QMR-200-v2 (2,00 bpp, ablacion negativa) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedores QMF-v1 (`.qmf`); no se redistribuyen pesos BF16 safetensors, GGUF ni binarios compatibles con Transformers |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-14B-Instruct, un transformer decoder-only de la familia Qwen2 con 48 capas, 40 cabezas de atención de consulta y 8 cabezas KV (GQA), embeddings desacoplados de 152.064 × 5.120 y 14.770.033.664 parámetros. El checkpoint upstream está fijado en la revisión `aedcc2d42b622764e023cf882b6652e646b95671`. No se ha realizado ningún entrenamiento adicional: la contribución del autor es exclusivamente de compresión y transformación de representaciones.

La cuantización QMF-v1 aplica transformadas de Hadamard sobre los pesos antes de la cuantización, junto con escalas, mínimos y sumas de verificación CRC-32 por blob y por fichero. La variante QMR-200 emplea GPTQ más adaptadores EchoCorrected, mientras que las variantes QMR-190 y QMR-175-v2 usan ResonanceMapB con asignación ponderada por comportamiento: en QMR-175-v2 se distribuyen 238 tensores en ternario, 99 en int2, 1 en int3 y 241 en F32 denso (normas y sesgos). El BPP completo se calcula como bytes serializados totales × 8 / 14.770.033.664, incluyendo cabeceras y manifiestos. No se documenta el dataset de calibración ni el número de tokens empleados en la cuantización.

## Capacidades

- Generación de texto y código en inglés, heredadas del modelo base Qwen2.5-Coder-14B-Instruct.
- Razonamiento aritmético, lógico y silogístico, evaluado en el conjunto `titan-suite-v1` de 12 tareas objetivas.
- Comprensión lectora y tareas de formato estructurado.
- Conocimiento general y estabilidad de generación (sin bucles) en modo greedy determinista.
- Conversación multi-turno mediante el flag `--chat` del runtime `qml`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües limitadas al inglés según la model card, aunque el modelo base Qwen2.5-Coder soporta más idiomas en su forma original.

## Casos de uso

- Investigación en cuantización extrema: el paquete permite reproducir los experimentos de ResonanceMapB y comparar regímenes de 1,75 a 3,25 bpp sobre un mismo modelo base, con sumas SHA-256 verificables para cada artefacto.
- Evaluación de robustez de modelos de código bajo compresión sub-2-bit: útil para estudiar qué tareas (lógica, comprensión, formato) se degradan antes y cuáles resisten, con datos concretos de la suite `titan-suite-v1`.
- Despliegue en hardware muy limitado: el artefacto QMR-175-v2 ocupa 3,01 GiB y requiere 2,85 GiB de VRAM para pesos, lo que permite ejecutarlo en GPUs de consumo con 4-6 GiB mediante el runtime `qml` con backend Vulkan.
- Prototipado de asistentes de código en entornos aislados: con contexto de 1024-2048 tokens y decodificación a 13-14 tok/s, es viable para autocompletado o explicación de fragmentos cortos en inglés.
- Docencia e investigación sobre formatos de serialización: los contenedores QMF-v1, con cabeceras, escalas y CRC-32 documentados, sirven como caso de estudio de diseño de formatos de pesos cuantizados.
- Reproducción de ablaciones negativas: el artefacto QMR-200-v2 (Int3 en embeddings y lm_head sin EchoCorrected) permite verificar la caída de 10/12 a 9/12 en la suite, útil para entender el impacto de decisiones de asignación de precisión.

## Benchmarks y rendimiento

Resultados de PROJECT TITAN v0.8.0 sobre `titan-suite-v1` (12 tareas objetivas, greedy, temperature 0,0, kv int8, max_tokens 256, RTX 4070 Laptop GPU con 7,76 GiB de VRAM, backend Vulkan):

| Artefacto | BPP | Contexto | VRAM pesos | Aciertos | Bucles | Decode tok/s | TTFT (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `int3.qmf` | 3,252 | 2048 | 5,30 GiB | 11/12 (91,7%) | 0 | 4,22 | 9.145,7 |
| `int2.qmf` | 2,252 | 2048 | 3,67 GiB | 11/12 (91,7%) | 0 | 8,20 | 4.479,0 |
| `qmr200.qmf` | 2,000 | 4096 | 3,14 GiB | 10/12 (83,3%) | 0 | 13,85 | 3.530,6 |
| `qwen25-14b-qmr190.qmf` | 1,900 | 2048 | 3,06 GiB | 9/12 (75,0%) | 0 | 13,30 | 3.710,9 |
| `qwen25-14b-qmr175-v2.qmf` | 1,750 | 2048 | 2,85 GiB | 9/12 (75,0%) | 1 | 14,49 | 3.529,7 |
| `qwen25-14b-qmr200-v2.qmf` | 2,000 | 1024 | 3,14 GiB | 9/12 (75,0%) | 0 | 14,33 | 3.458,7 |

Registros históricos COLOSSUS (contexto 1024): EXP-007 reporta para `int3.qmf` 11/14 tareas objetivas, ratio de perplejidad candidato/referencia de 1,01036 y 85,6% de acuerdo top-1 (107/125) en el corpus de referencia corto. EXP-008 (1024 de contexto, 384 tokens nuevos) reporta 1,079 y 0,365 tok/s antes de optimización. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM de pesos: 5,30 GiB (`int3.qmf`), 3,67 GiB (`int2.qmf`), 3,14 GiB (`qmr200.qmf` y `qmr200-v2`), 3,06 GiB (`qmr190`), 2,85 GiB (`qmr175-v2`).
- Residencia completa en GPU documentada en una RTX 4070 Laptop con 7,76 GiB de VRAM (337 tensores en GPU, 0 en CPU) mediante backend Vulkan.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070 8 GB y superiores; los artefactos de 3 GiB dejan margen para KV cache int8 y contexto de 2048-4096 tokens.
- Despliegue exclusivamente mediante el runtime `qml` / `qml-desktop` v0.8.0+ de Quantum Morph Laboratory; no compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Backend `gpu-full` con Vulkan; también se menciona ejecución parcial en CPU, aunque no se detallan cifras de throughput en ese modo.
- Throughput observado: 13,30-14,49 tok/s en decodificación y TTFT de 3,4-3,7 s para los artefactos sub-2-bit; 4,22-8,20 tok/s y TTFT de 4,5-9,1 s para int3 e int2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen2.5-Coder-14B-Instruct-QMF (QMR-175-v2) | 14,77B | 1024-4096 | QMF-v1 1,75 bpp | Apache-2.0 | Solo runtime `qml` |
| Qwen2.5-Coder-14B-Instruct (upstream) | 14,77B | 32.768 (modelo base) | BF16 safetensors | Apache-2.0 | Transformers, vLLM, llama.cpp, GGUF |
| Qwen2.5-Coder-14B-Instruct-GGUF (comunidad) | 14,77B | hasta 32.768 | Q4_K_M, Q5_K_M, Q8_0 | Apache-2.0 | llama.cpp, Ollama |
| Qwen2.5-Coder-7B-Instruct | 7,62B | 32.768 | BF16, GGUF | Apache-2.0 | Ecosistema estándar |

La comparación directa con cuantizaciones GGUF de la comunidad no está disponible en la información proporcionada: no se han publicado métricas equivalentes sobre `titan-suite-v1` para Q4_K_M o Q5_K_M, por lo que no es posible establecer una equivalencia de calidad entre QMF-v1 y los esquemas estándar.

## Limitaciones y advertencias

- Formato propietario: los contenedores `.qmf` solo se ejecutan con el runtime Quantum Morph Laboratory, lo que impide su uso en pipelines estándar de producción basados en Transformers, vLLM, TGI, llama.cpp u Ollama.
- No se redistribuyen pesos BF16 safetensors; el repositorio de 24,3 GB contiene únicamente contenedores QMF-v1, tokenizer, configuraciones y sumas SHA-256.
- Contexto efectivo limitado a 1024 tokens en la configuración de referencia y hasta 4096 en evaluación; muy por debajo de los 32.768 tokens del modelo base.
- Idiomas: la model card declara únicamente inglés, lo que restringe su uso en castellano u otros idiomas aunque el modelo base los soporte.
- Degradación medible en tareas objetivas: 9/12 a 1,75-1,90 bpp frente a 11/12 a 2,25-3,25 bpp, con aparición de un bucle en QMR-175-v2.
- Riesgo de alucinación y sesgos del modelo base no reevaluado tras la cuantización; no se documentan análisis de sesgo específicos para esta distribución.
- Artefactos experimentales con 58 descargas y 1 like: sin validación comunitaria independiente ni soporte a largo plazo del autor.
- La ablación negativa QMR-200-v2 se conserva por reproducibilidad, no como artefacto recomendado para uso práctico.
- Licencia Apache-2.0 heredada del modelo base, sin restricciones adicionales documentadas para uso comercial, pero la dependencia del runtime `qml` condiciona la viabilidad en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ShamelesAbyss/Qwen2.5-Coder-14B-Instruct-QMF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Runtime Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
- Revisión fijada del checkpoint upstream: `aedcc2d42b622764e023cf882b6652e646b95671`
