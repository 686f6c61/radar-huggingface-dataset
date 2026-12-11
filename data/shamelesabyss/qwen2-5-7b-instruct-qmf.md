# ShamelesAbyss/Qwen2.5-7B-Instruct-QMF

## Resumen

Qwen2.5-7B-Instruct-QMF es un paquete de investigación publicado por el usuario ShamelesAbyss que contiene representaciones cuantizadas del modelo Qwen2.5-7B-Instruct de Alibaba Cloud, transformadas mediante un formato propietario denominado QMF-v1 (Quantum Morph Format). No se trata de un checkpoint estándar de Transformers, GGUF, vLLM o llama.cpp, sino de artefactos serializados que requieren el runtime propio Quantum Morph Laboratory (qml / qml-desktop) para su carga y ejecución. El repositorio no redistribuye los pesos BF16 originales, sino tres contenedores cuantizados con integridad verificable mediante CRC-32 y SHA-256.

El modelo base subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.615.616.512 parámetros (14,19 GiB en BF16), con 28 capas, hidden size de 3584, 28 cabezas de consulta y 4 cabezas KV (GQA), y embeddings no atados de 152.064 × 3.584. La ficha del autor documenta tres artefactos: un baseline int3_hadamard (3,251 bpp), un QMR-200 (2,000 bpp) y un QMR-175 (1,750 bpp) que alcanza un colapso catastrófico de perplejidad y se archiva únicamente como evidencia histórica del límite sub-2 bits en modelos de 7B.

La relevancia de esta publicación es fundamentalmente metodológica y de reproducibilidad: documenta empíricamente el punto de ruptura de la cuantización sub-2-bpp en Qwen2.5-7B sobre una GPU de consumo (RTX 4070 Laptop, 8 GB), midiendo ratios de perplejidad, KL medio, acuerdo top-1 y retención. No obstante, su utilidad práctica para desarrolladores es muy limitada: requiere un runtime no estándar, no es compatible con el ecosistema Hugging Face habitual y el artefacto más pequeño es directamente degenerativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2), 28 capas, GQA con 28 cabezas de consulta y 4 KV |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | QMF-v1 propietario: int3_hadamard (3,251 bpp), QMR-200 (2,000 bpp), QMR-175 (1,750 bpp) |
| Idiomas soportados | en (segun metadatos del repo) |
| Licencia | apache-2.0 |
| Formato de pesos | .qmf (contenedor nativo Quantum Morph Laboratory); no safetensors, no GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct es un transformer decoder-only denso con atención de consultas agrupadas (28 cabezas Q, 4 cabezas KV), hidden size 3584, intermediate size 18944 y embeddings no atados de 152.064 × 3.584. Sobre esa arquitectura, el autor aplica transformaciones QMF-v1 que serializan los pesos en contenedores con cabeceras, escalas, mínimos, sesgos, manifiestos y checksums CRC-32 por blob y por fichero completo. El BPP completo se calcula como bytes totales del fichero × 8 / 7.615.616.512, incluyendo todos los metadatos.

No se documenta en la información proporcionada el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), ni detalles del algoritmo de cuantización más allá de las etiquetas int3_hadamard, QMR-200 y QMR-175. La calibración QMR-200 se describe como "calibrated sub-2-bpp threshold" y se menciona que el fallo de QMR-175 motivó el uso de una calibración ponderada por comportamiento denominada ResonanceMapB en el modelo posterior 14B QMR-175-v2 (PROJECT TITAN v0.8.0), pero no se especifica el mecanismo interno de dicha calibración.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, chat mediante flag --chat en el runtime qml).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen2.5-7B-Instruct, sujetos a la degradación introducida por la cuantización (retención del 49,8% en QMR-200 y 4,2% en QMR-175 según top-1 agreement y retención reportados).
- Streaming de tokens mediante el runtime Q-Core (se documenta streaming de 196 tokens en calibración BF16).
- Caché KV cuantizada a INT8 (flag --kv-cache int8).
- Ejecución en backend GPU completo (--backend gpu-full), con 197 operadores GPU y 0 operadores de fallback a CPU en la configuración medida.
- Soporte de tool calling, function calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: los metadatos solo declaran inglés (en).

## Casos de uso

- Reproducibilidad de experimentos de cuantización extrema: investigadores que quieran replicar los resultados de exp-006 (ratios de perplejidad, KL medio, acuerdo top-1) pueden cargar los tres artefactos con qml inspect-qmf y qml generate y verificar los checksums SHA-256 publicados.
- Estudio del límite sub-2-bpp en modelos de 7B: el artefacto qmr-175.qmf sirve como evidencia empírica del colapso de perplejidad (ratio 204,53) y permite analizar por qué la cuantización por debajo de 2 bpp requiere calibración ponderada por comportamiento.
- Benchmarking de runtimes alternativos: el bundle permite comparar el rendimiento de Quantum Morph Laboratory frente a otros runtimes de cuantización (llama.cpp, vLLM, AWQ) sobre el mismo modelo base, midiendo VRAM, tok/s y calidad.
- Validación de integridad de artefactos: el flujo qml inspect-qmf con CRC-32 por blob y por fichero completo es un caso de uso real para pipelines de verificación de pesos en entornos de investigación.
- Docencia sobre cuantización: el contraste documentado entre int3_hadamard (retención 89,7%) y qmr-175 (retención 4,2%) es material didáctico concreto sobre el impacto de la tasa de bits en la calidad.
- Inferencia local experimental en GPU de consumo: el artefacto qmr-200 ocupa 1.670,4 MiB de VRAM y decodifica a 9,1 tok/s en una RTX 4070 Laptop de 8 GB, lo que permite probar el modelo en hardware modesto, aceptando la degradación de calidad documentada.

