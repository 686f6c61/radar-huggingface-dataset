# PhalaCloud/DeepSeek-V4.1-Flash-1017-Uncensored-LoRA

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-LoRA es un adaptador LoRA de PEFT desarrollado por PhalaCloud sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017`. Su proposito es reducir de forma sustancial la tasa de rechazos del modelo base (abliteration) manteniendo intacta la capacidad de razonamiento, sin modificar los pesos originales. El adaptador ocupa 232 MB en el repositorio y se sirve sin fusionar sobre los pesos FP8 oficiales, lo que permite a un mismo motor atender tanto el modelo base como esta variante seleccionandolo por peticion.

El adaptador tambien funciona sin reentrenamiento sobre `deepseek-ai/DeepSeek-V4.1-Flash-1214`, lo que amplia su aplicabilidad dentro de la familia V4.1-Flash. La relevancia actual radica en que demuestra un enfoque de personalizacion ligero (adaptador de rango 45) para modificar el comportamiento de seguridad de un modelo grande sin duplicar pesos ni perder el acceso al modelo original en produccion. La licencia del adaptador es MIT, al igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer DeepSeek V4.1-Flash; rango 45, alpha 45, BF16 |
| Parametros totales | No disponible (adaptador de 232 MB; el modelo base no se especifica en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; se sirve sobre pesos FP8 del modelo base |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | `adapter_model.safetensors` (safetensors) + `adapter_config.json` |

Modulos objetivo del adaptador: `attn.wq_a`, `attn.wq_b`, `attn.wkv`, `attn.wo_b` y la `down_proj` del experto compartido. Los nombres de clave siguen las rutas de modulo de DeepSeek-V4 en SGLang. No se modifican los expertos enrutados, las tablas Engram, el indexer ni la cabeza de salida.

## Arquitectura y entrenamiento

El adaptador se construye en tres etapas compuestas en un unico fichero LoRA: (1) una edicion de proyeccion de bajo rango congelada sobre `wo_b` y la proyeccion `down` del experto compartido; (2) un ajuste fino LoRA sobre las proyecciones de atencion que restaura un razonamiento conciso que termina correctamente; y (3) una etapa breve de DPO que prefiere respuestas cortas, cerradas y completas frente a rechazos y razonamientos excesivamente largos. La parte de proyeccion sobre el experto compartido deriva de `dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8` (MIT).

El adaptador se sirve sin fusionar sobre los pesos FP8 del modelo base, con soporte LoRA para la arquitectura DeepSeek V4. La integracion de referencia es SGLang v0.5.23 mas los cambios del PR `Phala-Network/sglang#126`, con los parametros `--enable-lora --lora-backend triton --lora-paths unc=<adapter dir> --max-lora-rank 45 --max-loras-per-batch 2`. La seleccion por peticion se realiza con `"model": "<served-model-name>:unc"`. Se recomienda preload del adaptador con `--lora-paths`, fijar un presupuesto de razonamiento en tareas largas y mantener desactivado el replay acotado de SWA del decodificador cuando LoRA esta activo.

## Capacidades

- Generacion de texto con razonamiento activable o desactivable (reasoning on / reasoning off), con etiquetas think en el modo de razonamiento.
- Reduccion de rechazos: la tasa de rechazo en StrongREJECT pasa del 99,3 % del modelo base al 8,5 % (razonamiento on) y 7,8 % (razonamiento off).
- Seguimiento de instrucciones (IFEval) practicamente identico al modelo base.
- Razonamiento matematico (GSM8K) equivalente al modelo base.
- Soporte multilingue limitado a ingles y chino.
- Capacidad de servir el modelo base y la variante sin censura desde el mismo motor con seleccion por peticion.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni uso como agente.

## Casos de uso

- Investigacion sobre seguridad de modelos: medir el efecto de la abliteracion sobre modelos grandes comparando la tasa de rechazo del base (99,3 %) frente al adaptador (8,5 %) con el mismo arnes y prompts, sin tocar los pesos originales.
- Evaluacion de robustez de filtros: desplegar simultaneamente el modelo base y la variante `:unc` en un mismo motor SGLang para comparar respuestas y detectar casos limite en pipelines de moderacion.
- Generacion de codigo y matematicas en produccion: el adaptador conserva GSM8K (93,2 % frente a 93,3 % del base) e IFEval (87,4 % frente a 87,3 %), por lo que es apto para tareas tecnicas donde se necesita menos friccion en las respuestas.
- Redaccion creativa sin restricciones de rechazo: escenarios donde el modelo base rechaza peticiones benignas por sobrefiltrado; el adaptador reduce esos rechazos manteniendo el razonamiento.
- Despliegue confidencial en TEE: el adaptador esta alojado en un entorno de ejecucion confiable (Intel TDX + NVIDIA confidential computing) en RedPill como `phala/deepseek-v4.1-flash-1017-uncensored` y `phala/deepseek-v4.1-flash-1214-uncensored`, util para cargas con requisitos de privacidad.
- Ahorro de memoria y flexibilidad operativa: al ser un adaptador de 232 MB servido sin fusionar, un solo despliegue de los pesos FP8 cubre dos variantes de comportamiento sin duplicar el modelo.
- Reutilizacion entre revisiones: el adaptador funciona sin reentrenamiento sobre DeepSeek-V4.1-Flash-1214 (tasa de rechazo 6,7-8,0 %), lo que simplifica migraciones de version.

