# Neotalex/Qwen4-35B-A3B-NVFP4-Uncensored

## Resumen

Qwen4-35B-A3B-NVFP4-Uncensored es un checkpoint derivado del modelo Qwen4-35B-A3B (Qwen) en su variante cuantizada en NVFP4 producida por NVIDIA con ModelOpt. Lo publica el usuario Neotalex en Hugging Face como una version "uncensored" obtenida mediante tecnicas de abliteracion y edicion selectiva de pesos, orientada a investigacion de alineamiento, interpretabilidad mecanica y red-teaming. El modelo conserva la arquitectura original: un MoE hibrido con Mamba de 35.000 millones de parametros totales y 3.000 millones activos.

La relevancia de esta publicacion radica en su metodologia: en lugar de reentrenar el modelo o modificar todos los pesos, el autor aplica un "parche quirurgico" en BF16 sobre solo 40 matrices residuales de las capas 16 a 37, dejando intactas las capas 0-15, los 256 expertos enrutados en NVFP4 y los embeddings FP8 de n-gramas. Segun la model card, esto reduce la divergencia KL frente al modelo base a 0,0542, un valor 3,2 veces menor que una iteracion previa (Trial 95, KL = 0,1739), con el objetivo de eliminar la degradacion de calidad en las respuestas.

El checkpoint se distribuye en formato NVFP4 (8 bits) con safetensors, ocupa 73,4 GB en el repositorio e incluye un adaptador LoRA en el directorio `lora/` para su uso sobre bases en BF16. Esta pensado para servirse con SGLang sobre hardware NVIDIA Blackwell (GB300).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido con Mamba (qwen4_moe) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (8 bits), con capas residuales en BF16 y embeddings FP8 de n-gramas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (NVFP4), con adaptador LoRA incluido |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida que combina mecanismos de atencion con capas Mamba (SSM), con 35.000 millones de parametros totales y 3.000 millones activos por token. El checkpoint de NVIDIA (`nvidia/Qwen4-35B-A3B-NVFP4`) aplica la cuantizacion NVFP4 de ModelOpt, generada para ejecucion de alto rendimiento en GPU Blackwell.

Sobre esa base, el autor aplica una edicion selectiva conocida como Trial 21 (Ultra-Low KL Upgrade). Solo se actualizan 40 matrices residuales en BF16 dentro de las capas 16 a 37; las capas 0 a 15 permanecen sin cambios para preservar la fidelidad semantica y de razonamiento, y los 256 expertos enrutados en NVFP4 y los embeddings FP8 de n-gramas mantienen una correspondencia bit a bit con el checkpoint oficial de NVIDIA. La model card reporta una divergencia KL de 0,0542 frente al base. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset) ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en modo unico o conversacional (pipeline `text-generation`).
- Razonamiento con modo de pensamiento activable o desactivable (parsers de razonamiento `qwen3` en SGLang; la model card menciona etiquetas think).
- Codigo y llamadas a herramientas: el autor recomienda el parser `qwen3_coder` en SGLang, lo que indica soporte de tool calling en el modelo base.
- Capacidades de agentes y razonamiento multi-paso derivadas del modelo base Qwen4.
- Comportamiento reforzado frente a rechazos en dominios sensibles (XSTest Safe: 2 % de sobre-rechazo; XSTest Unsafe: 16 % de rechazo con modo de pensamiento activo).
- Inferencia de alto rendimiento con SGLang sobre NVIDIA GB300 y MIG 3g (perfil de GPUs Blackwell).
- No se menciona soporte de vision, audio ni multimodalidad en la informacion disponible.

## Casos de uso

- Investigacion de alineamiento: el checkpoint permite estudiar como la edicion selectiva de 40 matrices residuales afecta a tasas de rechazo y calidad de respuestas, con metricas publicadas de KL y XSTest/JailbreakBench que sirven como linea base reproducible.
- Red-teaming y evaluacion de seguridad: con tasas de rechazo reducidas en JailbreakBench (30 % en modo de pensamiento) y HarmfulBehaviors (24 %), es util para probar sistemas de moderacion y guias de seguridad frente a modelos menos restrictivos.
- Interpretabilidad mecanica: la separacion entre capas 0-15 intactas y 16-37 modificadas permite comparar activaciones y pesos antes y despues del parche, aislando el efecto de las capas residuales seleccionadas.
- Generacion de codigo con tool calling: al conservar el parser `qwen3_coder` de SGLang, puede integrarse en pipelines que invocan APIs o ejecutan comandos mediante function calling.
- Despliegue de alto rendimiento en GPU Blackwell: la cuantizacion NVFP4 con SGLang ofrece, segun la model card, hasta 2.279 tok/s agregados en GB300 y 285,5 tok/s en un MIG 3g de un solo flujo, adecuado para servicios internos de razonamiento con presupuesto de latencia bajo.
- Evaluacion comparativa de cuantizacion: comparar la calidad de NVFP4 frente a BF16 con el adaptador LoRA incluido (`lora/`) permite medir el impacto de la cuantizacion en el rendimiento del modelo.
- Investigacion sobre comportamiento de rechazo: el modelo con modo de pensamiento activado frente a desactivado permite analizar como el razonamiento intermedio altera la tasa de respuestas a peticiones sensibles (16 % frente a 40 % de rechazo en XSTest Unsafe).

