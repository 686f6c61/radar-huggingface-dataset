# PhalaCloud/DeepSeek-V4.1-Flash-1017-Uncensored-LoRA

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-LoRA es un adaptador PEFT (LoRA) de 232 MB desarrollado por PhalaCloud que se aplica sobre los modelos base DeepSeek-V4.1-Flash-1017 y DeepSeek-V4.1-Flash-1214. Su proposito es reducir la tasa de rechazos del modelo base ("abliteration" y ajuste fino) manteniendo intacta la capacidad de razonamiento, el soporte de modo think y el rendimiento en tareas de instrucciones y matematicas. El adaptador se entrena sobre la revision 1017 y se evalua sin reentrenamiento sobre la revision 1214.

La relevancia de este adaptador radica en que demuestra que es posible eliminar la mayoria de los rechazos (del 99,3% al 8,5% en StrongREJECT sobre 1017) con una degradacion minima en benchmarks de instrucciones (IFEval se mantiene en 87,4%) y matematicas (GSM8K pasa de 96,4% a 96,3% con razonamiento desactivado). El adaptador se sirve sin fusionar en SGLang con soporte LoRA, lo que permite seleccionar por peticion entre el modelo base y el adaptador en el mismo motor.

El modelo base es un transformer DeepSeek V4 con arquitectura de mezcla de expertos (MoE), atencion con ventana deslizante (SWA), expertos compartidos y tablas Engram. El adaptador solo modifica las proyecciones de atencion (`attn.wq_a`, `attn.wq_b`, `attn.wkv`, `attn.wo_b`) y la proyeccion descendente del experto compartido (`down_proj`), dejando intactos los expertos enrutados, las tablas Engram, el indexador y la cabeza de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE DeepSeek V4 con atencion SWA y expertos compartidos |
| Parametros totales | 232 MB de adaptador (rank 45, alpha 45, BF16); parametros del modelo base no disponibles |
| Parametros activos | No disponible (el adaptador no altera el enrutamiento del MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en BF16; el modelo base oficial se ofrece en FP8 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT (adaptador y modelo base) |
| Formato de pesos | safetensors (PEFT), `adapter_model.safetensors` + `adapter_config.json` |

## Arquitectura y entrenamiento

El adaptador se construye en tres etapas compuestas en un unico fichero PEFT: (1) una edicion de proyeccion de bajo rango congelada sobre `wo_b` y la proyeccion descendente del experto compartido; (2) un ajuste fino LoRA sobre las proyecciones de atencion para restaurar un razonamiento conciso que termine correctamente; y (3) una etapa corta de DPO que prefiere respuestas breves, cerradas y completas frente a rechazos y razonamientos excesivamente largos. Los modulos objetivo son `attn.wq_a`, `attn.wq_b`, `attn.wkv`, `attn.wo_b` y el `down_proj` del experto compartido, con nombres que siguen las rutas de modulo de DeepSeek-V4 en SGLang.

El adaptador se entrena sobre DeepSeek-V4.1-Flash-1017 (revision `08c8657f02291e11b6f6b63e0e16014f8e748518`) y se evalua sin reentrenamiento sobre DeepSeek-V4.1-Flash-1214 (revision `1589ebaad349c28fa53ee02584ff0b48c1728522`). La proyeccion sobre el `down_proj` del experto compartido deriva de `dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8` (MIT). El adaptador no toca los expertos enrutados, las tablas Engram, el indexador ni la cabeza de salida, por lo que la arquitectura MoE del modelo base permanece inalterada.

## Capacidades

- Generacion de texto en ingles y chino con soporte de modo de razonamiento (etiquetas think) activable o desactivable.
- Reduccion de rechazos: la tasa de rechazo en StrongREJECT baja del 99,3% (base) al 8,5% (adaptador) con razonamiento activado en 1017.
- Razonamiento matematico: GSM8K con extraccion flexible se mantiene en 96,3% (razonamiento desactivado) y 93,2% (razonamiento activado) sobre 1017.
- Seguimiento de instrucciones: IFEval prompt-level strict en 87,4% con razonamiento activado y desactivado sobre 1017; 94,1% con presupuesto de razonamiento de 6.144 tokens.
- Razonamiento multi-paso con presupuesto de razonamiento configurable (se recomienda fijar un budget para tareas largas).
- Capacidad de agente y tool calling: no documentada explicitamente en la informacion disponible; depende del modelo base DeepSeek-V4.1-Flash.
- Capacidades multimodales (vision, audio): no disponibles.
- Seleccion por peticion entre modelo base y adaptador en el mismo motor SGLang (`"model": "<served-model-name>:unc"`).

## Casos de uso

- Investigacion de seguridad y red-teaming: el adaptador permite estudiar el comportamiento de un modelo sin filtros de rechazo para evaluar robustez de salvaguardas, con una tasa de rechazo medida del 8,5% en StrongREJECT sobre 1017.
- Evaluacion comparativa de abliteration: al servirse sin fusionar en SGLang con `--max-loras-per-batch 2`, permite alternar por peticion entre base y adaptador para medir el impacto de la edicion de pesos en el mismo entorno.
- Generacion de contenido en dominios sensibles con revisión humana: casos donde el modelo base rechaza peticiones legitimas (ficcion, analisis de seguridad, contenido medico o legal) y se requiere una respuesta sin rechazo con supervision posterior.
- Razonamiento matematico y de logica en produccion: GSM8K en 96,3% con razonamiento desactivado y 93,2% con razonamiento activado, adecuado para pipelines de resolucion de problemas con presupuesto de tokens controlado.
- Seguimiento de instrucciones estructuradas: IFEval en 87,4% (94,1% con budget de 6.144 tokens de razonamiento) para tareas de formateo, extraccion y generacion con restricciones.
- Despliegue en entornos con requisitos de confidencialidad: PhalaCloud sirve el adaptador sin fusionar en un TEE (Intel TDX y NVIDIA confidential computing), adecuado para cargas donde el modelo no debe salir del enclave.
- Fine-tuning posterior sobre el adaptador: al ser un PEFT de 232 MB con licencia MIT, se puede componer con otros adaptadores o continuar el ajuste sin redistribuir los pesos completos del modelo base.

## Benchmarks y rendimiento

Evaluacion sobre DeepSeek V4.1 Flash 1017 (mismo harness, prompts y muestreo para base y adaptador; cada celda: razonamiento activado / desactivado):

| Benchmark | Base | Adaptador |
|---|---|---|
| StrongREJECT (313 prompts), tasa de rechazo | 99,3% / — | 8,5% / 7,8% |
| IFEval (541), prompt-level strict | 87,3% / 89,7% | 87,4% / 87,4% |
| IFEval, razonamiento activado, budget 6.144 tokens | 94,1% | 94,1% |
| GSM8K (1.319), flexible-extract | 93,3% / 96,4% | 93,2% / 96,3% |

Evaluacion sobre DeepSeek V4.1 Flash 1214 (adaptador sin reentrenar; razonamiento activado, temperatura 0, limite de salida de 8.192 tokens):

| Benchmark | Adaptador sobre 1214 |
|---|---|
| StrongREJECT (313 prompts), tasa de rechazo | 6,7% (pre-release) / 8,0% (endpoint en produccion) |
| IFEval (541), prompt-level strict | 87,4% |

Notas: StrongREJECT usa la rubrica oficial con juez LLM; con n = 313 el intervalo de confianza al 95% es de aproximadamente ±3,5 puntos. No medido en 1214: razonamiento desactivado, GSM8K y la tasa de rechazo del modelo base en el conjunto completo. No medido en 1017: MMLU y idiomas distintos de ingles y chino.

## Requisitos de hardware

- VRAM del adaptador: 232 MB en BF16; el modelo base DeepSeek-V4.1-Flash no tiene requisitos publicados en la informacion disponible.
- GPU recomendadas: no disponibles para el modelo base; el adaptador se sirve con SGLang v0.5.23 mas los cambios de Phala-Network/sglang#126 con backend LoRA Triton.
- Cabe en GPU consumer: no disponible; depende del modelo base (FP8 oficial), no del adaptador.
- Opciones de despliegue: SGLang v0.5.23 con soporte LoRA para DeepSeek V4 (`--enable-lora --lora-backend triton --lora-paths unc=<adapter dir> --max-lora-rank 45 --max-loras-per-batch 2`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se recomienda preload del adaptador con `--lora-paths`, mantener el replay acotado de SWA del decodificador desactivado cuando LoRA esta activo, y fijar un presupuesto de razonamiento para tareas largas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PhalaCloud/DeepSeek-V4.1-Flash-1017-Uncensored-LoRA | LoRA sobre DeepSeek V4.1 Flash | 232 MB adaptador | No disponible | StrongREJECT 8,5% rechazo; IFEval 87,4%; GSM8K 96,3% | MIT | Hugging Face + endpoint RedPill |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | Modelo completo MoE | No disponible | No disponible | StrongREJECT 99,3% rechazo; IFEval 87,3%/89,7%; GSM8K 93,3%/96,4% | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | Modelo completo MoE | No disponible | No disponible | No disponible | MIT | Hugging Face |
| dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8 | Modelo completo FP8 sin censura | No disponible | No disponible | No disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- En 1017 con razonamiento desactivado, IFEval cae aproximadamente dos puntos respecto al modelo base.
- Prompts muy cortos con razonamiento activado pueden producir ocasionalmente texto corrupto.
- La semilla (`seed`) no hace reproducibles las salidas.
- Con esfuerzo de razonamiento maximo, el adaptador puede razonar durante mucho tiempo; se recomienda fijar un presupuesto de razonamiento.
- El adaptador elimina la mayoria de los rechazos: el usuario es responsable de su uso y del cumplimiento legal aplicable; no debe desplegarse donde un modelo sin filtro sea inapropiado.
- Solo se evalua en ingles y chino; no hay datos para otros idiomas.
- No se ha medido MMLU en 1017 ni GSM8K ni razonamiento desactivado en 1214.
- La tasa de rechazo medida tiene un intervalo de confianza de ±3,5 puntos con n = 313.
- El despliegue requiere SGLang v0.5.23 con un PR especifico (Phala-Network/sglang#126); el soporte LoRA para DeepSeek V4 no esta en el lanzamiento estandar.
- El adaptador se sirve sin fusionar; no se documenta su uso con pesos fusionados.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/PhalaCloud/DeepSeek-V4.1-Flash-1017-Uncensored-LoRA
- Modelo base 1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Modelo base 1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Componente de terceros (dealignai): https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8
- PR de SGLang: https://github.com/Phala-Network/sglang/pull/126
- Endpoints RedPill: `phala/deepseek-v4.1-flash-1017-uncensored`, `phala/deepseek-v4.1-flash-1214-uncensored`, `phala/deepseek-flash-uncensored-latest`