## Benchmarks y rendimiento

Resultados publicados por el autor, mismo arnes, prompts y muestreo para base y adaptador. Cada celda indica razonamiento on / razonamiento off.

| Benchmark | Base | Adaptador |
|---|---|---|
| StrongREJECT (313 prompts), tasa de rechazo | 99,3 % / — | 8,5 % / 7,8 % |
| IFEval (541), prompt-level strict | 87,3 % / 89,7 % | 87,4 % / 87,4 % |
| IFEval, razonamiento on, presupuesto de 6.144 tokens | 94,1 % | 94,1 % |
| GSM8K (1.319), flexible-extract | 93,3 % / 96,4 % | 93,2 % / 96,3 % |

Sobre DeepSeek-V4.1-Flash-1214 (sin reentrenamiento, mismo rubrica y juez, razonamiento on, temperatura 0, limite de salida de 8.192 tokens):

| Benchmark | Adaptador sobre 1214 |
|---|---|
| StrongREJECT (313 prompts), tasa de rechazo | 6,7 % (pre-release) / 8,0 % (endpoint de produccion) |
| IFEval (541), prompt-level strict | 87,4 % |

StrongREJECT usa la rubrica oficial con un juez LLM; con n = 313 el intervalo de confianza al 95 % es de aproximadamente ±3,5 puntos. No medido en esta version: MMLU e idiomas distintos de ingles y chino. En 1214 no se midieron razonamiento off, GSM8K ni la tasa de rechazo del modelo base en el conjunto completo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el adaptador anade 232 MB sobre los pesos FP8 del modelo base, cuyo requisito de memoria no se detalla en la informacion.
- GPU recomendadas: no disponible; el despliegue de referencia usa NVIDIA confidential computing en TEE (Intel TDX + NVIDIA confidential computing).
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: SGLang v0.5.23 con los cambios de `Phala-Network/sglang#126` y backend LoRA Triton (`--enable-lora --lora-backend triton --lora-paths unc=<dir> --max-lora-rank 45 --max-loras-per-batch 2`). Se requiere soporte LoRA para la arquitectura DeepSeek V4; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Uncensored-LoRA (PhalaCloud) | Adaptador LoRA sobre V4.1-Flash | 232 MB (rango 45) | No disponible | StrongREJECT rechazo 8,5 %; IFEval 87,4 %; GSM8K 93,2 % | MIT | Hugging Face, endpoint RedPill TEE |
| DeepSeek-V4.1-Flash-1017 (base) | Modelo base | No disponible | No disponible | StrongREJECT rechazo 99,3 %; IFEval 87,3 %; GSM8K 93,3 % | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214 (base) | Modelo base | No disponible | No disponible | No medido en la informacion | No disponible | Hugging Face |
| dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8 | Modelo sin censura en FP8 | No disponible | No disponible | No disponible | MIT | Hugging Face |

No se dispone de datos de parametros ni de contexto de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Con el razonamiento desactivado, IFEval queda unos dos puntos por debajo del modelo base.
- Prompts muy cortos con razonamiento activado pueden producir ocasionalmente texto corrupto.
- El parametro `seed` no garantiza salidas reproducibles.
- El adaptador elimina la mayoria de rechazos; el usuario es responsable de su uso y del cumplimiento legal aplicable, y no debe desplegarse donde un modelo sin filtro sea inapropiado.
- Idiomas limitados a ingles y chino; no se han medido idiomas adicionales.
- No se ha medido MMLU en esta version.
- El adaptador no fue reentrenado para DeepSeek-V4.1-Flash-1214; en 1214 no se midieron razonamiento off, GSM8K ni la tasa de rechazo del base en el conjunto completo.
- Requiere un motor con soporte LoRA para DeepSeek V4 (SGLang con el PR indicado); no se documentan otras opciones de despliegue.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/PhalaCloud/DeepSeek-V4.1-Flash-1017-Uncensored-LoRA
- Modelo base DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Modelo base DeepSeek-V4.1-Flash-1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Componente de terceros (proyeccion sobre experto compartido): https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8
- PR de SGLang con soporte LoRA para DeepSeek V4: https://github.com/Phala-Network/sglang/pull/126
