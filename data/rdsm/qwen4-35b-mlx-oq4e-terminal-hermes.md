# rdsm/qwen4-35b-mlx-oq4e-terminal-hermes

## Resumen

Este repositorio contiene una edicion cuantizada en formato MLX (`oQ4e-mtp`) del modelo Qwen4-35B-A3B, adaptada para su ejecucion en Apple Silicon con unos 32,8 GiB de peso. Sobre la base cuantizada se ha fusionado un adaptador LoRA (r=32, alpha=64) entrenado mediante aprendizaje por refuerzo online multi-turno sobre tareas de terminal y agente (Terminal-RSI), sin demostraciones SFT escritas por humanos ni jueces LLM externos. El resultado es un checkpoint listo para usar en Macs de 48-64 GB de RAM unificada.

El modelo base es un transformer MoE con atencion hibrida (Gated DeltaNet y Qwen Sparse Attention), decodificacion especulativa MTP y una tabla PLE de n-gramas de 20,5B parametros. El autor reporta 56.823.261.843 parametros totales en safetensors, aunque la nomenclatura del modelo (35B-A3B) sugiere un total nominal distinto; esta discrepancia no queda aclarada en la informacion disponible.

La relevancia actual reside en que es una de las primeras adaptaciones publicas de Qwen4-35B-A3B para inferencia local en Apple Silicon con un adaptador de refuerzo orientado a uso agentico en terminal, empaquetada junto a variantes GGUF, FP8 y LoRA BF16 en la misma familia de release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: Gated DeltaNet (30 capas) + Qwen Sparse Attention (10 capas), con MTP (multi-token prediction) y tabla PLE de n-gramas |
| Parametros totales | 56.823.261.843 (safetensors); el nombre del modelo indica 35B-A3B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (4 bits, MLX affine); variante oQ4h disponible en repo hermano; GGUF Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 35,2 GB; GGUF y LoRA BF16 en repos de la misma familia |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina 30 capas de Gated DeltaNet con 10 capas de Qwen Sparse Attention, un esquema MoE con 256 expertos enrutados calibrados por imatrix, expertos compartidos, hyper-connections, un indexador QSA, un encoder de vision y una tabla PLE de n-gramas de 20,5B parametros. Incorpora ademas 55 tensores de decodificacion especulativa MTP en la revision `1207` de diciembre de 2026.

El adaptador se entreno con RL online multi-turno siguiendo la receta Terminal-RSI (arXiv:2610.22192), con descuento multiplicativo de longitud en zona libre (3.600 tokens de accion, 5 turnos, 12.000 caracteres de razonamiento por turno), re-muestreo autoguiado por tasa de exito (`p_hat`, pico de 4,0x en 0,50, enfriamiento a 0,20x en 0,85) y souping por SVD de bajo rango (Eckart-Young). Solo se entrenaron 130 proyecciones `qwen4_core` (28,51M parametros, 0,050% del total). La fusion se hizo mediante parcheo directo BF16->Q8 grid-aware sobre 2 de los 7 shards, con retencion media del delta LoRA de 0,9924 y error L2 relativo de recuantizacion de 0,006664; los 5 shards restantes y 2.870 tensores quedan identicos bit a bit (SHA-256 verificado) al base de `mlx-community`.

## Capacidades

- Generacion de texto y razonamiento multi-step orientado a tareas de terminal y agentes.
- Uso de herramientas y ejecucion de comandos en entornos tipo shell (entrenado especificamente para ello).
- Razonamiento con modo de esfuerzo configurable (`effort=off` reduce el presupuesto de tokens).
- Capacidades de vision heredadas del encoder del modelo base (333 tensores intactos), aunque no se detalla su uso en el adaptador.
- Decodificacion especulativa MTP para acelerar la generacion en Apple Silicon.
- Capacidades multilingues: no disponible.
- No se documentan modos de audio ni thinking explicito mas alla del razonamiento por turnos.

## Casos de uso

