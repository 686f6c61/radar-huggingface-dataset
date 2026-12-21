# Shockem/Qwen3.8-27b-Terse-Coder-NVFP4

## Resumen

Qwen3.8-27b-Terse-Coder-NVFP4 es una cuantización en NVFP4 (W4A16) del modelo Shockem/Qwen3.8-27b-Terse-Coder, un fine-tune de Qwen/Qwen3.8-27B orientado a reducir drásticamente la verbosidad del razonamiento en tareas de programación sin perder precisión. Lo desarrolla el usuario Shockem y se publica bajo licencia Apache 2.0. El objetivo es resolver un problema práctico: los modelos de razonamiento de ~27B generan cadenas de pensamiento muy largas que, en hardware de consumo, provocan esperas de minutos u horas antes de producir código o ediciones.

La cuantización emplea la receta v3 del autor, basada en modelopt 0.45 con W4A16 NVFP4, atención en FP8 y calibración ponderada por Hessian local en MLP y lm_head, además de incluir el stack de draft MTP para decodificación especulativa lista para usar. El resultado es un checkpoint de despliegue que, según el autor, reduce los tokens de razonamiento en torno a un 95% frente a la cuantización NVFP4 de NVIDIA y un 52% frente a Signal-3.8-27B, manteniendo el rendimiento en benchmarks externos.

Es relevante ahora porque demuestra que es posible recortar el presupuesto de deliberación mediante fine-tuning y preservar ese efecto a través de una compresión a 4 bits, algo que el propio autor documenta que falla con calibración absmax estándar. El modelo está pensado para despliegue local en GPUs de consumo con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8) con capa MTP para decodificación especulativa |
| Parametros totales | 27B (según nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (modelopt 0.45), atención FP8, draft MTP en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer denso de 27B parámetros. Sobre él, Shockem entrenó un adaptador LoRA que posteriormente fusionó en una receta propia, partiendo de trazas de razonamiento de Signal-3.8-27B, de la cuantización NVFP4 de NVIDIA y de una variante abliterada propia. El entrenamiento se realizó contra HumanEval con 600 preguntas por ronda, y esta es la ronda 7/8 del estudio Terse-Coder, que el autor presenta como release final.

La cuantización es una receta v3 del autor: W4A16 NVFP4 con PTQ en streaming por tensor (400 tensores en el conjunto de cuantización, con lista de exclusión), atención en FP8 calibrada por absmax (coincide en un 97-99% en bytes con el checkpoint de NVIDIA), y calibración ponderada por Hessian local en MLP y lm_head, con captura de Hessian sobre 2048 chunks de tráfico propio y resolución de escalas por MSE ponderado con bracketing e4m3 por bloque. El autor documenta que una calibración absmax de los mismos pesos atenúa el efecto de razonamiento terso a aproximadamente la mitad (−49,5% frente a −92,4% de recorte medido), con una ratio de error geomean ponderado por Hessian de 0,805 frente a la línea base absmax. Se incluye una capa MTP en BF16 con cabeza draft truncada a 40960 ids para que la decodificación especulativa funcione sin configuración adicional.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), con presupuesto de deliberación reducido en tareas de código.
- Generación y edición de código en múltiples lenguajes, evaluado en HumanEval+, MBPP+ y CRUXEval.
- Razonamiento científico de nivel avanzado (GPQA-Diamond) y matemáticas (GSM8K).
- Soporte de tool calling y contratos JSON, evaluado en el harness agéntico interno del autor.
- Comportamiento agéntico multi-paso, incluyendo handoff de compactación de contexto.
- Decodificación especulativa mediante MTP integrado (aceptación 0,412 en la configuración medida).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación de código en producción con baja latencia: el modelo produce respuestas de código con una media de 37 tokens de razonamiento en HumanEval+ y 88 en MBPP+, lo que reduce el tiempo hasta la primera edición en pipelines de CI/CD o asistentes de IDE.
- Agentes de edición de código en local: el harness interno del autor (instrucciones, código, razonamiento, compactación y contratos de herramientas) obtiene 12/12 en fácil, 27/27 en medio y 41/42 en difícil, lo que lo hace adecuado para agentes que deben ejecutar múltiples pasos sin agotar el presupuesto de tiempo.
- Servidores de código autoalojados en GPUs de consumo: con vLLM 0.28 y MTP activado se ejecuta en 2× RTX 5060 Ti de 16 GB, permitiendo despliegues privados sin depender de APIs externas.
- Asistencia en matemáticas y problemas cuantitativos: 98,5% en GSM8K con una media de 93 tokens de razonamiento, útil para tutores o validadores automáticos donde la latencia importa.
- Evaluación científica asistida: 79,8% en GPQA-Diamond con ~1.685 tokens de razonamiento de media (frente a los 10-20k típicos de modelos de pensamiento), adecuado para consultas técnicas donde se quiere respuesta rápida pero con capacidad de escalar el esfuerzo en problemas difíciles (máximo 16k tokens).
- Integración en herramientas de refactorización y revisión de código: el soporte de contratos JSON y tool calling permite conectarlo a linters, compiladores o APIs de control de versiones como paso intermedio en flujos automatizados.
- Despliegue con decodificación especulativa sin configuración extra: el stack MTP incluido permite servir el modelo con `--speculative-config` en vLLM para reducir latencia end-to-end en entornos interactivos.

