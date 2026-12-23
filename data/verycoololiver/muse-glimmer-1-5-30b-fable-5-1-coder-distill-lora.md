# verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA

## Resumen

Muse Glimmer 1.5 30B · Fable 5.1 Coder Distill (v2, Step 84) es un adaptador LoRA de tipo PEFT publicado por el usuario verycoololiver sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`. Su objetivo es transferir capacidades de razonamiento y programación agéntica destiladas a partir de trazas atribuidas a "Claude Fable 5.1 Max", mediante QLoRA de 4 bits sobre el backbone de texto de un modelo de 30.000 millones de parámetros con 52 capas.

El adaptador entrena 104,8 millones de parámetros (832 tensores LoRA, r=16, alpha=32) sobre las ocho proyecciones lineales de atención y MLP en las 52 capas, dejando intacto el codificador de visión del modelo base. La motivación declarada es reducir la longitud de las trazas de razonamiento y mejorar la precisión en tareas de código verificadas por ejecución (EvalPlus), manteniendo un cierre limpio de razonamiento.

Es relevante porque demuestra un flujo de destilación de bajo coste (dos Tesla T4, batch efectivo 16, `max_seq_len=2560`) que mejora métricas de código sobre un modelo de 30B sin reentrenar el modelo completo, y porque se distribuye con licencia Apache-2.0 y variantes GGUF para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador PEFT LoRA sobre modelo base (52 capas, 8 proyecciones lineales) |
| Parametros totales | 30B en el modelo base; adaptador LoRA con 104,8M parametros entrenables (832 tensores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con `max_seq_len=2560`) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 en entrenamiento; GGUF Q4_K_M, IQ4_XS, IQ3_M, Q5_K_M, Q6_K y Q8_0 en la release GGUF |
| Idiomas soportados | Ingles (`en`); trazas de entrenamiento multilingues en Python, TypeScript, Go, Rust, Java, C/C++, C# y Bash |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT/safetensors (adaptador LoRA, repo de 0,9 GB); GGUF en releases derivadas |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`, un transformer de 52 capas con proyecciones `q/k/v/o/attn_gate` y `mlp gate/up/down`. El entrenamiento emplea QLoRA con cuantizacion 4-bit NF4 del backbone de texto, manteniendo el codificador de visión sin modificar, de modo que la compatibilidad multimodal se conserva según la model card. La configuración LoRA es r=16, `lora_alpha=32` y dropout 0,05, con 832 tensores LoRA que suman 104,8 millones de parámetros entrenables.

El entrenamiento se reanuda desde el step 36 (`eval_loss=0.4012`) hasta el step 84 (`eval_loss=0.3619`), con batch efectivo 16, `max_seq_len=2560`, decaimiento coseno y dos Tesla T4. Los datos provienen de dos datasets: `MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x` (Apache-2.0, 429 trayectorias de código agéntico) y `DSFFGFG456/fable-5-coding-and-debugging-traces` (CC-BY-4.0, 339 trazas de código y depuración multilingüe). La model card indica que los 540 prompts de HumanEval+ y MBPP+ se filtraron del conjunto de entrenamiento antes del ajuste para evitar contaminación. Se menciona una pérdida de traza en held-out de Fable 5.1 que baja de 0,6053 a 0,3619 (-40,2 %).

## Capacidades