- Automatizacion de tareas de terminal en macOS: el adaptador esta entrenado con RL sobre tareas de shell, por lo que puede encadenar comandos, interpretar salidas y corregir errores en un bucle agentico.
- Asistente de ingenieria en local para desarrolladores con Mac de 48-64 GB: permite ejecutar un modelo de ~33 GiB sin depender de la nube, con la privacidad que ello implica.
- Agente de refactorizacion y depuracion de repositorios: combina tool calling con contexto multi-turno para inspeccionar ficheros, ejecutar tests y proponer parches.
- Orquestacion de pipelines CI/CD en estaciones de trabajo: el modelo puede invocar comandos de build y test y razonar sobre los fallos, integrado via API local de MLX.
- Prototipado de agentes autonomos de investigacion: la receta de entrenamiento (FDR/SPR) esta pensada para tareas de horizonte largo con recompensa verificable.
- Evaluacion comparativa de tecnicas de RL para agentes: al publicarse el adaptador LoRA BF16 (54,41 MiB) y el merged FP8, sirve como referencia reproducible para estudiar souping SVD y descuentos de longitud.
- Despliegue en servidor GPU con la variante FP8 merged (60,2 GB) para vLLM o SGLang cuando no se requiere local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de integridad del parcheo (retencion LoRA 0,9924, error L2 0,006664, 2.870 tensores verificados por SHA-256), no metricas de calidad de tarea.

## Requisitos de hardware

- VRAM/RAM unificada estimada: ~32,8 GiB para el checkpoint oQ4e; se recomienda Mac con 48-64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M2/M3/M4 Pro, Max y Ultra); para la variante FP8 merged, GPUs NVIDIA con >=80 GB (A100/H100) via vLLM o SGLang.
- Cabe en GPU consumer: si, en Macs con memoria unificada suficiente; en GPUs discretas de 24 GB no cabe la variante completa.
- Opciones de despliegue: MLX (`mlx-lm`) para esta variante; llama.cpp con los GGUF de la familia; vLLM/SGLang con el merged FP8.
- Latencia y throughput: no disponibles; la decodificacion MTP deberia reducirlos frente a generacion autoregresiva estandar, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rdsm/qwen4-35b-mlx-oq4e-terminal-hermes | 56,8B (nominal 35B-A3B) | no disponible | oQ4e 4-bit MLX | apache-2.0 | MLX, Apple Silicon |
| rdsm/qwen4-35b-mlx-oq4h-terminal-hermes | idem | no disponible | oQ4h | apache-2.0 | MLX, mayor precision |
| rdsm/qwen4-35b-gguf-terminal-hermes | idem | no disponible | Q4_K_M / Q6_K / Q8_0 | apache-2.0 | llama.cpp |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp (base) | idem | no disponible | oQ4e | apache-2.0 | MLX, sin adaptador RL |

## Limitaciones y advertencias

- Modelo liberado como "autonomous research release": el propio autor advierte de evaluarlo en tareas propias antes de usarlo en produccion.
- Entrenado sin SFT humano ni jueces LLM externos; el comportamiento puede desviarse en dominios fuera de terminal/agente.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que lo acoten.
- La discrepancia entre el nombre (35B-A3B) y los parametros reales en safetensors (56,8B) no se explica en la informacion disponible.
- Idiomas soportados y longitud de contexto no documentados: precaucion en despliegues multilingues o con contextos largos.
- Solo se parchearon 130 proyecciones; el resto del checkpoint hereda el comportamiento del base sin ajuste, incluida la tabla PLE y los expertos MoE.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 y de los pesos MTP de mlx-community.
- La variante esta atada a MLX/Apple Silicon; para otros entornos hay que usar los repos GGUF o FP8 de la familia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rdsm/qwen4-35b-mlx-oq4e-terminal-hermes
- Variante oQ4h: https://huggingface.co/rdsm/qwen4-35b-mlx-oq4h-terminal-hermes
- Variante GGUF: https://huggingface.co/rdsm/qwen4-35b-gguf-terminal-hermes
- Merged FP8: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-merged
- Adaptador LoRA BF16: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora
- Base MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Paper Terminal-RSI: https://arxiv.org/abs/2610.22192
- Paper DeepSeekMath (GRPO): https://arxiv.org/abs/2402.03300
- Paper DAPO: https://arxiv.org/abs/2503.14476
- Paper GSPO: https://arxiv.org/abs/2503.20783
- Paper de referencia adicional: https://arxiv.org/abs/2507.18071
- Paper de referencia adicional: https://arxiv.org/abs/2203.05482
