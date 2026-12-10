# TassP0lar/Qwen4-35B-A3B-Omni-RSI-NVFP4

## Resumen

Qwen4-35B-A3B-Omni-RSI-NVFP4 es una publicacion de pesos abiertos derivada por cuantizacion y modificacion arquitectonica a partir de `local-inference-lab/Qwen4-35B-A3B-NVFP4`, distribuida por el usuario TassP0lar. Se trata de un modelo de mezcla de expertos (MoE) de 35B de parametros nominales y aproximadamente 39.860 millones de parametros totales reales segun los tensores safetensors, con cuantizacion NVFP4/MXFP8 y empaquetado ModelOpt para su uso nativo en vLLM. El autor anade un sidecar de controlador (`qwen4_loop64_controller.pt`) que implementa un esquema de "columna cortical bidireccional" con iteraciones micro-adaptativas y un mecanismo de auto-mejora recursiva (RSI) sobre los expertos enrutados.

El modelo se presenta como una variante "Omni" orientada a razonamiento simbolico, sintesis de codigo embebido (ESP32, C11, Verilog) y conversacion bilingue, con un contexto declarado de 262.144 tokens en el ejemplo de despliegue. La propuesta tecnica mas singular es la rotacion de subespacios de especialistas (de 64 a 96 y hasta 128/256 expertos) sin incremento de VRAM, manteniendo congelados los tensores generalistas y el modulo de embeddings de tipo Engram PLE en CPU.

La relevancia actual del modelo es limitada y debe interpretarse con cautela: la model card mezcla terminologia neurobiologica con resultados de evaluacion no estandarizados, no reporta benchmarks oficiales reconocidos (MMLU, HumanEval, GSM8K) y declara un entrenamiento completo en una estacion de trabajo de doble GPU Blackwell de consumo. Es un artefacto de investigacion reproducible en vLLM, no un modelo de proposito general validado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `qwen4_moe` con looped-transformer, sidecar de columna cortical bidireccional y controlador de iteraciones adaptativas |
| Parametros totales | 39.858.509.680 (aprox. 39,86B) |
| Parametros activos | 3B nominales (designacion A3B); no se detalla el reparto exacto por token |
| Longitud de contexto | 262.144 tokens (segun ejemplo de despliegue vLLM) |
| Tipos de cuantizacion | NVFP4, MXFP8, 8-bit, empaquetado ModelOpt (`modelopt_mixed`); packing compartido `w13` con `max(gate_s2, up_s2)` |
| Idiomas soportados | no disponible (la model card menciona voz bilingue y evaluacion bilingue, sin listado formal) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 71,9 GB), artefactos sidecar `.pt` |

## Arquitectura y entrenamiento

La arquitectura parte de un transformer MoE de 40 capas con 256 expertos por capa (10.240 expertos totales) y anade un sidecar de control (`qwen4_loop64_controller.pt`) que implementa cinco componentes: comunicacion vertical bidireccional entre flujos basal y apical (`BiCorticalVerticalMHC`, con H=8 cabezas MHAR y error predictivo top-down), un tronco apical-basal con mezcla mediante cuaterniones unitarios SO(4) (`BACApicalBasalTrunk`), un bus de contexto talamico de memoria de trabajo de bajo rango con adaptacion de frecuencia de disparo (`ThalamicContextBus`), una salida adaptativa guiada por entropia cruzada (`OuroHazardQExit`) con hasta cuatro micro-iteraciones en tres picos (capas 12-15, 20-27 y 32-35) y una proteccion del "Voice Hub" de la capa 31 mediante proyector ortogonal. El autor afirma que el esquema evita bucles de repeticion y preserva el registro conversacional.

