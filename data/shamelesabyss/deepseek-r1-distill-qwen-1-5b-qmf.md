# ShamelesAbyss/DeepSeek-R1-Distill-Qwen-1.5B-QMF

## Resumen

DeepSeek-R1-Distill-Qwen-1.5B-QMF es una cuantizacion experimental del modelo de razonamiento DeepSeek-R1-Distill-Qwen-1.5B de DeepSeek AI, publicada por el usuario ShamelesAbyss bajo el marco Quantum Morph Laboratory (QML). El modelo base es un transformer Qwen2 de 1.777 millones de parametros (1,777,088,000) con 28 capas, hidden de 1536 y vocabulario de 151.936 tokens, destilado del DeepSeek-R1 para tareas de razonamiento en ingles.

La particularidad de esta publicacion es que no usa formatos estandar como GGUF o safetensors, sino un contenedor propietario QMF v1 generado con la libreria quantum-morph-laboratory, que no es cargable directamente por Transformers, llama.cpp ni vLLM. Se ofrecen tres variantes: una referencia BF16 sin perdida, una cuantizacion INT3 con Hadamard y GPTQ, y una variante QMR-300 de 3 bits por parametro (BPP) con compresion de 5,33x respecto al original.

Es relevante ahora porque propone un enfoque alternativo de compresion extrema con telemetria de fidelidad numerica detallada, aunque su ecosistema cerrado y la ausencia de benchmarks estandar limitan su evaluacion practica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only, 28 capas, hidden 1536, 12 cabeceras Q / 2 KV) |
| Parametros totales | 1.777.088.000 (1,777,088,000) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (referencia), INT3 (Hadamard + GPTQ), QMR-300 (MAP-B + GPTQ, 3 BPP) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | QMF v1 (contenedor propietario de Quantum Morph Laboratory; no GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2 con 28 capas, dimension oculta de 1536, 12 cabeceras de atencion de consulta y 2 de clave/valor (GQA), y un vocabulario de 151.936 tokens. Fue destilado por DeepSeek AI a partir de DeepSeek-R1 para tareas de razonamiento, con 339 tensores y un total de 1.777.088.000 parametros. El peso original en safetensors ocupa 3.554.214.621 bytes (3,31 GiB).

La publicacion QMF no entrena el modelo, sino que lo cuantiza con un pipeline propio ejecutado en Rust seguro (sin dependencias de Python). La variante INT3 aplica transformada de Hadamard y GPTQ; la variante QMR-300 usa MAP-B y GPTQ para alcanzar exactamente 3 BPP. La calibracion se realizo con un corpus de 6 documentos y 197 tokens, disjunto de los conjuntos de evaluacion. Los artefactos incluyen cabecera, directorio de tensores, escalas por bloque, metadatos y checksums CRC-32 por blob y de fichero completo. La verificacion numerica reporta 0,0 de error relativo de Frobenius y 0,0 de error relativo de matvec entre la referencia BF16 QMF y el safetensors original en 198 matrices.

## Capacidades

- Generacion de texto y razonamiento paso a paso, heredadas del modelo base DeepSeek-R1-Distill-Qwen-1.5B (etiquetas think en el modelo original).
- Capacidad de resolucion de problemas matematicos y logicos, segun el modelo base destilado de R1.
- Generacion de codigo y tareas de programacion basicas, limitadas por el tamano de 1.5B.
- Conversacion multi-turno en ingles.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente en la model card.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: ninguna adicional documentada; el foco es la compresion QMF.

## Casos de uso

- Inferencia en hardware muy limitado: la variante QMR-300 ocupa 570,9 MiB de pesos en GPU, lo que permite ejecutar un modelo de razonamiento de 1.5B en GPU consumer de gama baja o integrada mediante el runtime Q-Hub/Q-Synapse.
- Evaluacion de tecnicas de cuantizacion extrema: util para investigadores que quieran medir el impacto de 3 BPP con GPTQ y Hadamard sobre un modelo de razonamiento, con telemetria de fidelidad numerica ya publicada.
- Educacion y experimentacion con formatos propietarios: sirve para estudiar el diseno de contenedores QMF v1 y su verificacion por CRC-32 y SHA-256.
- Prototipado offline en Windows: el runtime oficial qml.exe para Windows permite ejecutar el modelo sin Python ni dependencias externas, adecuado para entornos aislados.
- Comparacion de fidelidad numerica: los datos de PPL, KL y acuerdo top-1 permiten analizar el compromiso entre compresion y calidad en tareas de generacion.
- Pruebas de razonamiento en ingles con presupuesto de VRAM reducido: la variante INT3 (627 MiB de pesos en GPU) ofrece un equilibrio entre compresion (4,92x) y fidelidad (78,46% compuesta) para experimentos de razonamiento.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluacion nativa con 74 tareas estandar y 12 casos de razonamiento, ctx=2048, max_tokens=1024, greedy, KV INT8):

