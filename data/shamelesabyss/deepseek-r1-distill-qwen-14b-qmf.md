# ShamelesAbyss/DeepSeek-R1-Distill-Qwen-14B-QMF

## Resumen

DeepSeek-R1-Distill-Qwen-14B-QMF es una cuantización experimental del modelo de razonamiento DeepSeek-R1-Distill-Qwen-14B (14.770 millones de parámetros, arquitectura Qwen2) publicada por el usuario ShamelesAbyss bajo el paraguas de su proyecto Quantum Morph Laboratory (QML). El objetivo declarado es comprimir el modelo original en BF16 (27,51 GiB) hasta un contenedor propietario QMF v1 que quepa íntegramente en una GPU de portátil de 8 GiB, con pesos residentes de entre 4,86 y 5,30 GiB y ejecución 100 % en GPU.

El modelo hereda la capacidad de razonamiento del destilado de DeepSeek-R1 sobre Qwen2-14B, incluyendo la generación de cadenas de razonamiento con etiquetas think antes de la respuesta final. La cuantización se realiza con dos variantes: `int3-general` (INT3 con Hadamard y GPTQ, ratio de compresión 4,92×) y `qmr-300-general` (esquema propio CONVERGENCE MAP-B más GPTQ, ratio 5,33×). Ambas se evalúan con métricas de fidelidad numérica frente a logits de referencia BF16.

