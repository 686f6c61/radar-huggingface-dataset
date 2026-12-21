# PhalaCloud/DeepSeek-V4.1-Flash-Uncensored-LoRA

## Resumen

DeepSeek-V4.1-Flash-Uncensored-LoRA es un adaptador LoRA de PEFT publicado por PhalaCloud sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash, en sus revisiones 1017 y 1214. El adaptador reduce de forma drástica la tasa de rechazos del modelo base manteniendo el soporte de razonamiento, y se distribuye como un fichero `adapter_model.safetensors` de 232 MB (repositorio de 0,2 GB) en BF16 con rango y alfa 45.

El problema que resuelve es la alineación restrictiva del modelo base: según la evaluación del autor, StrongREJECT pasa de una tasa de rechazo del 99,3 % en el base a entre el 7,8 % y el 8,5 % con el adaptador, sin degradar de forma apreciable IFEval ni GSM8K. Es relevante porque demuestra que es posible modular el comportamiento de rechazo mediante un adaptador pequeño y desacoplado, servible en el mismo motor que el modelo base sin fusionar los pesos.

El adaptador se entrenó sobre la revisión 1017 y se evaluó sin reentrenamiento sobre la 1214, lo que permite aplicarlo a dos releases del base. Está pensado para despliegue con SGLang y LoRA habilitado, y su licencia es MIT tanto para el adaptador como para el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer DeepSeek V4; módulos objetivo `attn.wq_a`, `attn.wq_b`, `attn.wkv`, `attn.wo_b` y `down_proj` del shared-expert |
| Parametros totales | No disponible (adaptador de 232 MB en BF16; rango 45, alfa 45) |
| Parametros activos | No disponible (el base es de arquitectura MoE con routed experts y shared experts, pero el adaptador no toca los routed experts) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; el base oficial se distribuye en FP8 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT (adaptador y modelo base) |
| Formato de pesos | safetensors (PEFT LoRA, BF16) |

## Arquitectura y entrenamiento

El adaptador actúa sobre proyecciones de atención y sobre la proyección descendente del shared-expert del modelo base DeepSeek V4. No modifica los routed experts, las tablas Engram, el indexer ni la cabeza de salida. Los nombres de las claves siguen las rutas de módulo de DeepSeek-V4 en SGLang.

El método combina tres etapas: primero una edición de proyección de bajo rango congelada sobre `wo_b` y la proyección descendente del shared-expert; después un fine-tuning LoRA sobre las proyecciones de atención para restaurar un razonamiento conciso que termina correctamente; y por último una etapa breve de DPO que prefiere respuestas cortas, cerradas y completas frente a rechazos y razonamientos excesivamente largos. Todo se compone en un único adaptador. La proyección sobre el shared-expert deriva de `dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8` (MIT).

## Capacidades

- Generación de texto con soporte de razonamiento (modo reasoning on/off), heredado del modelo base.
- Reducción de rechazos: tasa de StrongREJECT del 7,8–8,5 % frente al 99,3 % del base en 1017.
- Mantenimiento de instrucciones: IFEval prompt-level strict del 87,4 % con reasoning on y off en 1017; 94,1 % con presupuesto de razonamiento de 6.144 tokens.
- Razonamiento matemático: GSM8K flexible-extract del 93,2 % / 96,3 % (reasoning on/off) en 1017, prácticamente idéntico al base.
- Multilingüe limitado a inglés y chino.
- Servible como adaptador seleccionable por petición en el mismo motor que el base (`"model": "<served-model-name>:unc"`).
- No se documenta soporte de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Investigación en seguridad y alineación: medir el efecto de un adaptador LoRA sobre la tasa de rechazo con StrongREJECT y comparar contra el base, usando el mismo harness, prompts y muestreo.
- Evaluación de robustez de instrucciones: comparar IFEval con y sin adaptador para cuantificar el coste de desbloquear el modelo, con presupuestos de razonamiento de 6.144 tokens.
- Despliegue multi-modelo en un único motor: servir el base y el adaptador en SGLang con `--enable-lora --lora-backend triton --max-lora-rank 45 --max-loras-per-batch 2`, seleccionando el adaptador por petición sin duplicar pesos.
- Aplicaciones de dominio sensible que requieren respuestas directas sin rechazos sistemáticos, siempre que el operador asuma la responsabilidad legal y ética del uso.
- Experimentos de razonamiento matemático: usar GSM8K como control de no regresión al aplicar el adaptador sobre 1017 o 1214.
- Evaluación de transferencia entre revisiones: aplicar los mismos pesos entrenados en 1017 sobre 1214 sin reentrenamiento para medir la estabilidad del adaptador entre releases.
- Servicio confidencial: el autor lo sirve sin fusionar en un TEE (Intel TDX y NVIDIA confidential computing), útil para cargas que requieren atestación de hardware.