| Variante | TITAN /12 | CHIMERA /12 | SCRIBE /16 | CONVERGENCE /24 | MICRO /10 | Tok/s (TITAN) |
|---|---:|---:|---:|---:|---:|---:|
| original-bf16 | 5/12 | 4/12 | 0/16 | 4/24 | 0/10 | 7,85 |
| int3-general | 4/12 | 1/12 | no disponible | no disponible | no disponible | 19,87 |
| qmr-300-general | 2/12 (GpuFull) | no disponible | no disponible | no disponible | no disponible | 56,36 (GpuFull) |

Fidelidad numerica medida:

| Variante | Err. Frobenius medio | PPL ref. | PPL cand. | Ratio PPL | KL logit medio | Acuerdo top-1 | Fidelidad compuesta |
|---|---:|---:|---:|---:|---:|---:|---:|
| original-bf16 | 0,0000 | 14,757532 | 14,757532 | 1,0000x | 0,000000 | 100,00% | 100,00% |
| int3-general | 0,2310 | 14,757532 | 17,527814 | 1,1877x | 0,323513 | 72,73% | 78,46% |
| qmr-300-general | 0,2417 | 14,757532 | 19,454795 | 1,3183x | 0,509867 | 74,43% | 75,14% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las suites TITAN, CHIMERA, SCRIBE, CONVERGENCE y MICRO son internas del proyecto QML y no son comparables con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos en GPU de 3.087 MiB (BF16), 627 MiB (INT3) y 571 MiB (QMR-300); KV cache INT8 de 28,9 MiB en la prueba GpuFull con QMR-300.
- GPU recomendadas: la evaluacion se realizo en una NVIDIA GeForce RTX 4070 Laptop GPU de 8 GiB con Vulkan; el modelo cabe en cualquier GPU consumer con mas de 1 GiB de VRAM libre en las variantes cuantizadas.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o integradas con soporte Vulkan, usando las variantes INT3 o QMR-300.
- Opciones de despliegue: exclusivamente Q-Hub / Q-Synapse con el CLI o aplicacion de escritorio qml v0.12.0 (CONVERGENCE). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 56,36 tok/s de decodificacion media con backend GpuFull (QMR-300), 19,87 tok/s con int3-general en WGPU Hybrid y 7,85 tok/s con BF16 en WGPU Hybrid, medidos en un Intel Core i9-14900HX con 32 GiB de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B-QMF (este) | 1,777M | no disponible | QMF v1 | MIT | Requiere runtime QML |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,777M | 32.768 tokens (segun modelo base) | safetensors | MIT | Transformers, vLLM, llama.cpp |
| Qwen2.5-1.5B | 1,54B | 32.768 tokens | safetensors, GGUF | Apache 2.0 | Amplia |

La comparativa detallada de rendimiento con alternativas no esta disponible porque la model card no publica benchmarks estandar comparables con MMLU, HumanEval o GSM8K.

## Limitaciones y advertencias

- El formato QMF v1 es propietario y no es cargable por Transformers, llama.cpp, vLLM ni Ollama; requiere el runtime Q-Hub/Q-Synapse v0.12.0, lo que limita la portabilidad y la integracion en pipelines estandar.
- La cuantizacion QMR-300 degrada la perplejidad un 31,8% respecto a la referencia BF16 y reduce el acuerdo top-1 al 74,43%, con una fidelidad compuesta del 75,14%.
- La calibracion se realizo con solo 197 tokens en 6 documentos, lo que puede sesgar la cuantizacion hacia dominios muy concretos.
- El modelo solo declara soporte de ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a un modelo de 1.5B destilado de razonamiento, no cuantificado en la informacion disponible.
- Los benchmarks publicados son suites internas del proyecto QML (TITAN, CHIMERA, SCRIBE, CONVERGENCE, MICRO) no comparables con estandares publicos.
- Licencia MIT del modelo base, pero el runtime y el formato QMF pertenecen al proyecto Quantum Morph Laboratory; conviene revisar los terminos del repositorio GitHub antes de uso comercial.
- El proyecto se etiqueta como experimental y la model card no documenta soporte de tool calling ni capacidades de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShamelesAbyss/DeepSeek-R1-Distill-Qwen-1.5B-QMF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio GitHub de Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
- Release v0.12.0 CONVERGENCE: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/releases/tag/v0.12.0
- Coleccion en Hugging Face: https://huggingface.co/collections/ShamelesAbyss/quantum-morph-laboratory-6b15f26335f8a6a66b63fa0c
