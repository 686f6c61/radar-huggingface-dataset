# smoothovalrock/Inkling-2-Mini-Plato-GGUF

## Resumen

Inkling-2-Mini-Plato (en formato GGUF `IQ4_NL`) es una cuantización con adaptadores LoRA quirúrgicos en BF16 derivada de `thinkingmachines/Inkling-2-Mini`, un modelo MoE con bucle de 26B de parámetros (24 capas físicas, 48 visitas de profundidad en bucle, 128 expertos enrutados con `top_k=8`). El trabajo lo firma Clifford Swartz bajo el identificador `smoothovalrock`, con el código y los scripts de reproducibilidad publicados en el repositorio `github.com/Clifford-Swartz/platos-key`.

La propuesta técnica no es una cuantización convencional: en lugar de reentrenar o alterar los 128 expertos FFN enrutados (que concentran el 99,89% de los pesos), Plato modifica únicamente 216 matrices BF16 de atención y de control del bucle inter-pase (el 0,108% de los parámetros) mediante la superposición ortogonal de dos adaptadores entrenados de forma independiente: uno orientado a tool calling (BFCL) y otro a código con alineación de manifold de tres pasadas (Procrustes ortogonal). El resultado agregado en 888 tareas emparejadas es un 80,48% en BFCL (frente al 76,90% de la base, p=0,0275) y una reducción de tokens generados del 17% al 30% en varios benchmarks.