El entrenamiento se describe como "Full-Parameter Surgical Split-Memory NVFP4-QAT + APOLLO + COAT", sin LoRA ni destilacion de un profesor cerrado, ejecutado en una workstation con RTX PRO 4000 Blackwell SFF 24 GB, RTX 5070 Ti 16 GB y 62 GiB de DDR5. Se declara cero contaminacion de benchmarks y congelacion bit a bit de los expertos generalistas (128/256), las capas 0-11, `embed_tokens`, `lm_head` y el Engram PLE de 20,52 GB en CPU. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion declarada mas concreta es la rotacion ortogonal de subespacios de especialistas para activar el 50% de la capacidad de expertos enrutados sin VRAM adicional, y el empaquetado NVFP4 compartido que elimina ruido de recuantizacion en la carga en vLLM (diferencia maxima declarada de 0,0 frente al desquantizador ModelOpt exacto).

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto largo (hasta 262.144 tokens en la configuracion de ejemplo).
- Razonamiento simbolico en matematicas, fisica y quimica, con micro-iteraciones adaptativas en las capas 12-15.
- Verificacion simbolica profunda y autocorreccion en las capas 32-35.
- Generacion de codigo embebido: C11 para GCC, bring-up de ESP32-S3 y firmware/hardware.
- Generacion de Verilog y diseno digital (evaluado con VerilogEval v2).
- Planificacion y sintesis ejecutiva (InterEGR 397) segun la evaluacion del autor.
- Soporte multimodal de imagen (flag `--limit-mm-per-prompt '{"image":1}'` en vLLM), aunque no se detalla el codificador visual.
- Decodificacion especulativa nativa `Qwen4ExpMTP-3` en vLLM.
- Capacidad bilingue declarada (voz "Neighbor-Friend"), sin listado formal de idiomas.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Generacion de firmware para microcontroladores: el modelo se ha evaluado en tareas de bring-up de ESP32-S3 y C11 con sandbox de compilacion, por lo que encaja en la generacion y validacion de codigo embebido dentro de pipelines con compilador GCC.
- Sintesis de RTL y Verilog: con resultados declarados en VerilogEval v2, puede emplearse para generar modulos Verilog y testbenches en flujos de diseno digital, siempre con revision humana.
- Razonamiento cientifico asistido: las micro-iteraciones en capas 12-15 y 32-35 estan orientadas a formulacion y verificacion en matematicas, fisica y quimica, util para borradores tecnicos con comprobacion posterior.
- Analisis de documentacion tecnica de gran volumen: con 262K tokens de contexto puede procesar manuales de silicio, hojas de datos y esquematicos completos en una sola pasada.
- Asistente conversacional de dominio tecnico: el registro conversacional preservado por el Voice Hub y el bus talamico anti-repeticion lo hacen apto para dialogos multi-turno en atencion tecnica especializada.
- Servicio de inferencia de alta concurrencia: con decodificacion especulativa MTP-3 y prefix caching declarados a 176-267 tok/s, es desplegable en vLLM para cargas de batch o concurrencia moderada (4 vias).
- Investigacion en arquitecturas bioinspiradas: el sidecar y la tabla de enrutamiento de 10.240 expertos publicada permiten experimentar con enrutamiento dirigido y ajuste fino en GPUs de 16-24 GB.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en la model card; no son benchmarks oficiales estandarizados y no han sido verificados de forma independiente.

| Suite | Metrica | Resultado declarado |
|---|---|---|
| 8-Axis Bilingual Human Feel | Compuesto / Pacing (0-1) | 0,9727 / 0,8710 |
| Long-Context Silicon + Voice (115K+) | Needles / Ledger / Post-Feel | 3/3 / True / 0,9944 |
| UW-Madison ESL 118 + InterEGR 397 | Pass / Score | 1/5 (0,3960) |
| Adversarial Web Research (anti-inyeccion) | Pass / Reward | 2/5 (0,5155) |
| HFE 8x4 Consistency | Pass (pass^4) / Tier-0 think chars / Overthink | 29/32 (pass^4 6/8) / 32,2000 / 0,0800 |
| Cross-Scale Chip <-> PCB + InterEGR 397 | Pass Rate | 5/6 |
| ESP32-S3 / Embedded MCU (GCC C11 + bring-up) | Total / C-Sandbox / HW-FW | 10/10 (C=5/5, HW=5/5) |
| Hardened SiliconBench-Omni (12-MCP) | Pass / Compuesto 7 ejes | 4/12 (43,2300) |
| VerilogEval v2 oficial (N=156) | Pass@1 (wall-clock) | 95/156 (0,6090, 231,7000 s) |
| HLE-Verified + HLE-Rolling (12288 tok) | Combinado / Verified / Rolling | 15/100 (V=11/64, R=4/36) |
| TriPeak-4iter NLL held-out | Delta NLL vs 40L nativo | STEM -0,0221 / Chat -0,2018 |

