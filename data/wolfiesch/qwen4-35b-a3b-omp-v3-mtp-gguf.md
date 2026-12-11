# wolfiesch/Qwen4-35B-A3B-omp-v3-mtp-GGUF

## Resumen

Este repositorio no contiene un modelo completo, sino una cabeza de borrador (draft head) de prediccion multi-token (MTP) afinada especificamente para el modelo base Qwen/Qwen4-35B-A3B. La desarrolla el usuario independiente wolfiesch como complemento de su LoRA Qwen4-35B-A3B-omp-v3-lora, orientada a flujos de codificacion agentica con la herramienta oh-my-pi. El objetivo es acelerar la decodificacion especulativa en llama.cpp sin alterar la salida del modelo: segun el autor, las 60 de 60 completaciones greedy son identicas a las del modelo sin la cabeza.

El artefacto es pequeno: 1.875.743.488 parametros reales en safetensors y un repo de 8,8 GB, con variantes GGUF de 1,3 GB (Q4_K_M), 1,9 GB (Q8_0) y 3,6 GB (BF16), ademas de un safetensors BF16 crudo con los tensores mtp.*. Se distribuye bajo licencia Apache-2.0, igual que el modelo base, y esta pensado para ejecutarse junto al Qwen4-35B-A3B cuantizado, no de forma autonoma.

Su relevancia es practica: mejora la tasa de aceptacion del borrador en decodificacion especulativa, lo que se traduce en mayor throughput de generacion en el mismo hardware. El autor reporta un incremento del 24,4 % en velocidad de decodificacion en vivo sobre un Apple M5 Pro, con un 22,2 % menos de tokens borrador generados. Es, por tanto, una pieza de infraestructura de inferencia mas que un modelo conversacional por si mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MTP (multi-token prediction) sobre transformer MoE Qwen4-35B-A3B; 31 tensores mtp.* |
| Parametros totales | 1.875.743.488 (cabeza de borrador); el modelo base Qwen4-35B-A3B tiene 35B totales y 3B activos (segun nomenclatura del ID) |
| Parametros activos | 51,5M no-expertos afinados en la cabeza MTP (segun model card) |
| Longitud de contexto | 98.304 tokens en el ejemplo de arranque de llama-server (contexto configurado, no limite declarado del modelo) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16 (GGUF); safetensors BF16 crudo |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF y safetensors (BF16) |

## Arquitectura y entrenamiento

La pieza es una cabeza de prediccion multi-token que se acopla al trunk del Qwen4-35B-A3B (arquitectura MoE con 35B parametros totales y 3B activos, segun la nomenclatura del ID y los tags qwen4_moe). La cabeza predice varios tokens por paso para alimentar la decodificacion especulativa de llama.cpp mediante el tipo draft-mtp, con un maximo de 3 tokens borrador por ronda (--spec-draft-n-max 3, valor que el autor identifica como el mas rapido). Los GGUF replican el layout de ggml-org con 32 de 32 tensores y tipos hc_* BF16 verificados.

El entrenamiento se realizo sobre 470 trayectorias OMP anonimizadas (248 de entrenamiento, 74 de validacion, 148 de test, 696.545 tokens generados), con un recetario de ajuste de 51,5M parametros no-expertos de la MTP, learning rate 2e-5 y KL 0,5, contra los estados del trunk v3t-mask fusionado. El coste reportado es de 1,58 horas y 9,15 dolares en una H200. La innovacion clave es que la cabeza se ajusta para coincidir con el comportamiento del LoRA omp-v3, de modo que la decodificacion especulativa no degrada la calidad: el autor verifica 60 de 60 completaciones greedy identicas.

## Capacidades

- Decodificacion especulativa multi-token: acelera la generacion del Qwen4-35B-A3B en llama.cpp sin cambiar la salida greedy.
- Compatibilidad con llama.cpp >= b12973 (soporte qwen4_moe y draft-mtp).
- Funcionamiento en Linux (CUDA, ROCm, Vulkan, CPU), Windows y macOS con Metal.
- Uso en servidores GPU mediante los pesos safetensors mtp.* BF16 crudos.
- Integracion con el LoRA omp-v3 y la herramienta oh-my-pi para codificacion agentica.
- No es un modelo autonomo: no genera texto por si mismo sin el trunk Qwen4-35B-A3B.
- Sin soporte declarado de tool calling, vision ni audio propio; esas capacidades dependen del modelo base.

## Casos de uso

