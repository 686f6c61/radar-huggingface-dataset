# prithivMLmods/Nanbeige4.3-3B-pi-adapted-GGUF

## Resumen

Nanbeige4.3-3B-pi-adapted-GGUF es una colección de cuantizaciones GGUF del checkpoint fusionado `harness-hub/Nanbeige4.3-3B-pi-adapted`, un modelo de 3B parámetros basado en `Nanbeige/Nanbeige4.3-3B` al que se le ha incorporado un adaptador LoRA entrenado con AsyncGRPO para actuar como agente de programación bajo el arnés `pi`. El modelo está pensado para inferencia local con `llama.cpp` y para tareas de agentes de terminal y edición de código en múltiples turnos.

La arquitectura subyacente es un transformer con capas "looped" (22 capas en bucle con archivos de modelado personalizados `configuration_nanbeige.py` y `modeling_nanbeige.py`), ventana de contexto de 131k tokens y soporte de modo de razonamiento (etiquetas think) con `enable_thinking=true` y `preserve_thinking=true`. El adaptador LoRA (r=32, alpha=64, 47,9M parámetros entrenables sobre q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj) se entrenó durante 40 pasos con recompensa binaria sobre entornos sandbox de Harbor (`UltraTerminal`, split hard).

La relevancia de esta publicación es doble: por un lado ofrece el modelo ya fusionado en BF16 y cuantizado en múltiples formatos (desde IQ2_XXS de 1,37 GB hasta BF16 de 8,34 GB) para ejecución local sin soporte de LoRA en tiempo de ejecución; por otro incluye un draft model DFlash 2 de decodificación especulativa por difusión de bloques que acelera la generación de forma sin pérdida (lossless) en `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas looped (22 capas), archivos de modelado personalizados Nanbeige |
| Parametros totales | 3B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131k tokens |
| Tipos de cuantizacion | BF16, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_NL, Q8_0 (draft dflash2) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (y BF16 standalone del checkpoint base) |

## Arquitectura y entrenamiento

El modelo base `Nanbeige/Nanbeige4.3-3B` emplea una arquitectura de transformer con capas en bucle ("looped transformer"), con 22 capas que reutilizan pesos en varias iteraciones. Sobre ese base se aplicó un adaptador LoRA de rango 32 y alpha 64 con 47,9M parámetros entrenables que cubre las proyecciones de atención (q, k, v, o) y de MLP (gate, up, down) en las 22 capas. El adaptador se entrenó durante 40 pasos con AsyncGRPO (TRL) en entornos sandbox de Harbor, usando el split hard del dataset `UltraTerminal` y una recompensa binaria pura verificada por ejecución.

El checkpoint fusionado se sirve con `--trust-remote-code` y un `chat_template.jinja` que preserva el prefijo de razonamiento, lo que permite mantener las etiquetas think entre turnos (`preserve_thinking=true`). La generación local se acelera con DFlash 2, un drafter de difusión de bloques que predice un bloque completo de tokens candidatos en un solo forward pass; el modelo objetivo verifica el bloque en un paso, de modo que la decodificación es lossless (la salida greedy coincide exactamente con el objetivo y el muestreo preserva su distribución).

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento activable (etiquetas think).
- Agente de programación multi-turno orientado a tareas de terminal y edición de código (entrenado bajo el arnés `pi`).
- Razonamiento multi-paso con hasta 20.480 tokens de salida por turno y ventana de 131k tokens.
- Soporte de tool calling / function calling implícito en el flujo de agente de terminal.
- Decodificación especulativa con draft model DFlash 2 (aceleración lossless en `llama.cpp`).
- Cuantización con importance matrix (imatrix) para preservar calidad en formatos de baja precisión.
- Capacidades multilingües: limitadas a inglés según la model card.

## Casos de uso

- Agente de terminal autónomo: el modelo puede ejecutar bucles de razonamiento y llamadas a herramientas sobre un sandbox para resolver tareas de Terminal-Bench; su entrenamiento con recompensa binaria verificada en `UltraTerminal` lo hace adecuado para entornos donde la corrección se comprueba por ejecución.
- Asistente de edición de código en IDE local: con 131k tokens de contexto y `preserve_thinking=true`, puede mantener el hilo de razonamiento entre turnos en sesiones largas de refactorización o depuración.
- Automatización de tareas de shell en CI: integrado vía `llama-cli` o servidor compatible con endpoints, puede generar y validar comandos de shell en pipelines donde la verificación es determinista.
- Inferencia local en portátil o estación de trabajo sin GPU dedicada: las cuantizaciones IQ3/IQ4 (1,8–2,5 GB) permiten ejecutar el modelo en CPU con RAM modesta, manteniendo el comportamiento de agente.
- Despliegue en GPU de consumo con decodificación especulativa: cargando el draft DFlash 2 Q8_0 (931 MB) junto al modelo objetivo se reduce la latencia de generación en tareas de código, manteniendo salida idéntica al modelo objetivo en modo greedy.
- Evaluación de agentes en entornos reproducibles: al ser un checkpoint fusionado con plantilla de chat que preserva el prefijo de razonamiento, sirve como referencia para comparar arneses de agente (`pi`, `harbor`) sin depender de soporte LoRA en runtime.
- Generación de código asistida en entornos con restricciones de memoria: la variante IQ2_M (1,66 GB) permite ejecutar el modelo en dispositivos con menos de 4 GB de RAM disponible, a costa de pérdida de calidad.

## Benchmarks y rendimiento

Los datos publicados en la model card del adaptador (medidos bajo `pi`, no reevaluados sobre este checkpoint standalone):

| Benchmark | Base | Adaptado (pi) | Delta |
|---|---|---|---|
| Terminal-Bench 2.1 (Pass@1) | 46,0% | 58,0% | +12,8 puntos (paired) |
| SWE-bench Pro (hard 51) | 35,3% | 43,1% | +7,8 puntos (paired) |

Además, según la model card del adaptador, el modelo adaptado reduce la densidad de razonamiento por turno entre un 9% y un 14%, el wall time entre un 18% y un 22% y el total de tokens de salida entre un 8% y un 23% en tareas que ambos modelos resuelven. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache): BF16 ≈ 8,3 GB; IQ4_NL ≈ 2,5 GB; IQ3_M ≈ 2,1 GB; IQ2_M ≈ 1,7 GB; IQ2_XXS ≈ 1,4 GB. Con contexto de 131k tokens, el KV cache en BF16 añade varios GB adicionales según la longitud efectiva.
- GPU recomendadas: A100/H100 para BF16 con contexto completo; RTX 4090 o RTX 3090 para BF16 con contexto moderado; RTX 3060 12 GB o superior para cuantizaciones IQ4/IQ3 con contexto largo; GPUs de 8 GB o menos para IQ2/IQ3 con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 con cuantizaciones IQ4 o superiores; en GPUs de 6–8 GB solo con IQ2/IQ3 y contexto limitado.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), con soporte de `--spec-type draft-dflash` y `-md`/`--model-draft` para el draft DFlash 2; también compatible con endpoints OpenAI-style del servidor de `llama.cpp`. No se menciona soporte de vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles de forma numérica; la model card reporta reducciones de wall time del 18–22% con el adaptador bajo `pi`, y DFlash 2 acelera la decodificación local de forma lossless, pero no se publican tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-pi-adapted-GGUF (este) | 3B | 131k | Agente de terminal/código, GGUF + draft DFlash 2 | Apache-2.0 | Hugging Face, `llama.cpp` |
| Nanbeige/Nanbeige4.3-3B (base) | 3B | 131k | Modelo base sin adaptador de agente | no disponible en la información | Hugging Face |
| harness-hub/Nanbeige4.3-3B-pi-adapted (adaptador) | 3B + LoRA 47,9M | 131k | Adaptador LoRA para `pi`, requiere runtime LoRA o fusión | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos con otros modelos de 3B de la misma categoría (por ejemplo, Qwen2.5-3B o Llama-3.2-3B) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; el rendimiento en castellano u otros idiomas no está caracterizado.
- Los benchmarks reportados (Terminal-Bench 2.1 y SWE-bench Pro) provienen de la model card del adaptador y no se han reevaluado sobre este checkpoint fusionado; deben tomarse como indicativos.
- El entrenamiento del adaptador fue de solo 40 pasos con recompensa binaria; el riesgo de sobreajuste al dominio de `UltraTerminal` y al arnés `pi` es alto, y la generalización a otros arneses o dominios no está verificada.
- El modelo base requiere `--trust-remote-code` por sus archivos de modelado personalizados (`configuration_nanbeige.py`, `modeling_nanbeige.py`); esto implica ejecutar código del repositorio y debe revisarse antes de desplegar en producción.
- Las cuantizaciones IQ2 (1,37–1,66 GB) tienen pérdida de calidad notable según la propia model card; no son recomendables para tareas de agente en producción.
- El modelo puede alucinar comandos de shell o ediciones de código; en entornos de agente debe ejecutarse siempre en sandbox con verificación determinista.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `Nanbeige/Nanbeige4.3-3B` tiene su propia licencia que debe verificarse por separado antes de uso comercial.
- El repositorio ocupa 87,5 GB por incluir todas las cuantizaciones; descargar solo el archivo GGUF necesario.
- El draft DFlash 2 es un archivo separado y requiere flags específicos de `llama.cpp` (`--spec-type draft-dflash`); sin ellos no se activa la decodificación especulativa.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/prithivMLmods/Nanbeige4.3-3B-pi-adapted-GGUF
- Modelo base del adaptador: https://huggingface.co/harness-hub/Nanbeige4.3-3B-pi-adapted
- Modelo base original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/harness-hub/UltraTerminal
- Draft model DFlash 2 BF16: https://huggingface.co/prithivMLmods/Nanbeige4.3-3B-pi-adapted-GGUF/blob/main/dflash2/Nanbeige4.3-3B-dflash2.BF16.gguf
- Draft model DFlash 2 Q8_0: https://huggingface.co/prithivMLmods/Nanbeige4.3-3B-pi-adapted-GGUF/blob/main/dflash2/Nanbeige4.3-3B-dflash2.Q8_0.gguf
