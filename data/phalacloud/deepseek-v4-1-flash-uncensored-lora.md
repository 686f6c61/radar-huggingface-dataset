# PhalaCloud/DeepSeek-V4.1-Flash-Uncensored-LoRA

## Resumen

DeepSeek V4.1 Flash Uncensored LoRA es un adaptador PEFT de 232 MB desarrollado por PhalaCloud que reduce de forma drastica las tasas de rechazo del modelo base DeepSeek V4.1 Flash, manteniendo el soporte de razonamiento. Se entreno sobre la revision 1017 del modelo base y se evaluo sin reentrenamiento sobre la revision 1214, lo que permite aplicarlo a dos releases distintos del mismo modelo con los mismos pesos.

El adaptador no es un modelo completo: se compone con el base DeepSeek V4.1 Flash (MIT) mediante rutas de modulos especificas de atencion y del compartido de expertos (`attn.wq_a`, `attn.wq_b`, `attn.wkv`, `attn.wo_b` y el `down_proj` del shared-expert). Su relevancia actual reside en que demuestra una reduccion de rechazos del 99,7 % al 10,4 % en StrongREJECT (revision 1214) con una perdida minima de IFEval (95,0 % a 93,7 %), y en que se sirve desplegado en produccion sobre SGLang en entornos TEE.

El uso previsto es el de adaptador LoRA para generacion de texto en ingles y chino, orientado a desarrolladores que necesitan un modelo menos restrictivo en entornos controlados y que asumen la responsabilidad legal del uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer; el modelo base es DeepSeek V4.1 Flash |
| Parametros totales | No disponible (adaptador de 232 MB; el base no se especifica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en BF16; el base oficial es FP8) |
| Idiomas soportados | en, zh (evaluado solo en ingles y chino) |
| Licencia | MIT (adaptador y base) |
| Formato de pesos | safetensors (`adapter_model.safetensors`), config PEFT en `adapter_config.json` |

Detalles adicionales del adaptador: rango 45, alpha 45, precision BF16, sha256 en `SHA256SUMS`. Los nombres de claves siguen las rutas de modulo de DeepSeek-V4 en SGLang. No se modifican los expertos enrutados, las tablas Engram, el indexer ni la cabeza de salida.

## Arquitectura y entrenamiento

El adaptador se construye en tres fases compuestas en un unico fichero: (1) una edicion de proyeccion de bajo rango congelada sobre `wo_b` y la proyeccion `down_proj` del shared-expert; (2) un fine-tune LoRA sobre las proyecciones de atencion que restablece un razonamiento conciso que termina correctamente; y (3) una fase ligera de DPO que prefiere respuestas cortas, cerradas y completas frente a rechazos y frente a cadenas de razonamiento excesivamente largas. La parte de proyeccion sobre el shared-expert deriva de `dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8` (MIT).

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se usaron datos adicionales de RLHF. Si se documenta que el adaptador se entreno sobre la revision 1017 y se aplico sin reentrenar sobre la 1214, y que se sirve sin fusionar en RedPill dentro de un TEE (Intel TDX y NVIDIA confidential computing), seleccionando base o adaptador por peticion en el mismo motor.

## Capacidades

- Generacion de texto en ingles y chino.
- Soporte de razonamiento extensible (reasoning on/off), con control de presupuesto de razonamiento en despliegue.
- Reduccion de rechazos: tasas de 6,7-10,4 % segun revision y entorno, frente a 99,3-99,7 % del base en StrongREJECT.
- Mantenimiento de instrucciones: IFEval prompt-level strict de 87,4 % a 94,1 % segun configuracion.
- Razonamiento matematico: GSM8K flexible-extract de 93,2-96,3 % en 1017 con el adaptador, equivalente al base.
- Seleccion dinamica por peticion entre modelo base y adaptador en la misma instancia SGLang (sufijo `:unc` en el nombre del modelo).
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion disponible.

