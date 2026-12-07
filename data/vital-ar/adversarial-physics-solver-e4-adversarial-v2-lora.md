# vital-ar/adversarial-physics-solver-e4-adversarial-v2-lora

## Resumen

El modelo `vital-ar/adversarial-physics-solver-e4-adversarial-v2-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `CohereLabs/tiny-aya-global` (3.35B parámetros en FP16) por el usuario `vital-ar`. Forma parte del proyecto "Adversarial Physics Solver–Verifier" (Track 1: Data-Scarce University Physics), un marco de investigación que empareja un Solver (este adaptador) con un Verifier (el modelo `E4b`) para resolver problemas de física universitaria mediante directivas de corrección autocontenidas.

El adaptador está diseñado para resolver problemas de física en el Turn-0 y revisar derivaciones cuando recibe directivas `[[CHALLENGE]]` del Verifier en turnos posteriores (Turn-1 y Turn-2), sin repetir errores previos. El entrenamiento se realizó con SFT (Supervised Fine-Tuning) sobre 826 ejemplos, con un mix de 622 ejemplos de Turn-0, 77 de Turn-1 y 127 de Turn-2, cubriendo dominios como mecánica, electromagnetismo, física moderna, óptica, relatividad y termodinámica.

La relevancia de este modelo es fundamentalmente metodológica: documenta de forma transparente un caso de adaptación LoRA para razonamiento físico multi-turno con resultados de evaluación muy limitados (0,00% en validación y 2,04% en test), lo que lo convierte en un artefacto útil para estudiar fallos de entrenamiento y dinámicas Solver-Verifier, más que en un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (`CohereLabs/tiny-aya-global`) |
| Parametros totales | 3.35B (modelo base) + adaptador LoRA (r=16, alpha=32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de `tiny-aya-global`) |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-nc-4.0 (no comercial) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `CohereLabs/tiny-aya-global`, un transformer decoder-only de 3.35B parámetros. La adaptación es un LoRA con rango 16 y alpha 32, entrenado con SFT mediante `AlignTune` (versión 0.1.32) y la librería `trl`. La configuración reportada incluye learning rate 1.0e-4, entre 3 y 5 épocas, 156 pasos de entrenamiento, pérdida final de entrenamiento de 0.84, checkpoint seleccionado `checkpoint-156`, `completion_only_loss=true` y semilla 42.

Los datos de entrenamiento provienen del dataset `vital-ar/physics-solver-e4-adversarial-v2` (826 ejemplos con separación estricta MiniLM < 0.80 frente a los splits limpios de held-out) y de `YimengChen/PhysGym` como semilla. La composición por fuente es: `literature_curated` 788, `physgym_seed` 7, `synthetic_seed_subtopic` 31. La distribución por turnos es Turn-0 622, Turn-1 77 y Turn-2 127. La generación y filtrado de datos usó exclusivamente `aya-expanse-8b`, mientras que el entrenamiento y la recolección de fallos usaron `tiny-aya-global`. La estrategia v2 introdujo un LR más bajo, splits held-out ampliados a 60 problemas, normalización de `E1` y exports deduplicados.

## Capacidades

- Generación de texto con formato de resolución paso a paso de problemas de física (máximo 10 pasos lógicos, ecuaciones gobernantes, sustituciones algebraicas, unidades SI y respuesta final prefijada con `ANSWER:`).
- Razonamiento físico multi-turno: capacidad de revisar derivaciones ante directivas `[[CHALLENGE]]` autocontenidas del Verifier en Turn-1 y Turn-2.
- Cobertura de dominios: mecánica, electromagnetismo, física moderna, óptica, relatividad y termodinámica (según la distribución del dataset de entrenamiento).
- Formato conversacional y de generación de texto (`text-generation`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al bucle Solver-Verifier de dos turnos descrito.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre dinámicas Solver-Verifier: el adaptador sirve como pieza de un pipeline de dos modelos donde un Verifier emite directivas `[[CHALLENGE]]` y el Solver debe corregir su derivación; útil para estudiar bucles de corrección y propagación de errores.
- Estudio de fallos de SFT en dominios de datos escasos: los resultados de evaluación (0,00% en validación, 2,04% en test, 100% y 97,96% de sentinelas) lo convierten en un caso documentado para analizar modos de fallo como respuestas degeneradas o sentinelas.
- Reproducción de experimentos académicos: al estar publicados dataset, hiperparámetros, hashes SHA-256 de `AuditKIT` y splits held-out, permite replicar el entrenamiento y verificar resultados.
- Generación de borradores de resolución de problemas de física para revisión humana: pese a la baja precisión, puede usarse como generador de candidatos que un humano o un Verifier filtre después.
- Benchmarking de adaptadores LoRA sobre modelos pequeños (3.35B) en tareas de razonamiento científico: útil como línea base negativa frente a la que comparar futuras iteraciones (E5, E6, etc.).
- Docencia e investigación en ingeniería de datos sintéticos: el mix de fuentes (`literature_curated`, `physgym_seed`, `synthetic_seed_subtopic`) y los criterios de separación MiniLM sirven como ejemplo de curación de datasets para física.

## Benchmarks y rendimiento

| Split limpio | Precisión global | Precisión textbook | Sentinelas % | Degenerados % | SHA-256 AuditKIT |
|---|---|---|---|---|---|
| `validation` (n=44) | 0,00% (0/44) | 0,00% (0/6) | 100,00% | 0,00% | `2352f4f544f971ec` |
| `test` (n=49) | 2,04% (1/49) | 8,33% (1/12) | 97,96% | 2,04% | `1d57b2cf51e61b6a` |
| `YimengChen/PhysGym` (n=38) | 0,00% (0/38) | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en FP16 ocupa aproximadamente 6,7 GB; con el adaptador LoRA añadido, la huella es marginalmente superior. En cuantización de 8 bits cabría en torno a 3,5-4 GB y en 4 bits en torno a 2-2,5 GB (estimaciones para el base `tiny-aya-global`; no se especifican cuantizaciones oficiales del adaptador).
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluación a escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más en FP16 y en GPUs con 4-6 GB si se cuantiza el base.
- Opciones de despliegue: `transformers` + `peft` (formato nativo del adaptador), vLLM y TGI (cargando el base y aplicando el adaptador), llama.cpp/Ollama si se convierte el base a GGUF y se fusiona el adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión física reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vital-ar/adversarial-physics-solver-e4-adversarial-v2-lora` | 3.35B + LoRA | no disponible | 0,00% val / 2,04% test | cc-by-nc-4.0 | Hugging Face |
| `CohereLabs/tiny-aya-global` (base) | 3.35B | no disponible | no disponible | no disponible en la información | Hugging Face |
| `CohereForAI/aya-expanse-8b` (usado para generación de datos) | 8B | no disponible | no disponible | no disponible en la información | Hugging Face |

