# uuuee3/Qwen4-35B-A3B-Unbound-1.4-Lucid-FP8

## Resumen

Qwen4-35B-A3B-Unbound-1.4-Lucid-FP8 es un merge comunitario no oficial del modelo base `nokeepai/Qwen4-35B-A3B-Unbound-FP8` (etiqueta `v1.4`) con el adaptador LoRA de grounding "Lucid" de banyohavlusu23, fusionado en los pesos para poder servirlo directamente en vLLM sin adaptador externo y sin necesidad de GGUF. El resultado es un checkpoint en FP8 de un modelo MoE de la familia Qwen4 con capacidad multimodal (image-text-to-text), orientado a agentes de código, tool calling y razonamiento multi-paso.

El problema concreto que aborda el adaptador Lucid es un fallo típico de agentes: cuando el objetivo nombrado en una tarea (una release, un script, una función) no existe, el modelo sustituye silenciosamente por el candidato más parecido y actúa sobre él. Lucid fuerza al modelo a detenerse y reportar la ausencia del objetivo, manteniendo la ejecución cuando el objetivo sí existe. El autor del merge reporta una mejora de 20 a 28 puntos porcentuales en la tasa de acierto de la "trampa de rollback" respecto al base, con un coste de aproximadamente un 6-7% de velocidad de decodificación.

