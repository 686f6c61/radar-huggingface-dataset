# xFermat/Qwen2.5-1.5B-Instruct-hadamard-4bit

## Resumen

`xFermat/Qwen2.5-1.5B-Instruct-hadamard-4bit` es un checkpoint cuantizado a 4 bits del modelo `Qwen/Qwen2.5-1.5B-Instruct` de Alibaba, publicado por el usuario xFermat. No es un modelo entrenado desde cero, sino una transformacion del modelo base de Qwen que aplica rotaciones ortogonales de Hadamard (en la linea de SpinQuant) antes de la cuantizacion afin de 4 bits, con el objetivo de preservar la calidad numerica bajo compresion agresiva. El resultado se empaqueta en formato MLX para ejecucion nativa en Apple Silicon.

La relevancia del artefacto es doble: por un lado demuestra una tecnica de cuantizacion (rotacion Hadamard + norma final fusionada) que reduce el error de redondeo en pesos lineales; por otro, incluye soporte declarado para compresion de KV-cache en Metal (KIVI / TurboQuant RHT-LM), lo que permite mantener contexto de 32.768 tokens en equipos con 8 GB de memoria unificada. Segun la model card, el checkpoint ocupa 940 MB en disco y alcanza 1,629 GB de pico de GPU en un Apple M2 de 8 GB.

El modelo hereda la arquitectura y las capacidades del Qwen2.5-1.5B-Instruct original (transformer decoder-only, 1.5B parametros, contexto nativo de 32K), pero requiere un runtime especifico (`xfermat[llm]`) para cargarse, ya que los pesos incorporan rotaciones plegadas que `mlx-lm` estandar no interpreta. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), pesos con rotaciones Hadamard/SpinQuant plegadas |
| Parametros totales | 1.500 millones (modelo base); 270.500.864 parametros en el checkpoint safetensors reportado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun model card) |
| Tipos de cuantizacion | 4-bit affine, `group_size=64`; 4,50 bpw lineal, 5,11 bpw total; KV-cache comprimible a 2 bits (KIVI) |
| Idiomas soportados | no disponible (heredados del base Qwen2.5, no declarados en la card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) + `xfermat_quant_config.json` |

## Arquitectura y entrenamiento

El checkpoint no incluye entrenamiento adicional: es una transformacion post-entrenamiento del Qwen2.5-1.5B-Instruct. La innovacion tecnica consiste en aplicar matrices ortogonales de Hadamard a las entradas de las capas lineales antes de cuantizar, de modo que la distribucion de activaciones y pesos se vuelve mas uniforme y el error de cuantizacion a 4 bits se reduce. Las rotaciones quedan plegadas en los pesos guardados y en una norma final propia (`FermatFinalNorm`), y su metadata se registra en `xfermat_quant_config.json`. Esta es la misma idea que popularizo SpinQuant (rotaciones aprendidas o aleatorias para robustecer la cuantizacion).

El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only con atencion de causal estandar, entrenado por Alibaba con un corpus multilingue y ajustado con instrucciones y preferencias (RLHF/DPO), aunque los detalles exactos de tokens y mezcla del dataset no se recogen en la informacion disponible. La card menciona ademas soporte de decodificacion con KV-cache comprimido en Metal (KIVI / TurboQuant RHT-LM), con chunk de prefill de 512.

## Capacidades

- Generacion de texto e instrucciones en el estilo del Qwen2.5-1.5B-Instruct base.
- Razonamiento basico y respuesta a preguntas multi-turno.
- Generacion y explicacion de codigo (heredada del base).
- Matematicas de nivel escolar y problemas aritmeticos simples.
- Soporte de contexto largo: 32.768 tokens con KV-cache comprimido en Apple Silicon.
- Inferencia local en Apple Silicon via MLX con carga sub-segundo del checkpoint.
- No se declaran capacidades de vision, audio ni tool calling especificas en la card; deben asumirse las del modelo base y verificarse empiricamente.
- No se declara modo thinking ni etiquetas think en la informacion disponible.

## Casos de uso

- Asistente de chat offline en macOS: el checkpoint esta pensado para ejecutarse con el runtime xFermat y la app xFermat Studio en modo air-gapped, util para entornos sin conexion donde no se puede enviar texto a la nube.
- Procesamiento de documentos largos en portatiles: con 32K de contexto y KV-cache comprimido a 2 bits, cabe analizar contratos o informes extensos en un Mac con 8 GB de RAM unificada.
- Prototipado de pipelines RAG en local: el modelo sirve como generador de respuestas sobre fragmentos recuperados sin coste de API, adecuado para pruebas de concepto en equipos de desarrollo con Apple Silicon.
- Educacion y demos de cuantizacion: util como caso de estudio reproducible de SpinQuant/Hadamard frente a cuantizacion ingenua de 4 bits, comparando perplejidad y recall de passkey.
- Generacion de codigo asistida en editor local: al ser un modelo de 1.5B, encaja en autocompletado y explicacion de fragmentos con baja latencia en un M2, siempre que se acepte la calidad limitada frente a modelos mayores.
- Filtrado y clasificacion de texto en lote: tareas de etiquetado, resumen corto o extraccion de entidades que no requieren razonamiento profundo y se benefician de ejecucion local sin dependencias externas.
- Evaluacion de runtimes de inferencia: banco de pruebas para medir throughput de prefill/decode y consumo de memoria de MLX frente a llama.cpp u otras alternativas en el mismo hardware.