Rendimiento de servicio declarado en doble Blackwell: 176,7-183,3 tok/s con batch size 1 y 230,8-267,2 tok/s con 4 peticiones concurrentes, con longitud media de aceptacion especulativa de 2,40-2,92 y tasa de acierto de cache de prefijo del 80-90%.

## Requisitos de hardware

- VRAM estimada: el repo pesa 71,9 GB en safetensors NVFP4/MXFP8, por lo que la inferencia completa requiere al menos 72 GB de VRAM agregada; el autor la ejecuta con pipeline-parallel 2 en 24 GB + 16 GB (40 GB) mas offload del Engram PLE de 20,52 GB en CPU y 62 GiB de DDR5.
- GPUs recomendadas: configuracion de referencia con RTX PRO 4000 Blackwell SFF 24 GB + RTX 5070 Ti 16 GB; para una sola GPU se necesitarian A100 80 GB, H100 80 GB o H200.
- GPU de consumo: no cabe en una unica GPU de consumo de 16-24 GB sin offload a CPU y particionado por capas; el autor usa `VLLM_PP_LAYER_PARTITION="29,11"` con dos GPU.
- Despliegue: vLLM nativo con `--quantization modelopt_mixed`, `--kv-cache-dtype fp8`, `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`, `--enable-prefix-caching` y `--trust-remote-code`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 176,7-183,3 tok/s (BS=1) y 230,8-267,2 tok/s (4 concurrentes) en la configuracion de doble Blackwell descrita; no hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Omni-RSI-NVFP4 | 39,86B totales / 3B activos | 262.144 | Apache-2.0 | vLLM (NVFP4, ModelOpt) | Benchmarks no oficiales, autor unico, sidecar de investigacion |
| Qwen4-35B-A3B-NVFP4 (base) | 35B nominales / 3B activos | no disponible | Apache-2.0 | vLLM | Modelo de origen del que deriva esta publicacion |
| Alternativas MoE de ~30-40B abiertas | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se han publicado en la informacion disponible comparaciones verificables con modelos de la misma categoria.

## Limitaciones y advertencias

- Los benchmarks son internos y no estandarizados; no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones independientes.
- El modelo deriva de un checkpoint base no oficial y anade un sidecar `.pt` que requiere `--trust-remote-code`; esto implica ejecutar codigo arbitrario del autor.
- La terminologia de la model card (columnas corticales, talamo, cuaterniones SO(4)) no viene acompanada de un paper revisado por pares ni de ablaciones publicadas.
- Riesgo de alucinacion no cuantificado; los resultados en HLE (15/100) y SiliconBench-Omni (4/12) sugieren un rendimiento limitado en tareas de razonamiento dificil.
- El rendimiento en tareas de ingenieria (ESL 118: 1/5) es bajo segun los propios datos del autor.
- No se documenta la composicion del dataset ni los idiomas soportados formalmente; el soporte bilingue es una afirmacion sin listado.
- El despliegue exige hardware poco comun (doble Blackwell con offload a CPU) o GPUs de 80 GB; no hay soporte documentado en llama.cpp, Ollama o TGI.
- Aunque la licencia es Apache-2.0, la procedencia del modelo base y de los datos de entrenamiento no esta detallada, lo que introduce incertidumbre para uso comercial en produccion.
- El artefacto `dspark_drafter_frspec32k.pt` se declara experimental y no recomendado para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/TassP0lar/Qwen4-35B-A3B-Omni-RSI-NVFP4
- Modelo base: https://huggingface.co/local-inference-lab/Qwen4-35B-A3B-NVFP4
- Tabla de enrutamiento de expertos (mencionada en la model card): `qwen4_35b_directed_rsi_expert_table.json` en el repositorio del modelo
- Sidecar de controlador: `qwen4_loop64_controller.pt` en el repositorio del modelo
- Artefacto de investigacion DSpark: `dspark_drafter_frspec32k.pt` en el repositorio del modelo
- Paper, blog o demo adicionales: no disponible
