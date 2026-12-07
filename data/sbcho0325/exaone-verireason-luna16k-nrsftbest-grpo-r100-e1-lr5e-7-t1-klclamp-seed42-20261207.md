# sbcho0325/exaone-verireason-luna16k-nrsftbest-grpo-r100-e1-lr5e-7-t1-klclamp-seed42-20261207

## Resumen

ExaOne VeriReason Luna16K NR-SFT + GRPO es un adaptador LoRA (no un modelo completo) construido sobre LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct, especializado en generacion y razonamiento de codigo Verilog y tareas de diseno RTL. Lo desarrolla el usuario sbcho0325 y se publica como un adaptador PEFT que debe combinarse en dos fases: primero el adaptador SFT (sbcho0325/exaone-verireason-luna16k-noreasoning-lora-sft-r100-e5-lr2e-5-seed42-20261128) y despues este adaptador GRPO, ambos fusionados sobre el backbone EXAONE 3.5 7.8B en la revision 553ea250.

El interes tecnico esta en el pipeline de entrenamiento: SFT sobre 12.859 problemas etiquetados del conjunto VeriReason Luna-16K seguido de un refinamiento con GRPO (Group Relative Policy Optimization) usando recompensas funcionales de Verilog y de formato, con un esquema de KL acotado ("bounded k3") y parada diagnostica ante gradientes no finitos. El resultado reportado es un pass funcional de 497/1608 (0,309) en el test Luna y una retencion media del 98,87 % respecto al modelo base en capacidades generales (IFEval, GSM8K, HumanEval+, NQ, KMMLU-Pro).

Es relevante para quienes trabajan en generacion de codigo HDL asistida por IA: demuestra que un ajuste fino con RL sobre un modelo de 7.8B puede mejorar la correccion funcional en Verilog sin degradar de forma apreciable las capacidades generales del backbone. No obstante, es un artefacto de investigacion con cero descargas, sin licencia declarada y con instrucciones de carga muy especificas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone EXAONE-3.5-7.8B-Instruct) + adaptador LoRA (PEFT) |
| Parametros totales | 7.800 millones en el backbone; el adaptador LoRA ocupa 0,7 GB en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens de entrenamiento (max_length); contexto nativo del backbone no disponible en la informacion |
| Tipos de cuantizacion | no disponible (pesos del adaptador en BF16; cuantizacion del modelo fusionado no especificada) |
| Idiomas soportados | no disponible (el backbone EXAONE 3.5 soporta coreano e ingles; el adaptador esta orientado a codigo Verilog) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El backbone es EXAONE-3.5-7.8B-Instruct, un transformer decoder-only de 7.800 millones de parametros. Sobre el se aplica un adaptador LoRA con r=64, alpha=128, dropout=0,05 y aplicado a todas las capas lineales. El entrenamiento se hizo en BF16 con AdamW fused, weight_decay=0,01, epsilon=1e-6, max_grad_norm=0,5, learning rate constante de 5e-7, batch global de 16 (1 por dispositivo x 2 GPU x acumulacion 8), semilla 42, max_length=4096 y max_completion_length=2048, con gradient checkpointing y vLLM en modo colocate (TP1, utilizacion de memoria 0,3).

La fase GRPO uso el conjunto VeriReason Luna-16K (12.859 problemas, SHA256 ef6a35c2...), 1 epoca y checkpoint final 6429 (sin seleccion por validacion). El esquema de recompensas combina recompensa funcional de Verilog y recompensa de formato, identico al de la comparacion R/NR. El KL esta acotado con k3: u = clamp(ref_logp - policy_logp, -20, 20) y KL = clamp(exp(u) - u - 1, -10, 10); beta=0,04, temperatura 1,0, grupo G=8. Cualquier gradiente no finito o logprob de muestreo None/NaN/Inf provoca una parada diagnostica. El adaptador GRPO debe fusionarse despues del adaptador SFT; el backbone de adapter_config.json no contiene los pesos SFT.

## Capacidades

- Generacion de codigo Verilog y tareas de diseno RTL (especificacion a RTL, completado de modulos, localizacion de errores).
- Razonamiento funcional sobre especificaciones de hardware (evaluado en verilog-eval-v2-spec y complete).
- Razonamiento general y matematicas heredados del backbone (GSM8K 0,890; HumanEval+ pass@1 0,768 en la evaluacion de retencion).
- Generacion de codigo Python (HumanEval+) con retencion del 99,21 % respecto al vanilla.
- Seguimiento de instrucciones estricto (IFEval prompt strict 0,773, retencion 98,13 %).
- Conocimiento general y multilingue coreano (NQ 0,237; KMMLU-Pro 0,391).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de modulos Verilog a partir de especificaciones en lenguaje natural: el modelo traduce descripciones funcionales a RTL, evaluado con verilog-eval-v2-spec (0,429), adecuado para prototipado rapido de bloques.
- Completado de codigo RTL en editores: con contexto de 4096 tokens puede recibir un modulo parcial y completar puertos, logica secuencial y temporizacion, util para acelerar el desarrollo de testbenches y modulos auxiliares.
- Localizacion de errores en disenos RTL: la tarea location-is-key (0,371) mide la capacidad de senalar lineas problematicas, aplicable a revisiones automatizadas de pull requests de HDL.
- Generacion de codigo Python para scripts de verificacion y flujos EDA: mantiene HumanEval+ en 0,768, por lo que sirve para automatizar scripts de simulacion, sintesis y analisis de resultados.
- Asistente de documentacion tecnica de hardware: con retencion del 98 % en IFEval puede redactar especificaciones, comentarios y guias de integracion a partir de descripciones de modulos.
- Evaluacion comparativa de tecnicas de RL para codigo: el adaptador sirve como referencia reproducible (semilla, hiperparametros y SHA256 documentados) en experimentos de GRPO sobre modelos de 7-8B.
- Razonamiento matematico aplicado a calculo de temporizacion y recursos: GSM8K en 0,890 permite resolver calculos de latencia, areas y presupuestos de reloj en disenos digitales.