- Generación de texto y razonamiento en inglés, con modo de razonamiento configurable (`reasoning_effort=medium` en las evaluaciones).
- Generación, depuración y refactorización de código en múltiples lenguajes (Python, TypeScript, Go, Rust, Java, C/C++, C#, Bash según las trazas de entrenamiento).
- Flujos agénticos y de razonamiento multi-paso, orientados a tareas de programación.
- Cierre limpio de razonamiento (`to=self` closure al 100 % según la model card).
- Compatibilidad multimodal con visión heredada del modelo base, ya que el codificador de visión no se entrena.
- Soporte de chat mediante `apply_chat_template` de `transformers`.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Generación de código en producción: integrar el adaptador sobre el modelo base con `transformers` y `peft` para autocompletar funciones y parchear código, aprovechando el soporte de `apply_chat_template` y la mejora declarada de +2,1 pp en EvalPlus.
- Depuración automática de errores: usar las trazas multilingües de entrenamiento (Python, Go, Rust, Java, C/C++) para diagnosticar fallos a partir de logs y proponer correcciones.
- Agentes de programación multi-paso: el adaptador está destilado sobre trayectorias agénticas, lo que lo hace adecuado para bucles de planificación-ejecución-verificación en entornos de CI/CD.
- Asistente de revisión de código en IDE: desplegar la variante GGUF Q4_K_M o IQ4_XS con llama.cpp u Ollama para revisiones locales con baja latencia y sin dependencia de la nube.
- Destilación de razonamiento eficiente: emplear el adaptador como ejemplo reproducible de QLoRA sobre un modelo de 30B para reducir la longitud de las trazas de razonamiento (-13,1 % de tokens en EvalPlus).
- Evaluación comparativa de adaptadores: usar el checkpoint Step 84 como referencia para medir el efecto de LoRA r=16 sobre modelos de 30B en tareas de código verificadas por ejecución.
- Procesamiento multimodal con texto: aprovechar la compatibilidad con visión del modelo base para tareas que combinen capturas o diagramas con generación de código, aunque el adaptador solo entrena el backbone de texto.

## Benchmarks y rendimiento

Evaluación determinista (`do_sample=False`, `reasoning_effort=medium`, `max_new_tokens=2048`, base 4-bit NF4) sobre EvalPlus:

| Metrica | Base Muse-Glimmer-1.5-30B | v2 Step 84 LoRA | Delta |
|---|---:|---:|---:|
| Pérdida en trazas held-out de Fable 5.1 (64 filas) | 0,6053 | 0,3619 | -0,2434 (-40,2 %) |
| HumanEval+ pass@1 (24 tareas) | 22/24 (91,7 %) | 22/24 (91,7 %) | 789 vs 897 tokens (-12,1 %) |
| MBPP+ pass@1 (24 tareas) | 20/24 (83,3 %) | 21/24 (87,5 %) | +4,2 pp, -14,3 % tokens |
| EvalPlus combinado pass@1 (48 tareas) | 42/48 (87,5 %) | 43/48 (89,6 %) | +2,1 pp, -13,1 % tokens medios |
| Cierre de razonamiento `to=self` limpio | 100,0 % | 100,0 % | Preservado (`gate_passed: true`) |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks fuera de EvalPlus en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 30B en 4-bit NF4 requiere aproximadamente 16-18 GB de VRAM; en GGUF Q4_K_M, alrededor de 17-19 GB; en Q8_0, en torno a 32 GB. El adaptador LoRA en sí ocupa menos de 1 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para cuantizaciones 4-bit.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con Q4_K_M o IQ4_XS; en GPUs de 16 GB solo con cuantizaciones más agresivas como IQ3_M y posible descarga parcial a CPU.
- Opciones de despliegue: `transformers>=5.27.1` con `peft`, llama.cpp con `--lora` (adaptador GGUF de 200 MB), LM Studio y Ollama mediante la release GGUF fusionada. vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. El entrenamiento se realizó en 2× Tesla T4 con batch efectivo 16 y `max_seq_len=2560`, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA (v2) | 30B (104,8M entrenables) | No disponible | EvalPlus 89,6 % pass@1 (48 tareas) | Apache-2.0 | Hugging Face (PEFT + GGUF) |
| Muse-Glimmer-1.5-30B (base) | 30B | No disponible | EvalPlus 87,5 % pass@1 (48 tareas) | No disponible | Hugging Face |
| Adaptadores LoRA de código sobre modelos de 30B | Variable | No disponible | No disponible | Variable | No disponible |
| Modelos coder de 30B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Idioma: el adaptador está etiquetado únicamente en inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Contexto: no se publica la longitud de contexto del modelo base; el entrenamiento usó `max_seq_len=2560`, por lo que secuencias más largas no están validadas para el adaptador.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación; el foco exclusivo en código no garantiza comportamiento fiable en dominios generales.
- Sesgos: no se documentan análisis de sesgos; los datasets de destilación provienen de trazas generadas por un modelo propietario ("Claude Fable 5.1 Max"), lo que puede heredar sesgos y estilos de ese origen.
- Licencia: el adaptador es Apache-2.0, pero el uso comercial depende también de la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B`, que no está disponible en la información proporcionada.
- Evaluación limitada: los benchmarks se basan en subconjuntos de 24 y 48 tareas, no en los conjuntos completos de HumanEval+ y MBPP+, por lo que la generalización a otros conjuntos no está garantizada.
- Dependencia de versión: requiere `transformers>=5.27.1` para el soporte nativo de `muse_glimmer`; versiones anteriores pueden fallar al cargar el modelo base.
- Reproducibilidad: el adaptador se reanudó desde un checkpoint intermedio (step 36) y no se detalla la configuración completa del entrenamiento previo.
- Uso en producción: el número de descargas (157) y likes (6) es bajo, y no hay evidencia de validación independiente fuera de la model card del autor.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA
- Release GGUF fusionada: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF
- Adaptador LoRA para llama.cpp: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset de razonamiento: https://huggingface.co/datasets/MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x
- Dataset de trazas de código: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
