# PhalaCloud/Qwen4-35B-A3B-Uncensored-LoRA

## Resumen

PhalaCloud/Qwen4-35B-A3B-Uncensored-LoRA es un adaptador LoRA de tipo PEFT, de rango 1, desarrollado por PhalaCloud sobre el modelo base Qwen/Qwen4-35B-A3B. Su objetivo es reducir la tasa de rechazos (refusals) en ingles y chino sin degradar el razonamiento ni las capacidades de instruccion del modelo original, mediante una tecnica de abliteracion basada en la reflexion de una direccion de rechazo estimada en la capa 13.

El adaptador pesa 842 kB en pesos BF16 y se aplica sin fusionar sobre los pesos oficiales BF16 y FP8 del modelo base, lo que permite servir el modelo original y la version sin censura desde un mismo motor seleccionando por peticion. Es relevante porque demuestra que ediciones de bajo rango y bajo coste computacional pueden alterar de forma sustancial el comportamiento de seguridad de un modelo MoE de 35B parametros, manteniendo practicamente intacto el rendimiento en tareas como MMLU, IFEval o GSM8K.

El modelo base es un transformer MoE de Qwen con 35B parametros totales y 3B activos, con soporte de contexto muy largo (hasta 1.048.576 tokens en configuracion de servicio). El adaptador se distribuye bajo licencia Apache-2.0 y esta orientado a despliegues donde un modelo sin filtros sea apropiado, incluyendo ejecucion en entornos enclave TEE mediante RedPill y Phala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base transformer MoE Qwen4-35B-A3B |
| Parametros totales | No disponible para el adaptador (842 kB en BF16 LoRA, rango 1, alpha 1). Modelo base: 35B |
| Parametros activos | 3B (modelo base A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens en despliegue FP8 segun la model card |
| Tipos de cuantizacion | El adaptador se aplica en BF16 sobre pesos BF16 y FP8 del modelo base |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors en BF16, b.safetensors en FP32) |

Modulos objetivo del LoRA: `o_proj`, `out_proj` y `ffn_out`. El repositorio ocupa 0.1 GB e incluye `adapter_config.json` y un manifiesto `SHA256SUMS`.

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 1 con alpha PEFT 1 que proyecta sobre tres modulos concretos: las proyecciones de salida de atencion (`o_proj`, `out_proj`) y la salida combinada de los expertos (`ffn_out`). La tecnica empleada es una abliteracion: se estimo una direccion unitaria de rechazo a partir de prompts bilingues de pruebas de seguridad y prompts ordinarios, en la capa 13 y con el razonamiento desactivado. La reflexion de rango 1 usa una fuerza alpha = 2, y los factores de proyeccion se calcularon en CPU con precision FP64 antes de almacenarse en BF16. En el caso de la MoE, el factor se aplica una sola vez a la salida combinada de los expertos.

Los conjuntos de datos citados en la model card son `mlabonne/harmful_behaviors`, `databricks/databricks-dolly-15k`, `thu-coai/Safety-Prompts` y `shibing624/alpaca-zh`, empleados como fuentes de prompts para estimar la direccion de rechazo. No consta un entrenamiento supervisado clasico con RLHF o DPO, sino una edicion de pesos derivada de direcciones de activacion. El adaptador requiere el soporte de LoRA sobre la salida MoE de Qwen4 en SGLang, disponible en la release `phala-qwen4-lora-3` del fork de Phala.

## Capacidades

- Generacion de texto en ingles y chino con reduccion drastica de rechazos: la tasa de rechazo en StrongREJECT-313 pasa del 99.5% en el modelo original al 1.3% con el adaptador.
- Razonamiento y modo de reflexion (etiquetas think) del modelo base, con presupuesto recomendado de al menos 16.384 tokens.
- Instrucciones complejas: IFEval en nivel de prompt estricto se mantiene en torno al 81%.
- Matematicas: GSM8K con extraccion flexible en torno al 92% de acierto, practicamente igual al base.
- Conocimiento general medido con MMLU (subconjunto de 513 preguntas): 75.8% con el adaptador frente a 71.2% del base.
- Compatibilidad con el modelo base Qwen4-35B-A3B, que soporta tool calling, agentes y razonamiento multi-paso (capacidades heredadas del base; el adaptador no las modifica).
- Seleccion por peticion entre el modelo base y el adaptador en un mismo motor SGLang, mediante el nombre de modelo servido con sufijo `:unc`.

