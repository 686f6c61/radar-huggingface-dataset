# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw

## Resumen

Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw es una cuantizacion de 3 bits por peso (3bpw) del modelo Qwen/Qwen4-35B-A3B, realizada por Xylolabs mediante su metodo STQ (Sushi). El modelo base es un MoE de la arquitectura Qwen4, que combina atencion lineal y atencion dispersa, con una ventana de contexto nativa de 1.000.000 de tokens y capacidad multimodal image-text-to-text. El pack incluye el backbone de lenguaje, la torre de vision, un drafter MTP y una tabla de embeddings n-gram por capas en BF16.

La relevancia de esta ficha radica en que reduce el peso residente en GPU a 14,919 GiB y los shards de expertos enrutados a 12,235 GB, lo que permite ejecutar el modelo en equipos Apple Silicon con 24 GB o mas de memoria unificada. El coste en calidad es medible: la divergencia KL media frente a BF16 es de 0,072025, con una concordancia top-1 del 87,72 % en WikiText-2 y del 90,48 % en chat.

Es una cuantizacion orientada a entornos con memoria limitada (por debajo de 4,5 bpw), no un modelo nuevo: hereda las capacidades del Qwen4-35B-A3B original y anade la restriccion de ejecutarse con el runtime `sushi` en macOS sobre Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE con atencion hibrida (lineal + dispersa) y embeddings n-gram; torre de vision incluida |
| Parametros totales | no disponible (el recuento no esta verificado; el nombre indica 35B-A3B) |
| Parametros activos | no disponible (el nombre indica A3B) |
| Longitud de contexto | 1.000.000 de tokens (nativa, segun la model card del modelo base) |
| Tipos de cuantizacion | STQ 3bpw (pack de 3 bits por peso); el repo tambien publica variantes de 4bpw y 2.25bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model-trunk.safetensors, mtp-0.safetensors, ngram-00000..00010.safetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE construida sobre un hibrido de atencion lineal y atencion dispersa, disenado para reducir la huella de cache y acelerar la inferencia en secuencias largas, lo que habilita la ventana nativa de 1.000.000 de tokens. Ademas incorpora embeddings n-gram que mejoran la calidad sin anadir coste de computo ni memoria de acelerador. El pack cuantizado conserva el backbone de lenguaje completo, la torre de vision (`model-trunk.safetensors`), un drafter MTP (`mtp-0.safetensors`) y una tabla n-gram por capas en BF16 (`ngram-00000..00010.safetensors`), de la cual los shards `ngram-00000..00009` son ficheros originales sin modificar del modelo base.

La cuantizacion STQ de Xylolabs reduce los pesos a 3 bits por peso, con un peso residente en GPU de 14,919 GiB y 12,235 GB en shards de expertos enrutados. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO; la model card del modelo base menciona mejoras en capacidades agenticas de largo horizonte y en codigo para entregables visuales y creativos, pero sin cifras de entrenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text).
- Procesamiento de imagen y texto combinados gracias a la torre de vision incluida.
- Razonamiento y capacidades agenticas de largo horizonte, segun la model card del modelo base.
- Codigo, incluido desarrollo frontend y entregables visuales y creativos.
- Ventana de contexto de hasta 1.000.000 de tokens, adecuada para tareas de contexto muy largo.
- Decodificacion especulativa mediante el drafter MTP incluido en el pack.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (thinking): no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el pack esta pensado para ejecutarse con `sushi serve` en macOS sobre equipos con 24 GB o mas de memoria unificada, con 14,9 GiB de pesos residentes en GPU y 40,6 GiB de tabla n-gram en streaming. Es el escenario principal para el que se publica esta cuantizacion.
- Procesamiento de documentos largos con vision: al incluir torre de vision y contexto de 1.000.000 de tokens, permite analizar documentos extensos con imagenes intercaladas en una sola pasada, sin trocear el contexto.
- Asistente de codigo en local: el modelo base destaca en codigo y entregables frontend, por lo que la cuantizacion sirve para autocompletado y generacion de codigo en estaciones de trabajo sin GPU dedicada de gran memoria.
- Tareas agenticas de largo horizonte: la arquitectura Qwen4 esta optimizada para flujos de trabajo sostenidos; la cuantizacion permite ejecutarlos en hardware de consumo con memoria unificada.
- Evaluacion de compromiso calidad-memoria: el pack publica metricas KL y top-1 frente a BF16, lo que lo hace util para comparar variantes de 4bpw, 3bpw y 2.25bpw antes de decidir el despliegue.
- Prototipado multimodal: la combinacion de vision, contexto largo y ejecucion local facilita pruebas de pipelines image-text-to-text sin depender de APIs externas.
- Despliegue en entornos con restricciones de memoria: al estar por debajo de 4,5 bpw, esta variante esta declarada explicitamente para configuraciones con memoria limitada.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a BF16 (divergencia KL y concordancia top-1) para las tres variantes del pack:

