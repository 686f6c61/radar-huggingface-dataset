# vital-ar/adversarial-physics-solver-e1-manual-det-lora

## Resumen

`vital-ar/adversarial-physics-solver-e1-manual-det-lora` es un adaptador LoRA para el modelo base `CohereLabs/tiny-aya-global` (3,35B parámetros), desarrollado por el usuario `vital-ar` dentro de su proyecto Adversarial Physics Solver–Verifier, en la pista "Track 1: Data-Scarce University Physics". El adaptador está entrenado mediante SFT para resolver problemas de física universitaria de un solo turno, siguiendo un formato de razonamiento paso a paso y terminando con una línea `ANSWER:`.

Su relevancia no reside en el rendimiento, sino en su función metodológica: es el primer peldaño (E1) de una escalera de ablación E1→E4b que aísla la línea base de "extracción cruda de libro de texto". Se entrenó exclusivamente con ejercicios extraídos del libro abierto de Crowell y semillas de PhysGym, filtrados únicamente con reglas deterministas de Python, sin juicio por LLM (CuratorKIT) y sin aumentación sintética. Esto permite medir cuánto aporta cada técnica posterior de curación o generación de datos.

El adaptador tiene un tamaño de repositorio de 0,1 GB (solo pesos LoRA en safetensors), licencia CC BY-NC 4.0 y 43 descargas. Los resultados publicados en la propia model card son contundentes: 0,00% de acierto tanto en el split de validación (0/38) como en el de test (0/37), con una tasa de sentinela del 50% y 56,76% respectivamente, lo que lo convierte en una referencia negativa útil más que en un modelo desplegable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base tiny-aya-global) con adaptador LoRA (r=16, alpha=32) |
| Parámetros totales | 3,35B (base) + adaptador LoRA de rango 16 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de transformers, no especificadas) |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `CohereLabs/tiny-aya-global`, un transformer decoder-only de 3,35B parámetros en FP16. El entrenamiento se realizó con `AlignTune` (`aligntune==0.1.32`) usando LoRA con r=16 y alpha=32, learning rate 2,0e-4, entre 5 y 10 épocas, 340 pasos, `completion_only_loss=true` y semilla 42. La pérdida final de entrenamiento fue 1,1443 y se seleccionó el checkpoint final. El dataset de entrenamiento contiene 1076 ejemplos: 1064 extraídos del libro de Crowell (CC BY-SA 4.0) y 12 semillas de PhysGym (CC0-1.0), con separación estricta de similitud coseno < 0,80 frente a los splits limpios de evaluación.

La composición por dominio es MECHANICS 628, ELECTROMAGNETISM 208, MODERN_PHYSICS 100, OPTICS 62, RELATIVITY 45 y THERMODYNAMICS 33. El filtrado y la generación de datos usaron exclusivamente `aya-expanse-8b`, mientras que el entrenamiento y la recolección de fallos usaron `tiny-aya-global`. No se aplicó RLHF ni DPO: es SFT puro sobre datos crudos filtrados con reglas deterministas, lo que constituye precisamente la variable aislada en la ablación.

## Capacidades

- Generación de texto conversacional de un solo turno en inglés.
- Resolución de problemas de física universitaria con formato estructurado: ecuaciones de gobierno, sustitución algebraica, unidades SI y respuesta final tras el prefijo `ANSWER:`.
- Razonamiento paso a paso limitado a un máximo de 10 pasos lógicos según el prompt de entrenamiento.
- Cobertura temática de mecánica, electromagnetismo, física moderna, óptica, relatividad y termodinámica (en la proporción del dataset).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del formato de solución.
- Capacidades multilingües: solo inglés según la model card.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Referencia negativa en ablaciones de curación de datos: sirve para cuantificar cuánto mejora un pipeline cuando se añade juicio por LLM (CuratorKIT) o aumentación sintética frente al filtrado puramente determinista, ya que su 0% de acierto establece el suelo de la escalera E1→E4b.
- Reproducción de experimentos de data-scarcity: investigadores que estudien el efecto del filtrado de datos en dominios científicos pueden usar este adaptador como línea base reproducible con semilla 42 y dataset público.
- Estudio de modos de fallo en modelos pequeños de física: la model card reporta tasas de sentinela del 50% y 56,76% y de degeneración del 39,47% y 32,43%, lo que lo hace útil para analizar patrones de colapso en SFT con datos escasos.
- Docencia sobre PEFT y AlignTune: el adaptador y su configuración completa (r=16, alpha=32, LR 2e-4, 340 pasos) sirven como ejemplo didáctico de un entrenamiento LoRA mínimo sobre un modelo de 3,35B.
- Pruebas de infraestructura de inferencia: al ser un adaptador de 0,1 GB sobre un base de 3,35B, permite validar pipelines de carga con `peft` y `transformers` en entornos con recursos limitados.
- No se recomienda su uso en producción para resolución real de problemas de física, dado el 0% de acierto reportado en los splits limpios.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre splits limpios con similitud coseno < 0,80:

| Split limpio | Acierto global | Acierto libro de texto | Sentinela % | Degenerado % | SHA-256 AuditKIT |
|---|---|---|---|---|---|
| `validation` (n=38) | 0,00% (0/38) | N/A (solo PhysGym) | 50,00% | 39,47% | `7b8ddac44a121047` |
| `test` (n=37) | 0,00% (0/37) | N/A (solo PhysGym) | 56,76% | 32,43% | `8f315d25c67b9615` |

El conjunto duro reservado de `YimengChen/PhysGym` (38 problemas) se mantiene en 0/38 en todas las ejecuciones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 3,35B en FP16 requiere aproximadamente 7 GB de VRAM para los pesos, más overhead de activaciones y KV cache; el adaptador LoRA añade un consumo marginal (0,1 GB en disco).
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para FP16; una RTX 4090 (24 GB) o A100/H100 permiten holgura y mayor batch. En cuantización de 8 o 4 bits podría caber en GPUs consumer de 6-8 GB, aunque no se documentan recetas específicas para este adaptador.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en FP16 (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070) y potencialmente en 6 GB con cuantización.
- Opciones de despliegue: `transformers` + `peft` (según el ejemplo de la model card); no se documenta compatibilidad explícita con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Acierto en física (split limpio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vital-ar/adversarial-physics-solver-e1-manual-det-lora` | 3,35B + LoRA r=16 | no disponible | 0,00% (0/38 val, 0/37 test) | CC BY-NC 4.0 | Hugging Face, 43 descargas |
| `CohereLabs/tiny-aya-global` (base sin adaptador) | 3,35B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Otros adaptadores de la misma escalera E2-E4b del proyecto vital-ar | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Colección de Hugging Face del autor |

No se dispone de datos de benchmarks comparables de modelos de física de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento nulo documentado: 0,00% de acierto en validación y test limpios; no es apto para uso productivo en resolución de problemas de física.
- Alta tasa de respuestas sentinela (50-56,76%) y degeneradas (32,43-39,47%), lo que indica colapso del formato de salida en muchos casos.
- Sesgo de dominio: el 58% de los ejemplos de entrenamiento son de mecánica, por lo que la cobertura de relatividad (45 ejemplos) y termodinámica (33) es muy limitada.
- Riesgo elevado de alucinación en ecuaciones y sustituciones algebraicas, dado el entrenamiento con datos crudos sin verificación por LLM.
- Solo inglés; no se documenta soporte multilingüe.
- Licencia CC BY-NC 4.0: prohíbe el uso comercial. Además, el dataset de Crowell es CC BY-SA 4.0, lo que puede imponer obligaciones de compartir igual sobre obras derivadas.
- El adaptador requiere cargar el modelo base `CohereLabs/tiny-aya-global` por separado, con su propia licencia y condiciones.
- No se documenta la longitud de contexto del base en esta ficha, lo que impide garantizar el manejo de problemas extensos.
- Es un artefacto de investigación para ablaciones, no un modelo final; su valor es metodológico, no funcional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vital-ar/adversarial-physics-solver-e1-manual-det-lora
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Dataset de entrenamiento: https://huggingface.co/datasets/vital-ar/physics-solver-e1-manual-rules
- Dataset PhysGym: https://huggingface.co/datasets/YimengChen/PhysGym
- Repositorio GitHub del proyecto: https://github.com/vital-ar/adversarial_physics_problems_solver
- Colección de modelos Track 1: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-models-track-1-6af21ed6fe3d3d356ac11bc9
- Colección de datasets y trazas: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-datasets-and-traces-6af9bd217256661d47a74225