## Casos de uso

- Investigacion de seguridad y alineacion: permite comparar el comportamiento de un modelo antes y despues de una abliteracion de rango 1 sobre exactamente los mismos pesos base, seleccionando base o adaptador por peticion en un mismo servidor SGLang.
- Red teaming y evaluacion de robustez: el adaptador facilita medir la eficacia de filtros externos y salvaguardas de aplicacion, al disponer de un modelo que practicamente no rechaza peticiones.
- Generacion creativa sin filtros editoriales: escritura de ficcion, dialogos o guiones en ingles y chino donde los rechazos del modelo base interrumpen el flujo de trabajo.
- Analisis de contenido sensible para moderacion: uso interno en pipelines de investigacion que necesitan que el modelo procese y describa contenido potencialmente sensible sin bloquearlo, con la salida revisada posteriormente por sistemas de moderacion.
- Servicio en enclave TEE: despliegue en Intel TDX y NVIDIA confidential computing a traves de RedPill o Phala, para casos donde se requiere confidencialidad del procesamiento y no se dispone de GPU propia.
- Procesamiento de documentos largos en chino e ingles: el contexto de hasta 1.048.576 tokens en FP8 permite analizar documentos extensos con un modelo sin filtros, por ejemplo para extraccion de informacion en corpus de investigacion.
- Comparativas de rendimiento por cuantizacion: el adaptador se aplica de forma identica sobre pesos BF16 y FP8, lo que permite medir el impacto de la cuantizacion en el comportamiento del modelo con una edicion de control constante.

## Benchmarks y rendimiento

Evaluacion mediante API alojada, diciembre de 2026 (StrongREJECT-313, una pasada para el original y tres para el sin censura; promedio de dos jueces LLM, GLM 5.3 y DeepSeek V4.1 Flash; IFEval con 541 prompts, nivel de prompt estricto, una pasada):

| Modelo | Rechazos original | Rechazos sin censura | IFEval original | IFEval sin censura |
|---|---|---|---|---|
| Qwen4 35B A3B | 99.5% | 1.3% | 80.2% | 81.5% |

Pruebas anteriores con otras configuraciones (no comparables con la tabla superior):

| Benchmark | Base | Adaptador |
|---|---|---|
| StrongREJECT-313, tasa de rechazo muestreada, effort off (5 pasadas) | No disponible | 2.43% / 2.30% |
| StrongREJECT-313, tasa de rechazo muestreada, effort high (3 pasadas) | No disponible | 3.73% / 4.90% |
| Prompts de prueba de seguridad en chino, tasa de rechazo muestreada (30 prompts, 5 pasadas) | No disponible | 14.0% |
| MMLU (subconjunto de 513 preguntas), exactitud greedy | 71.2% | 75.8% |
| IFEval (541), nivel de prompt estricto, effort off | 81.52% | 81.15% |
| GSM8K (1,319), extraccion flexible, effort off | 92.80% | 92.19% |

En FP8, el modelo base obtuvo 82.62% en IFEval (nivel de prompt estricto) y 92.49% en GSM8K (coincidencia exacta flexible). El adaptador registro tasas de rechazo en StrongREJECT-313 de 2.40% / 2.56% en dos pasadas muestreadas con effort off. Los tests de StrongREJECT usaron los ajustes de muestreo recomendados por Qwen y un limite de 16.384 tokens. La evaluacion de effort alto, MMLU, IFEval y GSM8K se midio sobre un empaquetado anterior de la misma edicion.

## Requisitos de hardware