| Pack | Pesos GPU | Shards enrutados | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---:|---|---|---|
| Xylolabs 4bpw | 18,671 GiB | 16,263 GB | 0,044292 | 0,053673 / 90,27 % | 0,025427 / 92,50 % | 0,053775 / 88,80 % |
| Xylolabs 3bpw | 14,919 GiB | 12,235 GB | 0,072025 | 0,089854 / 87,72 % | 0,042563 / 90,48 % | 0,083656 / 86,00 % |
| Xylolabs 2.25bpw | 12,106 GiB | 9,215 GB | 0,130726 | 0,161252 / 83,91 % | 0,084552 / 87,54 % | 0,146374 / 80,66 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 14,919 GiB de pesos residentes en GPU; 12,235 GB en shards de expertos enrutados; 40,6 GiB de tabla n-gram en streaming; total del repositorio mas shards upstream de 53,07 GiB.
- Hardware objetivo declarado: Apple Silicon con 24 GB o mas de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el runtime requerido (`sushi`) es especifico de Apple Silicon macOS.
- Opciones de despliegue: `sushi serve` (beamivalice/sushi, con soporte Qwen4 STQ PAIR1/SPEC1) sobre macOS en Apple Silicon. El modelo base original es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esa compatibilidad no esta declarada para este pack cuantizado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad frente a BF16 (KL media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs 3bpw (este) | 35B-A3B (no verificado) | 1.000.000 | 0,072025 | apache-2.0 | Apple Silicon, runtime `sushi` |
| Xylolabs 4bpw | 35B-A3B (no verificado) | 1.000.000 | 0,044292 | apache-2.0 | Apple Silicon, runtime `sushi` |
| Xylolabs 2.25bpw | 35B-A3B (no verificado) | 1.000.000 | 0,130726 | apache-2.0 | Apple Silicon, runtime `sushi` |
| Qwen/Qwen4-35B-A3B (BF16) | 35B-A3B (no verificado) | 1.000.000 | referencia | apache-2.0 | Transformers, vLLM, SGLang, TokenSpeed |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible: KL media de 0,072025 y concordancia top-1 del 87,72 % en WikiText-2 frente a BF16; el pack esta declarado como destinado a configuraciones con memoria limitada.
- Dependencia de runtime: requiere `sushi` (beamivalice/sushi) con soporte Qwen4 STQ PAIR1/SPEC1 en Apple Silicon macOS; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Proceso de instalacion no trivial: hay que descargar shards n-gram upstream del modelo base, renombrarlos y verificar su hash SHA-256 antes de servir el modelo.
- Los shards `ngram-00000..00009` son ficheros originales del modelo base, no cuantizados; la tabla n-gram se sirve en streaming (40,6 GiB), lo que exige almacenamiento y ancho de banda de memoria.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento multilingue de esta cuantizacion.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- El recuento de parametros no esta verificado; los datos de 35B-A3B provienen del nombre del modelo y no deben usarse para inferir tamano de pesos ni VRAM.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar el fichero LICENSE del repositorio y las condiciones del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Variante 2.25bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Runtime `sushi`: https://github.com/beamivalice/sushi
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado del modelo base): https://www.qwencloud.com/models/qwen4-35b-a3b