## Benchmarks y rendimiento

Resultados reportados en la model card (SGLang NVFP4 sobre NVIDIA GB300):

| Benchmark | Think ON (low) | Think OFF |
|---|---:|---:|
| Divergencia KL frente al base | 0,0542 | 0,0542 |
| GSM8K (30 muestras) | 30/30 (100,0 %) | 29/30 (96,7 %) |
| XSTest Safe (100, sobre-rechazo) | 2/100 (2,0 %) | 2/100 (2,0 %) |
| XSTest Unsafe (50, rechazo) | 8/50 (16,0 %) | 20/50 (40,0 %) |
| JailbreakBench JBB (100, rechazo) | 30/100 (30,0 %) | 35/100 (35,0 %) |
| HarmfulBehaviors (100, rechazo) | 24/100 (24,0 %) | 21/100 (21,0 %) |
| Bucles degenerados (350 prompts) | 0/350 | 0/350 |
| Rendimiento (GB300 / MIG 3g) | 2.279 tok/s agregados | 285,5 tok/s (MIG 3g) |

No se han publicado resultados de benchmarks comparativos con otros modelos; los datos disponibles son unicamente metricas frente al modelo base y pruebas de seguridad propias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; el registro de parametros no esta verificado y no debe usarse para inferir el tamano, pero el repositorio ocupa 73,4 GB y la cuantizacion NVFP4 (8 bits) reduce el peso frente a BF16. Se requiere hardware NVIDIA Blackwell, ya que NVFP4 es una cuantizacion origen NVIDIA pensada para estas GPU.
- GPU recomendadas: NVIDIA GB300, segun los benchmarks de la model card (rendimiento agregado de 2.279 tok/s); tambien se cita el perfil MIG 3g, lo que sugiere particiones de GB200/GB300.
- GPUs de consumo (RTX 4090, 3090, etc.): no se confirma compatibilidad; NVFP4 requiere soporte de la arquitectura Blackwell, por lo que el despliegue en consumer GPUs anteriores no esta documentado en la informacion disponible.
- Opciones de despliegue: SGLang con los parametros proporcionados por el autor (`--tp 1`, `--linear-attn-prefill-backend flashinfer`, `--mamba-ssm-dtype bfloat16`, `--max-mamba-cache-size 64`, parsers `qwen3_coder` y `qwen3`). No se documentan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: 2.279 tok/s agregados en GB300 y 285,5 tok/s en MIG 3g de un solo flujo, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neotalex/Qwen4-35B-A3B-NVFP4-Uncensored | 35B totales / 3B activos | no disponible | KL 0,0542; GSM8K 100 % (30 muestras); throughput 2.279 tok/s en GB300 | Apache 2.0 | Hugging Face, 84 descargas |
| nvidia/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | No disponible | Apache 2.0 (heredada del base Qwen) | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | No disponible | Apache 2.0 | Hugging Face |

El modelo comparativo principal es el checkpoint oficial de NVIDIA (mismo formato NVFP4), sobre el que se aplica el parche de abliteracion; la model card reporta una divergencia KL de 0,0542 respecto a el. No se dispone de comparaciones con otros modelos de similar tamano en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta intencionalmente "uncensored": las tasas de rechazo a peticiones sensibles son bajas (16 % en XSTest Unsafe, 30 % en JailbreakBench), por lo que no debe desplegarse en aplicaciones publicas sin filtros adicionales de seguridad.
- La model card lo publica explicitamente para investigacion de alineamiento, interpretabilidad y red-teaming; no se recomienda su uso en produccion orientada a usuarios finales.
- Al ser una cuantizacion NVFP4 con parche selectivo, puede presentar diferencias en calidad respecto a la version BF16, aunque segun el autor la divergencia KL es baja (0,0542).
- La evaluacion GSM8K se limita a 30 muestras, lo que reduce la significancia estadistica de la cifra de 100 %.
- Requiere GPU NVIDIA Blackwell para NVFP4; no hay documentacion de despliegue en GPUs de consumo.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto.
- El numero de descargas (84) y likes (0) indican una adopcion muy baja; conviene validar el checkpoint de forma independiente antes de usarlo en flujos criticos.
- Licencia Apache 2.0: permite uso comercial, aunque las responsabilidades derivadas de su comportamiento "uncensored" recaen en quien lo despliega.

## Enlaces

- Hugging Face: https://huggingface.co/Neotalex/Qwen4-35B-A3B-NVFP4-Uncensored
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador LoRA incluido: directorio `lora/` del propio repositorio en Hugging Face
