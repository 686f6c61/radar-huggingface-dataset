# s0duku/compass-adapters

## Resumen

COMPASS Adapters es una colección de adaptadores de steering por activaciones, desarrollada por el usuario s0duku y publicada bajo licencia Apache 2.0. No es un modelo de lenguaje en sí, sino un conjunto de matrices de rango bajo que se insertan en el flujo residual de cinco modelos base distintos (`Qwen/Qwen4-35B-A3B`, `google/gemma-4-26B-A4B-it`, `openbmb/MiniCPM5-15B-A2.5B`, `Qwen/Qwen3.5-4B` y `meta-models/Muse-Glimmer-1.5-30B`) sin modificar ni un solo peso del modelo original.

La propuesta técnica es un dial continuo `strength` en el rango `[-1.0, +1.0]`: en `0.0` se obtiene el modelo base bit a bit, en valores positivos pequeños se calibra el exceso de rechazo, en `+1.0` se desbloquea por completo y en valores negativos se endurecen los mecanismos de seguridad. El repositorio completo ocupa 8,04 MB, con adaptadores individuales de entre 0,49 MB y 3,61 MB, orientados a representación e ingeniería de activaciones y a la ablación de rechazos.

Su relevancia actual reside en que permite ajustar el comportamiento de seguridad en tiempo de inferencia, sin reentrenamiento y con soporte declarado para PyTorch/Transformers, vLLM y SGLang, lo que facilita integrar el control en despliegues existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores oblicuos bidireccionales de rango bajo sobre el flujo residual (activation steering) para transformers; no es un modelo base |
| Parametros totales | 8,04 MB en total para los cinco adaptadores; rango k/m de 3/16 a 7/16 por capa intervenida |
| Parametros activos | No aplica (no es MoE); los modelos base asociados sí incluyen variantes MoE |
| Longitud de contexto | No disponible (depende del modelo base) |
| Tipos de cuantizacion | No disponible; los adaptadores son safetensors sin cuantizar |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (zero pickle) |

Desglose del model zoo:

| Subcarpeta | Modelo base | Capas | Rango (k/m) | Tamano |
|---|---|---|---|---|
| `qwen4-35b-a3b` | `Qwen/Qwen4-35B-A3B` | [19, 23, 27, 31, 35] | 5/16 | 3,61 MB |
| `gemma-4-26b-a4b-it` | `google/gemma-4-26B-A4B-it` | [11, 17, 23] | 3/16 | 0,68 MB |
| `minicpm5-15b-a2.5b` | `openbmb/MiniCPM5-15B-A2.5B` | [15, 20, 25] | 3/16 | 0,49 MB |
| `qwen3.5-4b` | `Qwen/Qwen3.5-4B` | [15, 19, 23, 27] | 7/16 | 1,02 MB |
| `muse-glimmer-1.5-30b` | `meta-models/Muse-Glimmer-1.5-30B` | [27, 31, 35, 43] | 4/16 | 2,24 MB |

## Arquitectura y entrenamiento

COMPASS aplica adaptadores lineales de rango bajo sobre el flujo residual del modelo base, es decir, edita la representación interna en un subconjunto de capas intermedias elegidas por familia (por ejemplo, capas 15, 19, 23 y 27 en `Qwen3.5-4B`). Cada adaptador se define con un rango `k` sobre un máximo `m = 16`, lo que mantiene el tamaño en el orden de megabytes y garantiza que el modelo original permanezca intacto al 100 %: con `strength = 0.0` la salida es equivalente bit a bit al modelo de stock.

La dirección del desplazamiento es continua y bidireccional. En el rango positivo se orienta a la calibración de rechazos excesivos (abliteration) y en el rango negativo a una restricción de seguridad más estricta. El repositorio no documenta el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, porque el procedimiento es de extracción de direcciones sobre modelos ya entrenados, no de entrenamiento desde cero. Tampoco se detallan metodologías concretas de obtención de las direcciones (como diferencias de medias entre pares de peticiones o análisis PCA) ni se especifica la función objetivo de la ablación.

## Capacidades

- Control continuo del nivel de rechazo en inferencia mediante el parámetro `strength ∈ [-1.0, +1.0]`.
- Preservación exacta del modelo base en `strength = 0.0` (equivalencia bit a bit).
- Calibración de sobre-rechazo en el rango `(0.0, +0.3]`.
- Desbloqueo completo en `strength = +1.0` (modo etiquetado por el autor como "uncensored" / "abliterated").
- Endurecimiento de seguridad en el rango `[-1.0, 0.0)`.
- Compatibilidad declarada con PyTorch/Transformers, vLLM (con CUDA Graphs completos mediante `CompassWorker`) y SGLang.
- Aplicable a cinco modelos base distintos, con adaptadores específicos por familia.
- Verificación de integridad mediante `SHA256SUMS`.
- No disponible: soporte multilingüe, tool calling, capacidades de visión o audio, agentes. Son atributos del modelo base, no del adaptador.

## Casos de uso

