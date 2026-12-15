# QiaoBro/Qwen4-35B-A3B-Unbound-SendMsgStyle-v4-LoRA

## Resumen

Qwen4-35B-A3B-Unbound-SendMsgStyle-v4-LoRA es un adaptador PEFT LoRA de tipo `lm_head`-only publicado por el usuario QiaoBro sobre el modelo base `nokeepai/Qwen4-35B-A3B-Unbound`, un modelo Qwen4 de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos (segun la nomenclatura del identificador). El adaptador tiene rango `r=64`, `alpha=64` y un tamano aproximado de 31 MB, y su unico modulo objetivo es la cabeza de salida (`lm_head` / `output.weight` en GGUF).

El objetivo declarado es refinar el estilo de chat chino en multiples contextos (`sendMessage` en grupo primario, entre grupos y mensajes directos), la fluidez del razonamiento interno con etiquetas think y la formulacion de texto plano en `assistant.text`, manteniendo intactas las 40 capas del transformer/MoE (`blk.0`-`blk.39`), los pesos PLE y los pesos de vision. Es relevante para quienes necesitan ajustar el comportamiento estilistico y de formato de un modelo grande sin alterar su tronco, de modo que las sondas de activacion internas y las intervenciones sobre capas concretas sigan siendo reproducibles sin deriva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA PEFT sobre cabeza de salida (`lm_head`) de un transformer MoE Qwen4; tronco de 40 capas congelado |
| Parametros totales | Adaptador de ~31 MB (rango 64); modelo base 35B-A3B segun identificador |
| Parametros activos | 3B (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite GGUF segun la model card) |
| Idiomas soportados | Chino (estilo de chat chino); resto no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT LoRA); compatible con `output.weight` en GGUF |

## Arquitectura y entrenamiento

El adaptador actua exclusivamente sobre `lm_head` (`output.weight` en GGUF) con rango 64 y alpha 64. Las 40 capas del tronco (`blk.0`-`blk.39`), los pesos PLE y los pesos de vision se conservan bit a bit identicos, lo que preserva las sondas de activacion internas (`qwen4-state-v2`, capas 20-38) y las intervenciones (`dual-v1`, capas 18-31) sin deriva. Ademas, se congela a cero las filas de `lora_B` correspondientes a 192.915 de los 248.320 tokens del vocabulario (no chinos, de control especial, XML/JSON y codigo) para evitar fugas de formato en tool calls o etiquetas.

El entrenamiento v4 emplea DPO on-policy con coincidencia exacta de features, estabilizacion NLL de los elegidos con RPO y una perdida ortogonal de anclaje de herramientas, sobre estados FP32 `head_mixed_` de Strata. Se usaron 857 pares que cubren chat, razonamiento y texto plano, mas 12.689 tokens de anclaje de herramientas. La tasa de victoria en validacion de preferencias paso de 39,53 % a 73,26 % (margen +0,4529, `anc_top1_keep` 96,83 %). El adaptador es compatible con `strata_merge_lora.py` con `--scale` ajustable entre 0,7 y 1,0.

## Capacidades

- Refinamiento del estilo de chat chino en tres contextos: grupo primario, entre grupos y mensajes directos.
- Mejora de la fluidez del razonamiento interno con etiquetas think y consistencia de persona.
- Calibracion de texto plano en `assistant.text` con control de repeticiones.
- Preservacion del formato de tool calling y de etiquetas XML/JSON mediante el bloqueo de filas de vocabulario.
- Compatibilidad con modo thinking de produccion y con modos no-thinking.
- Capacidades de vision heredadas del modelo base (pesos de vision intactos), aunque no se detallan en la informacion disponible.
- Capacidades multilingues: solo se documenta chino; resto no disponible.

## Casos de uso

- Ajuste de estilo conversacional en chino para asistentes multi-grupo: el adaptador modula la cabeza de salida para diferenciar registros entre chat de grupo, mensajes cruzados y mensajes directos sin reentrenar el tronco.
- Despliegue de agentes con tool calling sin regresiones de formato: el bloqueo de filas de `lora_B` en tokens XML/JSON y de codigo evita fugas de etiquetas, con 2/2 pruebas de no regresion en `bash`/`computer`.
- Razonamiento con modo thinking en produccion: se reporta 0/15 fugas de etiquetas XML en modo thinking y 0/10 regresiones en fluidez y anti-plantilla.
- Investigacion de interpretabilidad: al mantener el tronco bit a bit identico, las sondas `qwen4-state-v2` (capas 20-38) y las intervenciones `dual-v1` (capas 18-31) siguen siendo validas tras aplicar el adaptador.
- Generacion de texto plano controlada: util para respuestas de asistente sin plantillas repetitivas (0/6 repeticiones en evaluacion ciega).
- Fusion y ajuste de intensidad del efecto: mediante `strata_merge_lora.py` con escala entre 0,7 y 1,0 se puede graduar cuanto se aplica el estilo segun el producto.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tasa de victoria en preferencias (validacion) | 39,53 % -> 73,26 % |
| Margen de preferencia | +0,4529 |
| `anc_top1_keep` | 96,83 % |
| Fugas de etiquetas XML (no-thinking) | 0 / 90 |
| Fugas de etiquetas XML (thinking produccion) | 0 / 15 |
| No regresion tool calling (`bash`/`computer`) | 2 / 2 |
| Regresiones fluidez thinking / anti-plantilla | 0 / 10 |
| Repeticion en texto plano | 0 / 6 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa ~31 MB; el requisito real lo marca el modelo base Qwen4-35B-A3B en MoE con 3B activos.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende de la cuantizacion del base (BF16, 8 bits, 4 bits) y del contexto.
- GPU recomendadas para el base: no disponible; por tamano, el base de 35B totales requiere GPUs de clase A100/H100 o configuraciones multi-GPU en precision alta, y puede caber en consumer GPU solo con cuantizacion agresiva.
- Opciones de despliegue: PEFT sobre el base; la model card menciona GGUF (`output.weight`) y `strata_merge_lora.py` para fusionar el adaptador; no se detallan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-SendMsgStyle-v4-LoRA | ~31 MB adaptador sobre 35B-A3B | no disponible | 73,26 % win rate en validacion propia | no disponible | Hugging Face (QiaoBro) |
| Qwen4-35B-A3B-Unbound (base) | 35B totales / 3B activos | no disponible | referencia del adaptador | no disponible | Hugging Face (nokeepai) |
| Qwen4-35B-A3B sin adaptador | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las obligaciones de atribucion.
- El adaptador esta orientado a chino; el comportamiento en otros idiomas no esta documentado.
- La evaluacion se limita a metricas propias del autor (win rate, fugas de etiquetas, pruebas ciegas); no hay benchmarks estandar independientes.
- Al ser `lm_head`-only, solo modula el estilo de salida; no corrige capacidades de razonamiento o conocimiento del base.
- El bloqueo de filas de `lora_B` en 192.915 tokens reduce el riesgo de fuga de formato, pero no lo elimina en todos los casos posibles.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; hereda los del modelo base.
- Longitud de contexto y requisitos de memoria del base no disponibles, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/QiaoBro/Qwen4-35B-A3B-Unbound-SendMsgStyle-v4-LoRA
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