## Benchmarks y rendimiento

Resultados medidos por el autor en este checkpoint con vLLM 0.28 sobre 2× RTX 5060 Ti 16 GB, MTP activado, temperatura 0,6 / top_k 20 / top_p 0,95 / rep-penalty 1,05:

| Benchmark | Resultado | Tokens de razonamiento (media / mediana) |
|---|---|---|
| GSM8K (n=200) | 98,5% | 93 / 77 |
| GPQA-Diamond (198 completo) | 79,8% | 1.685 / 884 |
| HumanEval+ (164, EvalPlus, greedy) | 91,5% (base: 93,9%) | 37 / 28 |
| MBPP+ (378, EvalPlus, greedy) | 79,4% (base: 92,9%) | 88 / 25 |
| CRUXEval (ronda 7, no re-ejecutado en ronda 8) | 92,1% I / 92,9% O (800 completo) | no disponible |

Sonda interna held-out del autor (40 problemas de código, 20 HumanEval + 20 MBPP-sanitized, pass@1 por ejecución automática): 61% en este checkpoint con ~38 tokens de razonamiento de media, frente a ~701 del NVFP4 base. El adaptador de la ronda 8 servido como LoRA en runtime mide 70% en esa misma sonda, y la cuantización de la ronda 7 midió 67,5%, lo que el autor atribuye a una pequeña atenuación por fusión específica de la forma 4-bit fusionada.

Harness agéntico interno (30 pruebas × 3 ejecuciones): fácil 12/12, medio 27/27, difícil 41/42; el único fallo es un flake conocido de generación de código LRU que también aparece en la ronda 7.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 43,0 GB en disco; con cuantización NVFP4 W4A16 el peso en memoria es sustancialmente menor, pero el tamaño exacto de VRAM en inferencia no está disponible en la información proporcionada.
- Configuración probada por el autor: 2× RTX 5060 Ti de 16 GB (32 GB totales de VRAM) con vLLM 0.28, MTP activado y KV cache en FP8.
- GPU recomendadas: el autor no publica una lista; por el tamaño del repo y la configuración probada, GPUs de consumo de 16 GB en configuración multi-GPU son el objetivo declarado ("locally hosted models on consumer-grade hardware").
- Cabe en consumer GPU: sí, según la configuración probada (2× RTX 5060 Ti 16 GB). No se especifica si cabe en una sola GPU de 24 GB.
- Opciones de despliegue: vLLM (ruta probada, con `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'` y `--kv-cache-dtype fp8`). Otras opciones no están documentadas en la información disponible.
- Latencia y throughput: no se publican cifras absolutas; el autor indica que corre a la velocidad de pared del base stock con aceptación MTP de 0,412, y que el recorte de razonamiento es "gratis end-to-end".

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27b-Terse-Coder-NVFP4 (este) | 27B (no verificado) | no disponible | GSM8K 98,5%; GPQA-D 79,8%; HumanEval+ 91,5%; MBPP+ 79,4% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | HumanEval+ 93,9%; MBPP+ 92,9% (según el autor) | no disponible | Hugging Face |
| Signal-3.8-27B (agentionai) | 27B | no disponible | Referencia de partida del fine-tune; sin cifras publicadas en esta ficha | no disponible | Hugging Face |
| Cuantización NVFP4 de NVIDIA para Qwen3.8-27B | 27B | no disponible | Base de comparación del recorte de razonamiento (-95% tokens) | no disponible | Hugging Face |

Nota: el modelo sacrifica algo de precisión frente al base en HumanEval+ (-2,4 puntos) y MBPP+ (-13,5 puntos) a cambio de reducir drásticamente los tokens de razonamiento.

## Limitaciones y advertencias

- El autor documenta una atenuación por fusión específica de la forma 4-bit fusionada: la sonda interna held-out cae de 70% (LoRA en runtime) a 61% (checkpoint fusionado).
- En MBPP+ se observa una caída notable respecto al base (79,4% frente a 92,9%), mayor que en HumanEval+; conviene validar en el dominio concreto antes de desplegar.
- El comportamiento agéntico depende de la plantilla de chat: el autor advierte que servir sin Shockem/froggeric-terse-coder cambia el comportamiento agéntico, ya que esa plantilla incorpora las reglas anti-rumiación con las que se evaluó.
- Riesgo de alucinación: no se documenta explícitamente, pero el recorte de deliberación puede aumentar el riesgo en dominios fuera de la distribución de entrenamiento (código); el propio autor señala GPQA-Diamond como el punto donde una terseness fine-tune "debería sangrar".
- El recuento de parámetros de 27B no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B y el adaptador Signal-3.8-27B del que derivan trazas tienen sus propias condiciones no detalladas en esta información; conviene revisarlas.
- El checkpoint se presenta como release final del estudio, pero el autor publica un aviso de transparencia indicando que la sonda interna held-out mide menos que el adaptador servido en runtime.
- No hay información sobre sesgos, idiomas soportados ni longitud de contexto máxima; estos datos deben verificarse antes de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-NVFP4
- Modelo base del fine-tune: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Plantilla de chat recomendada: https://huggingface.co/Shockem/froggeric-terse-coder
- Plantilla base: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Repositorio del adaptador (referenciado en la model card): no disponible como URL directa en la información proporcionada