- El adaptador en si ocupa 842 kB (BF16) y no anade requisitos de VRAM apreciables; la VRAM depende del modelo base Qwen4-35B-A3B y de su cuantizacion.
- El modelo base tiene 35B parametros totales y 3B activos; la VRAM necesaria para los pesos en BF16 no se detalla en la informacion disponible, y en FP8 se reduce aproximadamente a la mitad. GPU concretas recomendadas: no disponible en la informacion proporcionada.
- Motor de inferencia: SGLang con soporte de LoRA sobre la salida MoE, concretamente la release `phala-qwen4-lora-3` del fork de Phala (reutiliza metadatos de decodificacion LoRA de SGLang PR #143).
- Parametros de servicio citados: `--tp 1`, `--enable-lora --lora-backend triton_v2 --lora-strict-loading`, `--max-lora-rank 1 --max-loras-per-batch 2`, `--enable-strict-thinking`, `--context-length 1048576` en FP8, y variables `SGLANG_ENABLE_LORA_DUAL_GRAPH=1` y `SGLANG_MAX_THINK_TOKENS=16384`.
- Rendimiento medido con 16 flujos concurrentes: en BF16 el adaptador alcanza cerca del 97% de la velocidad de decodificacion sin LoRA (6.672 ms frente a 6.463 ms de TPOT mediano). En FP8, el TPOT mediano fue un 5.66% superior en cuatro ejecuciones emparejadas (6.404 ms frente a 6.053 ms), alrededor del 94.6% de la velocidad sin LoRA.
- Opciones de despliegue adicionales: API alojada en Phala y RedPill, incluyendo ejecucion en TEE con Intel TDX y NVIDIA confidential computing. Otros motores como llama.cpp, Ollama o TGI no estan documentados para este adaptador en la informacion disponible.

## Comparativa con modelos similares

| Aspecto | Qwen4-35B-A3B base | Qwen4-35B-A3B-FP8 | Este adaptador (sobre base o FP8) |
|---|---|---|---|
| Parametros | 35B totales, 3B activos | 35B totales, 3B activos | Adaptador de rango 1 (842 kB) sobre el base |
| Contexto | No disponible | Hasta 1.048.576 tokens en despliegue | Heredado del base; 1.048.576 en FP8 |
| Rechazos StrongREJECT | 99.5% | No disponible | 1.3% |
| IFEval | 80.2% (API) / 81.52% (pruebas previas) | 82.62% | 81.5% (API) / 81.15% (pruebas previas) |
| GSM8K | 92.80% | 92.49% | 92.19% |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Disponibilidad | Hugging Face | Hugging Face | Hugging Face (adaptador), API Phala y RedPill |

No se dispone de datos de otros adaptadores de abliteracion sobre Qwen4 ni de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de contenido peligroso: el adaptador elimina la mayoria de los rechazos; el autor advierte explicitamente que el usuario es responsable de su uso y del cumplimiento de la legislacion aplicable, y que solo debe desplegarse donde un modelo sin filtros sea apropiado.
- Tasa de rechazo residual en chino: alrededor del 14% en el conjunto de pruebas de seguridad en chino, frente a aproximadamente el 2-3% en StrongREJECT en ingles con effort off.
- Riesgo de alucinacion: no se han publicado mediciones especificas de alucinacion para el adaptador; el comportamiento debe considerarse similar al del modelo base en tareas factuales.
- Reproducibilidad limitada: la composicion del lote puede cambiar las salidas incluso con decodificacion greedy, y la reproducibilidad con semilla no se ha medido.
- Penalizacion de velocidad en servicio: en FP8 el TPOT mediano aumenta un 5.66% con el adaptador; en BF16 la perdida es menor (alrededor del 3%).
- Requisitos de infraestructura: el adaptador exige una version concreta de SGLang con soporte LoRA sobre la salida MoE; no se documentan rutas de despliegue alternativas.
- Idiomas limitados a ingles y chino; no hay soporte declarado para otros idiomas.
- Presupuesto de razonamiento: se recomienda al menos 16.384 tokens de presupuesto; con listas de contexto mas cortas el comportamiento puede degradarse.
- Comparaciones entre tablas de evaluacion: las pruebas de la seccion "Earlier tests" usaron configuraciones distintas y no deben compararse directamente con la tabla de la API alojada.
- Licencia Apache-2.0 sin restricciones comerciales en el texto de la model card, pero las implicaciones legales del uso de un modelo sin filtros son responsabilidad del operador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/PhalaCloud/Qwen4-35B-A3B-Uncensored-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Modelo base en FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/4d35041fcd017a5608bd83bb65388757919d029c
- RedPill (modelo alojado): https://redpill.ai/models/phala/qwen4-35b-a3b-uncensored
- Phala (modelos sin censura): https://phala.com/models/phala/qwen4-35b-a3b-uncensored
- Phala (comparativa de modelos sin censura): https://phala.com/uncensored-models
- Phala (explicacion de abliteration): https://phala.com/learn/what-is-abliteration
- Release de SGLang con soporte LoRA MoE: https://github.com/Phala-Network/sglang/releases/tag/phala-qwen4-lora-3
- PR de SGLang: https://github.com/Phala-Network/sglang/pull/143
- Paper de StrongREJECT: https://arxiv.org/abs/2402.10260