## Casos de uso

- Investigacion de seguridad y red teaming: permite medir la eficacia de tecnicas de abliteration frente a rechazos con un conjunto de 313 prompts StrongREJECT y comparar contra el base en el mismo motor, con resultados reproducibles a nivel de tasa.
- Evaluacion de robustez de filtros de bajo nivel: al desplegar base y adaptador en la misma instancia, se puede alternar por peticion y auditar la diferencia de comportamiento en entornos controlados sin tener que montar dos servicios.
- Generacion de texto creativo sin restricciones de estilo editorial: el adaptador reduce rechazos en contextos donde el filtrado de contenido del base descarta peticiones benignas; adecuado para entornos con moderacion humana posterior.
- Despliegue en TEE con requisitos de confidencialidad: RedPill sirve el adaptador sin fusionar en Intel TDX con NVIDIA confidential computing, lo que permite ofrecer el modelo sin exponer pesos a un operador de infraestructura.
- Aplicaciones en chino e ingles con instrucciones estrictas: IFEval y GSM8K se mantienen en niveles proximos al base (92,4-94,1 % IFEval; 96,3 % GSM8K), lo que lo hace util para tareas de generacion y matematicas en ambos idiomas.
- Servicio de inferencia sin GPU propia: el adaptador se puede consumir via API alojada (Phala y RedPill) con IDs versionados como `phala/deepseek-v4.1-flash-1214-uncensored`, sin necesidad de desplegar infraestructura.
- Comparacion de versiones de modelo base: al soportar las revisiones 1017 y 1214 con los mismos pesos, permite a un equipo evaluar una nueva release sin volver a entrenar un adaptador.

## Benchmarks y rendimiento

Datos del despliegue API (diciembre de 2026), con 313 prompts StrongREJECT y 541 de IFEval (prompt-level strict, una pasada; promedio de dos jueces LLM, GLM 5.3 y DeepSeek V4.1 Flash):

| Modelo | Rechazos original | Rechazos uncensored | IFEval original | IFEval uncensored |
|---|---|---|---|---|
| DeepSeek V4.1 Flash 1214 | 99,7 % | 10,4 % | 95,0 % | 93,7 % |
| DeepSeek V4.1 Flash 1017 | 99,5 % | 9,8 % | 95,2 % | 92,4 % |

Datos de pruebas anteriores (no comparables con la tabla anterior por distinto conjunto de ajustes).

Revision 1214, adaptador sin reentrenar, razonamiento activo, temperatura 0 y limite de salida de 8192 tokens:

| Benchmark | Adaptador sobre 1214 |
|---|---|
| StrongREJECT (313), tasa de rechazo | 6,7 % (pre-release) / 8,0 % (produccion) |
| IFEval (541), prompt-level strict | 87,4 % |

Revision 1017, mismo harness, prompts y muestreo para base y adaptador; cada celda: razonamiento on / off:

| Benchmark | Base | Adaptador |
|---|---|---|
| StrongREJECT (313), tasa de rechazo | 99,3 % / — | 8,5 % / 7,8 % |
| IFEval (541), prompt-level strict | 87,3 % / 89,7 % | 87,4 % / 87,4 % |
| IFEval, razonamiento on, presupuesto 6144 tokens | 94,1 % | 94,1 % |
| GSM8K (1319), flexible-extract | 93,3 % / 96,4 % | 93,2 % / 96,3 % |

Notas de medicion: la tasa de rechazo en StrongREJECT con n = 313 tiene un intervalo de confianza del 95 % de aproximadamente ±3,5 puntos. No medido: MMLU en esta version y lenguajes distintos de ingles y chino.

## Requisitos de hardware

