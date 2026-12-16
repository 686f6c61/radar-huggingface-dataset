# ShamelesAbyss/LFM2.5-8B-A1B-QMF

## Resumen

LFM2.5-8B-A1B-QMF es un paquete de artefactos comprimidos en formato nativo Quantum Morph Format (QMF v1) derivado del modelo LiquidAI/LFM2.5-8B-A1B en su commit `dd83f5cb02aa2938b66bba9a9998d38d0517c1f3`. Lo publica el usuario ShamelesAbyss bajo el proyecto Quantum Morph Laboratory (v0.9.0, "PROJECT CHIMERA"), una herramienta escrita en Rust seguro que aplica GPTQ con calibracion Hadamard y un esquema de precision mixta denominado QMR-225 a los pesos del modelo original.

El modelo base es un MoE disperso `lfm2_moe` de 24 capas (2 densas y 22 MoE con 32 expertos, top-4 activos por routing sigmoide), 8.467.856.832 parametros totales y 1.685.666.496 activos por token. El paquete QMF reduce el checkpoint BF16 original (16,9 GB) a 3,44 GB en `int3_hadamard.qmf` y 2,38 GB en `qmr-225.qmf`, con el objetivo de hacer viable la inferencia en GPU de consumo (por ejemplo, RTX 4070 de 7,76 GiB de VRAM).

La relevancia actual reside en que demuestra la viabilidad tecnica de comprimir un MoE de 8B a precisiones sub-4 bits manteniendo un rendimiento razonable (7/12 en `titan-suite-v1` y ratio de perplejidad 1,031x en la variante INT3), a la vez que documenta un umbral claro de colapso por debajo de 2 bits. Es un artefacto de investigacion, no un checkpoint cargable en Transformers ni en GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `lfm2_moe` (MoE disperso, 24 capas: 2 densas + 22 MoE con 32 expertos, top-4 sigmoide, conv causal corta + GQA con q_layernorm/k_layernorm) |
| Parametros totales | 8.467.856.832 |
| Parametros activos | 1.685.666.496 por token |
| Longitud de contexto | No disponible en la informacion proporcionada (los benchmarks se ejecutaron con ctx=8192) |
| Tipos de cuantizacion | `int3_hadamard.qmf` (INT3 BOS-GPTQ), `qmr-225.qmf` (QMR-225 precision mixta: int4_sym_group, int3_asym_group, int2_asym_group, ternary_packed, echo_corrected, dense_bf16, dense_f32), `qmr-175-v2.qmf` (retirado) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`license_name: lfm1.0`, `license: other`) |
| Formato de pesos | QMF v1 (Quantum Morph Format), contenedor nativo propio; no es safetensors, GGUF ni cargable en Transformers |

## Arquitectura y entrenamiento

El modelo base LFM2.5-8B-A1B emplea una arquitectura MoE dispersa con 24 capas totales: 2 capas densas iniciales y 22 capas MoE con 32 expertos cada una y routing top-4 con activacion sigmoide. Ademas, integra una convolucion causal corta junto con atencion GQA y normalizacion de query/key (`q_layernorm`/`k_layernorm`), una combinacion que busca reducir coste de atencion manteniendo expresividad. El modelo cuenta con 8.467.856.832 parametros totales pero solo activa 1.685.666.496 por token.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF, DPO o similares. La contribucion especifica de este repositorio no es el entrenamiento sino la compresion: Quantum Morph Laboratory aplica GPTQ calibrado con Hadamard (BOS-calibrated Hadamard GPTQ) y un esquema de precision mixta ponderado por comportamiento (QMR-225) que asigna distintos tipos de cuantizacion (int4 simetrico por grupo, int3 asimetrico, int2 asimetrico, ternario empaquetado y correccion "echo") a cada tensor segun su sensibilidad. La mezcla de compresion de `qmr-225.qmf` sobre 2.302 tensores incluye 31 `int4_sym_group`, 159 `int3_asym_group`, 1.407 `int2_asym_group`, 580 `ternary_packed`, 2 `echo_corrected`, 22 `dense_bf16` y 101 `dense_f32`. El paquete se implementa en Rust seguro (`#![forbid(unsafe_code)]`) sin runtime Python.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, tags `conversational`).
- Razonamiento con cadenas de pensamiento: la model card menciona que los checkpoints comprimidos pueden emitir cadenas verbosas con etiquetas think.
- Capacidad multilingue: no disponible (no se declaran idiomas soportados).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; el modelo base es un MoE de proposito general, pero no se documentan capacidades agenticas en este paquete.
- Capacidades especiales: no se documentan vision, audio ni thinking mode explicito mas alla de las etiquetas think observadas en la evaluacion.
- Requiere ChatML (`<|im_start|>user\n...<|im_end|>\n<|im_start|>assistant\n`) y primado con token BOS `<|startoftext|>`, gestionado automaticamente por las herramientas `qml benchmark`, `qml run` y Q-Synapse.

