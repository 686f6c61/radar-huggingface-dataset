# xero0000/Qwen4-35B-Alembic-v2

## Resumen

Qwen4-35B-Alembic-v2 es un ajuste fino (fine-tuning) del modelo MoE Qwen/Qwen4-35B-A3B, desarrollado por el usuario xero0000. Parte de una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, y lo especializa en cuatro areas: generacion y optimizacion de kernels de GPU (CUDA/Triton), demostracion formal de teoremas en teoria de tipos cubica dependiente (AnTT), reparacion de repositorios multi-archivo y ciencia del post-entrenamiento.

El modelo se distribuye bajo licencia Apache 2.0, en formatos safetensors y GGUF, y esta orientado a generacion de texto en ingles. Su relevancia actual radica en que combina capacidades de programacion de bajo nivel (kernels GPU con verificacion de correccion numerica estricta a 1e-4) con razonamiento formal verificable y reparacion de codigo en repositorios completos, algo poco habitual en modelos de este tamano.

El checkpoint publicado como ganador es r8_cum_reinforce_k, obtenido mediante LoRA de rango 64 sobre el backbone compartido, con todos los 256 expertos enrutados del MoE completamente congelados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de Qwen4-35B-A3B; 256 expertos enrutados, backbone transformer |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (UD-IQ4_XS mencionado en el proceso de post-entrenamiento); BF16 para los adaptadores LoRA |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE): 35B parametros totales con 3B activos por token y 256 expertos enrutados. El ajuste se realizo sobre el backbone compartido con LoRA de rango 64 (expert_tensors = 0, expertos 100% congelados), partiendo de un ancla fija (stage1_v2_shared) para evitar deriva acumulada de KL entre rondas.

El entrenamiento combina varias tecnicas de post-entrenamiento comparadas de forma controlada: RPO-DPO acumulativo sin deriva (Zero-Drift Cumulative RPO-DPO), REINFORCE-K asincrono de NVIDIA (referencia arXiv:2612.27713) y LoRA Soups super-aditivos. Segun la model card, REINFORCE-K entreno 3,8 veces mas rapido que RPO-DPO acumulativo (18,9 min frente a 71,6 min) usando logprobs exactos de pre-muestreo de llama-server y log_softmax FP32 troceado en bloques de 512 tokens. La mezcla de DPO y REINFORCE-K aporto mejoras de +10,58 y +14,04 puntos en las rondas R7 y R9 respectivamente. El checkpoint final r8_cum_reinforce_k alcanzo un pico compuesto global de 381,12 con 2.182 trayectorias calibradas.

## Capacidades

- Generacion de texto y razonamiento tecnico especializado en sistemas, GPU y verificacion formal.
- Generacion y optimizacion de kernels CUDA y Triton, con correccion numerica verificada (tolerancias estrictas de 1e-4).
- Reparacion de bugs en codigo C++17 y sistemas de ML sobre repositorios multi-archivo, validada con suites de build y test completas.
- Demostracion formal de teoremas en teoria de tipos cubica dependiente (AnTT), verificable con la herramienta anthropics/rattle (antt check --no-cache).
- Generacion de codigo general (HumanEval) y resolucion de problemas de programacion.
- Modo de razonamiento con presupuesto configurable (niveles low/high) que reduce la longitud del razonamiento en cadena de pensamiento (mediana de 4.309 caracteres en high frente a 20.047 del modelo base, 4,7 veces menos).
- Reparacion iterativa en dos turnos (2-Turn Repair) para kernels y codigo.
- Capacidad multilingue limitada al ingles segun la metadata.

## Casos de uso

- Optimizacion de kernels GPU en produccion: el modelo genera kernels CUDA/Triton para operadores de PyTorch y los valida numericamente a 1e-4, integrándose en pipelines de benchmarking como KernelBench para reducir el tiempo de ingenieria de optimizacion manual.
- Reparacion de builds en CI/CD: dado un fallo de compilacion o test en un repositorio C++17 o de sistemas de ML, el modelo localiza y parchea multiples bugs en varios archivos, validando el resultado contra la suite de pruebas.
- Formalizacion y verificacion de teoremas: el modelo produce pruebas AnTT verificables automaticamente con rattle, util para formalizar propiedades de sistemas criticos o comprobaciones dentro de flujos de verificacion formal.
- Generacion de codigo asistida en entornos de desarrollo: con HumanEval de 91,5% puede completar y refactorizar funciones en ingles con una ventana de razonamiento compacta (mediana de 855 caracteres en effort=low), adecuada para autocompletado interactivo de baja latencia.
- Investigacion en post-entrenamiento: la model card documenta comparativas de RLHF/DPO/REINFORCE-K y LoRA Soups que el modelo puede usar para experimentar con tecnicas de alineacion sobre un checkpoint de referencia estable.
- Despliegue local en GPUs de consumo: al tener solo 3B parametros activos y distribuirse en GGUF IQ4_XS, es viable en GPUs con 24-48 GB de VRAM via llama.cpp/Ollama para tareas de generacion de codigo y kernel tuning.
- Agentes de reparacion iterativa: el modo 2-Turn Repair (compilacion del 92% en L1+L2 en KernelBench) lo hace util dentro de bucles de agente que compilan, ejecutan y corrigen hasta pasar los tests.

