# omnigrok/Qwen4-35B-A3B-opencode-bf16-merged-oQ4e-fp16-mtp

## Resumen

Qwen4-35B-A3B-opencode-bf16-merged-oQ4e-fp16-mtp es una distribucion cuantizada en formato MLX del modelo Qwen4-35B-A3B, publicada por el usuario omnigrok. La variante esta pensada para ejecucion en Apple Silicon y combina cuantizacion de precision mixta generada con oQ (oMLX v0.8.9) sobre el checkpoint BF16 fusionado, manteniendo la cabeza MTP (multi-token prediction) y un modulo de vision en FP32/FP16.

El checkpoint ocupa 36,1 GB en el repositorio y almacena 56.823 millones de parametros logicos repartidos en cuatro componentes: el modelo de lenguaje principal (35,038B), una tabla de embeddings N-gram (20,480B), un modulo de vision (0,447B) y la cabeza MTP (0,859B). La densidad media efectiva es de 5,084 bits por peso del checkpoint completo (5,131 bits/peso excluyendo la tabla N-gram), lo que permite alojar en memoria unificada lo que en BF16 superaria ampliamente los 100 GB.

Su relevancia es acotada pero concreta: el repositorio no tiene descargas ni likes y no incluye model card funcional, licencia ni datos de benchmark. Resulta util unicamente como referencia tecnica de un esquema de cuantizacion mixta extremadamente agresivo sobre una arquitectura MoE con cabeza de prediccion multi-token, no como artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag qwen4_moe), con modulo de vision y cabeza MTP |
| Parametros totales | 56,823B logicos en el checkpoint (35,038B en el modelo de lenguaje; la cifra "35B-A3B" del nombre no esta verificada) |
| Parametros activos | no disponible (el nombre sugiere A3B, es decir, aproximadamente 3B activos, sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 4-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, FP16, FP32, I64 y N-gram affine 4-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El checkpoint corresponde a un modelo de mezcla de expertos (MoE) Qwen4-35B-A3B en su variante "opencode-bf16-merged", es decir, un checkpoint fusionado en BF16 que ya incorpora los pesos combinados previamente a la cuantizacion. El nombre indica el sufijo A3B propio de los MoE de Qwen con aproximadamente 3.000 millones de parametros activos por token, aunque no hay verificacion independiente de esa cifra en la informacion disponible.

Sobre esa base, omnigrok aplica cuantizacion de precision mixta con oQ (oMLX v0.8.9). La distribucion resultante es: 33,018B en affine 4-bit con grupo de 64 (58,1% del total, 17,297 GiB), 20,480B de la tabla de embeddings N-gram en affine 4-bit con grupo de 32 (36,0%, 11,921 GiB), 2,218B en affine 8-bit grupo 64, 0,509B en affine 6-bit grupo 64, 0,129B en affine 8-bit grupo 128, 0,447B en FP32 (1,664 GiB, que coinciden con el modulo de vision) y 0,023B en FP16. La cabeza MTP ocupa 0,859B logicos almacenados en 0,475 GiB, lo que indica una precision efectiva superior a 8 bits en ese componente. El detalle de datos de entrenamiento, numero de tokens, composicion del dataset y si hubo RLHF o DPO no esta disponible.

## Capacidades

- Generacion de texto en formato autoregresivo con arquitectura MoE.
- Prediccion multi-token mediante la cabeza MTP incluida en el checkpoint (0,859B), habilitada para decodificacion especulativa o entrenamiento asistido.
- Procesamiento de imagen: el checkpoint incluye un modulo de vision de 0,447B parametros almacenado en FP32 (1,664 GiB), lo que implica soporte multimodal.
- Recuperacion/asociacion por N-gram: la tabla de embeddings N-gram de 20,480B (11,921 GiB) sugiere un mecanismo de memoria o lookup de secuencias, aunque su funcion exacta no esta documentada.
- Soporte de tool calling, razonamiento multi-paso, capacidades de agente, multilingues o modo thinking: no disponible en la informacion.
- Etiquetas think: no mencionadas en la model card.

## Casos de uso

- Evaluacion de esquemas de cuantizacion mixta: el checkpoint permite medir el impacto real de asignar 4 bits a la mayor parte del MoE, 8 bits a capas sensibles y FP32 al modulo de vision, usando como referencia el checkpoint BF16 fusionado original.
- Investigacion en decodificacion especulativa: la cabeza MTP almacenada con precision efectiva alta (0,475 GiB para 0,859B) sirve para probar drafts multi-token sobre el modelo cuantizado y comparar ratios de aceptacion frente al modelo sin cuantizar.
- Experimentos de inferencia local en Apple Silicon: con 36,1 GB de pesos, el checkpoint es candidato para equipos con memoria unificada de 64 GB o superior, como banco de pruebas de MLX frente a llama.cpp o vLLM.
- Estudio de tablas N-gram como mecanismo de memoria: sus 20,480B logicos (36% del checkpoint) pueden analizarse para medir cuanto aporta esa componente a la latencia y a la calidad frente a un MoE convencional.
- Benchmarking multimodal en cuantizacion: al conservar el modulo de vision en FP32 mientras cuantiza el LLM a 4 bits, permite aislar la degradacion de calidad atribuible al lenguaje en tareas vision-lenguaje.
- Reproduccion de pipelines oMLX: sirve como ejemplo practico de conversion con oMLX v0.8.9 y de como verificar la distribucion de bits por componente en checkpoints MoE grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 36,1 GB de pesos en disco y en memoria; con la sobrecarga de MLX para KV cache y activaciones, se recomienda al menos 48 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o mas (M2 Ultra, M3 Max 64/128 GB, M4 Max). No hay evidencia de ejecucion verificada en GPU NVIDIA, aunque el formato MLX es especifico de Apple.
- Cabe en GPU de consumo: si, pero solo en Apple Silicon con 64 GB o mas; no cabe en una RTX 4090 (24 GB) ni en una RTX 5090 (32 GB) sin offload parcial.
- Opciones de despliegue: libreria mlx y herramientas derivadas (mlx_lm, oMLX). vLLM, llama.cpp, Ollama y TGI no soportan pesos MLX directamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: no se dispone de datos de otros checkpoints cuantizados de Qwen4-35B-A3B ni de resultados de rendimiento para establecer comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial ni redistribucion.
- Idioma y soporte multilingue no documentados.
- Model card ausente: no hay instrucciones de chat template, prompt format ni requisitos de sistema.
- Checkpoint sin descargas ni likes: no hay evidencia de produccion ni comunidad de usuarios.
- Cuantizacion agresiva: 58,1% de los pesos logicos en 4 bits y 36,0% en N-gram 4-bit grupo 32, con densidad media de 5,084 bits/peso; el riesgo de degradacion frente al original BF16 no esta medido.
- La componente N-gram concentra el 36% de los parametros logicos y el 35,5% del almacenamiento (11,921 de 33,628 GiB); su comportamiento y utilidad reales no estan documentados.
- Tipo de cuantizacion affine de oQ (4/6/8 bits con grupos variables): requiere herramientas compatibles con mlx/oMLX, lo que limita la portabilidad frente a GGUF.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos: no documentados.
- Longitud de contexto: desconocida, lo que impide dimensionar KV cache y aplicaciones de contexto largo.
- Formato MLX: no sirve para despliegue en servidores NVIDIA o x86.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omnigrok/Qwen4-35B-A3B-opencode-bf16-merged-oQ4e-fp16-mtp
- oQ / oMLX (herramienta de cuantizacion citada): https://github.com/jundot/omlx
