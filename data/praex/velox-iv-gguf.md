# praex/Velox-IV-GGUF

## Resumen

Velox-IV-GGUF es la distribucion cuantizada en formato GGUF del modelo Velox-IV, desarrollado por Praex como su modelo de tercera generacion orientado a tareas de codigo y agentes. Se construye sobre el modelo base Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, al que se le aplica un ajuste fino supervisado (SFT) y aprendizaje por refuerzo con GRPO. Esta version GGUF esta pensada para ejecucion local en Ollama, llama.cpp y LM Studio.

La relevancia de esta ficha reside en que el autor publica una verificacion de codigo ejecutado real sobre cada cuantizacion: cada variante se sirve en `llama-server` y se evalua contra los 164 problemas de HumanEval con ejecucion de tests en subproceso, lo que permite detectar regresiones introducidas por la cuantizacion antes de su publicacion. El modelo incorpora ademas un proyector multimodal de vision (`mmproj-F16.gguf`) para entrada de imagenes.

El modelo base declara una ventana de contexto nativa de hasta 1M tokens (131k en el servicio alojado de Praex), atencion hibrida lineal mas dispersa, embeddings n-gram PLE y decodificacion especulativa MTP. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), atencion hibrida lineal + dispersa, MTP |
| Parametros totales | 56.376.690.560 (dato real de safetensors); 35B declarados en la model card |
| Parametros activos | 3B por token |
| Longitud de contexto | Hasta 1M nativo; 131k en el servicio alojado de Praex |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (mas mmproj-F16 para vision) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (shards multiples para Q6_K y Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE con 35B parametros totales y 3B activos por token, que combina atencion hibrida (lineal mas dispersa), embeddings n-gram PLE y decodificacion especulativa multi-token prediction (MTP). Sobre esta base, Praex aplica SFT y GRPO para especializarlo en codigo y uso como agente.

La version GGUF se obtiene mediante una fusion exacta de los 40 adaptadores LoRA de atencion (`r=64`, `lora_alpha=128`, sobre `q/k/v/o_proj`) del modelo praex/Velox-IV, acumulada en FP32 y almacenada en BF16, seguida de cuantizacion. Se incluye un proyector multimodal de vision en F16 (0.90 GB). El autor somete cada cuantizacion a una puerta de verificacion con codigo ejecutado real sobre HumanEval-164 en modo no-thinking y temperatura 0.

## Capacidades

- Generacion de texto y razonamiento general.
- Generacion de codigo con verificacion de ejecucion real sobre HumanEval-164.
- Modo thinking y modo no-thinking (think-on / think-off).
- Entrada de imagenes mediante el proyector `mmproj-F16.gguf` en `llama-server` y LM Studio.
- Orientado a flujos de agente y codificacion (tags `agent`, `coding`).
- Compatibilidad con endpoints tipo OpenAI (`endpoints_compatible`).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar funciones Python y verificar su correccion ejecutando los tests, gracias a su entrenamiento en codigo y a la puerta de verificacion HumanEval-164 documentada.
- Agente de codificacion en IDE o CLI: integrable a traves de la Praex CLI (MIT) apuntando a un `llama-server` u Ollama local mediante `baseURL` compatible con OpenAI.
- Ejecucion en estaciones de trabajo sin GPU de datacenter: las cuantizaciones Q4_K_M (36.08 GB) permiten servir el modelo en hardware de gama alta de consumo o profesional.
- Analisis de capturas de pantalla o diagramas: con el proyector de vision se pueden enviar imagenes a `llama-server` para tareas de image-text-to-text.
- Automatizacion de tareas de refactorizacion: la ventana de contexto larga (hasta 1M nativo) permite procesar repositorios o archivos extensos en una sola sesion.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de Q4_K_M, Q6_K y Q8_0 sobre la calidad de codigo ejecutado con un mismo modelo base.

## Benchmarks y rendimiento

Resultados de HumanEval-164 con codigo ejecutado real (temperatura 0, modo think-off), publicados por el autor:

| Variante | Tamano | HumanEval-164 (ejecutado) | Errores de sintaxis |
|---|---|---|---|
| Q4_K_M | 36.08 GB | 148/164 (90.24%) | 0 |
| Q6_K | 51.31 GB (2 shards) | 151/164 (92.07%) | 0 |
| Q8_0 | 59.99 GB (2 shards) | 149/164 (90.85%) | 0 |
| Referencia (FP8 + LoRA sin fusionar) | 53 MB LoRA | 152/164 (92.68%) think-off / 154/164 (93.90%) think-on | 0 |

No se han publicado otros resultados de benchmarks (MMLU, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~36 GB, Q6_K ~51 GB, Q8_0 ~60 GB, mas el proyector de vision (~0.90 GB) si se usa entrada de imagenes.
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU para las variantes Q6_K y Q8_0.
- GPU de consumo: Q4_K_M puede caber en GPUs de 48 GB (por ejemplo RTX A6000 o configuraciones duales de 24 GB); no cabe en una unica RTX 4090 de 24 GB sin offload a RAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/praex/Velox-IV-GGUF:Q4_K_M`), llama.cpp (`llama-server` con `--jinja -c 32768 --flash-attn on`), LM Studio, y la Praex CLI como cliente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | HumanEval-164 | Licencia |
|---|---|---|---|---|---|
| Velox-IV-GGUF (Q6_K) | 35B MoE (56,4B reales) | 3B | Hasta 1M nativo | 151/164 (92.07%) | Apache-2.0 |
| praex/Velox-IV (referencia FP8) | 35B MoE | 3B | Hasta 1M nativo | 152/164 (92.68%) think-off | Apache-2.0 |
| Qwen4-35B-A3B (base) | 35B MoE | 3B | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El conteo real de parametros de safetensors (56,4B) difiere de los 35B declarados en la model card; conviene verificar la procedencia de esa cifra antes de dimensionar hardware.
- El modelo es una cuantizacion: puede sufrir regresiones frente a la referencia FP8, aunque el autor documenta verificacion por cuantizacion con 0 errores de sintaxis.
- Riesgo de alucinacion en generacion de codigo no verificado; los resultados HumanEval son un indicador acotado y no garantizan correccion en produccion.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue.
- Los benchmarks publicados se limitan a HumanEval-164 en modo think-off; no hay datos de MMLU, GSM8K ni otras tareas.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y de los datos de entrenamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia externa de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/praex/Velox-IV-GGUF
- Modelo base (LoRA y detalles de entrenamiento): https://huggingface.co/praex/Velox-IV
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog tecnico Gen 3: https://praex.ai/blog/gen-3-faber-iii-velox-iv
- Coleccion Praex Open Coding Models: https://huggingface.co/collections/praex/praex-open-coding-models
- Praex CLI (MIT): https://github.com/ailucius/praex-cli
- Servicio alojado: https://praex.ai
