# ninachaubal/mvm-autolora

## Resumen

`mvm-autolora` es una colección de nueve adaptadores LoRA de rango 4 publicados en formato PEFT sobre Hugging Face, desarrollada por el usuario `ninachaubal` dentro del proyecto Model Vending Machine (`mvm v0.8.0`). Cada adaptador se compila a partir de una especificación declarativa en Markdown (tres especificaciones: `bfcl_function_calling.md`, `gsm8k_math.md` e `ifeval_strict.md`) y se empareja con uno de tres modelos base congelados de entre 26,4B y 35B parámetros: `thinkingmachines/Inkling-2-Mini`, `google/gemma-4-31B-it` y `Qwen/Qwen4-35B-A3B`.

El objetivo del proyecto es inyectar contratos de comportamiento —formato estricto de llamadas a herramientas, formato de respuesta matemática e instrucciones de formato— directamente en los pesos del modelo mediante destilación de contexto auto-supervisada en 16 pasos de AdamW, sin usar un conjunto de datos de entrenamiento externo. El resultado permite operar con cero tokens de system prompt, lo que reduce el coste y la latencia de entrada en producción.

Los adaptadores son extremadamente ligeros: entre 3,08M y 11,25M de parámetros, es decir, entre el 0,012% y el 0,036% del modelo base. Además, se canonicalizan mediante SVD thin-QR y se equilibran con gauge PEFT `(cB, cA, α/c²)` sobre la variedad de pesos de `weightspacelabs/theta-3B` (RMS 0,030), con un `roundtrip_global_r2` de 0,822 a 0,829 en los nueve adaptadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA de rango 4 (PEFT) sobre modelos base transformer densos y MoE híbrido |
| Parametros totales | 3,08M (Inkling-2-Mini), 11,25M (Gemma-4-31B-it), 4,79M (Qwen4-35B-A3B) |
| Parametros activos | No aplica a los adaptadores; el modelo base `Qwen/Qwen4-35B-A3B` es MoE híbrido (35B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

Los adaptadores son matrices LoRA de rango 4 acopladas a capas del modelo base congelado. Se compilan a partir de especificaciones Markdown mediante destilación de contexto auto-supervisada: 16 pasos locales de AdamW enseñan al modelo sin system prompt a replicar el comportamiento del modelo base cuando se le proporciona la especificación completa en el prompt. No se emplea ningún dataset de entrenamiento externo.

Tras el entrenamiento, cada adaptador se canonicaliza con SVD thin-QR y se equilibra con gauge PEFT `(cB, cA, α/c²)` sobre la variedad de pesos de `weightspacelabs/theta-3B`, con un RMS de 0,030. Los nueve adaptadores cumplen `on_theta_manifold = true` y presentan un `roundtrip_global_r2` entre 0,822 y 0,829. El repositorio incluye además checkpoints standalone de expansión de anchura y profundidad de 1B a 4B en repos hermanos (`ninachaubal/embiggened-gemma`, `ninachaubal/Llama-3.2-Slama` y `ninachaubal/solmo`).

## Capacidades

- Generación de texto y razonamiento matemático con formato estricto (`####` para GSM8K).
- Llamadas a funciones y herramientas con salida JSON estricta: modo `simple`, `multiple`, `parallel` y abstención ante irrelevancia (`[]`).
- Cumplimiento estricto de instrucciones de formato (IFEval): restricciones de longitud, formato y estructura.
- Operación con cero tokens de system prompt, lo que elimina el coste de contexto asociado a las especificaciones.
- Compatibilidad con PEFT para carga sobre el modelo base congelado.
- No se documentan capacidades de visión, audio, agentes multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Llamadas a herramientas en producción: el adaptador `bfcl` inyecta el contrato de llamada directamente en los pesos, de modo que el modelo emite JSON estricto sin consumir los 1,7K–2,2K tokens de especificación que requeriría el prompt completo.
- Pipeline de agentes con presupuesto de contexto ajustado: al operar con cero tokens de system prompt, se libera ventana de contexto para el historial de conversación y los resultados de herramientas.
- Resolución de problemas matemáticos en entornos de evaluación: el adaptador `gsm8k` mantiene el formato `####` y el razonamiento matemático con 86,67%–93,33% de precisión en `n=30` ítems.
- Generación con restricciones de formato (informes, plantillas, respuestas estructuradas): el adaptador `ifeval` aplica restricciones de longitud y formato sin prompt adicional.
- Despliegue en entornos con modelos base congelados: al ser adaptadores de 3M–11M de parámetros, se pueden intercambiar por tarea sin recargar el modelo base.
- Evaluación comparativa de técnicas de destilación de especificaciones: el repositorio proporciona resultados reproducibles en IFEval, BFCL v3 y GSM8K para tres modelos base distintos.

## Benchmarks y rendimiento

Evaluaciones con `n=30` ítems bloqueados por suite, comparando el modelo base sin prompt, con prompt mínimo, con especificación completa y con el adaptador AutoLoRA (cero tokens de sistema):

| Adaptador | Modelo base | Sin prompt | Prompt mínimo | Spec completa | + AutoLoRA (0 tok) |
|---|---|---:|---:|---:|---:|
| `inkling2-mini-bfcl` | Inkling-2-Mini (26,4B) | 0,00% | 70,00% | 76,67% | 73,33% |
| `inkling2-mini-gsm8k` | Inkling-2-Mini (26,4B) | 0,00% | 90,00% | 93,33% | 93,33% |
| `inkling2-mini-ifeval` | Inkling-2-Mini (26,4B) | 63,33% / 67,39% | — | 70,00% / 78,26% | 60,00% / 67,39% |
| `gemma-4-31b-it-bfcl` | Gemma-4-31B-it (31B) | 0,00% | 80,00% | 76,67% | 80,00% |
| `gemma-4-31b-it-gsm8k` | Gemma-4-31B-it (31B) | 0,00% | 20,00% | 96,67% | 90,00% |
| `gemma-4-31b-it-ifeval` | Gemma-4-31B-it (31B) | 70,00% / 78,26% | — | 93,33% / 93,48% | 76,67% / 80,43% |
| `qwen4-35b-a3b-bfcl` | Qwen4-35B-A3B (35B) | 0,00% | 73,33% | 80,00% | 63,33% |
| `qwen4-35b-a3b-gsm8k` | Qwen4-35B-A3B (35B) | 0,00% | 43,33% | 96,67% | 86,67% |
| `qwen4-35b-a3b-ifeval` | Qwen4-35B-A3B (35B) | 36,67% / 50,00% | — | 53,33% / 63,04% | 63,33% / 67,39% |

En BFCL v3 se reporta coincidencia exacta de AST JSON estricta, con variantes de formato agnóstico y abstención de irrelevancia. En IFEval se reportan dos métricas separadas por barra. Los resultados muestran que el adaptador iguala o supera al prompt de especificación completa en varios casos (Gemma BFCL, Inkling GSM8K, Qwen IFEval), pero queda por debajo en otros (Qwen BFCL: 63,33% frente a 80,00%).

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma específica para los adaptadores; depende del modelo base (26,4B–35B parámetros), que en bf16 requiere aproximadamente 53–70 GB.
- GPU recomendadas: no disponible en la documentación; por tamaño del modelo base, se necesitan A100 80GB, H100 o configuraciones multi-GPU.
- GPU de consumo: los modelos base de 26B–35B no caben en GPU de consumo en precisión completa; con cuantización de 4 bits podrían aproximarse a 16–20 GB, pero no se documenta soporte.
- Opciones de despliegue: PEFT sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El beneficio declarado es la eliminación de 1,3K–2,2K tokens de system prompt por llamada.

## Comparativa con modelos similares

No disponible. No se han identificado adaptadores LoRA comparables en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks usan `n=30` ítems por suite, una muestra pequeña que limita la significación estadística.
- En varios casos el adaptador rinde por debajo del prompt de especificación completa: Qwen BFCL (63,33% frente a 80,00%), Gemma IFEval (76,67% frente a 93,33%) e Inkling IFEval (60,00% frente a 70,00%).
- El adaptador `qwen4-35b-a3b-bfcl` reduce el rendimiento respecto al prompt mínimo del modelo base (63,33% frente a 73,33%).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos.
- La licencia MIT permite uso comercial, pero el uso queda sujeto a las licencias de los modelos base (Inkling-2-Mini, Gemma-4-31B-it y Qwen4-35B-A3B), que no se detallan.
- El método de entrenamiento (16 pasos de AdamW sin dataset externo) es poco convencional y no se ha validado de forma independiente.
- Riesgo de alucinación: no documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ninachaubal/mvm-autolora
- Repositorio del proyecto: https://github.com/ninachaubal/mvm
- `ninachaubal/mvm-theta3b`: https://huggingface.co/ninachaubal/mvm-theta3b
- `weightspacelabs/theta-3B`: https://huggingface.co/weightspacelabs/theta-3B
- `thinkingmachines/Inkling-2-Mini`: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- `google/gemma-4-31B-it`: https://huggingface.co/google/gemma-4-31B-it
- `Qwen/Qwen4-35B-A3B`: https://huggingface.co/Qwen/Qwen4-35B-A3B
- `ninachaubal/embiggened-gemma`: https://huggingface.co/ninachaubal/embiggened-gemma
- `ninachaubal/Llama-3.2-Slama`: https://huggingface.co/ninachaubal/Llama-3.2-Slama
- `ninachaubal/solmo`: https://huggingface.co/ninachaubal/solmo
- BFCL v3: https://github.com/gorilla-llm/Berkeley-Function-Calling-Leaderboard
