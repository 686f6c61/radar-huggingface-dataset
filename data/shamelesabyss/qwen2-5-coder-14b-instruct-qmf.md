# ShamelesAbyss/Qwen2.5-Coder-14B-Instruct-QMF

## Resumen

Qwen2.5-Coder-14B-Instruct-QMF es un paquete de investigación publicado por ShamelesAbyss que contiene representaciones transformadas del checkpoint oficial Qwen/Qwen2.5-Coder-14B-Instruct, un modelo de código de 14.770 millones de parámetros desarrollado originalmente por Alibaba Qwen. La transformación aplica el formato propietario QMF-v1 (Quantum Morph Format), generado con el runtime en Rust Quantum Morph Laboratory (PRISM / Q-Core / Q-Forge), con el objetivo de comprimir el modelo a regímenes de 1,75 a 3,25 bits por parámetro (bpp) manteniendo parte de la capacidad funcional.

El interés de esta ficha no reside en el modelo base, ampliamente conocido, sino en la propuesta de cuantización extrema: el autor publica seis artefactos con distintas asignaciones de bits, incluido un checkpoint sub-2-bpp (QMR-175-v2, 1,75 bpp, 3,01 GiB) que, según sus mediciones, retiene 9 de 12 tareas de una suite propia frente a las 7 de 12 de una cuantización ternaria uniforme. Es, por tanto, material experimental y reproducible más que un modelo listo para producción.

La relevancia actual es doble: por un lado, explora los límites prácticos de la compresión de un transformer denso de 14B; por otro, introduce un formato y un runtime no estándar (no compatible con Transformers, GGUF, vLLM ni llama.cpp), lo que condiciona por completo su adopción. El repositorio ocupa 24,3 GB e incluye únicamente contenedores QMF-v1, tokenizador, configuraciones y sumas de verificación, sin pesos BF16 en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2), 48 capas, 40 cabezas de consulta, 8 cabezas KV (GQA), embeddings no atados de 152.064 × 5.120 |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens en la configuración de referencia; evaluado hasta 2048 y 4096 según artefacto |
| Tipos de cuantizacion | QMF-v1: int3_hadamard (3,25 bpp), int2_hadamard (2,25 bpp), QMR-200 Resonance GPTQ + Echo (2,00 bpp), QMR-190 ResonanceMapB (1,90 bpp), QMR-175-v2 ResonanceMapB (1,75 bpp), QMR-200-v2 ablación negativa (2,00 bpp) |
| Idiomas soportados | Inglés (declarado en la model card); el modelo base Qwen2.5-Coder es multilingüe pero no se valida aquí |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedores .qmf (formato propietario QMF-v1); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only denso de la familia Qwen2, con 48 capas, 40 cabezas de atención de consulta y 8 cabezas KV (atención con query grouping), embeddings de entrada y salida no atados de 152.064 × 5.120 y revisión fijada aedcc2d42b622764e023cf882b6652e646b95671. Sobre ese checkpoint, el autor no reentrena ni aplica RLHF/DPO adicional: su trabajo es de compresión post-entrenamiento. Las técnicas empleadas combinan transformadas de Hadamard (int3_hadamard, int2_hadamard), GPTQ calibrado con adaptadores EchoCorrected en el artefacto QMR-200, y una asignación por capa ponderada por comportamiento denominada ResonanceMapB en los artefactos QMR-190 y QMR-175-v2.

La innovación declarada es la asignación mixta de precisión por tensor: en QMR-175-v2 se reparten 238 tensores en ternario, 99 en int2, 1 en int3 y 241 en F32 denso para normas y sesgos, con el objetivo de preservar capas sensibles (MLP tardías, proyecciones lineales) mientras se comprime agresivamente el resto. El autor documenta también una ablación negativa (QMR-200-v2) en la que forzar Int3 en embed_tokens y lm_head sin adaptadores EchoCorrected degrada 149 bloques MLP/lineales tardíos a ternario y reduce la puntuación de 10/12 a 9/12. No se especifican en la información disponible el número de tokens de calibración, la composición del dataset de calibración ni detalles del proceso de entrenamiento original de Qwen2.5-Coder.