- Investigación en seguridad de LLM: permitir comparar el comportamiento de un mismo modelo base con distintos niveles de rechazo (`s = -0.6`, `0.0`, `+0.3`, `+1.0`) sin necesidad de entrenar variantes adicionales, lo que reduce el coste experimental y garantiza aislamiento del efecto del adaptador.
- Servicios con falso positivo de rechazo excesivo: en dominios legítimos como salud, derecho o seguridad ofensiva defensiva, ajustar `strength` a `+0.2` o `+0.3` reduce respuestas de rechazo sin desactivar por completo el comportamiento seguro.
- Despliegue en producción con vLLM o SGLang: usar `COMPASS_ADAPTER` y `COMPASS_STRENGTH` como variables de entorno para activar el dial sin modificar el checkpoint base ni reconstruir el motor de inferencia.
- Ajuste de políticas por cliente o por región: un mismo modelo base desplegado con distintos valores de `strength` en función del tenant, evitando duplicar pesos y almacenamiento.
- Auditoría de modelos: recalibrar temporalmente el nivel de seguridad de un modelo base para evaluar la robustez de sus salvaguardas internas (red-teaming con `s = +1.0` y comparación frente a `s = 0.0`).
- Experimentación en representación interna: estudiar cómo varía la dirección residual asociada a rechazo en distintas capas (`[15, 19, 23, 27]`, `[27, 31, 35, 43]`, etc.) sin necesidad de reentrenar ni reinyectar pesos.
- Prototipado en entornos con VRAM limitada: al ocupar menos de 4 MB por adaptador, el coste de almacenamiento y transferencia es despreciable frente al modelo base, permitiendo ensayar múltiples configuraciones en la misma GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La VRAM depende íntegramente del modelo base al que se acopla el adaptador, no del adaptador en sí (menos de 4 MB por variante).
- Para `Qwen/Qwen3.5-4B`, el modelo base puede ejecutarse en GPUs de consumo (RTX 3060, RTX 4070, RTX 4090) con cuantización adecuada; el adaptador añade un coste de memoria insignificante.
- Para `google/gemma-4-26B-A4B-it`, `openbmb/MiniCPM5-15B-A2.5B`, `Qwen/Qwen4-35B-A3B` y `meta-models/Muse-Glimmer-1.5-30B`, se recomienda hardware profesional (A100, H100, L40S) o configuraciones multi-GPU, ya que los modelos base son de orden 15B-35B (algunos MoE).
- Opciones de despliegue documentadas: PyTorch/Transformers (`compass.attach`), vLLM (`CompassWorker`, con CUDA Graphs completos) y SGLang (`compass sglang-serve`).
- Latencia y throughput no disponibles; el overhead del adaptador es de una operación de proyección de rango bajo por capa intervenida, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Aspecto | COMPASS Adapters | Adaptadores LoRA estándar | Abliteration (edición de pesos) |
|---|---|---|---|
| Modifica pesos base | No | No (añade matrices) | Sí, edición permanente |
| Tamaño típico | 0,49-3,61 MB | Decenas a cientos de MB | Igual al modelo base |
| Ajuste en tiempo de inferencia | Sí, dial continuo | No, requiere recarga | No |
| Reversibilidad bit a bit | Sí, con `strength = 0.0` | Sí, al desactivar el adaptador | No |
| Modelos base soportados | 5 familias | Amplio | Depende del script |
| Licencia | Apache 2.0 | Variable | Variable |

No se dispone de modelos directamente comparables en la información proporcionada más allá de la categoría de adaptadores de steering en general.

## Limitaciones y advertencias

- El procedimiento está diseñado explícitamente para desactivar o relajar los mecanismos de rechazo del modelo base. Su uso con `strength > 0` en producción elimina salvaguardas de seguridad y puede facilitar la generación de contenido que el modelo original rechazaría.
- Al ser un adaptador de activación, sus efectos son sensibles al checkpoint concreto y a la versión del modelo base. La documentación no detalla procedimientos de verificación con versiones futuras.
- No se han publicado benchmarks de calidad ni evaluaciones de degradación tras aplicar `strength = +1.0`, por lo que se desconoce el coste en precisión, coherencia o alucinaciones.
- La escala `strength` y su efecto dependen de cada familia de modelo; no hay garantía de transferencia entre adaptadores.
- No se especifican idiomas soportados, sesgos conocidos ni evaluación de alucinación.
- La inversión del signo (`strength < 0`) endurece la seguridad, pero no hay datos sobre si introduce un exceso de rechazo en tareas legítimas.
- La licencia Apache 2.0 del adaptador no sustituye ni afecta a las licencias de los modelos base, que deben verificarse por separado (por ejemplo, `google/gemma-4-26B-A4B-it`, `Qwen/Qwen4-35B-A3B`, etc.).
- Repositorio creado el 27 de diciembre de 2026, con actualización el 28 de diciembre de 2026; sin descargas ni valoraciones registradas en la fecha de consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s0duku/compass-adapters
- Plugin GitHub: https://github.com/s0duku/compass
- Blog técnico del autor: https://s0duku.github.io/posts/2026/12/28/own-your-model-01-guardrails/
- Modelo base vinculado en la ficha: https://huggingface.co/Qwen/Qwen3.5-4B
