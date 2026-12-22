# xero0000/Qwen4-35B-Alembic-v2

## Resumen

Qwen4-35B-Alembic-v2 es un ajuste fino (fine-tune) del modelo MoE Qwen/Qwen4-35B-A3B, con 35.000 millones de parametros totales y 3.000 millones activos, publicado por el usuario xero0000 bajo licencia Apache 2.0. El modelo parte del checkpoint base y lo especializa en cuatro areas: generacion y optimizacion de kernels de GPU (CUDA y Triton), demostracion formal de teoremas en teoria de tipos dependientes cubica (AnTT), reparacion de repositorios multi-archivo con multiples bugs y ciencia de post-entrenamiento (comparativa entre RPO-DPO, REINFORCE-K y LoRA Soups).

La relevancia del modelo radica en que, segun la model card, consigue mejoras sustanciales sobre el modelo base en tareas de ingenieria de sistemas y verificacion formal: en KernelBench L1+L2 (n=200) pasa de un 29,5 % de acierto estricto a 1e-4 en el base a un 53,5 % en Alembic-v2, y en KernelBench Level 3 (n=50) multiplica por 10,5 el porcentaje de acierto estricto respecto a la version v1. El modelo se distribuye en formatos safetensors y GGUF, con cuantizaciones dinamicas de 8 niveles, y esta orientado exclusivamente a generacion de texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con 256 expertos enrutados; el ajuste se aplica sobre el backbone compartido con LoRA de rango 64 y expertos congelados al 100 % |
| Parametros totales | 35B (segun la model card del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun la model card del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion dinamica Unsloth de 8 niveles; se menciona UD-IQ4_XS; el resto de niveles no se detalla |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del base Qwen/Qwen4-35B-A3B: 35.000 millones de parametros totales con 3.000 millones activos por token y 256 expertos enrutados. El ajuste fino de Alembic-v2 se realizo mediante LoRA de rango 64 sobre el backbone compartido, manteniendo los 256 expertos completamente congelados (expert_tensors = 0), lo que reduce el coste de entrenamiento y evita el colapso de enrutamiento.

El entrenamiento se organiza en rondas (R7, R8, R9) que parten siempre del mismo ancla fija (`stage1_v2_shared`), evitando la deriva acumulada de KL. Se comparan tres estrategias de post-entrenamiento: RPO-DPO acumulativo sin deriva, REINFORCE-K asincrono de NVIDIA (arXiv:2612.27713) y LoRA Soups super-aditivos. Segun la model card, REINFORCE-K entreno 3,8 veces mas rapido que RPO-DPO (18,9 min frente a 71,6 min) usando logprobs exactos de `llama-server` y `log_softmax` en FP32 troceado a 512 tokens, y obtuvo mejor puntuacion (360,54 frente a 358,06). El checkpoint ganador es `r8_cum_reinforce_k`, con una puntuacion compuesta global de 381,12 y 2.182 trayectorias calibradas. La combinacion DPO+REINFORCE-K aporto +10,58 puntos en R7 y +14,04 en R9. El proceso de cuantizacion emplea imatrix y un esquema de fusion BF16 bit-exacta con cuantizacion dinamica Unsloth 2.0.

## Capacidades

- Generacion de codigo en CUDA y Triton, con enfasis en kernels de GPU optimizados (KernelBench L1, L2 y L3).
- Razonamiento matematico y de sistemas, con modo de pensamiento configurable (low/high) y presupuesto de tokens de razonamiento comprimido respecto al base.
- Demostracion formal de teoremas en AnTT (teoria de tipos dependientes cubica), verificable con `antt check --no-cache`.
- Reparacion de repositorios multi-archivo con multiples bugs en C++17, sistemas de ML y colectivos distribuidos, verificada con suites de build y test completas.
- Generacion de texto general y tareas de codigo estandar (HumanEval-164: 91,5 %).
- Soporte de razonamiento multi-turno: la evaluacion a 2 turnos eleva el acierto estricto en KernelBench L1+L2 del 53,5 % al 65,0 %.
- Capacidades multilingues: solo ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Optimizacion de kernels CUDA y Triton en produccion: el modelo puede generar implementaciones de operadores (GELU, TripletMarginLoss, AveragePooling1D, Softsign, MSELoss, convoluciones depthwise) y verificar su correccion numerica frente a una referencia con tolerancia 1e-4, integrándose en pipelines de CI que comparen rendimiento eager y minimo.
- Reparacion automatica de repositorios con multiples bugs: dado un proyecto C++17 o de sistemas ML con varios fallos simultaneos, el modelo propone parches multi-archivo que se validan ejecutando la suite de build y test completa; en la evaluacion interna acierta 6 de 12 casos (83,3 % en los originales, 16,7 % en los dificiles).
- Verificacion formal de especificaciones: traduccion de propiedades de correccion a pruebas en AnTT que se comprueban con `antt check --no-cache`, util en flujos de certificacion de software critico donde se requiere evidencia mecanizada.
- Asistente de investigacion en post-entrenamiento: el modelo incorpora conocimiento sobre comparativas RPO-DPO, REINFORCE-K y LoRA Soups, y puede ayudar a disenar experimentos de RLHF/DPO con anclas fijas para evitar deriva de KL.
- Generacion de codigo general en produccion: con un 91,5 % en HumanEval-164 y modo de pensamiento de bajo coste (mediana de 855 caracteres en eval-deep-101), es adecuado para autocompletado y generacion de funciones en pipelines de integracion continua.
- Evaluacion y benchmarking de kernels: el modelo puede actuar como generador de candidatos en harnesses tipo KernelBench, produciendo varias implementaciones por problema para seleccionar la de mayor speedup verificado (hasta 7,81x eager en MinGPTNewGelu y 4,02x en TripletMarginLoss).
- Razonamiento multi-turno con reparacion iterativa: en tareas de codigo donde el primer intento falla, un segundo turno de reparacion eleva el acierto estricto en Level 3 del 42 % al 52 % y el speedup fast_1_eager del 16 % al 30 %, lo que lo hace util en agentes de codigo con bucles de feedback.

## Benchmarks y rendimiento

Resultados publicados en la model card (NVIDIA RTX PRO 6000 Blackwell, 97,9 GB):

| Benchmark | Base Qwen4-35B-A3B | Alembic-v1 | Alembic-v2 Pass@1 | Alembic-v2 2-Turn |
|---|---|---|---|---|
| KernelBench L1+L2 (n=200), compilado | 42,5 % | 61,5 % | 78,5 % (low) / 76,0 % (high) | 92,0 % (high) |
| KernelBench L1+L2, estricto 1e-4 fast_0 | 29,5 % | 34,0 % | 50,0 % (low) / 53,5 % (high) | 65,0 % (high) |
| KernelBench L1+L2, oficial 1e-2 | 38,5 % | 48,5 % | 64,5 % (low) / 65,5 % (high) | 79,0 % (high) |
| KernelBench Level 3 (n=50), estricto | no disponible | 4 % | 42 % | 52 % |
| KernelBench Level 3, compilado | no disponible | 6 % | 62 % | 70 % |
| AnTT Formal Proofs (n=68) | no disponible | 36,8 % (25/68) | 44,1 % (30/68) | 54,4 % (37/68) |
| Multi-File Repo-Repair (n=12) | no disponible | no disponible | 50,0 % (6/12) | 50,0 % (6/12) |
| eval-deep-101 (effort=low) | no disponible | 91/101 (90,1 %) | 91/101 (90,1 %) | no disponible |
| HumanEval-164 (low) | no disponible | 86,6 % (142/164) | 91,5 % (150/164) | no disponible |

Speedups verificados destacados (Blackwell G4): L1 `88_MinGPTNewGelu` 7,81x eager (1,13x minimo), `99_TripletMarginLoss` 4,02x, `44_Average_Pooling_1D` 3,67x (2-turnos), `30_Softsign` 3,47x, `94_MSELoss` 3,23x, `85_conv_depthwise_2D` 2,46x; L2 `20_ConvTranspose3d_Sum_ResidualAdd_Multiply_ResidualAdd` 2,16x; L3 `27_RegNet` 1,36x, `50_ReLUSelfAttention` 1,32x, `12_VGG19` 1,32x, `25_ShuffleNetUnit` 1,18x.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. La model card indica que las evaluaciones se realizaron en una NVIDIA RTX PRO 6000 Blackwell de 97,9 GB, y el repositorio ocupa 288,4 GB (incluye multiples formatos y cuantizaciones). Con 35B parametros totales y 3B activos, en BF16 se requeririan aproximadamente 70 GB de pesos; en cuantizaciones GGUF de 4 bits el requisito seria mucho menor, pero no se publican cifras concretas.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (usada en los benchmarks); no se especifican otras.
- Cabe en GPU de consumo: no disponible; la model card no confirma compatibilidad con GPUs de consumo.
- Opciones de despliegue: se menciona `llama.cpp` y `llama-server` (usados para generar rollouts y logprobs durante el entrenamiento), asi como GGUF con imatrix. No se confirma soporte de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. Se reporta que REINFORCE-K entreno 3,8 veces mas rapido que RPO-DPO (18,9 min frente a 71,6 min), pero no hay cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-Alembic-v2 | 35B totales / 3B activos | no disponible | KernelBench L1+L2 estricto 53,5 %; L3 estricto 42 %; HumanEval 91,5 % | Apache 2.0 | Hugging Face (xero0000) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | KernelBench L1+L2 estricto 29,5 %; compilado 42,5 % | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-Alembic-v1 | 35B totales / 3B activos | no disponible | KernelBench L1+L2 estricto 34,0 %; L3 estricto 4 %; HumanEval 86,6 % | Apache 2.0 | Hugging Face (xero0000) |

La comparativa se limita a la familia Qwen4-35B-Alembic y su base, ya que la informacion proporcionada no incluye datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; en tareas de demostracion formal y reparacion de codigo existe riesgo de generar pruebas o parches sintacticamente validos pero incorrectos, por lo que la verificacion automatica (compilacion, tests, `antt check`) es imprescindible.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta publicada, lo que impide planificar tareas de contexto largo sin validacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: el modelo tiene 0 descargas y 2 likes en el momento de la consulta, lo que sugiere una validacion externa muy limitada; los benchmarks proceden exclusivamente de la model card del autor y no de terceros independientes; el repositorio de 288,4 GB implica un coste de almacenamiento y descarga considerable; el ajuste congela los expertos, por lo que las mejoras se concentran en el backbone compartido y pueden no transferirse a dominios fuera de los cuatro pilares entrenados; no se confirma soporte de tool calling ni de despliegue en vLLM/TGI.

## Enlaces

- Hugging Face: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version anterior: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v1
- Informe tecnico (Markdown): https://huggingface.co/xero0000/Qwen4-35B-Alembic-v2/blob/main/paper/PAPER.md
- Informe tecnico (PDF): https://huggingface.co/xero0000/Qwen4-35B-Alembic-v2/blob/main/paper/Qwen4-35B-Alembic-v2-Technical-Report.pdf
- Fuente LaTeX: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v2/blob/main/paper/alembic_v2_paper.tex
- Herramienta de verificacion AnTT: https://github.com/anthropics/rattle
- Paper REINFORCE-K: arXiv:2612.27713
- Paper adicional: arXiv:2612.23724
- Paper adicional: arXiv:2502.10517