Es relevante ahora porque demuestra una vía de bajo coste para especializar modelos MoE grandes sin degradar los bancos de conocimiento de los expertos congelados, y porque el artefacto resultante se distribuye directamente en GGUF `IQ4_NL` (17,63 GB) listo para llama-server, Ollama y LM Studio en entornos de 24 GB de VRAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped MoE): 24 capas físicas, 48 visitas de profundidad, 128 expertos enrutados, `top_k=8` |
| Parámetros totales | 26B (según la model card) |
| Parámetros activos | No disponible |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecución oficial (`-c 32768`) |
| Tipos de cuantización | GGUF `IQ4_NL` (atención parcheada a `Q8_0`, controladores de bucle a `F32`, expertos enrutados `IQ4_NL`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `LicenseRef-MITNC-1.0` (MIT + No Claude) para deltas, cuantización, RL y evaluaciones; pesos base upstream bajo Apache-2.0 |
| Formato de pesos | GGUF (`Inkling-2-Mini-Plato-IQ4_NL.gguf`, 17,63 GB) + `.parts.json`; safetensors en los repositorios de adaptadores |

## Arquitectura y entrenamiento

El modelo base es un MoE con bucle en profundidad: 24 capas físicas que se recorren hasta 48 veces, con 128 expertos FFN enrutados y `top_k=8`. Sobre esa base, el trabajo de Plato congela la totalidad de los expertos (99,89% de los pesos) y entrena dos adaptadores LoRA (`r=32, alpha=64, 2 épocas`) dirigidos exclusivamente a las 216 matrices BF16 de atención y controlador del bucle. La combinación se expresa como `W_Plato = W_base + ΔW_BFCL-ToolUse + ΔW_Coder-Plato3Pass`, y la model card reporta que ambos deltas ocupan subespacios casi ortogonales (coseno de Frobenius global `+0,0315`, mediana por tensor `+0,0048`, ángulo de 88,2°), de modo que componen sin interferencia apreciable.

En la ablación controlada del adaptador Coder v2 (940 tareas: 443 soluciones de código verificadas y 221 de auto-replay nativo balanceado), el SFT plano retrocedió 12 tareas en BigCodeBench + LeetCode (`46,26% → 43,46%`), mientras que la variante con alineación de manifold de tres pasadas (Procrustes ortogonal, alineando `layers[10]` de los pases 1/2/3 a activaciones de código de profundidad 3, con pérdida coseno ponderada por valores singulares y `λ = 0,15`) alcanzó el `47,66%` (+18/428, p=0,0222 sobre SFT plano; +12/200 en BigCodeBench, p=0,0169). No se reporta la composición del dataset de pretraining ni el detalle de RLHF/DPO del modelo base en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de chat y plantilla Jinja (`--jinja`).
- Tool calling estructurado y function calling en modo simple, paralelo y múltiple, evaluado en las 7 categorías de BFCL.
- Gestión de irrelevancia de herramientas (`live_irrelevance`, `irrelevance`), es decir, detección de peticiones que no requieren llamada a función.
- Generación de código Python y RTL/Verilog, evaluada en BigCodeBench, LiveCodeBench v6 y VerilogEval.
- Reducción de verbosidad en razonamiento y respuestas largas (17%–30% menos tokens en tres de los cuatro benchmarks).
- Compatibilidad de despliegue con LM Studio, Ollama y llama.cpp/llama-server.
- Razonamiento multi-paso con cadenas cortas; no se documenta un modo de pensamiento explícito.

## Casos de uso

- Agentes de tool calling en producción: integración con APIs vía llama-server usando la plantilla Jinja y el formato de función estándar, con un 80,48% en BFCL y menos tokens por traza (195 de media frente a 236), lo que reduce el coste por llamada y el riesgo de truncado.
- Asistentes IDE locales en máquinas de 24 GB: el GGUF `IQ4_NL` de 17,63 GB hasta 32K de contexto entra en una RTX 4090 con cuantización, y su soporte de código Python lo hace adecuado para autocompletado y refactorización combinado con edición parcial.
- Generación de HDL y Verilog para diseño de RTL: el modelo obtiene un 67,95% en VerilogEval con 29,4% menos tokens generados y 14 truncados menos que la base, lo que lo hace práctico para tareas de puerto de módulos y testbenches con presupuesto de tokens acotado.
- Pipelines de integración continua con verificación AST: los resultados de BigCodeBench están gradados por AST, por lo que el modelo puede ejecutarse en bucles de generación-verificación automáticos en CI sin revisión humana intermedia en tareas de bajo riesgo.
- Servicio multi-cliente en Ollama: `ollama run hf.co/smoothovalrock/Inkling-2-Mini-Plato-GGUF:IQ4_NL` permite entornos de desarrollador individuales con contexto de 32K, útil para asistentes de documentación y búsqueda en repositorios pequeños.
- Router de intenciones y clasificación de llamadas: las categorías de irrelevancia mejoradas (`76,9% → 80,5%` en el agregado de BFCL) permiten usarlo como primera etapa de un orquestador que decide si una consulta necesita herramienta o respuesta directa.
- Evaluación comparativa de técnicas de ajuste: sirve como caso de estudio reproducible (con `results/` y scripts en el repositorio) para investigadores que miden el efecto de adaptadores ortogonales sobre adaptadores LoRA estándar.

## Benchmarks y rendimiento

Evaluaciones emparejadas sobre 888 tareas deterministas, `temperature=0.0`, harness idénticos y p-valores de McNemar exactos:

| Benchmark | Tipo de split | Inkling-2-Mini (base) | Inkling-2-Mini-Plato | Delta (McNemar) | Tokens medios (base → Plato) |
|---|---|---:|---:|---|---:|
| BFCL Full (420) | Held-out tool use | 323/420 (76,90%) | 338/420 (80,48%) | +15 (+3,58%, p=0,0275) | 236 → 195 (17,4% menos) |
| BigCodeBench `medium_8k` (200) | Held-out Python | 94/200 (47,00%) | 94/200 (47,00%) | 0 (+13/-13, p=1,00) | 1.889 → 1.317 (30,3% menos) |
| LiveCodeBench v6 (112) | 100% OOD (2025 stdin) | 45/112 (40,18%) | 48/112 (42,86%) | +3 (+2,68%, p=0,51) | 4.034 → 3.836 (4,9% menos) |
| VerilogEval (156) | 100% OOD (RTL/HDL) | 108/156 (69,23%) | 106/156 (67,95%) | -2 (-1,28%, p=0,84) | 1.518 → 1.072 (29,4% menos) |
| Total (888 tareas) | Combinado | 570/888 (64,19%) | 586/888 (65,99%) | +16 (+1,80%, p=0,133) | 17%–30% menos |

Desglose BFCL por categoría (7/7 iguales o mejores):

| Categoría BFCL | Base | Plato | Delta |
|---|---:|---:|---:|
| `live_simple` (40) | 67,5% | 80,0% | +12,5% |
| `parallel_multiple` (60) | 80,0% | 88,3% | +8,3% |
| `parallel` (60) | 86,7% | 90,0% | +3,3% |
| `live_irrelevance` (40) | 77,5% | 80,0% | +2,5% |
| `multiple` (60) | 85,0% | 86,7% | +1,7% |
| `live_multiple` (120) | 66,7% | 67,5% | +0,8% |
| `irrelevance` (40) | 85,0% | 85,0% | 0,0% |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF `IQ4_NL` ocupa 17,63 GB en disco, por lo que la inferencia completa en GPU requiere aproximadamente 18–20 GB de VRAM considerando el contexto de 32K.
- GPU recomendadas: RTX 4090 (24 GB) en el límite ajustado con `-ngl 999`; A100 40/80 GB y H100 para contextos largos o lotes concurrentes.
- Cabe en consumer GPU: sí en tarjetas de 24 GB; en equipos de 16 GB no cabe el modelo completo y habría que hacer offload parcial a CPU, con la penalización de velocidad correspondiente.
- Opciones de despliegue: `llama-server` con `-ngl 999 -fa on --jinja` (flash attention activada), Ollama (`ollama run hf.co/...:IQ4_NL`) y LM Studio (`lms get`). No se documenta soporte de vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponible. La model card reporta el aviso de talón de cuantización (`48` tensores de expertos) y una nota de que el recuento de parámetros no está verificado, pero no incluye cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Plato (este) | 26B MoE | 32K (ejemplo oficial) | 80,48% | MITNC-1.0 (deltas) + Apache-2.0 (base) | GGUF, LoRA, HF |
| Inkling-2-Mini (base) | 26B MoE | no disponible | 76,90% | Apache-2.0 | Safetensors, HF |
| Qwen4-35B-A3B-Plato-v5 | 35B MoE (3B activos) | no disponible | 89,1% | MITNC-1.0 (deltas) | GGUF, HF |
| Modelos comparables de 26B MoE abiertos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otras familias abiertas de la misma categoría (Mixtral, Qwen-MoE clásicos, DeepSeek-MoE) no está cubierta por la información proporcionada y no se han inventado cifras.

## Limitaciones y advertencias

- La mejora de precisión en código es marginal: +0% en BigCodeBench, +1,28% de retroceso en VerilogEval y p-valores no significativos en LiveCodeBench (p=0,51) e insignificantes en el agregado (p=0,133). Solo BFCL alcanza significancia estadística.
- Los expertos FFN congelados limitan el alcance: el adaptador afina enrutamiento de atención y del bucle, no los bancos de conocimiento; esperar mejoras sustanciales en tareas de dominio es un error de uso.
- Riesgo de alucinación no cuantificado: no se reportan evaluaciones de fidelidad, calibración ni tasa de alucinación en la model card.
- Idiomas: solo inglés (`en`); no se documenta rendimiento multilingüe.
- Licencia: el uso comercial debe cumplir `LicenseRef-MITNC-1.0` (MIT + No Claude) para los deltas y Apache-2.0 para los pesos base; los deltas y derivados quedan sujetos a la restricción del término "No Claude". No es una licencia MIT pura.
- El recuento de parámetros de la tarjeta Hugging Face está marcado como no verificado, y la model card indica que no debe inferirse tamaño de pesos ni VRAM a partir de él; las cifras de VRAM de esta ficha son estimaciones basadas en el tamaño del archivo GGUF.
- Artefacto `IQ4_NL`: la cuantización de los 48 tensores de expertos enrutados introduce pérdida frente a BF16, no cuantificada de forma aislada en la información disponible.
- No hay cifras de latencia ni throughput; en despliegues de producción con SLA de respuesta habría que medir antes de comprometer el servicio.

## Enlaces

- Repositorio del modelo: https://huggingface.co/smoothovalrock/Inkling-2-Mini-Plato-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Código y scripts de reproducibilidad: https://github.com/Clifford-Swartz/platos-key
- Colección Plato Distills: https://huggingface.co/collections/smoothovalrock/plato-token-efficient-qwen4-and-coding-distills-6b23bd1498a184edcbe58389
- Modelo hermano `Qwen4-35B-A3B-Plato-v5`: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5
- Licencia: archivo `LICENSE` en el repositorio del modelo
