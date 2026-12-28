# walter-bd/Qwen3.5-4B-DiscoLoop-LoRA

## Resumen

`walter-bd/Qwen3.5-4B-DiscoLoop-LoRA` es un adaptador LoRA de PEFT sobre el modelo base `Qwen/Qwen3.5-4B`, publicado por el usuario walter-bd el 28 de diciembre de 2026. El adaptador, denominado `Arm3_Idempotent`, tiene 3,84 millones de parámetros entrenables (`r=16` sobre las capas de atención completa `[3, 7, 11, 15, 19, 23, 27, 31]`) y se acompaña de un controlador de slots discretos entrenado con el currículo sintético multi-paso DiscoLoop (`T1` de pointer chasing y `T3` de seguimiento de estado aritmético, con regularización KL sobre prosa held-out de 0,00291).

El interés técnico del proyecto está en su modo de despliegue `k=1` prefill-only: el adaptador actúa únicamente durante el prefill del prompt para organizar la caché KV y se desactiva durante la generación de las etiquetas think y de la respuesta, con lo que se elimina la sobrecarga de FLOPs en decodificación y se evita la deriva de formato. Según los resultados publicados por el autor, el adaptador alcanza paridad estadística con el modelo nativo en MMLU-Pro estratificado (`n=280`, tope de 8.192 tokens): 70,36 % frente a 70,00 %, con una mejora de 76,47 % frente a 62,50 % en precisión condicionada a cierre en los ítems largos de la segunda pasada.

Se trata de un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, orientado a reproducir el currículo DiscoLoop y a evaluar su efecto en modelos Qwen3.5 de distintos tamaños (0,8B, 2B y 4B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre `Qwen/Qwen3.5-4B`; rango `r=16` en capas de atención completa `[3, 7, 11, 15, 19, 23, 27, 31]` más controlador de slots discretos |
| Parametros totales | 3,84 M en el adaptador LoRA; el modelo base `Qwen3.5-4B` se mantiene congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; las evaluaciones se realizaron con topes de 4.096 y 8.192 tokens |
| Tipos de cuantizacion | GGUF (adaptador LoRA en GGUF, probado sobre `unsloth/Qwen3.5-4B-GGUF` en `UD-Q4_K_XL` y `UD-IQ2_XXS`); BF16 en el modelo base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT), `adapter_config.json`, `Arm3_Idempotent_4B_lora.gguf` (llama.cpp), `Arm3_Idempotent_4B_faithful_ckpt.pt` (checkpoint completo) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `Qwen/Qwen3.5-4B` (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) con los pesos base congelados. El entrenamiento utiliza el currículo sintético multi-paso DiscoLoop `Arm3_Idempotent`, con tareas de profundidad 1 a 4: `T1` (pointer chasing) y `T3` (seguimiento de estado aritmético), complementadas con una regularización KL de 0,00291 sobre prosa held-out para preservar el comportamiento zero-shot del modelo base. La model card menciona que el modelo base emplea DeltaNet, ya que el colapso observado en cuantización de 2 bits se atribuye a que esta arquitectura entra en bucles de repetición.

La innovación principal es el esquema de despliegue `k=1` prefill-only: el adaptador se ejecuta durante el prefill del prompt (organizando la caché KV) y se desactiva en la decodificación, de modo que no añade FLOPs en tiempo de decodificación ni provoca deriva en el formato de respuesta. En PyTorch se activa con `--lora-prefill-only` y en `llama.cpp` parcheado con `LLAMA_LORA_PREFILL_ONLY=1`. El autor reporta generalización OOD en `T3_JointOOD` del 89,1 % en modo automático y 90,6 % con overshoot `+2`, con escalado monótono entre tamaños: 0,8B 79,7 % → 2B 85,9 % → 4B 89,1 %.

## Capacidades

- Razonamiento multi-paso con etiquetas think, entrenado específicamente para tareas de seguimiento de estado y pointer chasing de profundidad 1 a 4.
- Seguimiento de estado aritmético y generalización OOD en tareas sintéticas (`T3_JointOOD` 89,1 %).
- Evaluación zero-shot en MMLU-Pro estratificado con plantilla `SINGLE_ANSWER_TEMPLATE` y scorer estricto `ANSWER: $LETTER`.
- Preservación del comportamiento zero-shot en prosa gracias a la regularización KL (0,00291).
- Compatibilidad con `peft` en PyTorch y con `llama.cpp` mediante adaptador LoRA en GGUF.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo específicas del adaptador.

