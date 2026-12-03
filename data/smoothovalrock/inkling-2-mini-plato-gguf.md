# smoothovalrock/Inkling-2-Mini-Plato-GGUF

## Resumen

Inkling-2-Mini-Plato es un ajuste fino quirúrgico del modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE de 26.070 millones de parámetros con arquitectura de bucle (24 capas físicas visitadas en 48 pasadas de profundidad, 128 expertos enrutados y top_k=8). Lo desarrolla el usuario independiente smoothovalrock (repositorio Platos-Key) y se distribuye en formato GGUF cuantizado IQ4_NL, además de un pack propietario Strata con decodificador especulativo DSpark incluido.

El modelo no reentrena ni recuantiza los expertos FFN (el 99,89 % de los pesos permanece congelado). En su lugar aplica una superposición ortogonal de dos adaptadores LoRA BF16 entrenados por separado —uno de tool calling (BFCL) y otro de código con alineación de variedad 3-Pass— sobre las 216 matrices de atención y de control de bucle (0,108 % de los parámetros). El resultado es una mejora medible en tool calling (BFCL 76,90 % → 80,48 %, p = 0,0275) y una reducción del 17 % al 30 % en tokens generados, manteniendo la licencia Apache 2.0 del modelo base.

Es relevante para quienes despliegan agentes con uso de herramientas y código en producción: mejora la precisión en llamadas estructuradas y reduce coste de inferencia sin necesidad de GPU de datacenter, ya que el pack Strata cabe en 24 GB de VRAM y alcanza 100–113,6 tok/s en una AMD RX 7900 XTX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de profundidad (24 capas fisicas, 48 visitas de profundidad, 128 expertos enrutados, top_k=8) |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | no disponible (top_k=8 sobre 128 expertos, sin cifra oficial de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (GGUF, 17,63 GB); Strata SQ-15 (14,35 GB, mezcla BF16/F32/Q8_ROW); adaptadores BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (base), GGUF (IQ4_NL), Strata v1.1 (.strata), PEFT LoRA (adapters) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un MoE con arquitectura de bucle: 24 capas fisicas que se recorren hasta 48 veces en profundidad, con 128 expertos enrutados por capa y seleccion top_k=8. El ajuste Plato congela integramente los 128 expertos FFN enrutados (99,89 % de los pesos) y modifica solo 216 matrices BF16 de atencion y de controlador de bucle inter-pasada, que representan el 0,108 % de los parametros. La actualizacion se formula como W_Plato = W_base + ΔW_BFCL-ToolUse + ΔW_Coder-Plato3Pass, donde ambos adaptadores ocupan subespacios casi ortogonales (coseno de Frobenius global +0,0315, mediana por tensor +0,0048, 88,2°), lo que permite componerlos sin interferencia.

El adaptador de tool calling se entrena con r=16 sobre tareas BFCL; el de codigo usa r=32, alpha=64, 2 epocas y una innovacion denominada 3-Pass Orthogonal Procrustes manifold alignment, que alinea las activaciones de las pasadas 1/2/3 de las capas[10] del modelo base con activaciones de codigo a 3 niveles de profundidad mediante una perdida coseno ponderada por valores singulares (λ = 0,15). En la ablacion controlada de 940 tareas, el SFT plano degradaba BigCodeBench + LeetCode de 46,26 % a 43,46 %, mientras que la alineacion 3-Pass lo elevaba a 47,66 % (+18/428, p = 0,0222). No se especifican en la informacion disponible el numero de tokens de entrenamiento del modelo base ni la composicion de su dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento implicito en las pasadas de bucle.
- Tool calling y function calling estructurado: mejora verificada en las 7 categorias BFCL (live_simple +12,5 %, parallel_multiple +8,3 %, parallel +3,3 %, live_irrelevance +2,5 %, multiple +1,7 %, live_multiple +0,8 %, irrelevance sin cambio).
- Generacion de codigo Python (BigCodeBench medium_8k, LiveCodeBench v6) y Verilog/HDL (VerilogEval).
- Razonamiento multi-paso y agentes: el modelo base soporta bucles de profundidad que permiten razonamiento iterativo; el ajuste reduce truncamientos en tareas largas.
- Razonamiento conciso: 17 %–30 % menos tokens generados en los benchmarks evaluados, con menos truncamientos (9 menos en LiveCodeBench, 14 menos en VerilogEval).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Agentes de tool calling en produccion: el ajuste sube BFCL de 76,90 % a 80,48 % (p = 0,0275) y reduce tokens por respuesta un 17,4 %, lo que abarata cada turno de agente y mejora la fiabilidad de las llamadas estructuradas en las 7 categorias evaluadas.
- Asistentes de codigo en IDE o CI/CD: con BigCodeBench medium_8k al 47,00 % y LiveCodeBench v6 al 42,86 %, es adecuado para autocompletado y generacion de funciones Python con 30,3 % menos tokens, lo que reduce latencia y coste por peticion.
- Generacion de RTL/Verilog: VerilogEval al 67,95 % con 29,4 % menos tokens y 14 truncamientos menos, util para pipelines de sintesis y validacion de hardware asistidos por LLM.
- Despliegue en estacion de trabajo con GPU consumer: el pack Strata SQ-15 (14,35 GB) cabe en 24 GB de VRAM con ~6 GiB de margen y rinde 100–113,6 tok/s en RX 7900 XTX, valido para prototipado local de agentes sin cloud.
- Servicio de inferencia de bajo coste: la cuantizacion IQ4_NL (17,63 GB) con atencion a Q8_0 y controladores a F32 preserva los expertos intactos, permitiendo servir el modelo en una sola GPU de 24 GB o en dos de 16 GB.
- Evaluacion y reproducibilidad de adaptadores: los scripts patch_inkling_gguf.py y patch_inkling_strata.py aplican los LoRA en CPU en 15–20 s sin recuantizar expertos, util para equipos que quieran componer sus propios adaptadores sobre el modelo base.
- Fine-tuning selectivo sobre modelo congelado: la metodologia de superposicion ortogonal sirve de referencia para anadir capacidades (tool use, codigo) a MoE grandes sin reentrenar los bancos de expertos.

## Benchmarks y rendimiento

Resultados verificados sobre 888 tareas emparejadas, temperatura 0,0, mismo harness para base y Plato, con valores p de McNemar exactos.

| Benchmark | Tipo | Base | Plato | Delta (McNemar) | Tokens medios (base → Plato) |
|---|---|---:|---:|---|---:|
| BFCL Full (420) | Tool use held-out | 323/420 (76,90 %) | 338/420 (80,48 %) | +15 (+3,58 %, p = 0,0275) | 236 → 195 (17,4 % menos) |
| BigCodeBench medium_8k (200) | Python held-out | 94/200 (47,00 %) | 94/200 (47,00 %) | +0 (p = 1,00) | 1.889 → 1.317 (30,3 % menos) |
| LiveCodeBench v6 (112) | 100 % OOD (2025 stdin) | 45/112 (40,18 %) | 48/112 (42,86 %) | +3 (+2,68 %, p = 0,51) | 4.034 → 3.836 (4,9 % menos) |
| VerilogEval (156) | 100 % OOD (RTL/HDL) | 108/156 (69,23 %) | 106/156 (67,95 %) | −2 (−1,28 %, p = 0,84) | 1.518 → 1.072 (29,4 % menos) |
| Total (888) | Combinado | 570/888 (64,19 %) | 586/888 (65,99 %) | +16 (+1,80 %, p = 0,133) | 17 %–30 % menos |

Desglose BFCL por categoria:

| Categoria BFCL | Base | Plato | Delta |
|---|---:|---:|---:|
| live_simple (40) | 67,5 % | 80,0 % | +12,5 % |
| parallel_multiple (60) | 80,0 % | 88,3 % | +8,3 % |
| parallel (60) | 86,7 % | 90,0 % | +3,3 % |
| live_irrelevance (40) | 77,5 % | 80,0 % | +2,5 % |
| multiple (60) | 85,0 % | 86,7 % | +1,7 % |
| live_multiple (120) | 66,7 % | 67,5 % | +0,8 % |
| irrelevance (40) | 85,0 % | 85,0 % | 0,0 % |

Ablacion de codigo controlada (940 tareas, r=32, alpha=64, 2 epocas): SFT plano 43,46 % frente a 3-Pass Plato 47,66 % (+18/428, p = 0,0222; +12/200 en BigCodeBench, p = 0,0169).

## Requisitos de hardware

- VRAM estimada: IQ4_NL GGUF 17,63 GB, requiere ~18–20 GB de VRAM con overhead de contexto; Strata SQ-15 14,35 GB, cabe en 24 GB con ~6 GiB de margen.
- GPU recomendadas: AMD RX 7900 XTX (24 GB, medida a 100–113,6 tok/s con DSpark); NVIDIA RTX 4090 (24 GB) y RTX 3090 (24 GB) por encajar el pack Strata; A100/H100 para mayor contexto y concurrencia.
- Cabe en GPU consumer de 24 GB (RX 7900 XTX, RTX 4090, RTX 3090); para 16 GB seria necesario cuantizar mas agresivamente los expertos, lo que el autor no ha validado.
- Opciones de despliegue: el autor proporciona el runtime strata-inkling (selfcheck y verify-hash) para el pack .strata; el GGUF IQ4_NL es compatible con el ecosistema GGUF habitual, aunque la informacion no confirma pruebas con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: 100–113,6 tok/s en RX 7900 XTX con el drafter especulativo DSpark, el 97 % del throughput del base; no se dispone de cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento tool use | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Plato | 26,07 B (MoE, 128 expertos, top_k=8) | no disponible | BFCL 80,48 % | Apache 2.0 | GGUF IQ4_NL, Strata, LoRA |
| thinkingmachines/Inkling-2-Mini (base) | 26,07 B (MoE) | no disponible | BFCL 76,90 % | Apache 2.0 | Safetensors, GGUF |
| Alternativas de 20–30 B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos alternativos de la misma categoria, por lo que la comparativa cuantitativa con terceros queda como no disponible.

## Limitaciones y advertencias

- La mejora en precision de codigo Python general es marginal: +0 % en BigCodeBench y +2,7 % en LiveCodeBench OOD; el ajuste afina atencion y enrutado de bucle, no reescribe los bancos de conocimiento de los expertos congelados.
- VerilogEval empeora ligeramente (−1,28 %, p = 0,84), aunque con 29,4 % menos tokens y 14 truncamientos menos; el resultado no es estadisticamente significativo.
- El delta global de 888 tareas (+1,80 %, p = 0,133) no alcanza significacion estadistica; solo BFCL Full la alcanza (p = 0,0275).
- Solo soporta ingles segun la model card; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente al modelo base no cuantificado en la informacion disponible; no se han publicado evaluaciones de sesgo.
- El pack Strata usa un formato propietario (.strata) y un runtime especifico (strata-inkling); fuera de ese runtime no hay garantia de compatibilidad.
- El throughput de 100–113,6 tok/s esta medido unicamente en AMD RX 7900 XTX; no hay datos para NVIDIA ni para despliegues multi-usuario.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los adaptadores deben conservar la atribucion correspondiente.
- La longitud de contexto no se documenta, lo que impide garantizar conversaciones multi-turno largas o repositorios extensos.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Inkling-2-Mini-Plato-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de codigo y scripts de reproducibilidad: https://github.com/Clifford-Swartz/platos-key