## Benchmarks y rendimiento

Evaluacion sobre Luna test1608, prompt de sistema comun think/answer, greedy T0, max_new_tokens 2048.

| Benchmark | Resultado |
|---|---|
| Pass funcional (Luna test1608) | 497/1608 = 0,3091 |
| Transfer weighted score | 0,3563 |
| verilog-eval-v2-spec | 0,4295 |
| rtllm-v2 | 0,4400 |
| archxbench | 0,1831 |
| rtlbench | 0,2750 |
| location-is-key | 0,3711 |
| verilog-eval-v2-complete | 0,2821 |
| IFEval prompt strict | 0,7726 (retencion 98,13 %) |
| GSM8K | 0,8901 (retencion 99,33 %) |
| HumanEval+ pass@1 | 0,7683 (retencion 99,21 %) |
| NQ alias containment | 0,2371 (retencion 96,39 %) |
| KMMLU-Pro choice exact match | 0,3912 (retencion 101,27 %) |
| Retencion media vs vanilla | 98,87 % |

No se proporcionan resultados de MMLU ni comparaciones directas con otros adaptadores Verilog en la informacion disponible.

## Requisitos de hardware

- El adaptador solo ocupa 0,7 GB, pero requiere cargar el backbone EXAONE-3.5-7.8B completo en BF16 (aproximadamente 15,6 GB de pesos) mas el adaptador SFT y el GRPO para la fusion.
- La fusion debe hacerse en CPU en orden BF16-base/FP32-LoRA y despues mover a GPU, segun las instrucciones del autor.
- GPU recomendadas: A100 40 GB o H100 para inferencia comoda en BF16; una RTX 4090 de 24 GB puede alojar el modelo fusionado en BF16 ajustado, o en cuantizacion 8/4 bits para mayor margen.
- Despliegue: transformers + peft (obligatorio para la fusion), y una vez fusionado puede servirse con vLLM (usado en el entrenamiento con TP1 y utilizacion de memoria 0,3), TGI o llama.cpp/Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entorno: requiere trust_remote_code=True, attn_implementation="sdpa" y la revision fijada del backbone (553ea250).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (EXAONE 3.5 7.8B + SFT + GRPO) | 7,8B + LoRA | 4096 (entrenamiento) | Verilog/RTL con RL | no disponible | Hugging Face, 0 descargas |
| LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct | 7,8B | no disponible | Generalista, coreano/ingles | no disponible en esta ficha | Hugging Face, ampliamente usado |
| Adaptador SFT base (sbcho0325/...-sft-r100-e5) | 7,8B + LoRA | 4096 | Verilog/RTL con SFT | no disponible | Hugging Face |
| Modelos especializados en Verilog de 7B (p. ej. CodeV/VeriGen) | ~7B | variable | Verilog | variable | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada para una comparacion cuantitativa directa.

## Limitaciones y advertencias

- No es un modelo autonomo: es un adaptador GRPO que exige fusionar antes el adaptador SFT; aplicarlo directamente sobre el EXAONE vanilla produce resultados incorrectos.
- El autor advierte que AutoPeftModel no debe usarse como cargador independiente; hay que seguir el orden de fusion documentado.
- Los repositorios SFT pueden requerir acceso de lectura separado; no se suben pesos base, optimizador, scheduler, estado RNG ni sampler.
- Licencia no declarada: no hay garantia de uso comercial; hay que verificar la licencia del backbone EXAONE 3.5 antes de cualquier despliegue en produccion.
- Riesgo de alucinacion en codigo Verilog: el pass funcional es del 30,9 %, por lo que la mayoria de las generaciones no superan la verificacion funcional; se requiere validacion con simulacion y linting.
- Contexto de entrenamiento limitado a 4096 tokens; disenos RTL grandes pueden exceder la ventana.
- Evaluacion con greedy T0 y un unico conjunto de test (Luna test1608); sin seleccion por validacion en la fase GRPO (checkpoint final 6429), lo que puede no ser el optimo.
- Cero descargas y cero likes: artefacto de investigacion sin validacion externa por la comunidad.
- Idiomas no declarados; el rendimiento fuera de coreano/ingles y codigo no esta medido.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/sbcho0325/exaone-verireason-luna16k-nrsftbest-grpo-r100-e1-lr5e-7-t1-klclamp-seed42-20261207
- Adaptador SFT requerido: https://huggingface.co/sbcho0325/exaone-verireason-luna16k-noreasoning-lora-sft-r100-e5-lr2e-5-seed42-20261128
- Backbone: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct
- Paper de GRPO: no disponible en la informacion proporcionada
- Blog o demo del autor: no disponible en la informacion proporcionada
