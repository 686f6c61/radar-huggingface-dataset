# vital-ar/adversarial-physics-verifier-e4-curated-v3-lora

## Resumen

El modelo `adversarial-physics-verifier-e4-curated-v3-lora` es un adaptador LoRA desarrollado por el usuario `vital-ar` que se monta sobre el modelo base `CohereLabs/tiny-aya-global` (3.35B parámetros en FP16). Su función es actuar como verificador adversarial de soluciones de problemas de física universitaria: recibe un par `[problema, solución propuesta]` y emite una directiva física concisa, autocontenida y sin referencias a pasos o líneas, seguida de una etiqueta `[[APPROVE]]` o `[[CHALLENGE]]` que fuerza al solver (un LoRA hermano, `E4a`) a corregir errores en un bucle de hasta tres iteraciones.

El adaptador forma parte del proyecto "Adversarial Physics Solver–Verifier" (Track 1: Data-Scarce University Physics) y se entrena con 720 ejemplos curados, con un fuerte desbalance hacia la clase `[[CHALLENGE]]` (612 frente a 108 `[[APPROVE]]`). Está pensado para investigación en evaluación automática de derivaciones físicas, no como asistente general: el propio autor reporta una precisión global muy baja en el bucle dual-LoRA (4.17% en validación, 3.64% en test) y un 0/38 en el conjunto duro PhysGym.

La relevancia actual reside en su enfoque metodológico: un verificador pequeño (LoRA r=8 sobre un backbone de 3.35B) que fuerza corrección iterativa en lugar de generar respuestas, con auditoría reproducible vía `AuditKIT` (SHA-256 de los splits) y detección de bucles de agente. Es un ejemplo de pipeline de verificación adversarial con trazabilidad de datos y evaluación honesta de fallos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder `CohereLabs/tiny-aya-global` |
| Parámetros totales | 3.35B (modelo base) + adaptador LoRA r=8 / alpha=16 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (entrenado en FP16; el repo contiene safetensors del adaptador) |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-nc-4.0 (no comercial) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, repo de 0.1 GB) |

## Arquitectura y entrenamiento

El adaptador se entrena con `AlignTune` (`aligntune==0.1.32`) mediante SFT sobre el backbone `tiny-aya-global` de 3.35B en FP16. La configuración LoRA es `r=8 / alpha=16`, learning rate `1.0e-4`, weight decay `0.03`, 7 épocas (287 pasos), `completion_only_loss=true`, semilla 42 y un 10% de validación. La pérdida final de entrenamiento es 0.8361 y se selecciona el checkpoint `final`. El adaptador del solver hermano (`E4a`) usa `r=16 / alpha=24` con dropout 0.08.

Los datos provienen del dataset `vital-ar/physics-verifier-e4-curated-v3` (720 ejemplos) con separación estricta frente a los splits limpios (similitud coseno MiniLM < 0.80). La distribución por dominios es: MECHANICS 373, ELECTROMAGNETISM 138, RELATIVITY 63, MODERN_PHYSICS 60, OPTICS 52, THERMODYNAMICS 34. La clase `[[APPROVE]]` son 108 ejemplos (15.0%, 18 por dominio); la clase `[[CHALLENGE]]` son 612, de los cuales 558 son errores sintéticos generados con `aya-expanse-8b` bajo una taxonomía de 5 tipos y 54 son fallos reales recolectados de `tiny-aya-global`. La curación v3 eliminó aprobaciones off-by-one, fórmulas alucinadas (solapamiento < 50%) y normalizó cabeceras `**Derivation:**\n`.

## Capacidades

- Verificación de derivaciones físicas: inspecciona pares `[problema, solución]` y emite una directiva física autocontenida sin referencias a pasos ni filtración de la respuesta final.
- Clasificación binaria de validez: salida `[[APPROVE]]` o `[[CHALLENGE]]` como etiqueta final de control.
- Generación de directivas correctivas: describe la regla o restricción exacta necesaria para corregir el error, sin resolver el problema.
- Integración en bucle iterativo: diseñado para forzar hasta 3 iteraciones de corrección sobre el solver `E4a`.
- Detección de errores de unidades, álgebra y física en dominios de mecánica, electromagnetismo, relatividad, óptica, física moderna y termodinámica.
- Soporte de parada por `stop_strings` (`[[APPROVE]]`, `[[CHALLENGE]]`) para control de generación.
- Capacidad multilingüe: limitada a inglés según la model card.
- No soporta tool calling, function calling, visión, audio ni modo thinking explícito.

## Casos de uso