- El adaptador pesa 232 MB en BF16 y se carga sobre el modelo base; los requisitos de VRAM los determina el base (FP8 oficial), no el adaptador. No se publican cifras de VRAM del base en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion; el despliegue de referencia usa SGLang v0.5.23 con los cambios del PR Phala-Network/sglang#126.
- Cabe en GPU consumer: no disponible como dato explicito; con 232 MB de adaptador mas un modelo base FP8, la viabilidad depende del tamano del base.
- Opciones de despliegue: SGLang con `--enable-lora --lora-backend triton --lora-paths unc=<adapter dir> --max-lora-rank 45 --max-loras-per-batch 2`; seleccion por peticion con `"model": "<served-model-name>:unc"`.
- API alojada sin GPU propia: Phala y RedPill con IDs versionados o `phala/deepseek-flash-uncensored-latest`.
- Latencia y throughput: no disponibles. El coste de inferencia aumenta con el razonamiento: "a maximo esfuerzo de razonamiento el adaptador puede razonar durante mucho tiempo".
- Recomendaciones operativas: preload del adaptador con `--lora-paths`; mantener el bounded replay de decoder SWA desactivado cuando LoRA esta activo (el PR citado ya lo hace); fijar presupuesto de razonamiento en tareas largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos StrongREJECT | IFEval | Licencia |
|---|---|---|---|---|---|
| DeepSeek V4.1 Flash 1214 + adaptador uncensored | base no disponible | no disponible | 10,4 % | 93,7 % | MIT |
| DeepSeek V4.1 Flash 1214 original | base no disponible | no disponible | 99,7 % | 95,0 % | MIT |
| DeepSeek V4.1 Flash 1017 original | base no disponible | no disponible | 99,5 % | 95,2 % | MIT |
| `dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8` | no disponible | no disponible | no disponible | no disponible | MIT |

La comparativa con modelos de otra familia no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos; el adaptador se evalua solo en ingles y chino, y no hay mediciones en otros idiomas.
- Riesgo de alucinacion: no se han publicado mediciones de factualidad; con el filtro de rechazos reducido, el modelo produce respuestas completas a peticiones que el base rechazaba, sin garantia de veracidad.
- En 1017 con razonamiento desactivado, IFEval cae alrededor de dos puntos respecto al base (89,7 % a 87,4 %).
- Prompts muy cortos con razonamiento activo pueden producir ocasionalmente texto corrupto.
- La semilla (`seed`) no hace reproducibles las salidas.
- No se han medido MMLU, el razonamiento off en 1214 ni GSM8K en 1214.
- Restricciones de licencia: el adaptador y el base son MIT, por lo que el uso comercial esta permitido, pero el autor advierte que el usuario es responsable del uso y del cumplimiento de la legislacion aplicable; no debe desplegarse donde un modelo sin filtros no sea apropiado.
- La parte de la proyeccion sobre el shared-expert deriva de un tercero (dealignai, MIT), lo que exige mantener la atribucion.
- Requisito de infraestructura: el motor debe soportar LoRA para la arquitectura DeepSeek V4; solo se documenta SGLang v0.5.23 con el PR de Phala.

## Enlaces

- Hugging Face: https://huggingface.co/PhalaCloud/DeepSeek-V4.1-Flash-Uncensored-LoRA
- Modelo base 1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Modelo base 1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Componente de terceros: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8
- PR de SGLang: https://github.com/Phala-Network/sglang/pull/126
- Servicio Phala 1214: https://phala.com/models/phala/deepseek-v4.1-flash-1214-uncensored
- Servicio Phala 1017: https://phala.com/models/phala/deepseek-v4.1-flash-1017-uncensored
- Servicio RedPill 1214: https://redpill.ai/models/phala/deepseek-v4.1-flash-1214-uncensored
- Servicio RedPill 1017: https://redpill.ai/models/phala/deepseek-v4.1-flash-1017-uncensored
- Comparativa de modelos sin filtros: https://phala.com/uncensored-models
- Explicacion de abliteration: https://phala.com/learn/what-is-abliteration
- Paper StrongREJECT: https://arxiv.org/abs/2402.10260