## Casos de uso

- Investigación sobre currículos sintéticos de razonamiento: el adaptador permite reproducir el entrenamiento DiscoLoop `Arm3_Idempotent` sobre Qwen3.5-4B y comparar el efecto del currículo frente al modelo base en tareas de pointer chasing y seguimiento de estado aritmético.
- Evaluación de generalización OOD: los checkpoints y resultados incluidos (`TRAIN_4B_FAITHFUL_RESULTS.json`) permiten medir el escalado del currículo entre 0,8B, 2B y 4B y validar la transferencia a `T3_JointOOD` con overshoot `+2`.
- Despliegue con sobrecarga cero en decodificación: el modo `k=1` prefill-only permite integrar el adaptador en pipelines de inferencia existentes con `llama.cpp` (`LLAMA_LORA_PREFILL_ONLY=1`) sin coste adicional de FLOPs durante la generación ni cambios en el formato de salida.
- Benchmarking de cuantización: el adaptador GGUF se ha probado sobre `UD-Q4_K_XL` (2,91 GB) y `UD-IQ2_XXS` (1,52 GB), lo que permite estudiar la interacción entre cuantización agresiva y adaptadores LoRA en arquitecturas con DeltaNet.
- Análisis de razonamiento largo: con topes de 8.192 tokens y una precisión condicionada a cierre del 77,25 % frente al 75,97 % del nativo, el adaptador es adecuado para experimentos sobre ítems de razonamiento extenso en MMLU-Pro.
- Reproducibilidad de artefactos PEFT: al incluir `adapter_config.json`, `adapter_model.safetensors` y el checkpoint completo `.pt`, sirve como referencia para estudiar la carga y fusión de adaptadores LoRA sobre modelos Qwen3.5.

## Benchmarks y rendimiento

Evaluación zero-shot con Inspect AI, plantilla `SINGLE_ANSWER_TEMPLATE`, scorer estricto `ANSWER: $LETTER` y muestreo oficial de Qwen3.5 Thinking (`temperature=0.6`, `top_p=0.95`, `top_k=20`, `presence_penalty=1.5`). Conjunto `TIGER-Lab/MMLU-Pro` estratificado, `n=280` (20 por categoría × 14).

BF16 a precisión completa, tope simétrico de 8.192 tokens (pasada 1 a 4.096 y pasada 2 a 8.192 sobre ítems truncados):

| Arm (`n=280`) | Pass 1 (4.096) | Pass 2 (8.192) | Merged (8.192) | Closed think | Acc when Closed | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| 4B BF16 Native | 53,93 % (151/280) | 47,87 % (45/94) | 70,00 % (196/280) | 92,1 % | 75,97 % | 3.320 |
| 4B BF16 DiscoLoop (`--lora-prefill-only`) | 51,79 % (145/280) | 55,91 % (52/93) | 70,36 % (197/280) | 91,1 % | 77,25 % | 3.334 |

Comparación pareada (`n=280`, tope 8.192): 183 aciertos en ambos, 70 fallos en ambos, 14 victorias de DiscoLoop frente a 13 del nativo (+0,36 pp, McNemar exacto `p = 1.000`). En los ítems largos de la pasada 2, DiscoLoop obtiene 76,47 % de precisión condicionada a cierre frente al 62,50 % del nativo.

Comparación con GGUF cuantizado (tope de 4.096 tokens, `n=280`):

| Arm (4.096, `n=280`) | Strict Acc | Loose Acc | Closed think | Avg Tokens | Notas |
|---|---:|---:|---:|---:|---|
| `unsloth/Qwen3.5-4B-GGUF` `UD-Q4_K_XL` (2,91 GB) Native | 50,36 % | 50,36 % | 63,6 % | 2.946 | Baseline 4 bits |
| `UD-Q4_K_XL` + DiscoLoop GGUF (`LLAMA_LORA_PREFILL_ONLY=1`) | 48,57 % | 48,57 % | 61,4 % | 2.840 | −106 tokens; sin deriva de formato |
| `UD-IQ2_XXS` (1,52 GB) Native | 5,36 % | 5,71 % | 8,6 % | 3.966 | Colapso de DeltaNet en bucles de repetición |
| `UD-IQ2_XXS` + DiscoLoop GGUF (LoRA activo en decodificación) | 1,07 % | 4,29 % | 10,7 % | 3.234 | Base de 2 bits ya colapsada |