## Capacidades

- Generación de texto y código: el modelo base está especializado en código (Qwen2.5-Coder), por lo que el paquete hereda esa orientación, aunque las evaluaciones publicadas se centran en tareas objetivas cortas.
- Razonamiento aritmético y lógico: la suite titan-suite-v1 incluye tareas de aritmética, lógica silogística y razonamiento, con resultados de 9/12 a 11/12 según artefacto.
- Comprensión lectora y formato: se evalúan tareas de comprensión (reading_comprehension_crates) y formateo estructurado.
- Modo chat: el runtime admite el flag --chat con plantilla conversacional y decodificación greedy determinista (temperature = 0).
- Gestión de caché KV: soporte de caché KV en int8 en el runtime Q-Core.
- Multilingüismo: no validado en esta ficha; la model card declara únicamente inglés.
- Tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente o razonamiento multi-paso: no documentadas; la evaluación es de turno único y 256 tokens máximos.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Investigación en compresión de modelos: reproducir los experimentos de cuantización extrema (1,75-3,25 bpp) sobre un 14B denso y comparar la degradación por tarea con la suite titan-suite-v1, verificando las sumas SHA-256 publicadas.
- Evaluación de formatos no estándar: estudiar el diseño del contenedor QMF-v1 (cabeceras de tensor, escalas, mínimos, manifiestos y CRC-32 por blob) como referencia para diseñar formatos propios de serialización comprimida.
- Despliegue en hardware muy limitado: el artefacto QMR-175-v2 ocupa 2,85 GiB de VRAM de pesos y cabe en una GPU de portátil con 7,76 GiB (RTX 4070 Laptop), lo que permite ejecutar un 14B en equipos de gama media mediante el runtime qml.
- Prototipado de asistentes de código offline: con contexto de 1024-2048 tokens y 13-14 tok/s de decodificación, sirve para autocompletado y explicación de fragmentos cortos en entornos sin conectividad.
- Docencia y demostraciones de cuantización: ilustra de forma tangible la relación entre bits por parámetro, tamaño en disco, velocidad de decodificación y precisión en tareas objetivas.
- Auditoría de reproducibilidad: el repositorio incluye ATTRIBUTION.md, LICENSE y SHA256SUMS, lo que facilita la verificación de integridad en estudios comparativos de métodos de cuantización (Hadamard, GPTQ, asignación por capas).

## Benchmarks y rendimiento

Evaluación determinista (temperature = 0,0, kv int8, max_tokens 256, titan-suite-v1, 12 tareas objetivas) en RTX 4070 Laptop, 7,76 GiB de VRAM, backend Vulkan:

| Artefacto | BPP | Contexto | VRAM de pesos | Puntuación | Bucles | Decode tok/s | TTFT (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|
| int3.qmf | 3,252 | 2048 | 5,30 GiB | 11/12 (91,7%) | 0 | 4,22 | 9.145,7 |
| int2.qmf | 2,252 | 2048 | 3,67 GiB | 11/12 (91,7%) | 0 | 8,20 | 4.479,0 |
| qmr200.qmf | 2,000 | 4096 | 3,14 GiB | 10/12 (83,3%) | 0 | 13,85 | 3.530,6 |
| qmr190.qmf | 1,900 | 2048 | 3,06 GiB | 9/12 (75,0%) | 0 | 13,30 | 3.710,9 |
| qmr175-v2.qmf | 1,750 | 2048 | 2,85 GiB | 9/12 (75,0%) | 1 | 14,49 | 3.529,7 |
| qmr200-v2.qmf | 2,000 | 1024 | 3,14 GiB | 9/12 (75,0%) | 0 | 14,33 | 3.458,7 |

Registros históricos COLOSSUS (contexto 1024): EXP-007 reporta 11/14 tareas objetivas para int3.qmf, con ratio de perplejidad candidato/referencia de 1,01036 y 85,6% de acuerdo top-1 (107/125) en un corpus de referencia corto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM de pesos: 5,30 GiB (int3), 3,67 GiB (int2), 3,14 GiB (QMR-200), 3,06 GiB (QMR-190) y 2,85 GiB (QMR-175-v2), medidos en el runtime Q-Core.
- GPU validadas: RTX 4070 Laptop (7,76 GiB, Vulkan) con residencia completa en GPU (337 tensores en GPU, 0 en CPU). No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: sí, cabe en tarjetas con 6-8 GiB o más; los artefactos de 1,75-2,00 bpp dejan margen para caché KV int8 y contexto de 2048-4096.
- Opciones de despliegue: exclusivamente Quantum Morph Laboratory (qml / qml-desktop, v0.8.0+ con backend gpu-full). No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Rendimiento observado: 4,22-14,49 tok/s de decodificación y TTFT de 3,46-9,15 s en la RTX 4070 Laptop; el throughput mejora a medida que baja el bpp, con un máximo de 14,49 tok/s en QMR-175-v2.
- Almacenamiento: el repositorio completo ocupa 24,3 GB; cada artefacto individual pesa entre 3,01 y 5,59 GiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / tamaño | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen2.5-Coder-14B-Instruct-QMF (QMR-175-v2) | 14,77B | 2048 (validado) | 1,75 bpp, 3,01 GiB | Apache-2.0 | Runtime propietario qml |
| Qwen2.5-Coder-14B-Instruct (original) | 14,77B | 32.768 (model card original) | BF16, ~28 GiB | Apache-2.0 | Transformers, vLLM, llama.cpp |
| Cuantización GGUF Q4_K_M del mismo base | 14,77B | Hasta 32K según runtime | ~4,5 bpp, ~9 GiB | Apache-2.0 | llama.cpp, Ollama |
| Cuantización ternaria uniforme (referencia del autor) | 14,77B | 2048 | 1,727 bpp, 2,97 GiB | Apache-2.0 | Runtime qml |

La comparación directa con cuantizaciones GGUF estándar no está disponible en la información proporcionada; el autor solo compara contra su propia línea base ternaria uniforme, sobre la que QMR-175-v2 gana 2 tareas (9/12 frente a 7/12).

## Limitaciones y advertencias

- Formato no estándar: los contenedores .qmf solo se ejecutan con Quantum Morph Laboratory; no hay soporte en Transformers, GGUF, vLLM, llama.cpp, Ollama ni TGI, lo que bloquea su integración en pipelines convencionales.
- Naturaleza experimental: el autor etiqueta el paquete como experimental y de investigación; no hay garantías de estabilidad ni de soporte a largo plazo.
- Degradación medible: la puntuación cae de 11/12 (int3 e int2) a 9/12 en los artefactos sub-2-bpp, con aparición de bucles en QMR-175-v2 (1 bucle registrado).
- Contexto limitado: la configuración de referencia es de 1024 tokens y las evaluaciones llegan como máximo a 4096; no se valida el contexto nativo de 32K del modelo base.
- Idiomas: solo se declara inglés; el multilingüismo del base Qwen2.5-Coder no se ha verificado tras la cuantización.
- Riesgo de alucinación: no evaluado en la información disponible; las tareas de la suite son objetivas y de respuesta corta, sin medición de factualidad.
- Sesgos: no documentados.
- Licencia: Apache-2.0 permite uso comercial, pero el runtime qml y el formato QMF-v1 son proyectos del mismo autor y su licencia de uso no se detalla en la información disponible; conviene verificarla antes de un despliegue comercial.
- Sin pesos originales: el repositorio no redistribuye safetensors BF16, por lo que no es posible recuantizar ni verificar el modelo base a partir de este paquete.
- Trazabilidad: se incluyen SHA-256 por artefacto y SHA256SUMS, pero no se publican curvas de perplejidad completas ni comparación con benchmarks estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShamelesAbyss/Qwen2.5-Coder-14B-Instruct-QMF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Runtime Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
- Repositorio del autor en Hugging Face: https://huggingface.co/ShamelesAbyss
