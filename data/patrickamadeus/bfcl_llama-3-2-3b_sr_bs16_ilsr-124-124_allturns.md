# patrickamadeus/bfcl_Llama-3.2-3B_SR_bs16_ILSR.124.124_allturns

## Resumen

El modelo `bfcl_Llama-3.2-3B_SR_bs16_ILSR.124.124_allturns` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` orientado especificamente a la tarea de function calling multi-turno. Lo publica el usuario de Hugging Face `patrickamadeus` como parte del proyecto "imagined-experience", una reproduccion de los experimentos de "Early Experience" sobre el benchmark BFCL (Berkeley Function Calling Leaderboard) de Gorilla. No es un modelo generalista: es un artefacto de investigacion concebido para medir cuanto puede mejorar un modelo pequeno de 3B en llamadas a funciones cuando se le entrena con filas de experto combinadas con filas de auto-reflexion.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.212.749.824 parametros y una ventana de contexto de 128.000 tokens en su version original. Se entrena con un maximo de 12.288 tokens por muestra, lo que es relevante porque las trayectorias multi-turno de BFCL pueden ser largas. La relevancia actual es doble: por un lado, demuestra que un modelo de 3B puede superar su linea base en BFCL con un dataset minimo (1.976 filas en total); por otro, sirve como referencia reproducible para quien quiera replicar la metodologia de auto-reflexion en tareas de agentes.

El nombre del repositorio codifica toda la configuracion experimental: benchmark `bfcl`, modelo `Llama-3.2-3B`, brazo `SR` (self-reflection), batch efectivo 16, y una unica etapa `ILSR.124.124` que indica 124 pasos sobre un total de 124 (es decir, una epoca completa). El checkpoint esta terminado, no es una instantanea intermedia. El repo ocupa 12,9 GB y acumula 6 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2 3B); entrenamiento con maximo de 12.288 tokens |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16; no se publican GGUF ni AWQ) |
| Idiomas soportados | no disponibles en la model card; hereda los de Llama 3.2 3B Instruct (8 idiomas oficiales: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 12,9 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Dataset de entrenamiento | osunlp/early-experience (split bfcl/), 1.976 filas (1.224 de experto + 752 de reflexion) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: transformer decoder-only con atencion por grupos (GQA) y RoPE. El ajuste es completo (todos los pesos se actualizan), no LoRA ni QLoRA. El entrenamiento se realizo con LlamaFactory en modo SFT, con learning rate 1e-5, scheduler coseno con un 3% de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, semilla 0 y longitud maxima de 12.288 tokens. La perdida se calcula sobre todos los turnos del asistente (comportamiento por defecto de LlamaFactory), no solo sobre el ultimo turno.

El dataset combina dos tipos de filas del split `bfcl/` de `osunlp/early-experience`: 1.224 filas de experto y 752 filas de reflexion, mezcladas y barajadas en una unica etapa. En total, 1.976 filas recorridas en 124 pasos con batch efectivo de 16, lo que equivale a 1,00 epocas. Las filas de reflexion son la innovacion metodologica: el modelo ve no solo la trayectoria correcta de un experto, sino tambien una reflexion sobre por que una trayectoria alternativa es incorrecta, lo que en el paper original se denomina "early experience". El modelo solo entrena sobre 123 casos de `multi_turn_base`; la evaluacion se hace sobre los 77 numeros de caso que no estan en el conjunto de entrenamiento.

## Capacidades

- Function calling multi-turno: es la capacidad central y el unico objetivo del ajuste. El modelo esta entrenado para emitir llamadas a funciones dentro de trayectorias de varios turnos, con argumentos tipados y dependencias entre llamadas.
- Razonamiento de auto-reflexion: el brazo `SR` incorpora filas de reflexion, por lo que el modelo ha visto ejemplos donde se explica por que una llamada previa fallo y como corregirla.
- Generacion de texto general: al ser un fine-tune completo sobre Llama 3.2 3B Instruct, conserva las capacidades conversacionales del modelo base, aunque no se han evaluado en esta ficha.
- Soporte multilingue: heredado del modelo base (8 idiomas oficiales), sin validacion especifica en la model card.
- Modo thinking: no disponible. El modelo no usa etiquetas think ni tiene modo de razonamiento extendido.
- Vision y audio: no disponibles. Llama 3.2 3B es solo texto.
- Tool calling en formato BFCL: si, con el esquema de funciones de Gorilla v4.

## Casos de uso

- Evaluacion de agentes de function calling: el modelo sirve como referencia reproducible para medir el impacto de la auto-reflexion en BFCL. Se puede usar para comparar contra el Llama 3.2 3B Instruct base en los splits Base, Long-Context, Miss-Function y Miss-Parameters.
- Prototipado de asistentes con herramientas en entornos con recursos limitados: al ser un modelo de 3B, se puede desplegar en una unica GPU consumer y usar para validar pipelines de tool calling antes de escalar a modelos mayores.
- Investigacion sobre datasets pequenos: con solo 1.976 filas de entrenamiento, es un caso de estudio de cuanto se puede mejorar un modelo pequeno con datos de alta calidad y reflexion, util para quien disene datasets de agentes.
- Generacion de trayectorias sinteticas: el modelo puede producir llamadas a funciones multi-turno que sirvan como datos de entrenamiento para modelos mayores o para aumentar un dataset de BFCL.
- Benchmarking de infraestructura de inferencia: su tamano permite medir latencia y throughput de vLLM, TGI o llama.cpp en tareas de tool calling sin necesidad de hardware de datacenter.
- Educacion y demos: util para explicar en un curso o tutorial como funciona el function calling multi-turno y como se evalua con el checker de Gorilla, sin requerir GPUs de gama alta.

## Benchmarks y rendimiento

Resultados de la model card, medidos con el checker multi-turno de Gorilla (commit aed2de1), un episodio por caso, temperatura 0.4, top_p 1.0, sobre los 77 numeros de caso no vistos en entrenamiento (valid / 77). Se compara con la Tabla 7 del paper de Early Experience para Llama-3.2-3B.

| Split | Exactitud del modelo (%) | Paper Early Experience (%) |
|---|---|---|
| Base | 42,9 (33/77) | 29,3 |
| Long-Context | 39,0 (30/77) | 21,3 |
| Miss-Function | 13,0 (10/77) | 5,3 |
| Miss-Parameters | 14,3 (11/77) | 14,7 |

El modelo supera la linea base del paper en Base (+13,6 puntos), Long-Context (+17,7) y Miss-Function (+7,7), y queda practicamente igual en Miss-Parameters (-0,4). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible, y no deben inferirse del ajuste.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos moderados.
- VRAM en cuantizacion 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, unos 2 GB. No se publican versiones GGUF oficiales, por lo que habria que generarlas a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090, RTX 4080, RTX 3090 para desarrollo.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en bf16; en GPUs de 8 GB requiere cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras convertir a GGUF), Ollama (tras convertir), Transformers con `device_map="auto"`.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un modelo denso de 3B, se espera un throughput alto en vLLM con batching, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bfcl_Llama-3.2-3B_SR (este) | 3,2B | 128k (entreno 12k) | Function calling multi-turno con auto-reflexion | llama3.2 | Hugging Face, safetensors |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | Instruccion general | llama3.2 | Hugging Face, safetensors y GGUF |
| Gorilla LLM (modelos BFCL) | variable (7B+) | variable | Function calling especifico | variable | Hugging Face y leaderboard BFCL |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Instruccion general con buen tool calling | Apache 2.0 | Hugging Face, safetensors y GGUF |

La comparacion directa mas justa es contra el modelo base sin ajustar: este checkpoint mejora la exactitud Base de 29,3 a 42,9 en la metrica del paper, a costa de un entrenamiento muy especifico. Frente a Qwen2.5-3B-Instruct, la licencia Apache 2.0 de este ultimo es mas permisiva para uso comercial, pero no hay datos de BFCL comparables en la informacion disponible.

## Limitaciones y advertencias

- Especializacion extrema: el ajuste se ha hecho solo sobre 123 casos de `multi_turn_base` de BFCL. El rendimiento en otras tareas de function calling, en conversation general o en otros benchmarks no esta validado y puede degradarse respecto al modelo base.
- Riesgo de sobreajuste al benchmark: con 1.976 filas y 1 epoca, la mejora en los splits evaluados es real, pero el modelo puede estar aprendiendo sesgos del checker de Gorilla o del formato BFCL v4.
- Miss-Parameters sigue siendo bajo (14,3%), practicamente identico al paper (14,7%). El modelo no resuelve bien los casos donde faltan parametros, lo que limita su uso en produccion sin validacion externa de esquemas.
- Alucinacion de funciones y argumentos: como cualquier modelo de function calling, puede inventar nombres de funciones o valores de parametros no presentes en el esquema. Requiere validacion estricta contra el JSON Schema en produccion.
- Sesgos: no se han documentado evaluaciones de sesgo en la model card. Hereda los sesgos de Llama 3.2 3B Instruct y de los datos de entrenamiento de BFCL.
- Licencia Llama 3.2 Community License: permite uso comercial con restricciones (por ejemplo, si se superan los 700 millones de usuarios mensuales hay que solicitar licencia a Meta, y hay clausulas de uso aceptable). No es una licencia open source aprobada por la OSI.
- Idiomas: aunque el modelo base soporta 8 idiomas, el entrenamiento de function calling es en ingles (BFCL), por lo que el tool calling en castellano no esta validado.
- Reproducibilidad: el autor documenta decisiones que el paper no especifica (1 epoca, longitud maxima 12.288, perdida en todos los turnos), lo que puede generar diferencias con otras reproducciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/bfcl_Llama-3.2-3B_SR_bs16_ILSR.124.124_allturns
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto imagined-experience: https://github.com/patrickamadeus/imagined-experience
- Dataset osunlp/early-experience: https://huggingface.co/datasets/osunlp/early-experience
- Leaderboard BFCL de Gorilla: https://gorilla.cs.berkeley.edu/leaderboard.html
- Repositorio de Gorilla: https://github.com/ShishirPatil/gorilla