- Aceleracion de inferencia local en llama.cpp: cargar la cabeza como draft (-md) junto al Qwen4-35B-A3B Q4_K_M y el LoRA para reducir latencia por token en estaciones de trabajo y portatiles Apple Silicon.
- Codificacion agentica con oh-my-pi: usar el conjunto trunk + LoRA + cabeza MTP para tareas de reparacion de codigo con muchos pasos, donde el ahorro de tokens de salida (3,5x menos segun el autor) reduce coste y tiempo.
- Servidores GPU con vLLM: emplear los safetensors mtp.* BF16 para decodificacion especulativa en despliegues de mayor throughput.
- Pipelines de CI/CD con verificacion de codigo: el modelo base con la cabeza acelera la generacion de parches y la ejecucion de tests en bucle, manteniendo la salida identica al modelo sin borrador.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: la cabeza sirve como referencia reproducible para medir tasa de aceptacion y tokens por ronda en distintos hardwares.
- Despliegue en hardware de consumo: con Q4_K_M (1,3 GB de borrador) cabe junto al modelo base cuantizado en GPU de 24 GB o en memoria unificada de Apple Silicon, habilitando inferencia rapida sin servidor dedicado.

## Benchmarks y rendimiento

| Metrica | Cabeza original | Cabeza ajustada (v3t-mask) | Mejora |
|---|---|---|---|
| Acuerdo offline paso 1 | 0,853 | 0,853 | +0,1 pts |
| Acuerdo offline paso 2 | 0,538 | 0,809 | +27,1 pts |
| Acuerdo offline paso 3 | 0,299 | 0,754 | +45,5 pts |
| Aceptacion offline / tokens por ronda | 0,4731 / 2,419 | 0,6539 / 2,962 | +18,07 pts / +22,4 % |
| Aceptacion en vivo A-B-A (n_max=3) | 0,5114 (4.075/7.969) | 0,7528 (4.669/6.202) | +24,15 pts [+22,1; +26,3] |
| Throughput de decodificacion en vivo | 46,05 / 36,68 tok/s (media 41,37) | 51,47 tok/s | +24,4 % (-22,2 % tokens borrador) |

Mediciones realizadas offline sobre 148 secuencias reservadas y en vivo sobre Apple M5 Pro con llama.cpp b12973, Q4_K_M y lora-v3t-mask, en orden A-B-A con 60 turnos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cabeza en la informacion disponible.

## Requisitos de hardware

- VRAM para la cabeza: 1,3 GB (Q4_K_M), 1,9 GB (Q8_0) o 3,6 GB (BF16), adicional a la del modelo base.
- El modelo base Qwen4-35B-A3B en Q4_K_M ocupa aproximadamente 3 shards (descarga de ggml-org) y requiere GPU con suficiente VRAM o memoria unificada; la cabeza anade poco sobre eso.
- GPU recomendadas: H200 para el entrenamiento (reportado), A100/H100 para servidores GPU con safetensors BF16, RTX 4090 (24 GB) para Q4_K_M, y Apple Silicon (M5 Pro verificado) para uso local.
- Cabe en GPU de consumo con cuantizacion Q4_K_M; el autor valida el rendimiento en Apple M5 Pro.
- Despliegue: llama.cpp >= b12973 (llama-server con --spec-type draft-mtp), vLLM mediante safetensors BF16 crudos; no se mencionan Ollama ni TGI.
- Throughput medido: 51,47 tok/s en vivo en M5 Pro con Q4_K_M y n_max=3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wolfiesch/Qwen4-35B-A3B-omp-v3-mtp-GGUF | 1,875B (cabeza) | 98.304 configurados | Cabeza MTP para decodificacion especulativa | Apache-2.0 | Hugging Face, GGUF + safetensors |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible en la informacion | Modelo MoE de generacion de texto | Apache-2.0 | Hugging Face |
| wolfiesch/Qwen4-35B-A3B-omp-v3-lora | No disponible | No disponible | LoRA para codificacion agentica | Apache-2.0 | Hugging Face |

No se dispone de datos de otras cabezas MTP comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el trunk Qwen4-35B-A3B y, para el maximo rendimiento, el LoRA omp-v3; sin ellos no genera texto.
- Solo declarado para ingles (en); el rendimiento en otros idiomas no esta verificado.
- Depende de llama.cpp >= b12973; versiones anteriores no soportan qwen4_moe ni draft-mtp.
- Las metricas de rendimiento provienen del autor y de un unico hardware (Apple M5 Pro); la extrapolacion a otras GPU no esta validada.
- El ajuste se realizo sobre trayectorias de una herramienta concreta (oh-my-pi); su comportamiento fuera de ese dominio puede degradarse.
- Riesgo de sesgos y alucinacion heredado del modelo base Qwen4-35B-A3B; la cabeza no los corrige.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del LoRA por separado.
- El contexto de 98.304 tokens es una configuracion de ejemplo, no un limite garantizado del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-mtp-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA asociado: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-lora
- Codigo y writeup: https://github.com/wolfiesch/omp-lora
- Herramienta oh-my-pi: https://github.com/can1357/oh-my-pi
- GGUF del modelo base: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
