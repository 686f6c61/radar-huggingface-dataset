# TassP0lar/Qwen4-35B-A3B-Omni-RSI-NVFP4

## Resumen

Qwen4-35B-A3B-Omni-RSI-NVFP4 es un modelo MoE de tipo looped-transformer publicado por el usuario TassP0lar, derivado del checkpoint base local-inference-lab/Qwen4-35B-A3B-NVFP4 mediante un proceso de ajuste fino cuantizado descrito por el autor como "Full-Parameter Surgical Split-Memory NVFP4-QAT + APOLLO + COAT". El modelo declara 39.858.509.680 parametros totales en safetensors, aunque su denominacion comercial lo situa en la familia "35B-A3B" (aproximadamente 35.000 millones totales y 3.000 millones activos por token, segun la convencion de nombres; el dato exacto de parametros activos no se detalla en la informacion disponible).

El modelo incorpora innovaciones arquitectonicas no convencionales documentadas en su model card: una "columna cortical bidireccional" con comunicacion vertical (BiCorticalVerticalMHC), un sidecar TriPeak-Loop con hasta cuatro micro-iteraciones adaptativas, un bus de contexto talamico con adaptacion de frecuencia de disparo, y una rotacion ortogonal de subespacios de expertos que activa 128 de los 256 expertos enrutados por capa. Estas tecnicas buscan mejorar el razonamiento simbolico, la verificacion profunda y la estabilidad conversacional en un unico modelo.

