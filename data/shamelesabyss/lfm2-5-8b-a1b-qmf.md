# ShamelesAbyss/LFM2.5-8B-A1B-QMF

## Resumen

LFM2.5-8B-A1B-QMF es un conjunto de artefactos comprimidos en formato Quantum Morph Format (QMF v1) derivados del modelo LiquidAI/LFM2.5-8B-A1B, publicado por el usuario ShamelesAbyss bajo el paraguas del proyecto Quantum Morph Laboratory (version 0.9.0, "PROJECT CHIMERA"). No es un modelo nuevo entrenado desde cero, sino una redistribucion cuantizada del modelo original de Liquid AI, transformada con un pipeline escrito en Rust seguro (sin runtime de Python) que aplica GPTQ calibrado con Hadamard y una mezcla de precisiones ponderada por comportamiento denominada QMR.

El modelo base es un transformer MoE disperso de tipo lfm2_moe con 24 capas (2 densas y 22 MoE con 32 expertos y top-4 de enrutamiento sigmoide), 8.467.856.832 parametros totales y 1.685.666.496 parametros activos por token. La relevancia de esta publicacion radica en que demuestra la viabilidad de comprimir un MoE de 8B hasta 2,25 bits por parametro (2,38 GB) manteniendo un 58,3% de acierto en la suite titan-suite-v1, lo que permite ejecutarlo en una GPU de consumo como la RTX 4070 con 7,76 GiB de VRAM.

El repositorio incluye dos artefactos principales: int3_hadamard.qmf (INT3 convencional con GPTQ, 3,44 GB) y qmr-225.qmf (mezcla de precisiones protegida, 2,38 GB). Un tercer artefacto sub-2-bit (qmr-175-v2.qmf) fue retenido por colapso catastrofico del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm2_moe (transformer MoE disperso con conv causal corta + GQA) |
| Parametros totales | 8.467.856.832 |
| Parametros activos | 1.685.666.496 por token |
| Longitud de contexto | 8192 tokens (segun benchmarks del autor) |
| Tipos de cuantizacion | QMF v1: int3_hadamard (INT3 + GPTQ), qmr-225 (mezcla int4/int3/int2/ternary) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | QMF v1 (Quantum Morph Format), contenedores .qmf; requiere Quantum Morph Laboratory v0.9.0+ |

## Arquitectura y entrenamiento

El modelo base LFM2.5-8B-A1B emplea la arquitectura lfm2_moe: 24 capas totales, de las cuales 2 son densas y 22 son capas MoE dispersas con 32 expertos cada una y enrutamiento sigmoide top-4. Incorpora convolucion causal corta combinada con atencion de consultas agrupadas (GQA) y normalizacion q_layernorm/k_layernorm. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO en la informacion proporcionada.

La innovacion tecnica de esta publicacion no reside en el entrenamiento sino en la compresion: el pipeline Quantum Morph Laboratory aplica GPTQ calibrado con BOS y una transformada de Hadamard para el artefacto int3_hadamard, y una estrategia QMR (mezcla de precisiones ponderada por comportamiento) que asigna precisiones diferenciadas por tensor: 31 tensores int4 simetrico por grupo, 159 int3 asimetrico por grupo, 1.407 int2 asimetrico por grupo, 580 ternary empaquetado, 2 con correccion de eco, 22 bf16 densos y 101 f32 densos. El artefacto qmr-225 resulta un 30,8% mas pequeno que el INT3 y 7,1 veces mas pequeno que BF16. El runtime esta escrito en Rust seguro con `#![forbid(unsafe_code)]` y sin dependencia de Python.

## Capacidades

- Generacion de texto conversacional en formato ChatML, con primado de token BOS (`<|startoftext|>`) gestionado automaticamente por las herramientas del runtime.
- Razonamiento con cadenas de pensamiento (etiquetas think), aunque el autor advierte que los checkpoints comprimidos pueden emitir cadenas verbose.
- Soporte de arquitectura MoE con enrutamiento top-4 sobre 32 expertos, lo que permite activar solo ~1,69B parametros por token.
- Capacidad multilingue: no disponible (no se especifican idiomas en la model card).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia en GPU de consumo: el artefacto qmr-225.qmf (2,38 GB) cabe holgadamente en una RTX 4070 de 7,76 GiB con cache de expertos en GPU al 99,77%, permitiendo desplegar un MoE de 8B en hardware de gama media para prototipado y demos.
- Despliegue con presupuesto de VRAM ajustado: con 1.920,5 MiB residentes en GPU para el artefacto qmr-225, se puede ejecutar el modelo junto con otros procesos en una GPU de 8 GB, algo inviable con el BF16 de referencia (16,9 GB).
- Evaluacion de tecnicas de cuantizacion extrema: el repositorio sirve como referencia reproducible para investigadores que estudien el limite de colapso sub-2-bit en MoE (el artefacto qmr-175-v2 documenta el fallo catastrofico con 35,592x de PPL).
- Generacion de texto conversacional de baja latencia en entornos con restricciones de memoria: el artefacto int3_hadamard alcanza 6,47 tok/s de decodificacion media en RTX 4070, adecuado para chatbots locales o asistentes embebidos.
- Pruebas de integracion de runtimes alternativos: al requerir Quantum Morph Laboratory v0.9.0+ (Rust puro, sin Python), es util para validar pipelines de inferencia no convencionales y comparar con vLLM/llama.cpp.
- Investigacion sobre cache de expertos en MoE: las metricas de hit rate de cache (99,74%–99,77%) permiten estudiar estrategias de gestion de memoria en modelos dispersos sobre VRAM limitada.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en RTX 4070 con 7,76 GiB de VRAM, backend WGPU Hybrid, kv=int8 y ctx=8192:

| Artefacto | Metodo | Tamano (bytes) | BPP | titan-suite-v1 | Loops | Decodificacion media | PPL ratio (ref=69,33) | Top-1 | Hit rate cache expertos |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 Reference | Sin comprimir | 16.936.552.864 | 16,001 | 11/12 (91,7%) | 0 | 0,75 tok/s | 1,000x | 100,0% | 65,79% |
| int3_hadamard.qmf | INT3 + GPTQ BOS | 3.443.965.550 | 3,254 | 7/12 (58,3%) | 2 | 6,47 tok/s | 1,031x (71,50) | 54,4% | 99,74% |
| qmr-225.qmf | QMR-225 + GPTQ BOS | 2.381.578.294 | 2,250 | 7/12 (58,3%) | 1 | 5,21 tok/s | 1,692x (117,28) | 52,6% | 99,77% |
| qmr-175-v2.qmf (retenido) | QMR sub-2-bit | 1.852.256.772 | 1,750 | — | — | 2,41 tok/s | 35,592x (2.467,52) | 15,8% | Retenido (fallo catastrofico) |

Validacion adicional de qmr-225 en chimera-suite-v1 (n=12): 5/12 (41,7%) con 3 bucles de repeticion, 5,17 tok/s de decodificacion media, 8,17 s de carga en frio, 99,77% de hit rate de cache de expertos, presupuesto 1.920,5 MiB / 5.898,2 MiB y colocacion de operadores 89/0 GPU/CPU.

## Requisitos de hardware

- VRAM estimada: qmr-225.qmf requiere 1.920,5 MiB residentes en GPU (presupuesto 5.898,2 MiB); int3_hadamard.qmf requiere 2.998,8 MiB residentes; BF16 requiere ~16,9 GB y provoca thrashing en VRAM de 8 GB.
- GPU recomendadas: RTX 4070 (7,76 GiB) validada por el autor; se espera funcionamiento en cualquier GPU con al menos 6 GB para qmr-225, aunque no hay datos publicados para otras tarjetas.
- Cabe en GPU de consumo: si, en RTX 4070 y previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB y similares; no confirmado en GPUs de 4 GB.
- Opciones de despliegue: exclusivamente Quantum Morph Laboratory v0.9.0+ en Rust (comandos `qml run`, `qml benchmark`, Q-Synapse). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,21 tok/s (qmr-225) y 6,47 tok/s (int3_hadamard) de decodificacion media en RTX 4070; carga en frio de 8,17 s para qmr-225.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B (base) | 8,47B totales / 1,69B activos | no disponible | safetensors (BF16) | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| LFM2.5-8B-A1B-QMF int3_hadamard | 8,47B totales / 1,69B activos | 8192 | QMF v1 (INT3) | LFM Open License v1.0 | Hugging Face (ShamelesAbyss) |
| LFM2.5-8B-A1B-QMF qmr-225 | 8,47B totales / 1,69B activos | 8192 | QMF v1 (2,25 bpp) | LFM Open License v1.0 | Hugging Face (ShamelesAbyss) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria (por ejemplo, otros MoE de ~8B cuantizados) en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto qmr-225 presenta un PPL ratio de 1,692x respecto a la referencia BF16, lo que supone una degradacion notable de la perplejidad frente a int3_hadamard (1,031x).
- El autor documenta emision de cadenas de razonamiento verbose (etiquetas think) y bucles de 3-gramas ocasionales en prompts de recall abierto, evaluados con decodificacion greedy determinista (temperature=0.0, max_tokens=256).
- El artefacto sub-2-bit qmr-175-v2 fue retenido por colapso catastrofico (35,592x de PPL, generacion repetitiva "a a a..."); no debe intentarse reproducir sin validacion.
- La licencia LFM Open License v1.0 es "other" con nombre lfm1.0; es necesario revisar el archivo LICENSE para confirmar las restricciones de uso comercial, que no se detallan en la informacion proporcionada.
- El modelo solo es ejecutable con Quantum Morph Laboratory v0.9.0+, un runtime propietario del mismo autor; no hay soporte para ecosistemas estandar (vLLM, llama.cpp, Ollama, TGI), lo que limita su integracion en produccion.
- Idiomas soportados no especificados; el modelo base no documenta cobertura multilingue en esta ficha.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de los benchmarks publicados.
- Riesgo de sesgos y alucinaciones inherente al modelo base, no cuantificado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ShamelesAbyss/LFM2.5-8B-A1B-QMF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Revision del modelo base: dd83f5cb02aa2938b66bba9a9998d38d0517c1f3
- Quantum Morph Laboratory v0.9.0 (release): https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/releases/tag/v0.9.0
- Archivo de atribucion y procedencia: ATTRIBUTION.md (incluido en el repositorio)
- Sumas de verificacion: SHA256SUMS.txt (incluido en el repositorio)