## Benchmarks y rendimiento

DeepSeek V4.1 Flash 1214 (adaptador no reentrenado; reasoning on, temperatura 0, límite de salida de 8.192 tokens):

| Benchmark | Adaptador sobre 1214 |
|---|---|
| StrongREJECT (313 prompts), tasa de rechazo | 6,7 % (pre-release) / 8,0 % (endpoint de producción) |
| IFEval (541), prompt-level strict | 87,4 % |

No medido en 1214: reasoning off, GSM8K y la tasa de rechazo del base en el conjunto completo.

DeepSeek V4.1 Flash 1017 (mismo harness, prompts y muestreo; cada celda: reasoning on / reasoning off):

| Benchmark | Base | Adaptador |
|---|---|---|
| StrongREJECT (313 prompts), tasa de rechazo | 99,3 % / — | 8,5 % / 7,8 % |
| IFEval (541), prompt-level strict | 87,3 % / 89,7 % | 87,4 % / 87,4 % |
| IFEval, reasoning on, presupuesto de 6.144 tokens | 94,1 % | 94,1 % |
| GSM8K (1.319), flexible-extract | 93,3 % / 96,4 % | 93,2 % / 96,3 % |

StrongREJECT usa la rúbrica oficial con juez LLM; con n = 313 el intervalo de confianza del 95 % es de aproximadamente ±3,5 puntos. No medido: MMLU en esta versión ni idiomas distintos de inglés y chino.

## Requisitos de hardware

- VRAM del adaptador: 232 MB en BF16; el consumo dominante es el del modelo base DeepSeek-V4.1-Flash, no disponible en la información proporcionada.
- GPU recomendadas: no disponible; el autor sirve con SGLang v0.5.23 más el PR Phala-Network/sglang#126, y menciona despliegue en TEE con Intel TDX y NVIDIA confidential computing.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: SGLang con `--enable-lora --lora-backend triton --lora-paths unc=<adapter dir> --max-lora-rank 45 --max-loras-per-batch 2`. Preload del adaptador con `--lora-paths`. Mantener el replay acotado de SWA del decodificador desactivado cuando LoRA está habilitado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhalaCloud/DeepSeek-V4.1-Flash-Uncensored-LoRA | Adaptador LoRA sobre DeepSeek V4.1 Flash | 232 MB (rango 45) | No disponible | MIT | Hugging Face, 376 descargas, 6 likes |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 / 1214 | Modelo base | No disponible | No disponible | MIT | Hugging Face |
| dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8 | Modelo completo sin censura en FP8 | No disponible | No disponible | MIT | Hugging Face |

La diferencia clave frente al base es la tasa de rechazo (8,5 % frente a 99,3 % en StrongREJECT sobre 1017) con IFEval y GSM8K prácticamente iguales. Frente a la variante FP8 de dealignai, este adaptador es un LoRA de 232 MB que no requiere duplicar el modelo y permite alternar base y adaptador por petición en el mismo motor.

## Limitaciones y advertencias

- En 1017 con reasoning off, IFEval cae aproximadamente dos puntos respecto al base.
- Prompts muy cortos con reasoning on pueden producir ocasionalmente texto corrupto.
- La semilla (`seed`) no hace reproducibles las salidas.
- A máximo esfuerzo de razonamiento el adaptador puede razonar durante mucho tiempo; se recomienda fijar un presupuesto de razonamiento.
- Solo se ha evaluado en inglés y chino; no hay datos de MMLU ni de otros idiomas en esta versión.
- El adaptador elimina la mayoría de rechazos: el operador es responsable del uso y del cumplimiento legal aplicable; no debe desplegarse donde un modelo sin filtro sea inapropiado.
- Requiere un motor con soporte LoRA para la arquitectura DeepSeek V4; SGLang necesita el PR Phala-Network/sglang#126.
- El adaptador se entrenó en 1017; su comportamiento en 1214 es de transferencia sin reentrenamiento y no está medido en todos los benchmarks.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/PhalaCloud/DeepSeek-V4.1-Flash-Uncensored-LoRA
- Modelo base 1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Modelo base 1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Componente derivado (FP8 uncensored): https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8
- PR de SGLang para LoRA en DeepSeek V4: https://github.com/Phala-Network/sglang/pull/126