## Benchmarks y rendimiento

Resultados en NVIDIA RTX PRO 6000 Blackwell (97,9 GB), según la model card:

| Benchmark | Base Qwen4-35B-A3B | Alembic-v1 | Alembic-v2 Pass@1 | Alembic-v2 2-Turn |
|---|---|---|---|---|
| KernelBench L1+L2 (n=200) compilado | 42,5% | 61,5% | 78,5% (low) / 76,0% (high) | 92,0% |
| KernelBench L1+L2 strict 1e-4 fast_0 (L1/L2) | 29,5% | 34,0% | 50,0% (low) / 53,5% (high) | 65,0% (54%/76%) |
| KernelBench L1+L2 official 1e-2 | 38,5% | 48,5% | 64,5% (low) / 65,5% (high) | 79,0% |
| KernelBench Level 3 (n=50) compilado | — | 6% | 62% | 70% |
| KernelBench Level 3 strict 1e-4 | — | 4% | 42% (10,5x) | 52% (13x) |
| AnTT Formal Proofs (n=68) | — | 36,8% (25/68) | 44,1% (30/68) | 54,4% (37/68) |
| Repo-Repair multi-archivo (n=12) | — | — | 50,0% (6/12) | 50,0% (6/12) |
| eval-deep-101 (effort=low) | — | 91/101 (90,1%) | 91/101 (90,1%) | — |
| HumanEval-164 (low) | — | 86,6% (142/164) | 91,5% (150/164) | — |

Aceleraciones verificadas pico (Blackwell G4): L1 88_MinGPTNewGelu 7,81x eager (1,13x min), 99_TripletMarginLoss 4,02x, 30_Softsign 3,47x, 94_MSELoss 3,23x, 85_conv_depthwise_2D 2,46x; L2 20_ConvTranspose3d 2,16x; L3 27_RegNet 1,36x, 50_ReLUSelfAttention 1,32x, 12_VGG19 1,32x, 25_ShuffleNetUnit 1,18x.

## Requisitos de hardware

- VRAM estimada: con 35B totales, la inferencia en BF16 exige aproximadamente 70-80 GB de VRAM; en cuantizacion UD-IQ4_XS se reduce a unos 20-25 GB; los 3B parametros activos reducen el coste computacional por token.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (97,9 GB) para los benchmarks publicados; A100 80GB o H100 para BF16; en cuantizacion IQ4_XS cabe en GPUs consumer de 24 GB (RTX 4090) o 32 GB.
- Cabe en GPU consumer: si, en RTX 4090/5090 con cuantizaciones GGUF IQ4_XS o inferiores.
- Opciones de despliegue: llama.cpp y llama-server (usado en el entrenamiento con REINFORCE-K), Ollama y vLLM para BF16/safetensors.
- Latencia y throughput: no disponible en la informacion proporcionada; durante el entrenamiento se menciona un tiempo de ronda de 18,9 min con REINFORCE-K, pero no es una medida de inferencia de produccion.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-Alembic-v2 | 35B / 3B | no disponible | KernelBench L1+L2 compilado 78,5% (low), HumanEval 91,5% | Apache 2.0 | safetensors + GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | no disponible | KernelBench L1+L2 compilado 42,5%, strict 1e-4 29,5% | Apache 2.0 | safetensors |
| xero0000/Qwen4-35B-Alembic-v1 | 35B / 3B | no disponible | KernelBench L1+L2 compilado 61,5%, AnTT 36,8%, HumanEval 86,6% | Apache 2.0 | safetensors + GGUF |

## Limitaciones y advertencias

- Idioma: el modelo esta entrenado y documentado solo en ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Longitud de contexto: no se especifica, por lo que no se garantiza un manejo fiable de contextos largos sin comprobar el modelo base.
- Riesgo de alucinacion: aunque las pruebas formales y numericas se validan con verificadores externos (rattle, benchmarking a 1e-4), las salidas sin verificacion automatica pueden contener errores plausibles.
- Repo-Repair: el exito en repositorios reales (n=12) es del 50%, lo que implica aproximadamente la mitad de fallos en tareas complejas; el subconjunto "Hard" solo logra 1/6 (16,7%).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Practicas de despliegue: los resultados provienen de un hardware concreto (RTX PRO 6000 Blackwell); el comportamiento en otras GPUs puede variar.
- Datos de benchmarks de los articulos citados (arXiv:2612.27713, 2612.23724, 2502.10517) no verificados externamente en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version previa: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v1
- Informe tecnico (Markdown): https://huggingface.co/xero0000/Qwen4-35B-Alembic-v2/blob/main/paper/PAPER.md
- Informe tecnico (PDF): https://huggingface.co/xero0000/Qwen4-35B-Alembic-v2/blob/main/paper/Qwen4-35B-Alembic-v2-Technical-Report.pdf
- Fuente LaTeX: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v2/blob/main/paper/alembic_v2_paper.tex
- Herramienta de verificacion AnTT (rattle): https://github.com/anthropics/rattle
- Articulos citados: arXiv:2612.27713, arXiv:2612.23724, arXiv:2502.10517
