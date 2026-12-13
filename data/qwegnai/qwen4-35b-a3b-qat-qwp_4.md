# qwegnai/Qwen4-35B-A3B-QAT-QWP_4

## Resumen

Qwen4-35B-A3B-QAT-QWP_4 es un checkpoint cuantizado y sometido a Quantization-Aware Training (QAT) del modelo multimodal Qwen4-35B-A3B, publicado por el usuario qwegnai. Se distribuye en el formato propietario QWP1 del runtime Qwegn, un motor de inferencia nativo para Apple Silicon (Metal 4) sin dependencias de Python ni de C. El modelo base pertenece a la familia Qwen4 y combina una arquitectura MoE híbrida de 40 capas con atención lineal Gated DeltaNet y compresión Key-Pool QSA, además de una torre de visión y un contexto máximo de 1 millón de tokens.

El pack aplica una receta de QAT en dos etapas sobre el modelo BF16 original: primero un ajuste por bloques con STE sobre las 40 capas y después un LoRA global destilado contra un profesor BF16 exacto mediante divergencia forward-KL. El resultado declarado es una reducción del 48,8 % en la KL forward respecto a la cuantización post-entrenamiento estándar, manteniendo el backbone en unos 20,73 GiB y añadiendo una tabla PLE de n-gramas de 10,9 GiB. La licencia es Apache 2.0.

La relevancia de este checkpoint es doble: por un lado demuestra que es posible llevar un MoE de 35B parámetros totales a un portátil o equipo de sobremesa con Apple Silicon manteniendo una fidelidad cercana al BF16; por otro, introduce un formato de pesos y un runtime alternativos a safetensors, GGUF y MLX, lo que limita su interoperabilidad pero habilita decodificación especulativa integrada y un rendimiento declarado superior a 250 tok/s en decodificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida de 40 capas: 30 capas Gated DeltaNet con gating sigmoide de salida + 10 capas QSA con Key-Pool comprimido; 256 expertos enrutados con 8+1 activos; Hyper-Connections de 4 ramas con hc_lowrank=256; MTP-1 nativo; torre ViT Qwen4 |
| Parámetros totales | 36.342.803.056 (backbone + ViT + MTP); 35,36 B en pesos cuantizados; la tabla PLE añade 160.003.584 filas × 128 dimensiones |
| Parámetros activos | 8+1 expertos enrutados por token (el número exacto de parámetros activos no está disponible) |
| Longitud de contexto | 1.000.000 tokens (máximo declarado) |
| Tipos de cuantización | HQ4_G32 (500 proyecciones densas 2D), HQ8_G32 (lm_head), HQ4_G64 (82 stacks 3D de expertos), BF16 (752 tensores de normas, embeddings, routers y visión); 4,90 bpw medios; tabla PLE en VQ2_G32 |
| Idiomas soportados | Inglés (en) y chino (zh) según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 + QNGRAM v3 (model.qwp de 20,727 GiB + ngram.bin de 10,900 GiB; total 31,626 GiB). No es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido que alterna 30 capas de Gated DeltaNet (atención lineal con compuerta sigmoide de salida) y 10 capas de QSA con pool de claves comprimido, lo que reduce el coste de atención en contextos largos hasta 1M tokens. El MoE cuenta con 256 expertos enrutados de los que se activan 8 más 1 compartido, y emplea Hyper-Connections de 4 ramas con rango bajo (hc_lowrank=256) para estabilizar el flujo residual. Incorpora además Multi-Token Prediction (MTP-1) nativo, una capa PLE en la posición 2 y una torre de visión Qwen4 para entrada image-text-to-text.

El proceso de cuantización con QAT se estructura en dos etapas. La etapa 1 aplica STE por bloques sobre las 40 capas, calibrando cada una secuencialmente contra activaciones BF16 exactas (64 filas estratificadas × 512 tokens, 36 pasos por capa, 16,01 GiB de pico en memoria unificada) con un optimizador SplitBlockOptimizer que combina AdamW con tope de learning rate de 1e-5 para densas y una región de confianza RMS por experto con tope de 2e-4; esto eleva la SQNR de los expertos 3D de 19,34 dB a 21,33 dB y la de las densas de 20,97 dB a 22,53 dB. La etapa 2 entrena un LoRA global (rank 16, alpha 32, 43,7 M parámetros entrenables) durante 90 pasos destilando exclusivamente contra un profesor BF16 MLX con caché top-128 (400 filas balanceadas Think+Direct, 346.478 tokens supervisados, masa top-k media de 0,99867), sin contaminación de SFT/CE (distill_ce_weight=0,0). La exportación final se hace en una sola pasada desde el BF16 original más los deltas FP32, evitando la doble cuantización.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modos Think y Direct diferenciados en el entrenamiento de destilación.
- Generación de código: la model card reporta 76/100 en Code-100 y resultados en EvalPlus HumanEval para el pack hermano Mixed.
- Razonamiento matemático: 96,7 % en GSM8K declarado para este pack.
- Razonamiento científico: 80,0 % en GPQA-30 declarado.
- Comprensión de imágenes: pipeline image-text-to-text con torre ViT Qwen4 integrada.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Soporte de decodificación especulativa mediante el pack DFlash-2 complementario (block-diffusion Split-KV/NAX).
- Conformidad de API declarada: 294/294 en MUST API Conformance.

## Casos de uso

