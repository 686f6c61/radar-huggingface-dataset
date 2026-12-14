# scarionn/hwe-rl-nemotron-3.5-lightning-rlvr

## Resumen

HWE-RL Nemotron-3.5-Lightning-30B-A3B es un checkpoint de tipo LoRA post-entrenado sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, publicado por el usuario `scarionn` para la competición White Circle Halo (pista `ft-nemotron`, liderada por `@FeSens`). El modelo base es un híbrido de 31,6B parámetros totales con 3B activos que combina 23 capas Mamba-2, 23 capas MoE y 6 capas de atención. El ajuste se ha orientado de forma exclusiva a tareas de verificación formal y optimización de hardware RISC-V RV32IM, reparación de bugs detectados por Verilator con `-Wall`, uso interactivo de herramientas EDA y evolución cerrada de arquitecturas FPGA.

El interés de esta ficha reside en que documenta un caso poco habitual: un pipeline de post-entrenamiento con aprendizaje por refuerzo verificable (RLVR) y GRPO offline aplicado a un dominio de ingeniería de hardware, con métricas de mejora medidas contra el modelo base en evaluaciones ciegas de múltiples turnos. El autor reporta incrementos de hasta 21× en la tasa de aplicación de ediciones y 16× en la tasa de paso de Verilator `-Wall` sobre tareas no vistas, manteniendo prácticamente intactas las capacidades generales (GSM8K y MMLU sin degradación significativa).

El modelo se distribuye como adaptador LoRA fusionado sobre el base, con pesos en safetensors y licencia NVIDIA Open Model License. El repositorio ocupa 63,2 GB, coherente con un checkpoint de 31,6B parámetros en BF16, aunque el recuento de parámetros indicado por Hugging Face no está verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 23 capas Mamba-2 + 23 capas MoE + 6 capas de atención (familia Nemotron-H) |
| Parametros totales | 31,6B (según model card; recuento de Hugging Face sin verificar) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de servicio con vLLM) |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (heredada del modelo base) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base NVIDIA Nemotron-3.5-Lightning-30B-A3B emplea una arquitectura híbrida de tipo Nemotron-H: 23 capas Mamba-2 para modelado secuencial eficiente, 23 capas de mezcla de expertos (MoE) y 6 capas de atención clásica, con 31,6B parámetros totales y 3B activos por token. Sobre esta base, el autor aplica un pipeline de tres etapas de LoRA (r=32, alpha=64, sin rsLoRA, con `merge_expert_lora_on_save: true`) ejecutado en la imagen oficial White Circle Halo 1.3.0 con EP=4 sobre 4× B200 en Modal.

La primera etapa (Stage 1b) es un SFT quirúrgico con trazas de razonamiento fundamentadas: 928 ejemplos de entrenamiento y 34 de validación que emparejan diffs concisos de SystemVerilog verificados por Verilator con trazas de etiquetas think (99,88% verificadas sin fuga). La segunda etapa (Stage 2b) aplica GRPO offline puramente on-policy con recompensa verificada por Verilator: 350 grupos × 6 rollouts = 2.100 completions, con DAPO y `quantile_norm`, a `lr=1e-5`. Esta etapa elevó la tasa de `git apply` estricto en un solo intento de 1,67% a 24,17% (14,5×) y redujo la truncación de 63,33% a 1,67% (38×). La tercera etapa (Stage 4) es un RFT multi-turno de uso de herramientas EDA (ReST^EM) con `tools_field: tools`, `interleaved_thinking: true` y `train_on_completions_only: true`, sobre 439 ejemplos de entrenamiento y 18 de validación, partiendo del checkpoint-126 de la etapa anterior. Se seleccionó el checkpoint-70 (época 2) por mínimo de pérdida de validación (0,2840, 91,49% de precisión de token).

## Capacidades

- Generación de texto y razonamiento con modo thinking activable mediante etiquetas think.
- Reparación de bugs en SystemVerilog detectados por Verilator con `-Wall`, incluyendo auto-reparación en múltiples turnos.
- Optimización verificable de hardware RISC-V RV32IM (mejora de iter/s y reducción de área).
- Uso interactivo de herramientas EDA en bucle cerrado: lint, cosim RVFI de 5 ELF, CoreMark CRC, BMC `riscv-formal` de 105 comprobaciones y place-and-route en FPGA Tang Nano 20K.
- Soporte de tool calling y function calling (parser `qwen3_coder` en vLLM, parser de razonamiento `nemotron_v3`).
- Razonamiento multi-paso y agentes multi-turno (hasta 10 turnos en el evaluador oficial).
- Capacidades generales preservadas: matemáticas (GSM8K) y conocimiento técnico (MMLU en informática y electrotecnia).
- Capacidades multilingües: no disponible.