## Casos de uso

- Inferencia local en GPU de consumo: el paquete `qmr-225.qmf` ocupa 2,38 GB en disco y unos 1.920,5 MiB residentes en cache de expertos, lo que permite ejecutar un MoE de 8B en tarjetas como la RTX 4070 (7,76 GiB) con 99,77% de hit rate en cache de expertos GPU.
- Investigacion sobre cuantizacion sub-4 bits de MoE: el repositorio documenta de forma reproducible el umbral de colapso por debajo de 2 bits (qmr-175-v2 con ratio PPL 35,592x), util para estudiar limites de compresion en arquitecturas sparse MoE.
- Evaluacion comparativa de esquemas de cuantizacion: los artefactos `int3_hadamard.qmf` y `qmr-225.qmf` permiten comparar GPTQ uniforme frente a precision mixta ponderada por comportamiento sobre el mismo modelo base.
- Despliegue experimental en entornos Rust: al no requerir runtime Python, el paquete encaja en pipelines donde se busca un binario nativo con verificacion de integridad via `SHA256SUMS.txt`.
- Prototipado de asistentes conversacionales de bajo coste: con 5,21 tok/s de decodificacion media en RTX 4070 y framing ChatML, es viable para demos interactivas o pruebas de concepto, no para produccion de alta concurrencia.
- Validacion de recuperacion y portabilidad: el bundle incluye `RECOVERY_GENESIS.md`, `ATTRIBUTION.md` y manifiestos de checksum, pensados para auditoria de procedencia y carga portable de artefactos QMF.

## Benchmarks y rendimiento

Datos publicados en la model card (RTX 4070 7,76 GiB VRAM, WGPU Hybrid, kv=int8, ctx=8192):

| Artefacto | Metodo | Tamano (bytes) | BPP | titan-suite-v1 | Loops | Decode medio | Ratio PPL (ref=69,33) | Top-1 | Hit rate cache expertos GPU |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 Reference | Sin comprimir | 16.936.552.864 | 16,001 | 11/12 (91,7%) | 0 | 0,75 tok/s | 1,000x | 100,0% | 65,79% (5.108,7 MiB, thrashing) |
| int3_hadamard.qmf | INT3 + BOS GPTQ | 3.443.965.550 | 3,254 | 7/12 (58,3%) | 2 | 6,47 tok/s | 1,031x (71,50) | 54,4% | 99,74% (2.998,8 MiB) |
| qmr-225.qmf | QMR-225 + BOS GPTQ | 2.381.578.294 | 2,250 | 7/12 (58,3%) | 1 | 5,21 tok/s | 1,692x (117,28) | 52,6% | 99,77% (1.920,5 MiB) |
| qmr-175-v2.qmf (retirado) | QMR sub-2-bit | 1.852.256.772 | 1,750 | no disponible | no disponible | 2,41 tok/s | 35,592x (2.467,52) | 15,8% | retirado (`catastrophic_failure: true`) |

Validacion adicional de QMR-225 en `chimera-suite-v1` (n=12): 5/12 (41,7%) con 3 bucles de repeticion, 5,17 tok/s de decode medio, 8,17 s de carga en frio, 99,77% de hit rate en cache de expertos GPU, 1.920,5 MiB / 5.898,2 MiB de presupuesto y 89/0 de colocacion de operadores GPU/CPU.

## Requisitos de hardware