- Asistente de código en local sobre Apple Silicon: el pack cabe en un Mac con 32 GiB o más de memoria unificada y ofrece 301,9 tok/s en CLI con DFlash-2, lo que permite integrarlo en editores y terminales sin conexión a la nube.
- Análisis de repositorios completos: con 1M tokens de contexto se pueden cargar árboles de código extensos y hacer preguntas cruzadas entre ficheros, algo inviable en modelos de contexto corto.
- Atención al cliente multi-turno: la ventana de 1M tokens y la caché de prefijo (7-8 ms exactos en 4K en caliente) permiten mantener historiales largos con baja latencia percibida.
- Procesamiento de documentos con imagen y texto: la torre ViT permite extraer información de capturas, formularios escaneados y diagramas combinándolos con texto en la misma conversación.
- Razonamiento matemático y científico asistido: los resultados declarados en GSM8K (96,7 %) y GPQA-30 (80,0 %) lo hacen utilizable para tutoría y verificación de cálculos en entornos educativos o de investigación.
- Despliegue en flujos agénticos con tool calling: la conformidad 294/294 en MUST API Conformance y el soporte de MTP-1 y decodificación especulativa facilitan pipelines de agentes con múltiples llamadas a herramientas.
- Prototipado de investigación en cuantización: al ser un checkpoint QAT con métricas de KL publicadas, sirve como referencia para estudiar el impacto de HQ4/HQ8 en MoE híbridos.

## Benchmarks y rendimiento

Datos declarados en la model card para este pack (no verificados de forma independiente):

| Benchmark | Resultado |
|---|---|
| GSM8K | 96,7 % |
| GPQA-30 | 80,0 % |
| Code-100 | 76/100 |
| Core-92 | 71/92 |
| MUST API Conformance | 294/294 |
| Forward KL vs BF16 | 0,03484 (-48,8 % vs PTQ estándar) |
| Prefill @4K | 5.676 tok/s |
| Prefill 16K HTTP q4 | 5.425 tok/s |
| Decodificación especulativa | 424,3–433,0 tok/s |
| Decodificación q4 / f16 HTTP | 250,4 / 234,7–246,0 tok/s |
| CLI DFlash-2 sin pérdida | 301,9 tok/s |
| GPU estocástica T=1.0 | 254,1 tok/s |
| Concurrencia x8 | 614,6 tok/s |

## Requisitos de hardware

- Memoria: el pack ocupa 31,626 GiB en disco (20,727 GiB model.qwp + 10,900 GiB ngram.bin); se necesita memoria unificada suficiente para cargar ambos, por lo que un equipo de 32 GiB es el mínimo teórico y 48-64 GiB es recomendable para margen.
- Plataforma: exclusivamente Apple Silicon (M1 a M6) con Metal 4; el runtime Qwegn no tiene dependencias de Python ni de C.
- GPU: no se soportan GPUs NVIDIA (A100, H100, RTX 4090) ni AMD con este formato; el checkpoint no carga en vLLM, llama.cpp, Ollama ni TGI.
- Despliegue: únicamente mediante el runtime Qwegn v0.48.0 o superior (verificado en v0.52.1), con soporte de servidor HTTP y CLI.
- Rendimiento: pico de 16,01 GiB de memoria unificada durante la calibración QAT; en inferencia, latencias de caché caliente de 7-8 ms exactos, 57 ms en turno 2 y 122 ms parciales en 4K.
- Latencia y throughput: los valores declarados oscilan entre 234,7 y 614,6 tok/s según modo y concurrencia; no hay datos de latencia en GPUs de datacenter.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QAT-QWP_4 (este) | 35,36 B cuantizados (36,34 B backbone+ViT+MTP) | 1M | Apache 2.0 | QWP1 + QNGRAM v3 | Solo runtime Qwegn en Apple Silicon |
| Qwen4-35B-A3B-QAT-QWP-Mixed (mismo autor) | Similar, +0,85 GiB | 1M | Apache 2.0 | QWP1 + QNGRAM v3 | Solo runtime Qwegn; declara 83,0 % MMLU-Pro-100 y 77,26 % IFEval |
| Qwen/Qwen4-35B-A3B (base BF16) | 36,34 B | 1M | Apache 2.0 | Safetensors | Hugging Face, múltiples runtimes |
| Qwen4-35B-A3B-QWP_4 (PTQ estándar) | Similar | 1M | Apache 2.0 | QWP1 | Solo runtime Qwegn; KL de 0,06800 frente a 0,03484 del QAT |

## Limitaciones y advertencias

- El formato QWP1 no es compatible con safetensors, GGUF ni MLX: no se puede cargar en vLLM, llama.cpp, Ollama, TGI ni MLX, lo que limita su uso a Apple Silicon con el runtime Qwegn.
- La model card solo declara soporte de inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de factualidad ni de calibración.
- Los benchmarks reportados (GSM8K, GPQA-30, Code-100, Core-92) proceden del autor y no han sido verificados de forma independiente; además, varios se presentan con muestras pequeñas (GPQA-30, Code-100), lo que reduce su significancia estadística.
- La licencia Apache 2.0 permite uso comercial, pero el runtime Qwegn y su ecosistema deben evaluarse por separado en cuanto a soporte y mantenimiento.
- El checkpoint depende de una tabla PLE de n-gramas de 10,9 GiB que debe distribuirse junto al modelo; sin ella el pack no funciona correctamente.
- El autor no reporta sesgos específicos; al entrenarse sobre datos de Qwen4, hereda los sesgos del modelo base, no documentados en esta ficha.
- El tamaño del repo (55,9 GB) y la madurez del runtime (versión 0.52.1) implican un riesgo de estabilidad en producción mayor que el de stacks consolidados.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP_4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack hermano Mixed: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP-Mixed
- Pack de decodificación especulativa: https://huggingface.co/qwegnai/Qwen4-35B-A3B-DFlash2-QWP_4
- Repositorio del runtime: https://github.com/qwegnai/qwegn
- Documentación de cuantización: https://github.com/qwegnai/qwegn/blob/main/docs/quantization.md
