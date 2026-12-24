# ninachaubal/mvm-autolora

## Resumen

`mvm-autolora` es una colección de nueve adaptadores LoRA de rango 4 en formato `peft` que aplican contratos de comportamiento definidos en especificaciones Markdown sobre tres modelos base abiertos de 26,4B a 35B parámetros: `thinkingmachines/Inkling-2-Mini`, `google/gemma-4-31B-it` y `Qwen/Qwen4-35B-A3B`. El repositorio lo publica el usuario `ninachaubal` y está pensado como prototipo de investigación experimental, no como material listo para producción.

La propuesta técnica es la destilación de contexto a partir de especificaciones declarativas (`specs/*.md`) sin usar ningún conjunto de datos externo: se entrenan 16 pasos locales de AdamW para que el modelo base, sin system prompt, reproduzca el comportamiento del mismo modelo con la especificación completa en contexto. Cada adaptador representa entre el 0,012 % y el 0,036 % de los parámetros del modelo base (de 3,08M a 11,25M parámetros) y se evalúa en tres benchmarks públicos: BFCL v3 de function calling, GSM8K de matemáticas e IFEval de seguimiento de instrucciones.

Su interés radica en la eficiencia en tokens de system prompt: los adaptadores ejecutan las capacidades con 0 tokens de system prompt, frente a los 1,3K-2,2K tokens que requiere inyectar la especificación completa, y con resultados cercanos o superiores a los del modelo con prompt mínimo en varios casos. Los delta tensors del repositorio se publican bajo licencia MIT, pero el uso de los adaptadores con cada modelo base queda sujeto a los términos de licencia del modelo ascendente correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 4 sobre modelos base transformer; delta tensores canonicalizados mediante SVD con QR fino y equilibrado de gauge (cB, cA, α/c²) sobre la variedad de peso de `weightspacelabs/theta-3B` (RMS 0,030) |
| Parametros totales | Adaptador: 3,08M (Inkling-2-Mini, 26,4B), 11,25M (Gemma-4-31B-it, 31B), 4,79M (Qwen4-35B-A3B, 35B). Modelo base: no disponible en el repositorio |
| Parametros activos | No aplica (el adaptador es rango 4; MoE solo en el modelo base Qwen4-35B-A3B, datos de parámetros activos no disponibles) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; los pesos se distribuyen en bf16 (safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | MIT (delta tensores del adaptador); sujeto a la licencia del modelo base ascendente |
| Formato de pesos | safetensors, librería `peft` (tamaño del repo: 0,2 GB) |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA de rango 4 que se compila de forma determinista desde una especificación Markdown (por ejemplo, `bfcl_function_calling.md`, `gsm8k_math.md` o `ifeval_strict.md`). El proceso, denominado destilación de contexto de especificación autosupervisada, entrena el modelo base durante 16 pasos locales de AdamW con el objetivo de que el modelo sin system prompt iguale al modelo con la especificación completa en contexto, sin usar ningún dataset externo. Tras el entrenamiento, los delta tensores se canonicalizan con un SVD con descomposición QR fina y se reequilibra el gauge de PEFT mediante la reparametrización (cB, cA, α/c²) para situarlos sobre la variedad de pesos de `weightspacelabs/theta-3B` (RMS 0,030). Las nueve variantes cumplen `on_theta_manifold = true` con un `roundtrip_global_r2` entre 0,822 y 0,829.

Los modelos base afectados son dos densos (Inkling-2-Mini de 26,4B y Gemma-4-31B-it de 31B en 60 capas) y uno híbrido MoE+PLE (Qwen4-35B-A3B). El repositorio no documenta los datos de entrenamiento de los modelos base ni si estos incluyeron RLHF o DPO; la única información de entrenamiento propia disponible es la del procedimiento mvm v0.8.0 descrito arriba.

## Capacidades

- Function calling: los adaptadores `bfcl` aplican el contrato de especificación de BFCL v3 sin system prompt.
- Razonamiento matemático: los adaptadores `gsm8k` reproducen el formato de respuesta `####` de GSM8K y el razonamiento paso a paso del modelo base.
- Seguimiento estricto de instrucciones: los adaptadores `ifeval` aplican los criterios estrictos de IFEval.
- Eliminación de tokens de system prompt: ejecutan las capacidades con 0 tokens de system prompt frente a 88-2.242 tokens según el caso.
- Compatibilidad con modelos base de código abierto de 26,4B-35B: Inkling-2-Mini, Gemma-4-31B-it y Qwen4-35B-A3B.
- Evaluaciones basadas en `benchmarks.png` y en tablas del README con `n=30` ítems por suite.
- Nota: los resultados del tercer benchmark `qwen4-35b-a3b-gsm8k` aparecen truncados en la información disponible (`86.67%` visible como dato parcial).

## Casos de uso

- Integración de function calling sin system prompt: un backend que debe invocar herramientas según contratos JSON puede cargar el adaptador `bfcl` y prescindir de la especificación de ~1.700-2.200 tokens por llamada, con lo que se reduce el coste por petición en entornos con muchas llamadas.
- Servicio de atención al cliente con seguimiento estricto de formato: los adaptadores `ifeval` permiten respetar restricciones de formato y estructura sin repetir instrucciones en cada petición, útil para chat multi-turno donde la ventana se comparte con historial.
- Cálculo matemático en pipelines de asistencia: el adaptador `gsm8k` permite obtener el formato `####` y el razonamiento asociado con 0 tokens de system prompt, lo que reduce la latencia de entrada en tareas de resolución numérica.
- Agentes con múltiples herramientas: usar los adaptadores de BFCL como capa de comportamiento base de un agente que, en cada paso, decide qué función llamar sin cargar el esquema completo en el contexto.
- Evaluación de pipelines PEFT: el repositorio sirve para comparar con precisión la pérdida de rendimiento entre un adaptador compilado sin datos y el prompt completo, útil como referencia técnica en laboratorios de investigación.
- Prototipado investigador de compilación de especificaciones a pesos: `mvm v0.8.0` permite reproducir el proceso de destilación de especificaciones para nuevos contratos Markdown sobre modelos base abiertos.
- Optimización de coste de inferencia en despliegues con modelos de 26B-35B: al reducir el contexto de sistema, se liberan tokens de la ventana para el historial de conversación, lo que es relevante en despliegues con límites estrictos de TPS.

## Benchmarks y rendimiento

Evaluaciones con `n=30` ítems bloqueados por suite en tres benchmarks públicos (`google/IFEval`, BFCL v3, `openai/gsm8k`), comparando el modelo base sin prompt, con prompt mínimo y con la especificación completa, frente al modelo base con AutoLoRA (0 tokens de system prompt):

| Adaptador | Modelo base | Benchmark | Sin prompt | Prompt mínimo | Espec. completa | + AutoLoRA |
|---|---|---|---|---|---|---|
| inkling2-mini-bfcl | Inkling-2-Mini (26,4B) | BFCL | 0,00 % | 70,00 % (88 tok) | 76,67 % (2.242 tok) | 73,33 % |
| inkling2-mini-gsm8k | Inkling-2-Mini (26,4B) | GSM8K | 0,00 % | 90,00 % (26 tok) | 93,33 % (1.317 tok) | 93,33 % |
| inkling2-mini-ifeval | Inkling-2-Mini (26,4B) | IFEval | 63,33 % / 67,39 % | — | 70,00 % / 78,26 % (1.922 tok) | 60,00 % / 67,39 % |
| gemma-4-31b-it-bfcl | Gemma-4-31B-it (31B) | BFCL | 0,00 % | 80,00 % (71 tok) | 76,67 % (1.778 tok) | 80,00 % |
| gemma-4-31b-it-gsm8k | Gemma-4-31B-it (31B) | GSM8K | 0,00 % | 20,00 % (26 tok) | 96,67 % (1.297 tok) | 90,00 % |
| gemma-4-31b-it-ifeval | Gemma-4-31B-it (31B) | IFEval | 70,00 % / 78,26 % | — | 93,33 % / 93,48 % (1.679 tok) | 76,67 % / 80,43 % |
| qwen4-35b-a3b-bfcl | Qwen4-35B-A3B (35B) | BFCL | 0,00 % | 73,33 % (68 tok) | 80,00 % (1.716 tok) | 63,33 % |
| qwen4-35b-a3b-gsm8k | Qwen4-35B-A3B (35B) | GSM8K | 0,00 % | 43,33 % (27 tok) | 96,67 % (1.309 tok) | 86,67 % (dato parcial en la información disponible) |

Cada adaptador reporta un `Theta` $R^2$ entre 0,8224 y 0,8293. Las métricas detalladas de longitud de salida y de irrelevancia se detallan en la tabla del README (`len.`, `irrel.`, `out`), pero no se han publicado resultados adicionales como MMLU o HumanEval.

## Requisitos de hardware

- El adaptador pesa 0,2 GB y los delta tensores deben cargarse junto con un modelo base de 26B-35B; la VRAM de inferencia depende del modelo base y de su cuantización, no del adaptador.
- VRAM estimada para el modelo base en bf16: decenas de GB (no disponible cuantificación ni tablas de memoria en el repositorio).
- GPU recomendadas para los modelos base: no disponibles en la información; con parámetros de 26B-35B, los despliegues en bf16 requieren GPU de centro de datos (A100/H100 y equivalentes) y las cuantizaciones de menor precisión permiten GPU de consumo con VRAM suficiente, dato no confirmado por el repositorio.
- Cabe en consumer GPU únicamente mediante cuantización del modelo base; dato no confirmado.
- Opciones de despliegue: no documentadas; al ser adaptadores `peft` en safetensors, son compatibles con la pila de Hugging Face `transformers`+`peft`, pero el repositorio no detalla vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (datos disponibles en el repo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mvm-autolora (Inkling-2-Mini) | 3,08M adaptador sobre 26,4B | no disponible | BFCL 73,33 %; GSM8K 93,33 %; IFEval 60,00 % | MIT (adaptador) | Hugging Face |
| mvm-autolora (Gemma-4-31B-it) | 11,25M adaptador sobre 31B | no disponible | BFCL 80,00 %; GSM8K 90,00 %; IFEval 76,67 % | MIT (adaptador) | Hugging Face |
| mvm-autolora (Qwen4-35B-A3B) | 4,79M adaptador sobre 35B | no disponible | BFCL 63,33 %; GSM8K 86,67 % (parcial) | MIT (adaptador) | Hugging Face |
| LoRA estándar de Hugging Face (`peft`) | no disponible | no disponible | no disponible | MIT y otras | Hugging Face |

No se han identificado en la información disponible adaptadores comparables de destilación de especificaciones a LoRA de rango 4 sobre modelos de 26B-35B; los resultados no son directamente comparables con checkpoints de modelos completos de la misma categoría.

## Limitaciones y advertencias

- Prototipo experimental: el autor lo declara explícitamente no apto para producción ("expect rough edges, honest negative results, and active iteration; not intended for production deployment").
- Evaluaciones con `n=30` ítems por suite, lo que produce intervalos de confianza amplios y una fiabilidad estadística limitada.
- Empeoramiento en algunos casos: el adaptador `ifeval` de Inkling-2-Mini baja del 63,33 % al 60,00 % respecto al modelo sin prompt, y el adaptador BFCL de Qwen4-35B-A3B baja al 63,33 % frente al 80,00 % con especificación completa.
- Brecha respecto a la especificación completa: en IFEval de Gemma-4-31B-it, el adaptador obtiene 76,67 % frente al 93,33 % con la especificación completa; no todos los contratos se compilan al mismo nivel de rendimiento.
- La información no reporta sesgos, alucinación ni cobertura idiomática; el README no documenta idiomas soportados ni una evaluación de seguridad.
- Restricción de licencia: aunque los delta tensores son MIT, deben aplicarse las licencias de `thinkingmachines/Inkling-2-Mini`, `google/gemma-4-31B-it` y `Qwen/Qwen4-35B-A3B`, que el repositorio no detalla.
- Repositorio sin descargas ni likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso ni validación externa.
- El contenido de la entrada `qwen4-35b-a3b-gsm8k` aparece truncado en la información disponible; el dato de 86,67 % es parcial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ninachaubal/mvm-autolora
- Repositorio del proyecto Model Vending Machine: https://github.com/ninachaubal/mvm
- Modelo base del procedimiento `mvm`: https://huggingface.co/ninachaubal/mvm-theta3b
- Variedad de pesos de referencia: https://huggingface.co/weightspacelabs/theta-3B
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo base Gemma-4-31B-it: https://huggingface.co/google/gemma-4-31B-it
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección de checkpoints `mvm v0.8 Demo Checkpoints`: https://huggingface.co/collections/ninachaubal/mvm-v08-demo-checkpoints-6b27363efa481a4771190fd1
- Checkpoint `embiggened-gemma`: https://huggingface.co/ninachaubal/embiggened-gemma
- Checkpoint `Llama-3.2-Slama`: https://huggingface.co/ninachaubal/Llama-3.2-Slama
- Checkpoint `solmo`: https://huggingface.co/ninachaubal/solmo