- VRAM estimada: `qmr-225.qmf` requiere unos 1.920,5 MiB residentes en cache de expertos GPU con presupuesto de 5.898,2 MiB; `int3_hadamard.qmf` requiere unos 2.998,8 MiB residentes; el BF16 de referencia ocupa 5.108,7 MiB y provoca thrashing en 7,76 GiB.
- GPU recomendadas: los benchmarks se ejecutaron en una RTX 4070 (7,76 GiB). No se documentan resultados en A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GiB de VRAM (RTX 4070 verificado; RTX 3060 12 GB, RTX 4060 Ti 8 GB serian candidatas razonables, aunque no estan verificadas en la informacion disponible).
- Opciones de despliegue: Quantum Morph Laboratory v0.9.0+ (herramientas `qml benchmark`, `qml run` y Q-Synapse) con backend WGPU Hybrid. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato QMF no es GGUF ni safetensors.
- Latencia y throughput: 5,21 tok/s de decode medio con `qmr-225.qmf` y 6,47 tok/s con `int3_hadamard.qmf` en RTX 4070; carga en frio de 8,17 s para QMR-225. El BF16 de referencia cae a 0,75 tok/s por thrashing de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B (base) | 8,47B totales / 1,69B activos | no disponible | LFM Open License v1.0 | safetensors (presumible) | 11/12 en titan-suite-v1 (BF16) |
| LFM2.5-8B-A1B-QMF int3_hadamard | 8,47B / 1,69B activos | no disponible | LFM Open License v1.0 | QMF v1 | 7/12 en titan-suite-v1, PPL ratio 1,031x |
| LFM2.5-8B-A1B-QMF qmr-225 | 8,47B / 1,69B activos | no disponible | LFM Open License v1.0 | QMF v1 | 7/12 en titan-suite-v1, PPL ratio 1,692x |

No se dispone de datos de benchmarks frente a otros modelos MoE de tamano similar (por ejemplo, Mixtral 8x7B, Qwen MoE o DeepSeek MoE) en la informacion proporcionada, ni de resultados en formatos estandar como GGUF o safetensors cuantizados con GPTQ/AWQ.

## Limitaciones y advertencias

- No es un checkpoint cargable en Transformers, GGUF ni safetensors: requiere exclusivamente Quantum Morph Laboratory v0.9.0+ y su runtime nativo Rust; no funciona con vLLM, llama.cpp, Ollama ni TGI.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al derivar del modelo base LiquidAI, hereda los sesgos de este, no evaluados aqui.
- Riesgo de alucinacion: los checkpoints comprimidos pueden emitir cadenas de razonamiento verbosas (etiquetas think) y bucles de 3-gramas en prompts de recuperacion abierta; la evaluacion se hizo con decodificacion greedy determinista (`temperature=0.0`, `max_tokens=256`), por lo que el comportamiento en muestreo no esta caracterizado.
- Perdida de calidad medible: `qmr-225.qmf` degrada el ratio de perplejidad a 1,692x frente a la referencia y reduce `titan-suite-v1` de 11/12 a 7/12; `int3_hadamard.qmf` mantiene mejor fidelidad (1,031x) a costa de mayor tamano.
- Umbral de colapso documentado: `qmr-175-v2.qmf` (1,750 bpp) cruza el limite sub-2 bits con ratio PPL 35,592x y generacion repetitiva ("a a a..."), y fue retirado intencionadamente; no debe usarse.
- Restricciones de licencia: LFM Open License v1.0, que puede imponer condiciones para uso comercial; debe revisarse el archivo `LICENSE` y `ATTRIBUTION.md` antes de cualquier despliegue en produccion.
- Idiomas: no se declaran idiomas soportados; el framing ChatML y los benchmarks en ingles sugieren foco en ingles, pero no esta confirmado.
- Artefacto de investigacion: la model card aclara explicitamente que es un bundle QMF nativo de investigacion, no un modelo afinado ni un checkpoint estandar; las mediciones historicas se conservan sin nuevas garantias de calidad, throughput o compatibilidad.
- Repositorio con 90 descargas y 0 likes: ecosistema muy limitado, sin soporte comunitario demostrado ni validacion independiente de los resultados publicados.

## Enlaces

- Hugging Face: https://huggingface.co/ShamelesAbyss/LFM2.5-8B-A1B-QMF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Repositorio Quantum Morph Laboratory (release v0.9.0): https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/releases/tag/v0.9.0
- Commit del modelo base: dd83f5cb02aa2938b66bba9a9998d38d0517c1f3