## Casos de uso

- Reparación automática de RTL en CI: el modelo recibe el diff fallido y la salida de Verilator `-Wall` y propone un parche que se aplica con `git apply` estricto; su tasa de aplicación del 87,5% en tareas no vistas lo hace viable como paso previo a revisión humana.
- Optimización de núcleos RISC-V: dado un diseño RV32IM, el modelo itera sobre variantes y verifica cada propuesta con cosim RVFI y CoreMark, reportando mejoras de iter/s y reducción de área (el autor documenta -11,9% en `reg_file.sv`).
- Agente EDA de bucle cerrado: integrado en `auto-arch-tournament`, el modelo encadena lint, cosim, BMC y P&R FPGA en 20 slots con una tasa de edición del 75%, lo que permite explorar el espacio de arquitecturas sin intervención manual.
- Asistente de verificación formal: genera y ajusta propiedades `riscv-formal` (105 comprobaciones) y corrige las que fallan en BMC, útil para equipos que mantienen suites formales sobre núcleos propios.
- Tutoría técnica de SystemVerilog: con contexto de 65.536 tokens puede ingerir módulos completos y explicar por qué una construcción dispara warnings de Verilator, manteniendo trazas de razonamiento auditables.
- Generación de testbenches y estímulos: a partir de la especificación de un módulo, produce bancos de pruebas y secuencias de estímulo que se validan automáticamente con Verilator antes de incorporarse al repositorio.
- Preprocesado en pipelines de síntesis: como paso de limpieza de código RTL heredado, aplicando correcciones de estilo y latencia antes de la síntesis en FPGA.

## Benchmarks y rendimiento

Evaluación ciega multi-turno con Verilator `-Wall` (40 tareas `rep6` no vistas × 3 semillas = 120 evaluaciones, sin `lint_off`):

| Modelo | Edición aplicada | Paso Verilator `-Wall` | `pass@3` | Auto-reparación activa | Paso de optimización | Paso de reparación | Puntuación media |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base Nemotron-3.5-Lightning | 4,17% | 1,67% | 5,0% (2/40) | 0,83% | 1,11% | 3,33% | 0,0108 |
| Este modelo (ckpt-70) | 87,50% (21,0×) | 26,67% (16,0×) | 57,5% (23/40) | 15,00% (18,1×) | 30,00% (27,0×) | 16,67% (5,0×) | 0,1942 (18,0×) |

Torneo cerrado `auto-arch-tournament` (pila completa de 4 puertas: Verilator `-Wall` → cosim RVFI de 5 ELF + CoreMark CRC → BMC `riscv-formal` de 105 comprobaciones → P&R FPGA Tang Nano 20K con 3 semillas):

| Modelo | Slots | Edición | Lint y cosim | `riscv-formal` 105 | FPGA 3 semillas | Recompensa media | Mejor resultado auditado |
|---|---:|---:|---:|---:|---:|---:|---|
| Base Nemotron-3.5-Lightning | 12 | 16,7% | 8,3% | 8,3% | 8,3% (0 victorias) | 0,0775 | 301,04 iter/s (0 mejoras) |
| Este modelo (ckpt-70) | 20 | 75,0% (4,5×) | 35,0% (4,2×) | 25,0% (3,0×) | 20,0% (1 victoria) | 0,2960 (3,8×) | 303,37 iter/s (136,3 MHz, 8.704 LUT4, -11,9% de área en `reg_file.sv`) |

Comprobación de regresión de capacidades generales (thinking activado):