Su relevancia practica radica en tres factores: cuantizacion NVFP4/MXFP8 lista para servir con vLLM, soporte nativo de decodificacion especulativa MTP-3 (176,7-183,3 tok/s a batch 1 en una estacion Dual-Blackwell), y una ventana de contexto declarada de 262.144 tokens. La licencia Apache-2.0 facilita su adopcion comercial, aunque el ecosistema de validacion externa es practicamente inexistente (1 descarga y 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con looped-transformer, columna cortical bidireccional (BiCorticalVerticalMHC), sidecar TriPeak-Loop y bus de contexto talamico |
| Parametros totales | 39.858.509.680 (safetensors); familia nominal 35B |
| Parametros activos | no disponible (familia "A3B", ~3B segun nomenclatura) |
| Longitud de contexto | 262.144 tokens (segun quick start de vLLM) |
| Tipos de cuantizacion | NVFP4 y MXFP8 (modelopt_mixed); pesos de 8 bits en el repo |
| Idiomas soportados | no disponibles (la model card menciona "bilingual" sin especificar pares) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (vLLM, ModelOpt) |
| Tamano del repo | 71,9 GB |
| Modelo base | local-inference-lab/Qwen4-35B-A3B-NVFP4 |
| Libreria de inferencia | vLLM |

## Arquitectura y entrenamiento

La arquitectura combina un esqueleto MoE de 40 capas con 256 expertos enrutados por capa (10.240 expertos totales), de los cuales el ajuste activa 128 por capa mediante una rotacion ortogonal de subespacios ("64 -> 96 -> 128/256"). El autor describe cinco mejoras estructurales sobre el modelo base: comunicacion vertical bidireccional con ocho cabezas de atencion multi-cabeza (MHAR) y error predictivo top-down ponderado por precision; un tronco apico-basal con cuaterniones unitarios SO(4) y activaciones dendriticas heterogeneas (SiLU, GELU, ReLU^2); un bus de contexto talamico de baja jerarquia con adaptacion de frecuencia de disparo para evitar bucles repetitivos; una salida adaptativa OuroHazardQExit con hasta cuatro micro-iteraciones agrupadas en tres picos (formulacion simbolica en capas 12-15, sintesis ejecutiva en 20-27 y verificacion profunda en 32-35); y una proteccion del "Voice Hub" de la capa 31 mediante proyector ortogonal de subespacio de voz.

El entrenamiento se realizo, segun la model card, en una estacion de trabajo con dos GPU Blackwell (RTX PRO 4000 SFF 24 GB + RTX 5070 Ti 16 GB) y 62 GiB de DDR5, usando QAT en NVFP4 con reparto quirurgico de memoria, optimizador APOLLO y COAT, sin LoRA y sin destilacion de un profesor cerrado. El autor afirma "100% zero benchmark contamination". Se congelan bit a bit (0 bytes de deriva) los tensores de las capas 0-11, embed_tokens, lm_head y el modulo Engram PLE de 20,52 GB en CPU. El packing NVFP4 compartido de w13 con max(gate_s2, up_s2) elimina el ruido de requantize_with_max_scale en la carga de vLLM.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento simbolico en matematicas, fisica y quimica (pico 1 del sidecar TriPeak).
- Planificacion, sintesis ejecutiva y arquitectura embebida (pico 2).
- Verificacion simbolica profunda y autocorreccion con hasta cuatro micro-iteraciones (pico 3).
- Generacion de codigo, incluido C11 para sandbox y firmware para microcontroladores ESP32-S3.
- Diseno de hardware: Verilog (VerilogEval v2), transicion chip <-> PCB y bring-up embebido.
- Tool calling y orquestacion multi-MCP (la evaluacion "Hardened SiliconBench-Omni" usa 12 MCP).
- Capacidad multimodal de imagen: el quick start de vLLM incluye --limit-mm-per-prompt '{"image":1}'.
- Decodificacion especulativa nativa MTP-3 (3 tokens especulativos) con cache de prefijos.
- Capacidades bilingues declaradas (pares no especificados).
- Modo de razonamiento con etiquetas think y control de sobrepensamiento (metrica "Anti-Overthinking" reportada).

## Casos de uso

- Asistente de ingenieria electronica: el modelo puede generar codigo C11 para ESP32-S3 y firmware de bring-up, ademas de Verilog para sintesis; su entrenamiento declarado en EDA y silicio lo hace adecuado para prototipado rapido de drivers y modulos de placa.
- Copiloto de diseno de PCB y chip: con evaluacion reportada en "Cross-Scale Chip <-> PCB" (5/6), puede asistir en la traduccion de restricciones de silicio a nivel de placa y en la revision de esquematicos.
- Razonamiento cientifico con verificacion: el pico 3 del sidecar permite autoverificar formulas de fisica y quimica antes de responder, util en entornos educativos o de investigacion donde la trazabilidad importa.
- Analisis de documentos largos: con 262.144 tokens de contexto y cache de prefijos (80-90% de acierto declarado), es adecuado para revision de contratos, normativas o codigo legacy de gran extension.
- Servicio de inferencia de alto throughput: con MTP-3 y vLLM sobre Dual-Blackwell alcanza 230,8-267,2 tok/s en 4 peticiones concurrentes, apropiado para backends de atencion al cliente o generacion masiva de codigo.
- Agentes con tool calling: el soporte multi-MCP y la verificacion iterativa permiten construir agentes que consultan APIs, ejecutan pruebas en sandbox y corrigen sus propios errores en varios pasos.
- Investigacion en arquitecturas bioinspiradas: los sidecars publicados (controlador de bucle y drafter DSpark) permiten reproducir y extender el diseno de columnas corticales y decodificacion especulativa.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| 8-Axis Bilingual Human Feel | Compuesto / Pacing | 0,9727 / 0,8710 |
| Long-Context 115K+ Silicon + Voice | Needles / Ledger / Post-Feel | 3/3 / True / 0,9944 |
| UW-Madison ESL 118 + InterEGR 397 | Aprobado / Puntuacion | 1/5 (0,3960) |
| Web Research adversarial (anti-inyeccion) | Aprobado / Reward | 2/5 (0,5155) |
| HFE 8x4 consistencia y anti-sobrepensamiento | pass^4 / Tier-0 think chars / overthink | 29/32 (6/8) / 32,2000 / 0,0800 |
| Cross-Scale Chip <-> PCB + InterEGR 397 | Tasa de aprobado | 5/6 |
| ESP32-S3 / MCU embebido (GCC C11 + bring-up) | Total / C-Sandbox / HW-FW | 10/10 (5/5, 5/5) |
| Hardened SiliconBench-Omni (12-MCP) | Aprobado / Compuesto 7 ejes | 4/12 (43,2300) |
| VerilogEval v2 oficial (N=156) | Pass@1 | 95/156 (0,6090, 231,7 s) |
| HLE-Verified + HLE-Rolling (12.288 tok) | Combinado / Verified / Rolling | 15/100 (11/64, 4/36) |
| Held-out NLL vs 40L nativo | Delta NLL | STEM -0,0221 / Chat -0,2018 |

Rendimiento de servicio declarado: 176,7-183,3 tok/s a batch 1 y 230,8-267,2 tok/s con 4 peticiones concurrentes, con longitud media de aceptacion especulativa de 2,40-2,92 tokens.

## Requisitos de hardware

- VRAM estimada: el repo pesa 71,9 GB en safetensors; en NVFP4 cabe en dos GPU de 24 GB + 16 GB con pipeline parallelism (configuracion declarada por el autor). Una sola GPU de 24 GB no es suficiente para los pesos completos.
- GPU recomendadas: RTX PRO 4000 Blackwell SFF 24 GB y RTX 5070 Ti 16 GB (configuracion de referencia del autor); alternativas con mayor VRAM (A100 80 GB, H100 80 GB) permitirian servir en una sola tarjeta.
- Consumer GPU: si cabe en configuraciones multi-GPU de gama alta (por ejemplo, 2x RTX 4090 24 GB o 2x RTX 5090), aunque no hay validacion publica de ello.
- Despliegue: vLLM con --quantization modelopt_mixed, pipeline-parallel-size 2, kv-cache-dtype fp8 y --trust-remote-code. No se documentan recetas para llama.cpp, Ollama o TGI.
- Latencia y throughput: 176,7-183,3 tok/s (BS=1) y 230,8-267,2 tok/s (4 concurrentes) en Dual-Blackwell, segun el autor.
- Memoria adicional: el modulo Engram PLE de 20,52 GB se mantiene en CPU, lo que exige al menos 62 GiB de DDR5 en la configuracion de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Omni-RSI-NVFP4 | 39,86B totales (familia 35B-A3B) | 262.144 tok | Apache-2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B-NVFP4 (base) | ~35B (familia A3B) | no disponible | Apache-2.0 (heredada) | Hugging Face |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicos de benchmarks independientes de los modelos comparables en la informacion proporcionada; la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Validacion externa practicamente nula: 1 descarga y 0 likes en el momento de la consulta; todos los benchmarks son autodeclarados por el autor y no han sido reproducidos de forma independiente.
- Procedencia dudosa de la familia "Qwen4": el modelo base es local-inference-lab/Qwen4-35B-A3B-NVFP4, no un checkpoint oficial de Alibaba; conviene verificar la cadena de custodia antes de usarlo en produccion.
- Riesgo de alucinacion no cuantificado: la evaluacion HLE reporta 15/100 combinado, lo que indica margen de error considerable en razonamiento de alta dificultad.
- Rendimiento debil en tareas academicas y de investigacion web: 1/5 en ESL 118 + InterEGR 397 y 2/5 en busqueda web adversarial.
- SiliconBench-Omni solo aprueba 4/12 pruebas, pese a la orientacion del modelo a EDA y silicio.
- Idiomas no declarados formalmente; las capacidades bilingues no especifican pares, por lo que el soporte real de castellano es desconocido.
- Requiere --trust-remote-code, lo que implica ejecutar codigo del autor con privilegios en el servidor de inferencia.
- Dependencia de vLLM y ModelOpt: no hay recetas para otros motores (llama.cpp, Ollama, TGI), lo que limita el despliegue en entornos sin GPU Blackwell o sin vLLM.
- El sidecar experimental dspark_drafter_frspec32k.pt no esta pensado para produccion; el autor recomienda usar MTP-3 nativo.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de auditoria independiente traslada al adoptante el riesgo de sesgos y errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TassP0lar/Qwen4-35B-A3B-Omni-RSI-NVFP4
- Modelo base: https://huggingface.co/local-inference-lab/Qwen4-35B-A3B-NVFP4
- Tabla de enrutamiento de expertos (incluida en el repo): qwen4_35b_directed_rsi_expert_table.json
- Sidecar controlador: qwen4_loop64_controller.pt
- Sidecar experimental: dspark_drafter_frspec32k.pt
- Documentacion de vLLM: https://docs.vllm.ai
- NVIDIA ModelOpt: https://github.com/NVIDIA/TensorRT-Model-Optimizer
- VerilogEval: https://github.com/NVlabs/verilog-eval