La relevancia de esta ficha es limitada pero informativa: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, con motor de inferencia propio (Rust, `qml 0.12.1`) y sin integración con ecosistemas estándar como llama.cpp, vLLM u Ollama. Es útil como referencia de técnicas de cuantización agresiva sub-4 bits sobre modelos de razonamiento, pero no como opción de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only), 48 capas, hidden 5120, intermediate 13824, 40 cabezas de atención, 8 cabezas KV, rope_theta 1.000.000, vocabulario 152.064 |
| Parametros totales | 14.770.033.664 (14,77 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; las evaluaciones se realizan con ctx=2048 y ctx=8192 |
| Tipos de cuantizacion | INT3 (Hadamard + GPTQ) y QMR-300 (CONVERGENCE MAP-B + GPTQ); KV cache en INT8 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | QMF v1 (contenedor propietario de Quantum Morph Laboratory); no safetensors ni GGUF |
| Tamano del repo | 11,5 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-14B (revisión 1df8507178afcc1bef68cd8c393f61a886323761) |
| Motor de inferencia | qml 0.12.1 (Rust, `#![forbid(unsafe_code)]`), release RESONANCE |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base DeepSeek-R1-Distill-Qwen-14B: un transformer decoder-only Qwen2 de 48 capas con 40 cabezas de atención y 8 cabezas KV (GQA), dimensión oculta 5120, dimensión intermedia 13824 y vocabulario de 152.064 tokens. El modelo base fue destilado por DeepSeek a partir de DeepSeek-R1 sobre Qwen2-14B, lo que le confiere la capacidad de emitir cadenas de razonamiento mediante etiquetas think antes de la respuesta final.

Esta publicación no entrena el modelo: aplica cuantización post-entrenamiento sobre los pesos BF16 originales (29.540.133.872 bytes, 27,51 GiB en 4 shards). Se generan dos artefactos QMF v1: `int3-general.qmf` (6.003.510.565 bytes, 3,2517 bits por parámetro, compresión 4,9205×, 5,30 GiB de VRAM en pesos) y `qmr-300-general.qmf` (5.538.753.679 bytes, 2,999995 bits por parámetro, compresión 5,3334×, 4,86 GiB de VRAM en pesos). La calibración usa un corpus reducido de 6 documentos y 197 tokens de fixtures generales de QML, disjunto de los conjuntos de evaluación.

La innovación técnica declarada es el contenedor QMF v1 y el esquema QMR-300 (CONVERGENCE MAP-B + GPTQ), junto con una caché KV INT8 de 198 MiB a ctx=2048 y ejecución 100 % GPU-resident (337 operadores GPU, 0 fallback a CPU) en una RTX 4070 Laptop de 8 GiB.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso mediante cadenas de pensamiento con etiquetas think antes de la respuesta final.
- Resolución de problemas de razonamiento matemático y lógico (evaluado en el conjunto DeepSeek Reasoning con ctx=8192 y max_tokens=4096).
- Generación de código y tareas de instrucción general, heredadas del destilado de R1 sobre Qwen2-14B.
- Ejecución 100 % en GPU con backend `gpu` (`GpuFull`) y modo híbrido (`GpuHybrid`) con paridad bit-exacta verificada (128/128 tokens).
- Caché KV en INT8 (198 MiB a ctx=2048) para reducir huella de memoria.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni multimodalidad en la información disponible.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Evaluación de técnicas de cuantización sub-4 bits: el artefacto sirve como referencia reproducible para investigar cuánto rendimiento se pierde al comprimir un modelo de razonamiento de 14,77 B a ~3 bits por parámetro, con métricas de fidelidad (KL de logits, acuerdo top-1, PPL ratio) ya publicadas.
- Investigación en motores de inferencia en Rust: el proyecto QML demuestra un runtime sin dependencias de Python que ejecuta un modelo de 14,77 B íntegramente en una GPU de 8 GiB; útil para estudiar diseño de runtimes embebidos.
- Prototipado en portátiles con GPU de 8 GiB: permite ejecutar un modelo de razonamiento de 14 B en hardware consumer (RTX 4070 Laptop) con 4,86–5,30 GiB de VRAM en pesos, algo inviable en BF16 (27,51 GiB).
- Validación de cadenas de razonamiento en inglés: el conjunto DeepSeek Reasoning (12 tareas, ctx=8192) permite comprobar la coherencia del formato think y la exactitud de respuestas finales en tareas de razonamiento.
- Estudio de calibración con corpus mínimo: el uso de 197 tokens de calibración es un caso extremo útil para analizar la sensibilidad de GPTQ/Hadamard a corpus muy pequeños.
- Comparación de esquemas de compresión: `int3-general` frente a `qmr-300-general` ofrece un par controlado para medir el compromiso entre ratio de compresión (4,92× vs 5,33×) y fidelidad (90,74 % vs 86,62 % compuesta).
- No se recomienda su uso en producción, atención al cliente ni pipelines de CI/CD: el modelo tiene cero descargas, motor propietario y licencia MIT sobre un destilado cuyo uso comercial debe verificarse contra la licencia del modelo base.

## Benchmarks y rendimiento

Evaluación de fidelidad numérica frente a logits BF16 de referencia (Ref PPL = 10,470629), medida en Windows 11 con Intel Core i9-14900HX, 32 GiB RAM y RTX 4070 Laptop 8 GiB (Vulkan):

| Variante | Error Frobenius relativo medio | Ref PPL | Cand PPL | PPL ratio | KL de logits medio | Acuerdo top-1 | Coseno capa final | Fidelidad compuesta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `int3-general` | 0,2270 | 10,470629 | 11,348359 | 1,0838× | 0,123414 | 89,20 % | 0,9563 | 90,74 % |
| `qmr-300-general` | 0,2240 | 10,470629 | 11,896446 | 1,1362× | 0,202889 | 85,23 % | 0,9385 | 86,62 % |

Paridad `GpuFull` vs `GpuHybrid` (ctx=2048, KV INT8, max_tokens=128):

| Variante | Paridad bit-exacta | Velocidad GpuFull | Velocidad GpuHybrid | Aceleración |
|---|---:|---:|---:|---:|
| `int3-general` | 128/128 | 3,89 tok/s | 2,65 tok/s | 1,47× |
| `qmr-300-general` | 128/128 | 4,70 tok/s | 1,79 tok/s | 2,63× |

Benchmarks internos del proyecto (backend `gpu`, `GpuFull`):

| Variante | TITAN /12 | CHIMERA /12 | SCRIBE /16 | CONVERGENCE /24 | MICRO /10 (max=128) | Puerta adaptativa |
|---|---:|---:|---:|---:|---:|---|
| `int3-general` | 6/12 (4,71 tok/s) | 5/12 (4,72 tok/s) | 1/16 (4,56 tok/s) | 8/24 (4,35 tok/s) | Rechazado (piso de 6 GiB) | Skip |
| `qmr-300-general` | 5/12 (5,59 tok/s) | 5/12 (5,66 tok/s) | 1/16 (5,47 tok/s) | 4/24 (5,08 tok/s) | 0/10 (+2 sin puntuar) | Skip |

Evaluación suplementaria DeepSeek Reasoning (ctx=8192, max_tokens=4096, greedy, backend `gpu`, KV INT8):

| Variante | Backend | Aprobado estricto etiqueta final | Coincidencia con respuesta de referencia | Etiqueta think cerrada | Truncados (4096) |
|---|---:|---:|---:|---:|---:|
| `int3-general` | Rechazado (piso de 6 GiB) | — | — | — | — |
| `qmr-300-general` | `gpu` (`GpuFull`) | 0/12 | 10/12 (R01–R10 exactas) | 10/12 | 2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las puntuaciones internas del proyecto (TITAN, CHIMERA, SCRIBE, CONVERGENCE, MICRO) son conjuntos propietarios de QML y no son comparables con benchmarks públicos.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,30 GiB en pesos para `int3-general` y 4,86 GiB para `qmr-300-general`; caché KV INT8 de 198 MiB a ctx=2048; pico de VRAM medido en 8 GiB de GPU con 100 % de residencia.
- RAM de host: el proyecto declara 11,10 GiB de working set pico para `qmr-300-general`; la puerta de seguridad exige 6 GiB libres y rechaza la ejecución si no se cumplen.
- GPU recomendadas: NVIDIA GeForce RTX 4070 Laptop GPU 8 GiB (Vulkan) es el hardware de referencia medido. No hay datos para A100, H100 ni otras GPUs.
- Cabe en GPU consumer: sí, en GPUs de 8 GiB o más con backend Vulkan y el motor `qml 0.12.1`.
- Opciones de despliegue: exclusivamente el motor propietario `qml 0.12.1` (Windows `qml.exe`, SHA-256 `f6af0eb633dd14818661ab63df156baa41bb73520a3b83aea4ff8df060db2378`). No hay soporte declarado para vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput medidos: 4,35–4,72 tok/s para `int3-general` y 5,08–5,66 tok/s para `qmr-300-general` en `GpuFull`; en `GpuHybrid`, 2,65 tok/s y 1,79 tok/s respectivamente.
- El modelo BF16 original (27,51 GiB) no cabe en 8 GiB de VRAM ni en 15,84 GiB de RAM libre; la referencia BF16 se calcula mediante streaming acotado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-14B (base) | 14,77 B | No disponible en la información | BF16 | MIT | Safetensors | Hugging Face, ecosistema estándar |
| DeepSeek-R1-Distill-Qwen-14B-QMF `int3-general` | 14,77 B | No disponible; evaluado a 2048/8192 | INT3 (Hadamard + GPTQ) | MIT | QMF v1 | 0 descargas, motor propietario |
| DeepSeek-R1-Distill-Qwen-14B-QMF `qmr-300-general` | 14,77 B | No disponible; evaluado a 2048/8192 | QMR-300 (MAP-B + GPTQ) | MIT | QMF v1 | 0 descargas, motor propietario |

No se dispone de datos de benchmarks públicos ni de modelos comparables de terceros en la información proporcionada. La comparación con el modelo base se limita a tamaño (27,51 GiB BF16 frente a 5,30/4,86 GiB en QMF) y a las métricas de fidelidad frente a logits BF16 ya presentadas.

## Limitaciones y advertencias

- Artefacto experimental con cero descargas y cero likes: no hay evidencia de uso en producción ni validación independiente.
- Formato de pesos propietario QMF v1 y motor de inferencia propietario `qml 0.12.1`: no es compatible con transformers, llama.cpp, vLLM, Ollama ni TGI, lo que bloquea su integración en pipelines estándar.
- Solo inglés: la model card declara `language: en`; no hay soporte multilingüe verificado.
- Fidelidad numérica degradada: PPL ratio de 1,0838× (`int3-general`) y 1,1362× (`qmr-300-general`) frente a BF16, con acuerdo top-1 del 89,20 % y 85,23 % respectivamente; riesgo de alucinación y de errores en razonamiento aumentado respecto al modelo base.
- Evaluación de razonamiento débil en el conjunto interno: 0/12 aprobados estrictos en el conjunto DeepSeek Reasoning para `qmr-300-general` (aunque 10/12 coinciden con la respuesta de referencia y 2 se truncan a 4096 tokens).
- Corpus de calibración extremadamente pequeño (6 documentos, 197 tokens): la generalización de la cuantización a dominios distintos de los evaluados no está verificada.
- El backend `int3-general` fue rechazado en la evaluación de razonamiento por el piso de memoria de 6 GiB, por lo que no hay datos de esa variante en ctx=8192.
- Licencia MIT declarada sobre el artefacto, pero el modelo base es un destilado de DeepSeek-R1; el uso comercial debe verificarse contra las condiciones del modelo original y de Qwen2.
- Rendimiento bajo en términos absolutos: 4,35–5,66 tok/s, insuficiente para aplicaciones interactivas en tiempo real.
- Sin soporte declarado de tool calling, agentes, visión ni audio.
- La fecha de creación del repositorio (2026-12-14) y el tamaño del repo (11,5 GB) deben contrastarse con los artefactos publicados (6,00 GB y 5,54 GB) antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShamelesAbyss/DeepSeek-R1-Distill-Qwen-14B-QMF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Repositorio GitHub de Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
- Release v0.12.1 RESONANCE: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/releases/tag/v0.12.1
- Colección en Hugging Face: https://huggingface.co/collections/ShamelesAbyss/quantum-morph-laboratory-6b15f26335f8a6a66b63fa0c