- Evaluación automática de soluciones de física en entornos educativos: el verificador recibe la solución de un alumno o de otro modelo y emite `[[CHALLENGE]]` con la regla física incumplida, permitiendo feedback sin revelar la respuesta.
- Bucle solver-verifier en investigación: emparejado con `E4a` sobre el mismo backbone, fuerza correcciones iterativas y permite medir la tasa de falsas aprobaciones (12.96% en validación, 24.07% en test) como métrica de calidad del pipeline.
- Auditoría de datasets de física: el adaptador puede clasificar pares problema-solución de un corpus para detectar derivaciones erróneas antes de usarlas en entrenamiento.
- Detección de errores de unidades y álgebra en pipelines de generación: al emitir directivas sin números de paso, se integra en sistemas que requieren correcciones genéricas y no dependientes del formato.
- Investigación en data-scarce fine-tuning: sirve como referencia reproducible de un LoRA r=8 sobre backbone de 3.35B con separación estricta de splits y hashes de auditoría `AuditKIT`.
- Pruebas de robustez adversarial: al estar entrenado con 558 errores sintéticos de 5 taxonomías, puede usarse para evaluar la capacidad de un solver de corregir errores tipificados.
- Benchmarking de verificadores pequeños: comparar la tasa de falsas aprobaciones y el F1 de challenge frente a verificadores basados en modelos mayores en el mismo conjunto limpio.

## Benchmarks y rendimiento

| Split | Overall Acc | Textbook Acc | Sentinel % | Degenerate % | AuditKIT SHA-256 |
|---|---|---|---|---|---|
| validation (n=48) | 4.17% (2/48) | 20.00% (2/10) | 100.00% | 0.00% | `781e797efc3463b9` |
| test (n=55) | 3.64% (2/55) | 11.76% (2/17) | 100.00% | 0.00% | `f6e22dd6625778c7` |

Diagnóstico del verificador en modo standalone y bucle:

| Split | Challenge F1 | False Approval | AgentLoopDetection loop-free |
|---|---|---|---|
| validation | 92.61% | 12.96% | 1.00 |
| test | 84.97% | 24.07% | 1.00 |

Conjunto duro `YimengChen/PhysGym` (38 problemas): 0/38 en todas las ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone de 3.35B en FP16 requiere aproximadamente 6.7 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits bajaría a ~3.5 GB y en 4 bits a ~2 GB (no confirmado por el autor).
- GPU recomendadas: el adaptador es pequeño (0.1 GB) y el backbone cabe en GPUs consumer de 8-12 GB en FP16 con cuidado de memoria; para mayor comodidad, A100 o H100 no son necesarias.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, siempre que se gestione la memoria del backbone de 3.35B.
- Opciones de despliegue: transformers + PEFT (formato nativo del adaptador), con posibilidad de fusionar el adaptador en el backbone para usar vLLM, TGI o llama.cpp tras conversión a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adversarial-physics-verifier-e4-curated-v3-lora | 3.35B + LoRA r=8 | no disponible | Verificador adversarial de física | cc-by-nc-4.0 | Hugging Face (73 descargas) |
| CohereLabs/tiny-aya-global (base) | 3.35B | no disponible | Generación multilingüe | no disponible | Hugging Face |
| aya-expanse-8b | 8B | no disponible | Generación y errores sintéticos | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros verificadores de física en la información proporcionada.

## Limitaciones y advertencias

- Precisión global muy baja en el bucle dual-LoRA: 4.17% en validación y 3.64% en test, lo que indica que el sistema completo rara vez produce soluciones finales correctas.
- Tasa de falsas aprobaciones significativa: 12.96% en validación y 24.07% en test, es decir, el verificador deja pasar soluciones erróneas en una de cada cuatro en test.
- 0/38 en el conjunto duro `YimengChen/PhysGym`, lo que evidencia falta de generalización a problemas fuera de distribución.
- Entrenado únicamente en inglés; no se garantiza comportamiento en castellano ni otros idiomas.
- Licencia cc-by-nc-4.0: prohíbe uso comercial sin permiso del autor.
- Riesgo de alucinación en fórmulas y directivas, aunque la curación v3 eliminó fórmulas con solapamiento < 50%.
- Desbalance de clases extremo (15% APPROVE frente a 85% CHALLENGE), lo que puede sesgar al verificador hacia el rechazo.
- Dependencia del formato de prompt de `AlignTune` y del prefijo `**Derivation:**\n`; fuera de ese formato el rendimiento puede degradarse.
- No soporta tool calling, agentes multi-paso generales, visión ni audio.
- El adaptador no incluye los pesos del backbone; requiere descargar `CohereLabs/tiny-aya-global` por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vital-ar/adversarial-physics-verifier-e4-curated-v3-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/vital-ar/physics-verifier-e4-curated-v3
- Dataset PhysGym: https://huggingface.co/datasets/YimengChen/PhysGym
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Repositorio GitHub del proyecto: https://github.com/vital-ar/adversarial_physics_problems_solver
- Colección de modelos Track 1: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-models-track-1-6af21ed6fe3d3d356ac11bc9
- Colección de datasets y trazas: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-datasets-and-traces-6af9bd217256661d47a74225
