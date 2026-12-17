# smoothovalrock/Inkling-2-Mini-Plato-GGUF

## Resumen

Inkling-2-Mini-Plato es un ajuste fino y cuantización del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario smoothovalrock bajo el proyecto Plato (repositorio platos-key). El modelo base es un MoE con arquitectura de bucle (looping) de 26 000 millones de parámetros, 24 capas físicas visitadas en 48 pasos de profundidad, 128 expertos enrutados y top_k=8. Plato no reentrena ni perturba los expertos FFN (el 99,89 % de los pesos): aplica dos LoRA BF16 sobre las 216 matrices de atención y controladores de bucle (el 0,108 % de los parámetros), combinadas mediante superposición ortogonal.

El objetivo es mejorar el uso de herramientas (tool calling, evaluado con BFCL) y reducir la verbosidad en tareas de código, manteniendo el resto del modelo congelado. Según la model card, el resultado es un incremento de +3,58 puntos en BFCL (76,90 % a 80,48 %, p=0,0275) y una reducción del 17 % al 30 % en tokens generados, con cambios mínimos en precisión de código puro. Se distribuye como GGUF cuantizado en IQ4_NL (17,63 GB) y como paquete Strata con un borrador especulativo DSpark, pensado para inferencia local en GPU de 24 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped Transformer): 24 capas físicas, 48 visitas de profundidad, 128 expertos enrutados, top_k=8 |
| Parámetros totales | 26 000 millones (según la model card del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_NL (GGUF, 17,63 GB); Strata v1.1 SQ-15 (14,35 GB); atención en Q8_0, controladores de bucle en F32, expertos enrutados en IQ4_NL |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, Strata v1.1, safetensors (adaptadores LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea un Transformer MoE con mecanismo de bucle: 24 capas físicas que se recorren en 48 visitas de profundidad, con 128 expertos FFN enrutados y top_k=8. Plato congela el 99,89 % de los pesos (todos los expertos) y entrena dos adaptadores LoRA BF16 independientes sobre las 216 matrices de atención y controladores de bucle (0,108 % de los parámetros): uno orientado a tool calling (BFCL, r=16) y otro a código (Coder-Plato3Pass, r=32, alpha=64, 2 épocas). La combinación se hace por superposición ortogonal: W_Plato = W_base + ΔW_BFCL-ToolUse + ΔW_Coder-Plato3Pass, con un coseno de Frobenius global entre ambos deltas de +0,0315 (mediana por tensor +0,0048, 88,2°), lo que evita interferencias.

El adaptador de código incorpora alineación de manifold mediante Procrustes ortogonal en 3 pasos: alinea las activaciones de las capas 10 en los pases 1, 2 y 3 del modelo base con activaciones de código a 3 profundidades, usando pérdida coseno ponderada por valores singulares (λ=0,15). En la ablación controlada de 940 tareas, el SFT plano degradaba BigCodeBench + LeetCode en 12 tareas (46,26 % a 43,46 %), mientras que el Plato de 3 pasos lo recuperaba hasta 47,66 % (+18/428, p=0,0222). No se dispone de datos sobre el número de tokens de entrenamiento del modelo base ni sobre el uso de RLHF/DPO.

## Capacidades

- Generación de texto en inglés con razonamiento y salida concisa (reducción del 17 % al 30 % en tokens generados frente al base).
- Uso de herramientas y function calling estructurado: BFCL 80,48 % en el conjunto completo de 420 tareas, con mejora o igualdad en las 7 categorías evaluadas (live_simple 80,0 %, parallel_multiple 88,3 %, parallel 90,0 %, irrelevance 85,0 %).
- Generación de código Python: BigCodeBench medium_8k 47,00 % (sin cambio frente al base), LiveCodeBench v6 42,86 % (+2,68 puntos).
- Generación de Verilog/RTL: VerilogEval 67,95 % (-1,28 puntos frente al base, con 29,4 % menos tokens).
- Razonamiento multi-paso y agentes: el ajuste refuerza el enrutamiento de atención y bucle, no los bancos de conocimiento de los expertos.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Agentes de tool calling en producción: el modelo alcanza 80,48 % en BFCL con 17,4 % menos tokens que el base, lo que reduce coste y latencia en pipelines de llamadas a funciones encadenadas.
- Asistentes de código en IDE o CI/CD: con 47,00 % en BigCodeBench y 42,86 % en LiveCodeBench v6, es adecuado para autocompletado, generación de tests y revisión de parches en Python, aunque no para tareas de razonamiento algorítmico complejo.
- Generación de RTL/Verilog: 67,95 % en VerilogEval con 29,4 % menos tokens y 14 truncamientos menos que el base, útil para prototipado de módulos HDL en entornos con presupuesto de tokens ajustado.
- Despliegue local en estación de trabajo: el paquete Strata SQ-15 (14,35 GB) cabe en 24 GB de VRAM con unos 6 GiB de margen y alcanza 100-113,6 tok/s en una AMD RX 7900 XTX gracias al borrador especulativo DSpark incluido.
- Enrutamiento de consultas y detección de irrelevancia: las categorías irrelevance (85,0 %) y live_irrelevance (80,0 %) permiten usarlo como clasificador previo para decidir si una petición requiere herramienta o debe rechazarse.
- Evaluación comparativa de adaptadores: el repositorio incluye el LoRA BFCL armA_sft (r=16) y scripts de reproducibilidad en platos-key, útil para investigar composición ortogonal de adaptadores sobre MoE congelados.
- Servicio de texto general en inglés con latencia baja: la reducción de tokens y el borrador especulativo lo hacen apto para chat conversacional de un solo idioma con presupuesto de contexto moderado.

## Benchmarks y rendimiento

Evaluaciones pareadas sobre 888 tareas, temperatura 0,0, mismo harness para base y Plato, con valores p de McNemar exactos.

| Benchmark | Tareas | Base | Plato | Delta | Tokens medios (base → Plato) |
|---|---:|---:|---:|---|---|
| BFCL Full (held-out tool use) | 420 | 76,90 % (323/420) | 80,48 % (338/420) | +3,58 % (p=0,0275) | 236 → 195 (-17,4 %) |
| BigCodeBench medium_8k | 200 | 47,00 % (94/200) | 47,00 % (94/200) | 0 % (p=1,00) | 1 889 → 1 317 (-30,3 %) |
| LiveCodeBench v6 (OOD) | 112 | 40,18 % (45/112) | 42,86 % (48/112) | +2,68 % (p=0,51) | 4 034 → 3 836 (-4,9 %) |
| VerilogEval (OOD) | 156 | 69,23 % (108/156) | 67,95 % (106/156) | -1,28 % (p=0,84) | 1 518 → 1 072 (-29,4 %) |
| Total combinado | 888 | 64,19 % (570/888) | 65,99 % (586/888) | +1,80 % (p=0,133) | -17 % a -30 % |

Desglose BFCL por categoría (base → Plato): live_simple 67,5 % → 80,0 %; parallel_multiple 80,0 % → 88,3 %; parallel 86,7 % → 90,0 %; live_irrelevance 77,5 % → 80,0 %; multiple 85,0 % → 86,7 %; live_multiple 66,7 % → 67,5 %; irrelevance 85,0 % → 85,0 %.

Ablación de código (940 tareas, 443 soluciones verificadas + 221 de autorreproducción): SFT plano 43,46 % frente a Plato 3 pasos 47,66 % (+18/428, p=0,0222; +12/200 en BigCodeBench, p=0,0169).

## Requisitos de hardware

- VRAM estimada: 17,63 GB para el GGUF IQ4_NL; 14,35 GB para el paquete Strata SQ-15 (cabe en 24 GB con unos 6 GiB de margen).
- GPU recomendadas: AMD RX 7900 XTX (24 GB) medida a 100-113,6 tok/s con DSpark; cualquier GPU con 24 GB o más, como RTX 4090, RTX 3090, A10G o L4 con holgura limitada.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB; no en tarjetas de 8-16 GB con la cuantización principal.
- Opciones de despliegue: llama.cpp/GGUF para el archivo IQ4_NL; runtime Strata (strata-inkling) para el paquete SQ-15 con verificación de hash; vLLM, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: 100-113,6 tok/s en RX 7900 XTX con el paquete SQ-15 y DSpark (97 % del throughput del base); no hay datos para el GGUF IQ4_NL ni para otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Plato | 26B MoE (base), adaptadores 0,108 % | no disponible | 80,48 % | apache-2.0 | GGUF, Strata, LoRA en HF |
| thinkingmachines/Inkling-2-Mini (base) | 26B MoE | no disponible | 76,90 % | no disponible en la información | HF |
| Qwen4-35B-A3B-Plato-v5 (mismo autor) | 35B MoE, 3B activos | no disponible | 89,1 % | no disponible en la información | HF |

No se han publicado comparativas con otros modelos de la misma categoría en la información disponible; la única referencia directa es el modelo base y el otro ajuste del mismo autor.

## Limitaciones y advertencias

- Solo inglés: la model card declara language: en, sin cobertura multilingüe verificada.
- El ajuste no mejora la precisión de código Python puro (BigCodeBench sin cambios, LiveCodeBench +2,68 puntos con p=0,51, no significativo) porque el 99,89 % de los pesos permanece congelado.
- VerilogEval empeora ligeramente (-1,28 puntos, p=0,84) aunque con menos tokens y truncamientos.
- La mejora global combinada (+1,80 %, p=0,133) no alcanza significación estadística; solo BFCL la alcanza de forma individual.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo es de generación de texto sin verificación factual documentada.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en conversaciones largas.
- La licencia apache-2.0 del ajuste no aclara la licencia del modelo base thinkingmachines/Inkling-2-Mini, que no figura en la información proporcionada; conviene verificarla antes de uso comercial.
- El paquete Strata depende de un runtime específico (strata-inkling) y de verificación SHA-256; el GGUF IQ4_NL es la opción portable.
- Solo 600 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios reducido y poca validación externa.
- La model card incluye afirmaciones de marketing del propio autor (por ejemplo, comparaciones con Qwen4-35B-A3B-Plato-v5) sin verificación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smoothovalrock/Inkling-2-Mini-Plato-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección Plato Distills: https://huggingface.co/collections/smoothovalrock/plato-token-efficient-qwen4-and-coding-distills-6b23bd1498a184edcbe58389
- Repositorio de código y reproducibilidad: https://github.com/Clifford-Swartz/platos-key
- Modelo relacionado del mismo autor: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5