## Benchmarks y rendimiento

Resultados registrados en exp-006 (v0.6.0, RTX 4070 Laptop GPU 8 GB, WGPU GpuFull + KV-cache INT8, 197 operadores GPU / 0 CPU, calibración BF16 de 196 tokens):

| Artefacto | BPP completo | VRAM (MiB) | Decode tok/s | Ratio PPL | KL medio | Acuerdo top-1 | Retención % | Estado |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| int3_hadamard.qmf | 3,251 | 2.741,5 | 6,8 | 1,07 | 0,164 | 86,3% | 89,7% | OK |
| qmr-200.qmf | 2,000 | 1.670,4 | 9,1 | 2,13 | 1,633 | 52,6% | 49,8% | OK |
| qmr-175.qmf | 1,750 | 1.477,6 | 6,9 | 204,53 | 6,403 | 8,0% | 4,2% | CLIFF |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 2.741,5 MiB (int3_hadamard), 1.670,4 MiB (qmr-200) y 1.477,6 MiB (qmr-175) en la configuración medida con KV-cache INT8.
- GPU recomendadas: RTX 4070 Laptop (8 GB) es la única GPU documentada en las mediciones; no se especifican A100, H100 ni otras.
- Cabe en GPU de consumo: sí, los tres artefactos caben en 8 GB de VRAM según las mediciones reportadas.
- Opciones de despliegue: exclusivamente Quantum Morph Laboratory (qml / qml-desktop) con backend gpu-full; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,8 tok/s (int3_hadamard), 9,1 tok/s (qmr-200) y 6,9 tok/s (qmr-175) en decodificación sobre RTX 4070 Laptop.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-QMF (este) | 7,62 B | no disponible | .qmf (runtime propietario) | Apache-2.0 | Hugging Face + GitHub del autor |
| Qwen2.5-7B-Instruct (base) | 7,62 B | no disponible en esta ficha | safetensors | Apache-2.0 | Hugging Face oficial |
| Qwen2.5-7B-Instruct-GGUF (cuantizaciones comunitarias) | 7,62 B | no disponible en esta ficha | GGUF | Apache-2.0 | Hugging Face (múltiples autores) |
| Qwen2.5-7B-Instruct-AWQ / GPTQ | 7,62 B | no disponible en esta ficha | safetensors cuantizado | Apache-2.0 | Hugging Face (múltiples autores) |

No se dispone de datos de benchmarks comparativos entre este bundle y las alternativas en la información proporcionada.

## Limitaciones y advertencias

- El artefacto qmr-175.qmf presenta degradación extrema documentada por el propio autor: ratio de perplejidad 204,53, retención del 4,2% y salida degenerativa. No debe usarse para inferencia real.
- El artefacto qmr-200.qmf retiene solo el 49,8% según la métrica del autor y tiene un ratio de perplejidad de 2,13, lo que implica degradación sustancial de calidad frente al modelo base.
- Incompatibilidad total con el ecosistema estándar: no carga en Transformers, vLLM, llama.cpp, Ollama ni TGI; requiere el runtime Quantum Morph Laboratory.
- El repositorio no redistribuye los pesos BF16 originales, solo los contenedores QMF; la recuperación del modelo original depende de los mecanismos descritos en RECOVERY_GENESIS.md.
- Idiomas declarados: solo inglés (en), pese a que el modelo base Qwen2.5-7B-Instruct es multilingüe.
- Riesgo de alucinación: no cuantificado en la información proporcionada; la degradación por cuantización agrava este riesgo de forma no medida.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial del artefacto, pero la viabilidad práctica del uso comercial es dudosa por la degradación de calidad y la dependencia de un runtime no estándar.
- El autor indica explícitamente que el uso previsto es "estrictamente experimental" y que deben revisarse las salidas antes de usarlas.
- La fecha de creación del repositorio (2026-12-06) y la sección "In Loving Memory" con fecha de fallecimiento (2026-11-13) sugieren un contexto personal y no un producto mantenido con garantías de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/ShamelesAbyss/Qwen2.5-7B-Instruct-QMF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio del runtime: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
- Registro del experimento exp-006: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/blob/main/experiments/exp-006-event-horizon-wave3-7b-sub2bit.toml
- ATTRIBUTION.md y LICENSE: incluidos en el repositorio de Hugging Face
- RECOVERY_GENESIS.md: incluido en el repositorio de Hugging Face (no se proporciona URL directa)