No se dispone de comparativas con otros adaptadores de física del mismo proyecto en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo en los splits limpios: 0,00% en validación y 2,04% en test, con 100% y 97,96% de respuestas clasificadas como sentinelas, lo que indica que el modelo emite mayoritariamente respuestas no válidas o degeneradas.
- El held-out duro `YimengChen/PhysGym` se mantiene en 0/38 en todas las ejecuciones, lo que sugiere falta de generalización fuera de la distribución de entrenamiento.
- Riesgo elevado de alucinación y de derivaciones físicamente incorrectas: no debe usarse en producción sin verificación humana o por un Verifier independiente.
- Idiomas: solo inglés declarado; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Licencia `cc-by-nc-4.0`: restringe el uso comercial; cualquier despliegue en producto requiere revisión legal.
- Dataset de entrenamiento pequeño (826 ejemplos) y con alta proporción de datos curados por literatura (788/826), lo que limita la diversidad de problemas.
- El adaptador depende del modelo base `CohereLabs/tiny-aya-global`; su comportamiento no es transferible a otros modelos sin reentrenamiento.
- No hay información publicada sobre sesgos demográficos o culturales del adaptador ni del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vital-ar/adversarial-physics-solver-e4-adversarial-v2-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/vital-ar/physics-solver-e4-adversarial-v2
- Dataset PhysGym: https://huggingface.co/YimengChen/PhysGym
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Modelo usado para generación de datos: https://huggingface.co/CohereForAI/aya-expanse-8b
- Repositorio GitHub del proyecto: https://github.com/vital-ar/adversarial_physics_problems_solver
- Colección de modelos Track 1: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-models-track-1-6af21ed6fe3d3d356ac11bc9
- Colección de datasets y trazas: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-datasets-and-traces-6af9bd217256661d47a74225