Resultados sintéticos OOD reportados: `T3_JointOOD` 89,1 % automático y 90,6 % con overshoot `+2`; escalado 0,8B 79,7 % → 2B 85,9 % → 4B 89,1 %.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. El adaptador LoRA ocupa 3,84 M de parámetros y el repositorio completo 0,1 GB; el modelo base `Qwen3.5-4B` debe cargarse aparte.
- El autor no especifica GPU recomendadas.
- El adaptador GGUF se ha probado sobre `unsloth/Qwen3.5-4B-GGUF` en `UD-Q4_K_XL` (2,91 GB) y `UD-IQ2_XXS` (1,52 GB), lo que indica que el despliegue previsto es mediante `llama.cpp` con cuantizaciones de 4 y 2 bits.
- Opciones de despliegue documentadas: `peft` en PyTorch con la bandera `--lora-prefill-only`, y `llama.cpp` parcheado con la variable de entorno `LLAMA_LORA_PREFILL_ONLY=1`.
- Latencia y throughput: no disponibles. Sí se reporta el número medio de tokens generados en MMLU-Pro: 3.320 (BF16 nativo), 3.334 (BF16 DiscoLoop), 2.946 (`UD-Q4_K_XL` nativo), 2.840 (`UD-Q4_K_XL` + DiscoLoop), 3.966 (`UD-IQ2_XXS` nativo) y 3.234 (`UD-IQ2_XXS` + DiscoLoop).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro (`n=280`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `walter-bd/Qwen3.5-4B-DiscoLoop-LoRA` | 3,84 M (LoRA) sobre 4B | Hasta 8.192 en evaluación | 70,36 % (BF16, merged 8.192) | Apache 2.0 | Hugging Face, 0 descargas |
| `Qwen/Qwen3.5-4B` (nativo) | 4B | No disponible | 70,00 % (BF16, merged 8.192) | No disponible en la información | Modelo base referenciado |
| `unsloth/Qwen3.5-4B-GGUF` `UD-Q4_K_XL` (nativo) | 4B cuantizado a 4 bits (2,91 GB) | No disponible | 50,36 % (tope 4.096) | No disponible en la información | Hugging Face |
| `unsloth/Qwen3.5-4B-GGUF` `UD-IQ2_XXS` (nativo) | 4B cuantizado a 2 bits (1,52 GB) | No disponible | 5,36 % (tope 4.096) | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- El adaptador no mejora al modelo base en MMLU-Pro BF16 a tope 8.192: la diferencia de +0,36 pp no es estadísticamente significativa (McNemar exacto `p = 1.000`). En GGUF `UD-Q4_K_XL` a tope 4.096 el adaptador rinde ligeramente peor (48,57 % frente a 50,36 %).
- En cuantización `UD-IQ2_XXS` el modelo base colapsa en bucles de repetición (5,36 % de precisión estricta), y el adaptador no lo recupera (1,07 %). No debe desplegarse en 2 bits.
- El modo `k=1` prefill-only requiere parches específicos (`--lora-prefill-only` en PyTorch o `LLAMA_LORA_PREFILL_ONLY=1` en `llama.cpp`); sin ellos el adaptador permanece activo en decodificación y puede introducir deriva de formato.
- Los benchmarks se limitan a MMLU-Pro estratificado (`n=280`) y a tareas sintéticas del propio currículo DiscoLoop; no hay evaluación en otros dominios (código, matemáticas, multilingüismo).
- No se documentan sesgos conocidos ni riesgos de alucinación específicos del adaptador; al heredar el modelo base `Qwen3.5-4B`, comparte los sesgos y riesgos de este.
- La licencia Apache 2.0 se declara para el adaptador; no se especifica la licencia del modelo base en la información disponible, por lo que conviene verificarla antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y el recuento de parámetros no está verificado según la propia plataforma; se trata de un artefacto de investigación sin validación comunitaria.
- El autor reporta que el adaptador no añade FLOPs en decodificación, pero no se han publicado mediciones de latencia o throughput que lo confirmen.

## Enlaces

- Hugging Face: https://huggingface.co/walter-bd/Qwen3.5-4B-DiscoLoop-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantizaciones GGUF del modelo base: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Conjunto de evaluación: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
