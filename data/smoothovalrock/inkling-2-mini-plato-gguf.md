# smoothovalrock/Inkling-2-Mini-Plato-GGUF

## Resumen

Inkling-2-Mini-Plato-GGUF es una distribucion cuantizada en formato GGUF del modelo base thinkingmachines/Inkling-2-Mini, un MoE de 26B parametros con arquitectura de bucle (24 capas fisicas, 48 visitas de profundidad, 128 expertos enrutados con top_k=8). El autor, smoothovalrock (Clifford Swartz), aplica un ajuste fino quirurgico sobre el modelo base que modifica unicamente 216 matrices BF16 de atencion y controladores de bucle entre pasadas (0,108% de los parametros), dejando congelados los 128 expertos FFN enrutados (99,89% de los pesos).

El ajuste combina dos adaptadores LoRA entrenados de forma independiente (BFCL-ToolUse y Coder-Plato3Pass) mediante superposicion ortogonal (coseno de Frobenius global +0,0315), de modo que ambos se componen sin interferencia. El resultado principal es una mejora en tool calling estructurado (BFCL de 76,90% a 80,48%, p=0,0275) y una reduccion del 17% al 30% en tokens generados en benchmarks de codigo y herramientas.

La relevancia actual radica en que demuestra que se puede mejorar el comportamiento agentico y la concision de un MoE grande sin reentrenar sus bancos de conocimiento, y se distribuye en GGUF IQ4_NL (17,63 GB) y un paquete Strata con drafter especulativo DSpark incluido, con licencia MITNC-1.0 sobre los deltas y Apache-2.0 sobre los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped MoE): 24 capas fisicas, 48 visitas de profundidad, 128 expertos enrutados, top_k=8 |
| Parametros totales | 26B (segun model card) |
| Parametros activos | no disponible (top_k=8 sobre 128 expertos; no se indica el numero exacto de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (GGUF, 17,63 GB); Strata v1.1 SQ-15 (14,35 GB); pesos de atencion parcheados en Q8_0, controladores de bucle en F32 |
| Idiomas soportados | en (ingles) |
| Licencia | mitnc-1.0 (MIT + No Claude) para deltas, cuantizacion y evaluaciones; Apache-2.0 para los pesos base upstream |
| Formato de pesos | GGUF, safetensors (repo), Strata v1.1 (.strata) |

## Arquitectura y entrenamiento

El modelo base es un MoE con arquitectura de bucle: 24 capas fisicas que se recorren en 48 visitas de profundidad, con 128 expertos FFN enrutados y top_k=8. El ajuste Plato no reentrena los expertos, sino que modifica 216 matrices BF16 de atencion y controladores de bucle entre pasadas mediante la suma de dos adaptadores LoRA entrenados por separado: W_Plato = W_base + dW_BFCL-ToolUse + dW_Coder-Plato3Pass. La ortogonalidad entre ambos (coseno global +0,0315, mediana por tensor +0,0048, 88,2 grados) permite que se compongan sin interferencia.

El entrenamiento del adaptador Coder v2 se realizo sobre 940 tareas (443 soluciones de codigo verificadas y 221 de self-replay nativo balanceado, r=32, alpha=64, 2 epocas). La innovacion clave es la alineacion de variedad ortogonal Procrustes en 3 pasadas: se alinean las activaciones de las pasadas 1, 2 y 3 de layers[10] del modelo base con activaciones de codigo a 3 profundidades mediante una perdida coseno ponderada por valores singulares (lambda=0,15). En la ablacion controlada, el SFT plano regresaba -12 tareas en BigCodeBench + LeetCode (46,26% a 43,46%), mientras que la variante con 3-Pass Procrustes alcanzaba 47,66% (+18/428, p=0,0222; +12/200 en BigCodeBench, p=0,0169).

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling estructurado, con mejora verificada en BFCL (7 de 7 categorias iguales o mejores).
- Razonamiento multi-paso y uso de agentes, con reduccion de tokens generados (17%-30% menos en benchmarks).
- Generacion de codigo Python (BigCodeBench, LiveCodeBench v6) y Verilog/HDL (VerilogEval).
- Modo de razonamiento conciso: menos truncamientos en tareas de codigo y herramientas.
- Capacidad multilingue limitada al ingles segun la model card.
- Decodificacion especulativa mediante el drafter DSpark incluido en el paquete Strata v1.1 SQ-15.

## Casos de uso

- Atencion al cliente automatizada con agentes: el modelo gestiona conversaciones multi-turno con tool calling estructurado (80,48% en BFCL), lo que permite invocar APIs de pedidos, devoluciones y consultas de estado con menor tasa de errores de formato.
- Generacion de codigo en produccion: soporta generacion de Python y Verilog con menos tokens de salida (30,3% menos en BigCodeBench, 29,4% menos en VerilogEval), adecuado para pipelines de CI/CD donde el coste por token y la latencia importan.
- Agentes de automatizacion de tareas con multiples llamadas a herramientas: la categoria parallel_multiple de BFCL sube de 80,0% a 88,3%, lo que lo hace apto para orquestar varias APIs en paralelo.
- Asistente de desarrollo para RTL/HDL: VerilogEval en dominio fuera de distribucion alcanza 67,95% con 29,4% menos tokens, util para generacion de modulos Verilog y revision de diseno.
- Evaluacion y prototipado de agentes en local: al distribuirse en GGUF IQ4_NL (17,63 GB) y Strata SQ-15 (14,35 GB), permite probar flujos agenticos en hardware de una sola GPU sin depender de APIs externas.
- Generacion de codigo con presupuesto de tokens ajustado: la reduccion de 17%-30% en longitud de generacion lo hace adecuado para entornos con limites estrictos de contexto o coste por token.
- Razonamiento con deteccion de irrelevancia en herramientas: las categorias live_irrelevance (80,0%) e irrelevance (85,0%) permiten rechazar llamadas innecesarias en agentes de produccion.

## Benchmarks y rendimiento

Resultados verificados sobre 888 tareas emparejadas, temperatura 0,0, harness identico para base y Plato, con valores p de McNemar:

| Benchmark | Base | Plato | Delta | Tokens medios (Base a Plato) |
|---|---:|---:|---|---:|
| BFCL Full (420) | 76,90% | 80,48% | +3,58% (p=0,0275) | 236 a 195 (17,4% menos) |
| BigCodeBench medium_8k (200) | 47,00% | 47,00% | +0% (p=1,00) | 1.889 a 1.317 (30,3% menos) |
| LiveCodeBench v6 (112, OOD) | 40,18% | 42,86% | +2,68% (p=0,51) | 4.034 a 3.836 (4,9% menos) |
| VerilogEval (156, OOD) | 69,23% | 67,95% | -1,28% (p=0,84) | 1.518 a 1.072 (29,4% menos) |
| Total (888 tareas) | 64,19% | 65,99% | +1,80% (p=0,133) | 17%-30% menos |

Desglose BFCL por categoria:

| Categoria BFCL | Base | Plato | Delta |
|---|---:|---:|---:|
| live_simple (40) | 67,5% | 80,0% | +12,5% |
| parallel_multiple (60) | 80,0% | 88,3% | +8,3% |
| parallel (60) | 86,7% | 90,0% | +3,3% |
| live_irrelevance (40) | 77,5% | 80,0% | +2,5% |
| multiple (60) | 85,0% | 86,7% | +1,7% |
| live_multiple (120) | 66,7% | 67,5% | +0,8% |
| irrelevance (40) | 85,0% | 85,0% | 0,0% |

Ablacion controlada de Coder v2 (940 tareas): SFT plano 43,46% frente a 3-Pass Procrustes 47,66% (+18/428, p=0,0222).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,63 GB para el GGUF IQ4_NL y 14,35 GB para el paquete Strata SQ-15, mas overhead de contexto KV (no disponible el calculo exacto).
- GPU recomendadas: no disponible de forma explicita; por tamano de pesos, encaja en GPUs de 24 GB o superiores (RTX 4090, A6000) y en A100/H100 para mayor contexto y throughput.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) con el GGUF IQ4_NL o el paquete Strata SQ-15; en GPUs de 16 GB no cabe con los tamanos indicados.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF); el paquete Strata v1.1 requiere el runtime strata-inkling (verificado con --selfcheck); vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponible; el paquete Strata incluye drafter especulativo DSpark para acelerar la decodificacion, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Plato | 26B MoE (top_k=8) | no disponible | BFCL 80,48%; total 65,99% | MITNC-1.0 (deltas) + Apache-2.0 (base) | GGUF y Strata en HF |
| Inkling-2-Mini (base) | 26B MoE (top_k=8) | no disponible | BFCL 76,90%; total 64,19% | Apache-2.0 | HF |
| Qwen4-35B-A3B-Plato-v5 | 35B MoE (3B activos) | no disponible | BFCL 89,1% | no disponible | HF (mencionado en la model card) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el ajuste no modifica los bancos de conocimiento de los expertos, por lo que la precision factual depende del modelo base.
- Limitaciones de contexto o idioma: solo ingles; longitud de contexto no disponible.
- Restricciones de licencia: los deltas, la cuantizacion y las evaluaciones usan MITNC-1.0 (MIT + No Claude), que restringe el uso con Claude; los pesos base upstream son Apache-2.0. Verificar compatibilidad antes de uso comercial.
- Caveat de produccion: la mejora en codigo general es marginal (+0% en BigCodeBench, +2,68% en LiveCodeBench con p=0,51 no significativo) y VerilogEval empeora ligeramente (-1,28%, p=0,84). La mejora solida se concentra en tool calling y concision.
- El paquete Strata v1.1 requiere un runtime especifico (strata-inkling), lo que limita su portabilidad frente al GGUF estandar.
- El recuento de parametros del repo no esta verificado; no inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Inkling-2-Mini-Plato-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de codigo y pipeline: https://github.com/Clifford-Swartz/platos-key
- Coleccion Plato Distills: https://huggingface.co/collections/smoothovalrock/plato-token-efficient-qwen4-and-coding-distills-6b23bd1498a184edcbe58389
- Modelo relacionado Qwen4-35B-A3B-Plato-v5: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5
