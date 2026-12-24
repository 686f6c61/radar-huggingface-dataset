# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r14

## Resumen

salad-chaski-frontier-9b-op1-r14 es un adaptador LoRA (capa PEFT) sobre el modelo base Qwen/Qwen3.5-9B, publicado por SZLHOLDINGS dentro de su programa interno "salad-chaski-frontier-9b-op1", descrito por el autor como un programa frontier con conciencia de abstención (abstention-aware) sobre Qwen3.5-9B. El repositorio no contiene pesos completos, sino ficheros de adaptador distribuidos en subcarpetas (`ckpt/step_686/` y `final/`), con un total de 4 ficheros de pesos y 37 ficheros en el árbol del repositorio.

El activo está marcado como rung histórico del programa, sustituido por el incumbente operativo en el momento de la auditoría (SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25). La tarjeta fue reescrita por una auditoría interna del estate el 2026-12-06 y ampliada el 2026-12-21 y el 2026-12-24 con instrucciones de carga por subcarpeta. Es relevante únicamente como artefacto de trazabilidad y proveniencia: no hay evaluaciones públicas, ni idiomas declarados, ni datos de entrenamiento documentados.

Al ser un adaptador sobre un modelo de 9B parámetros, su interés técnico reside en el modelo base (Qwen3.5-9B) y en el procedimiento de carga PEFT, no en las métricas propias del adaptador, que no se han publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/PEFT sobre transformer decoder-only Qwen/Qwen3.5-9B (detalles de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible para el adaptador; modelo base Qwen3.5-9B (9B nominales) |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende de la configuracion del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | No disponible; el repositorio publica ficheros de adaptador en safetensors |
| Idiomas soportados | No disponibles (no declarados en la model card ni en los tags) |
| Licencia | Apache 2.0 (declarada en el campo `license` y en los tags) |
| Formato de pesos | Safetensors (adaptador PEFT dividido en `ckpt/step_686/` y `final/`) |

## Arquitectura y entrenamiento

El repositorio no publica una descripcion arquitectonica propia. Los tags indican `szl-kind:adapter`, lo que confirma que se trata de un adaptador PEFT y no de un fine-tune completo, pese a que la tarjeta menciona tambien la posibilidad de cargarlo con `AutoModelForCausalLM.from_pretrained(..., subfolder=...)`. El modelo base es Qwen/Qwen3.5-9B, un transformer decoder-only de 9B parámetros de Qwen; las especificaciones finas de esa arquitectura (número de capas, dimensiones, atencion, ventana de contexto) no aparecen en la informacion proporcionada.

No se documentan datos de entrenamiento: ni número de tokens, ni composición del dataset, ni uso de RLHF, DPO o similares. El único contexto operativo es que el programa se describe como "abstention-aware frontier program", es decir, orientado a que el modelo reconozca cuándo debe abstenerse de responder, pero no hay evidencia publicada del método ni de sus resultados. Existen referencias a recibos internos (`SZLHOLDINGS/wave-logs`, `mesh/2026-12-06/ouroboros/lap105-model-audit/`) que no están enlazados en la información disponible.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`), heredada del modelo base Qwen3.5-9B.
- Capacidad declarada de abstención en el programa del autor ("abstention-aware frontier program"), sin metodología ni evaluación públicas.
- Razonamiento, código, matemáticas y multilingüismo: no disponibles de forma explícita en la información proporcionada; dependerían del modelo base.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo cognitivo, visión, audio): no disponibles en la información proporcionada.
- Carga mediante PEFT (`PeftModel.from_pretrained`) especificando subcarpeta `ckpt/step_686` o `final`.

## Casos de uso

- Trazabilidad y reproducibilidad de linaje: el repositorio se conserva como rung histórico del programa `salad-chaski-frontier-9b-op1`; sirve para auditar qué versión del adaptador existía en cada momento y compararla con el incumbente `r20-shrink25`.
- Base para experimentos de abstención: investigadores que quieran estudiar políticas de "no responder" pueden cargar el adaptador sobre Qwen3.5-9B mediante PEFT y reproducir la configuración, aunque sin métricas públicas de referencia.
- Punto de partida para fine-tuning adicional: al ser un adaptador LoRA sobre un 9B, se puede continuar el entrenamiento con coste reducido en VRAM frente a un fine-tune completo, usando la subcarpeta `final/` como checkpoint.
- Integración en pipelines internos de evaluación: el repo incluye 4 ficheros de pesos en dos subcarpetas, lo que permite ejecutar comparativas de checkpoints intermedios (`step_686`) frente al final.
- Despliegue experimental en entornos con GPU de consumo: al combinarse con el base Qwen3.5-9B cuantizado (por ejemplo GGUF o AWQ del base), es viable en GPUs de 16-24 GB, siempre que se valide la compatibilidad de la carga.
- Auditoría de gobernanza de artefactos: el patrón de la tarjeta (stamp de gobernanza, recibos de auditoría, nota de subruta) sirve como plantilla para documentar modelos internos con control de proveniencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta menciona "eval verdicts" en los recibos internos de `SZLHOLDINGS/wave-logs`, pero no se incluyen cifras ni enlaces directos en la información proporcionada.

## Requisitos de hardware

- VRAM para inferencia: no determinable para el adaptador en solitario; el modelo base Qwen3.5-9B requiere aproximadamente 18-20 GB en fp16/bf16, 9-10 GB en cuantización de 8 bits y 5-6 GB en 4 bits (estimaciones estándar para 9B, no datos publicados por el autor).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para el base en bf16; GPUs de 16 GB o menos requieren cuantización del modelo base.
- GPU de consumo: sí, con el modelo base cuantizado a 4 u 8 bits en RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 3090/4090.
- Despliegue: PEFT + transformers (procedimiento documentado en la tarjeta con `subfolder="ckpt/step_686"` o `subfolder="final"`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; para esos motores habría que fusionar el adaptador con el base previamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r14 (adaptador sobre Qwen3.5-9B) | 9B (base) + LoRA | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas, 1 like) |
| SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25 | 9B (base) | No disponible | No disponible | No disponible en esta info | HF (incumbente operativo según la tarjeta) |
| Qwen/Qwen3.5-9B | 9B | No disponible en esta info | No disponible en esta info | No disponible en esta info | HF (modelo base) |
| Otros adaptadores LoRA sobre Qwen3.5-9B | 9B (base) | Depende del base | No disponible | Variable | HF |

No hay datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas; las tres filas se incluyen solo como referencia estructural.

## Limitaciones y advertencias

- Artefacto histórico: la tarjeta lo marca como "HISTORICAL FRONTIER RUNG (superseded, retained for provenance)"; no es el modelo recomendado para producción dentro del propio estate (el incumbente es `r20-shrink25`).
- Sin benchmarks ni evaluaciones públicas: no hay evidencia medible de calidad, abstención o robustez.
- Sin datos de entrenamiento: se desconoce el corpus, el número de tokens y si hubo alineamiento (RLHF/DPO), lo que impide evaluar sesgos y riesgo de alucinación.
- Idiomas no declarados: no se puede asumir soporte multilingüe más allá del que ofrezca el base Qwen3.5-9B.
- Carga no trivial: los ficheros del adaptador están en subcarpetas (`ckpt/step_686/`, `final/`); una llamada sobre la raíz del repo falla. Es necesario indicar `subfolder` en PEFT.
- Licencia Apache 2.0 declarada, pero el uso comercial debería verificarse frente a la licencia del modelo base Qwen3.5-9B, que no figura en la información proporcionada.
- Descargas y adopción nulas (0 descargas en auditoría, 1 like): no hay comunidad que haya validado el artefacto.
- Riesgo de confusión entre adaptador y fine-tune completo: la tarjeta sugiere ambas vías de carga (`PeftModel` y `AutoModelForCausalLM`), lo que puede inducir errores de integración.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r14
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Índice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Repositorio del autor: https://github.com/szl-holdings
- Recibos de auditoría y linaje (referenciados en la tarjeta): SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-06/ouroboros/lap105-model-audit/` (sin URL directa en la información proporcionada)