| Benchmark | Base | Este modelo | Variación de tokens |
|---|---:|---:|---:|
| GSM8K (n=100) | 98,0% (692 tok) | 98,0% (531 tok) | -23,3% |
| MMLU `college_computer_science` + `electrical_engineering` (n=100) | 88,0% (967 tok) | 87,0% (810 tok) | -16,3% |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63 GB solo para pesos, más caché KV y caché SSM Mamba-2; el autor recomienda `--mamba-ssm-cache-dtype float32`, lo que incrementa el consumo de memoria respecto a un transformer puro.
- GPU recomendadas: B200 (usadas en el entrenamiento, EP=4) y A100/H100 de 80 GB para servir el checkpoint completo en BF16. En H100 con 80 GB el modelo cabe con contexto moderado; para 65.536 tokens se recomienda A100/H100 de 80 GB o B200.
- GPU de consumo: no cabe en RTX 4090 (24 GB) sin cuantización agresiva; no se documentan variantes GGUF, AWQ ni GPTQ, por lo que no hay una ruta oficial para GPU de consumo.
- Opciones de despliegue: vLLM con la imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`, con `--max-model-len 65536`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder` y `--reasoning-parser nemotron_v3`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible de forma directa; el autor reporta CoreMark de 303,37 iter/s y 136,3 MHz en el diseño FPGA resultante, que no son métricas de inferencia del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| HWE-RL Nemotron-3.5-Lightning-30B-A3B (este) | 31,6B totales / 3B activos | 65.536 | NVIDIA Open Model License | LoRA RLVR sobre Nemotron-H para RTL/EDA | Hugging Face, 0 descargas |
| NVIDIA Nemotron-3.5-Lightning-30B-A3B (base) | 31,6B totales / 3B activos | 65.536 | NVIDIA Open Model License | Modelo generalista híbrido Mamba-2/MoE/atención | Hugging Face (NVIDIA) |
| Adaptadores HWE-RL intermedios (`scarionn/hwe-rl-halo-surgical-think-sft`, `scarionn/hwe-rl-nemotron-think-onpolicy-grpo`, `scarionn/hwe-rl-nemotron-tool-rft`) | 31,6B totales / 3B activos | 65.536 | NVIDIA Open Model License | Etapas 1b, 2b y 4 del mismo pipeline | Hugging Face (autor) |

No se dispone de comparación con otros modelos especializados en RTL/EDA de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en un dominio muy concreto (RISC-V RV32IM, SystemVerilog, Verilator, EDA y FPGA Tang Nano 20K); fuera de ese dominio su ventaja frente al base es marginal o nula.
- Riesgo de alucinación en APIs de EDA, flags de Verilator y nombres de señales no vistas durante el entrenamiento; el pipeline depende de verificación automática (lint, cosim, BMC) para filtrar propuestas incorrectas.
- El autor no documenta sesgos sociales ni evaluación multilingüe; los idiomas soportados figuran como no disponibles.
- La licencia NVIDIA Open Model License impone condiciones de uso comercial que deben revisarse antes de producción; el campo `license: other` en Hugging Face apunta a dicha licencia.
- El checkpoint se seleccionó por mínimo de pérdida de validación sobre 18 ejemplos, una muestra pequeña; la varianza de las métricas de agente no se reporta con intervalos de confianza.
- El recuento de parámetros de Hugging Face está marcado como no verificado; el tamaño real del repo (63,2 GB) es coherente con 31,6B en BF16, pero conviene validarlo antes de dimensionar infraestructura.
- No hay variantes cuantizadas publicadas, lo que limita el despliegue en hardware de consumo.
- El modelo se entrenó con `merge_expert_lora_on_save: true`; cargarlo sin la imagen Halo 1.3.0 puede requerir ajustes en la configuración de vLLM (parser de razonamiento `nemotron_v3` y caché SSM en float32).
- Cero descargas y cero likes en el momento de la ficha: no hay validación independiente de los resultados reportados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scarionn/hwe-rl-nemotron-3.5-lightning-rlvr
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Checkpoint SFT Stage 1b: https://huggingface.co/scarionn/hwe-rl-halo-surgical-think-sft
- Checkpoint GRPO Stage 2b: https://huggingface.co/scarionn/hwe-rl-nemotron-think-onpolicy-grpo
- Checkpoint RFT Stage 4: https://huggingface.co/scarionn/hwe-rl-nemotron-tool-rft
- Conjunto de evaluación: https://huggingface.co/scarionn/hwe-rl-halo-eval
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Imagen de servicio vLLM: `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`
- Imagen de entrenamiento Halo: `public.ecr.aws/whitecircle/halo:blackwell-1.3.0`