## Benchmarks y rendimiento

La model card reporta metricas de eficiencia y una prueba de recall de contexto largo, no benchmarks academicos estandar:

| Metrica | Valor reportado |
|---|---|
| Passkey recall a 32.768 tokens (Apple M2 8 GB) | 5/5 (100%) |
| Pico de GPU | 1,629 GB |
| KV-cache 4-bit KIVI | 191,8 MB |
| Throughput prefill (chunk=512) | 136,5 ± 3,2 tok/s |
| Throughput decode | 16,1 ± 3,5 tok/s |
| Bit-width efectivo | 4,50 bpw lineal / 5,11 bpw total |
| Tamano en disco | 940 MB (`model.safetensors`) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: el checkpoint pesa 940 MB; la card reporta 1,629 GB de pico de GPU con KV-cache de 32K comprimido en un Apple M2 de 8 GB.
- Hardware recomendado: Apple Silicon (M1, M2, M3, M4) con al menos 8 GB de memoria unificada; el modelo esta empaquetado para MLX y Metal.
- GPU NVIDIA: no soportado de forma nativa por este checkpoint (formato MLX); requeriria conversion a otro formato y perderia las rotaciones plegadas.
- Consumer GPU: si, en cualquier Mac con 8 GB o mas; no se declara soporte para GPUs de consumo NVIDIA/AMD.
- Despliegue: `pip install "xfermat[llm]"` y carga con `fermat.persistence.load_compressed_model`; no es compatible con `mlx-lm` estandar ni con vLLM, llama.cpp, Ollama o TGI en su formato actual.
- Latencia/throughput: 136,5 tok/s de prefill y 16,1 tok/s de decode en Apple M2 de 8 GB segun la card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| xFermat/Qwen2.5-1.5B-Instruct-hadamard-4bit | 1,5B | 32.768 | MLX safetensors 4-bit | Apache 2.0 | Requiere runtime xFermat; KV-cache comprimible |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | safetensors FP16/BF16 | Apache 2.0 | Modelo base sin cuantizar; ~3 GB en disco |
| Qwen2.5-1.5B-Instruct-GGUF (varias fuentes) | 1,5B | 32.768 | GGUF Q4/Q5/Q8 | Apache 2.0 | Compatible con llama.cpp/Ollama; cuantizacion estandar sin rotacion Hadamard |
| Llama-3.2-1B-Instruct | 1,2B | 128K | safetensors/GGUF | Llama 3.2 Community License | Alternativa de tamano similar con contexto mayor, licencia mas restrictiva |

La diferencia principal frente a las alternativas GGUF es la tecnica de cuantizacion (rotaciones Hadamard plegadas) y el ecosistema cerrado al runtime xFermat, que limita la portabilidad pero habilita la compresion de KV-cache en Metal.

## Limitaciones y advertencias

- Dependencia de runtime propietario en la practica: aunque la licencia es Apache 2.0, la carga requiere `xfermat[llm]`; `mlx-lm` estandar no interpreta las rotaciones plegadas.
- Ecosistema muy limitado: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros.
- Solo Apple Silicon: no hay soporte declarado para CUDA, ROCm ni CPU generica.
- Riesgo de alucinacion: inherente a un modelo de 1,5B; no apto para tareas de alta precision sin verificacion.
- Sesgos: heredados del corpus de entrenamiento de Qwen2.5, no auditados en esta ficha.
- Idiomas: no declarados en la card; deben asumirse los del base, con calidad desigual fuera de ingles y chino.
- Contexto: los 32K dependen de la compresion de KV-cache; sin ella el consumo de memoria crece y puede exceder los 8 GB.
- Uso comercial: permitido por Apache 2.0, pero conviene revisar los terminos del runtime xFermat y del modelo base Qwen2.5 antes de desplegar en produccion.
- Fecha de creacion futura (2026-12-08) en los metadatos de Hugging Face, lo que sugiere posible manipulacion o error en el registro; tratar la procedencia con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/xFermat/Qwen2.5-1.5B-Instruct-hadamard-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del runtime: https://github.com/xFermat/xFermat
- Dataset de benchmarks KV: https://huggingface.co/datasets/xFermat/mlx-apple-silicon-kv-benchmarks
- Whitepaper tecnico: https://xfermat.com/whitepaper
- App xFermat Studio: https://xfermat.com
