# sbcho0325/exaone-verireason-luna16k-rsftbest-grpo-r100-e1-lr5e-7-t1-klclamp-seed42-20261207

## Resumen

VeriReason R-SFT best + GRPO es un adaptador LoRA de tipo PEFT sobre el modelo EXAONE-3.5-7.8B-Instruct de LG AI Research, especializado en generación y razonamiento de código Verilog para tareas de diseño y verificación de hardware (RTL). Lo publica el usuario sbcho0325 y forma parte de una cadena de entrenamiento en dos etapas: primero un ajuste supervisado (SFT) sobre un conjunto etiquetado de problemas Verilog, y después un refinamiento con GRPO (Group Relative Policy Optimization) sobre 12.859 problemas del conjunto VeriReason Luna-16K.

El adaptador no es autónomo: requiere fusionar primero el adaptador SFT de referencia (`Jongbin-kr/exaone-verireason-luna16k-reasoning-lora-sft-r100-e5-lr2e-5-seed42-20261125`) sobre el backbone EXAONE-3.5-7.8B-Instruct y, solo después, cargar y fusionar este adaptador GRPO. Aplicarlo directamente sobre el modelo base produce resultados incorrectos, según advierte el autor.

Su relevancia radica en que demuestra una receta de RLHF ligera (LoRA + GRPO) aplicada a un dominio muy específico como es la generación de Verilog, con métricas de evaluación funcional (pass@k sobre VerilogEval v2, RTLLM v2, ArchXBench, RTLBench) y una retención del 97,56 % del rendimiento del modelo base en tareas generales (IFEval, GSM8K, HumanEval+, NQ, KMMLU-Pro). Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only EXAONE-3.5-7.8B-Instruct |
| Parametros totales | 7,8B en el modelo base; el adaptador LoRA ocupa 0,7 GB en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens de entrenamiento (max_length); contexto nativo del backbone no disponible en la informacion |
| Tipos de cuantizacion | no disponible (pesos en BF16; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (heredados del backbone EXAONE-3.5, no documentados en esta ficha) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con r=64, alpha=128, dropout=0,05 y aplicación sobre todas las capas lineales del backbone EXAONE-3.5-7.8B-Instruct. El entrenamiento se realizó en BF16 con AdamW fused, learning rate constante de 5e-7, weight_decay 0,01, epsilon de Adam 1e-6, max_grad_norm 0,5, temperatura 1,0 y beta 0,04 para GRPO. El batch global fue de 16 (1 por dispositivo × 2 GPU × acumulación 8), semilla 42, max_length 4.096 y max_completion_length 2.048, con gradient checkpointing y vLLM en modo colocate (TP1, utilización de memoria 0,3).

El conjunto de entrenamiento es el VeriReason Luna-16K etiquetado, con 12.859 problemas y SHA256 `ef6a35c2cf4e77de532a58f4a95b25b711a40eda28e9208d89dd288e5ab3cef4`. Se realizó una sola época y se seleccionó el checkpoint final (6429) por finalización programada, sin selección por validación. La recompensa combina una función Verilog funcional y una recompensa de formato, idénticas a las de la comparación R/NR. Se aplicó un KL acotado k3: u = clamp(ref_logp − policy_logp, −20, 20) y KL = clamp(exp(u) − u − 1, −10, 10). Los gradientes no finitos o logprobs de muestreo None/NaN/Inf provocan una parada diagnóstica. No se subieron pesos del backbone ni del SFT, ni estado de optimizador, scheduler, RNG o sampler.

## Capacidades

- Generación de código Verilog orientada a especificaciones funcionales (VerilogEval v2 spec, RTLLM v2).
- Razonamiento de varios pasos en el dominio de diseño RTL y verificación de hardware.
- Generación de módulos Verilog completos (VerilogEval v2 complete).
- Localización de errores en código RTL (benchmark Location-is-Key).
- Razonamiento matemático general (GSM8K) y resolución de problemas de código en Python (HumanEval+), heredados del backbone y preservados en gran medida.
- Seguimiento de instrucciones (IFEval) y conocimiento enciclopédico (NQ) con retención alta.
- Conocimiento específico de Corea (KMMLU-Pro) con retención del 100,35 % respecto al modelo base.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Generación de módulos Verilog a partir de especificaciones en lenguaje natural: el adaptador produce código RTL funcional evaluado con VerilogEval v2 spec (35,26 % de acierto), útil como asistente de primer borrador para ingenieros de hardware.
- Completado de código RTL en editores: dado un esqueleto de módulo, el modelo puede completar la lógica combinacional y secuencial, apoyándose en el entrenamiento específico sobre VerilogEval v2 complete (22,44 %).
- Localización de bugs en diseños RTL: el benchmark Location-is-Key (33,58 %) sugiere capacidad para identificar líneas o regiones problemáticas en código Verilog, aplicable a herramientas de revisión automatizada.
- Asistencia en flujos de verificación: el modelo puede generar testbenches y razonar sobre especificaciones de temporización, aunque su rendimiento en RTLLM v2 (42 %) indica que requiere revisión humana.
- Prototipado rápido en investigación de EDA: sirve como base para experimentos de RLHF aplicado a dominios técnicos, dado que el autor documenta la receta completa (LoRA + GRPO con recompensas funcionales).
- Evaluación comparativa de adaptadores: la métrica de retención (97,56 % sobre tareas generales) permite usar este adaptador como referencia en estudios sobre olvido catastrófico en ajuste fino de dominio.
- Generación de explicaciones de diseño: el modo think del backbone permite producir cadenas de razonamiento antes de la respuesta, útil para documentar decisiones de diseño RTL.

## Benchmarks y rendimiento

Evaluación sobre Luna test1608, con prompt de sistema común think/answer, decodificación greedy (T0) y max_new_tokens 2.048.

| Benchmark | Resultado |
|---|---|
| Verilog-eval-v2-spec | 0,3526 |
| RTLLM-v2 | 0,4200 |
| ArchXBench | 0,1690 |
| RTLBench | 0,2063 |
| Location-is-Key | 0,3358 |
| Verilog-eval-v2-complete | 0,2244 |
| Transfer weighted score | 0,3101 |
| Functional pass (Luna test1608) | 474/1608 = 0,2948 |
| Mean Vanilla-relative retention | 97,5581 % |

Retención por benchmark respecto al modelo base:

| Benchmark | Puntuación | Retención |
|---|---|---|
| IFEval prompt strict | 0,7634 | 96,95 % |
| GSM8K | 0,8886 | 99,16 % |
| HumanEval+ pass@1 | 0,7378 | 95,27 % |
| NQ alias containment | 0,2363 | 96,05 % |
| KMMLU-Pro choice exact match | 0,3877 | 100,35 % |

La fórmula de transfer es 0,25·(Spec + RTLLM) + 0,125·(ArchX + RTLBench + LiK + Complete). No se proporcionan comparaciones directas con otros adaptadores Verilog en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,7 GB; el modelo fusionado en BF16 requiere aproximadamente 15,6 GB de VRAM (7,8B × 2 bytes) más overhead de activaciones y KV cache.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer con 24 GB o más (RTX 3090, RTX 4090) para inferencia en BF16 con contexto moderado.
- Cabe en GPU consumer de 24 GB en BF16 para contextos cortos; para contextos de 4.096 tokens puede requerir cuantización o reducción de batch.
- El autor usa vLLM en modo colocate con TP1 y utilización de memoria 0,3 durante el entrenamiento, lo que sugiere que la inferencia con vLLM es viable.
- Opciones de despliegue: transformers + PEFT (merge_and_unload), vLLM tras la fusión, y potencialmente llama.cpp/Ollama si se convierte a GGUF, aunque el autor no documenta esta ruta.
- Latencia y throughput estimados: no disponibles.
- La fusión debe hacerse en CPU en orden BF16-base/FP32-LoRA y después mover a GPU, según las instrucciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeriReason R-SFT + GRPO (este) | 7,8B (LoRA sobre EXAONE-3.5) | 4.096 (entrenamiento) | Verilog/RTL con GRPO | no disponible | Hugging Face, requiere acceso al SFT |
| EXAONE-3.5-7.8B-Instruct (base) | 7,8B | no disponible | Propósito general | no disponible | Hugging Face (LGAI-EXAONE) |
| Adaptador SFT VeriReason (Jongbin-kr) | 7,8B (LoRA) | 4.096 | Verilog/RTL con SFT | no disponible | Hugging Face, acceso separado |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa directa no está disponible.

## Limitaciones y advertencias

- El adaptador no es autónomo: debe fusionarse sobre el adaptador SFT y el backbone en el orden indicado; aplicarlo directamente sobre EXAONE vanilla produce resultados incorrectos.
- El repositorio SFT puede requerir acceso de lectura separado, lo que condiciona la reproducibilidad.
- No se han subido pesos del backbone, del SFT, ni estado de optimizador, scheduler, RNG o sampler; solo se publican los tensores GRPO (SHA256 `ad2d9f4d2e5663a2ff5ad8f5d2566f182e035997dc591cc1793f5e6be072fc4b`).
- El checkpoint final (6429) se eligió por finalización programada, no por mejor validación, por lo que puede no ser el óptimo.
- Rendimiento absoluto bajo en tareas Verilog: 29,48 % de pass funcional y 16,9 % en ArchXBench, insuficiente para uso autónomo en producción sin revisión humana.
- Riesgo de alucinación en código RTL: puede generar módulos sintácticamente válidos pero funcionalmente incorrectos.
- Licencia no declarada: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas soportados no documentados; el backbone EXAONE-3.5 está orientado a coreano e inglés, pero esta ficha no lo confirma.
- El entrenamiento usó 4.096 tokens de contexto; entradas más largas pueden degradar el rendimiento.
- Sin soporte documentado de tool calling, agentes, visión o audio.
- El modelo está pensado para investigación en EDA/RLHF, no como producto final.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/sbcho0325/exaone-verireason-luna16k-rsftbest-grpo-r100-e1-lr5e-7-t1-klclamp-seed42-20261207
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct (revisión `553ea250b9a5317231459279d5847d6cf955b9aa`)
- Adaptador SFT requerido: https://huggingface.co/Jongbin-kr/exaone-verireason-luna16k-reasoning-lora-sft-r100-e5-lr2e-5-seed42-20261125 (revisión `56698fd5f8e4`)
- No se han encontrado papers, blogs, repos ni demos adicionales en la información proporcionada.