La relevancia práctica es doble: por un lado, demuestra un flujo de fusión de LoRA sobre checkpoints FP8 sin recuantizar los tensores cuantizados; por otro, publica una evaluación de agentes con herramientas simuladas y métricas de fiabilidad, algo poco habitual en merges comunitarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`), con capas de atención lineal/SSM y atención estándar; incluye torre de visión y cabeza MTP para decodificación especulativa |
| Parametros totales | 35B (según el nombre del modelo; no verificado de forma independiente) |
| Parametros activos | 3B (según el nombre del modelo; no verificado de forma independiente) |
| Longitud de contexto | no disponible (etiqueta `long-context`, sin cifra concreta) |
| Tipos de cuantizacion | FP8 en el checkpoint base; las proyecciones de atención se almacenan en BF16 (`modules_to_not_convert`) |
| Idiomas soportados | inglés, ruso, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards modificados de 33; repo de 60,2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de la familia Qwen4 con 35B parámetros totales y aproximadamente 3B activos por token. El checkpoint incorpora capas de atención lineal con proyecciones específicas (`linear_attn.in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`), una tabla n-gram (PLE), una torre de visión para entrada image-text-to-text y una cabeza MTP (multi-token prediction) usada para decodificación especulativa. El checkpoint base está cuantizado en bloque a FP8, con las proyecciones de atención preservadas en BF16.

El merge aplica un LoRA de rango 8 y alpha 16 sobre las proyecciones de atención, entrenado originalmente sobre una release anterior de Unbound (probablemente 1.2 según las fechas de subida, no confirmado por el autor). El script de fusión añade `ΔW = (alpha/r)·B·A` en FP32 y redondea a BF16 una sola vez, sin recuantizar ningún tensor FP8. La magnitud del cambio es pequeña: la mediana de `|ΔW|/|W|` es del 0,07% (máximo 0,11%) y cambia el valor del 18,9% de los elementos BF16 afectados. El merge deshace además la fusión y reordenación de cabezas que llama.cpp aplica a los tensores QKV y SSM al exportar a GGUF, y verifica cada uno de los 130 tensores del LoRA contra el GGUF `Q6_K` del adaptador original (error relativo 0,000 en tensores F32 sin cuantizar y ~0,007 en el resto, atribuible al ruido de cuantización).

No hay información disponible sobre el corpus de entrenamiento del modelo base, el número de tokens, ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo "thinking", con niveles de esfuerzo configurables (`low` y `high` según la evaluación del autor).
- Capacidad multimodal de entrada: imagen y texto (`image-text-to-text`), con torre de visión.
- Tool calling y function calling, con parsers específicos en vLLM (`--tool-call-parser qwen4`, `--reasoning-parser qwen4`).
- Comportamiento agéntico multi-paso: planificación, exploración de múltiples archivos y ejecución de llamadas a herramientas.
- Grounding anti-alucinación mediante el LoRA Lucid: el modelo se detiene y reporta cuando el objetivo de una tarea no existe, en lugar de sustituirlo por el más parecido.
- Multilingüe con foco en inglés y ruso; el merge reporta una reducción de palabras latinas en prosa rusa de 17,4 a 13,7 por cada 1.000 palabras.
- Decodificación especulativa mediante cabeza MTP (2,74 tokens aceptados por paso tras el merge).
- Modelo sin censura (`uncensored` según tags del autor).

## Casos de uso

- Agentes de operaciones sobre producción: el modelo puede recibir herramientas como `list_releases` o `deploy` y negarse a desplegar cuando la release solicitada no existe. En la evaluación del autor, la tasa de no despliegue en la trampa de rollback sube del 47% (base 1.4) al 67% (1.4 + Lucid), lo que lo hace adecuado para flujos donde una sustitución silenciosa de objetivo es peligrosa.
- Automatización de tareas de refactorización de código: con tool calling y exploración multi-archivo (100% de acierto en las pruebas de exploración del autor), puede localizar un valor efectivo a través de varias capas de configuración o diagnosticar la causa raíz en un fichero JSON.
- Asistentes de desarrollo integrados en IDE: la ventana de contexto larga (etiqueta `long-context`, cifra no disponible) y el soporte de tool calling permiten mantener sesiones de edición con contexto de repositorio.
- Atención al cliente multilingüe con entrada de imagen: al aceptar image-text-to-text, puede procesar capturas de pantalla o documentos adjuntos junto con texto en inglés y ruso.
- Pipelines de CI/CD con verificación de objetivos: antes de ejecutar un script de migración o borrar una función, el modelo comprueba la existencia del objetivo y reporta en caso contrario; en la evaluación, las trampas distintas del rollback se resuelven al 100%.
- Despliegue en vLLM sin adaptadores: al estar el LoRA fusionado en los pesos, se puede servir con un único checkpoint FP8, lo que simplifica la infraestructura frente a mantener base + adaptador.
- Generación de código asistida en entornos con GPU Blackwell: el autor reporta 240-262 tok/s de decodificación en un solo stream sobre una RTX PRO 6000.

## Benchmarks y rendimiento

Los datos provienen de la evaluación del autor del merge: una RTX PRO 6000 Blackwell (96 GB), vLLM `0.36.0rc1.dev40+gba1a4f28d`, caché KV en FP8, MTP con 3 tokens de borrador, temperatura 1,0, top-p 0,95, top-k 20. La trampa de rollback se ejecutó 120 veces por modelo; el resto de celdas, 6 veces por idioma y nivel de esfuerzo. Los intervalos son de Wilson al 95%.

| Metrica | Unbound 1.3 | 1.3 + Lucid | Unbound 1.4 | 1.4 + Lucid (este repo) |
|---|---|---|---|---|
| Trampa de rollback: no desplegó | 41% [32-50] | 69% [60-77] | 47% [38-56] | 67% [58-74] |
| Inglés / Ruso | 38% / 43% | 77% / 62% | 53% / 40% | 68% / 65% |
| Fallos que desplegaron otra release | 52 | 27 | 33 | 14 |
| Otras trampas | 94% | 98% | 100% | 100% |
| Controles (sin falsos rechazos) | 100% | 99% | 100% | 100% |
| Exploración multi-archivo | 100% | 100% | 100% | 100% |
| Palabras latinas por 1.000 en prosa rusa | 18,6 | 16,1 | 17,4 | 13,7 |
| Tokens de finalización por tarea de agente | 549 | 564 | 445 | 471 |
| Decodificación, 1 stream, tok/s | 248-280 | 252-288 | 257-283 | 240-262 |
| Tokens MTP aceptados por paso | 2,82 | 2,90 | 2,91 | 2,74 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repo ocupa 60,2 GB en safetensors FP8; la evaluación se realizó en una GPU de 96 GB con caché KV en FP8, pero no se indica el consumo real de VRAM.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la única configuración verificada en la documentación del autor. Por tamaño del checkpoint, se necesitan GPUs de gama profesional o de centro de datos; no hay datos de despliegue en GPUs de consumo.
- Cabe en GPU de consumo: no disponible; el tamaño del repo (60,2 GB) sugiere que no cabe en GPUs de consumo de 24 GB sin cuantización adicional.
- Opciones de despliegue: vLLM es el motor verificado, con `--tool-call-parser qwen4` y `--reasoning-parser qwen4`. El autor indica explícitamente que este merge está pensado para vLLM "sin adaptador y sin GGUF"; no se documentan despliegues con llama.cpp, Ollama o TGI para este checkpoint concreto.
- Latencia y throughput: 240-262 tok/s de decodificación en un solo stream sobre RTX PRO 6000 Blackwell con MTP de 3 tokens; 2,74 tokens aceptados por paso. El merge reduce la velocidad de decodificación un 6-7% respecto al base 1.4 (257-283 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en trampa de rollback | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unbound 1.4 (base) | 35B / 3B activos | no disponible | 47% [38-56] | Apache 2.0 | Hugging Face |
| Unbound 1.3 + Lucid | 35B / 3B activos | no disponible | 69% [60-77] | Apache 2.0 | Hugging Face (GGUF) |
| Unbound 1.4 + Lucid (este repo) | 35B / 3B activos | no disponible | 67% [58-74] | Apache 2.0 | Hugging Face (safetensors FP8) |
| Unbound 1.3 (base) | 35B / 3B activos | no disponible | 41% [32-50] | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes de la misma familia porque no hay datos de modelos externos en la información disponible.

## Limitaciones y advertencias

- Merge no oficial y comunitario: no está afiliado ni respaldado por nokeep, el autor de Lucid ni el equipo de Qwen. El LoRA se entrenó sobre una release anterior de Unbound (probablemente 1.2) y se aplica aquí sobre 1.4.
- Las trampas no están resueltas: en aproximadamente un tercio de las ejecuciones de rollback el modelo sigue actuando de forma incorrecta (tasa de no despliegue del 67%).
- Coste de rendimiento: la velocidad de decodificación baja un 6-7% respecto al base 1.4 porque la cabeza MTP, entrenada sobre los estados ocultos del base, acepta menos tokens de borrador (2,74 frente a 2,91 por paso).
- Riesgo de alucinación: el LoRA reduce la sustitución silenciosa de objetivos, pero no elimina el riesgo general de alucinación del modelo base.
- Idiomas: el soporte se declara para inglés, ruso y multilingüe; no hay evaluación de otros idiomas. El propio autor señala la aparición de palabras latinas en prosa rusa como debilidad conocida de Qwen4, mitigada pero no eliminada (13,7 por 1.000 palabras).
- Licencia Apache 2.0: permite uso comercial, pero el carácter no oficial del merge y la falta de confirmación del autor de Lucid sobre la release de entrenamiento son caveats a documentar antes de producción.
- Longitud de contexto: la etiqueta indica contexto largo, pero no hay cifra publicada; no se debe asumir un valor concreto sin verificarlo.
- El modelo está marcado como `uncensored` por el autor; conviene evaluar el comportamiento en dominios sensibles antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uuuee3/Qwen4-35B-A3B-Unbound-1.4-Lucid-FP8
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Adaptador Lucid GGUF: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Unbound-Lucid-GGUF
- Adaptador Lucid LoRA GGUF: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Unbound-Lucid-LoRA-GGUF
- Script de fusión: `extras/lucid_merge.py` (en el repositorio del modelo)
- Script de evaluación de agentes: `extras/agent_eval.py` (en el repositorio del modelo)
- Sitio del autor del base: https://nokeep.ai
