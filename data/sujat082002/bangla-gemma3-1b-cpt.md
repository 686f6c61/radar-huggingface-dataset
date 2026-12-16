# sujat082002/bangla-gemma3-1b-cpt

## Resumen

Bangla Gemma 3 1B — Continual Pre-Training es un modelo derivado de `google/gemma-3-1b-pt` (a través de `unsloth/gemma-3-1b-pt`) al que se ha aplicado un preentrenamiento continuado (continual pre-training, CPT) para reforzar el bengalí (`bn`) manteniendo el inglés (`en`). Lo publica el usuario `sujat082002` en Hugging Face y está etiquetado como un experimento en curso (`RUNNING`), no como un modelo finalizado.

El objetivo declarado es adaptar un modelo base pequeño (1B parámetros) a bengalí mediante 4.0B tokens de un mix propio denominado "Strict M4": aproximadamente un 90% de datos bengalíes (M3: Core + GigaKriya + B-CORE) y un 10% de replay en inglés procedente de `fineweb-edu`. Se emplea un esquema de tasa de aprendizaje Two-Stage WSD (Warmup–Stable–Decay) con una fase de annealing de alta calidad.

Su relevancia es limitada pero informativa: sirve como referencia metodológica de CPT multilingüe de bajo coste (entrenamiento sobre una única RTX 5090 con ~6.87 GiB de VRAM pico) y como punto de partida para quien necesite un modelo pequeño con competencia en bengalí. No obstante, en el momento de la instantánea el entrenamiento está al 0.0% (0 de 15,257 pasos), por lo que no hay pesos entrenados ni resultados de evaluación finales publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 3 1B; detalles específicos de la arquitectura no disponibles en la model card) |
| Parametros totales | 1B (según el nombre del modelo y el modelo base `google/gemma-3-1b-pt`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Gemma 3 1B soporta hasta 32K tokens, pero no se confirma para esta variante) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Bengalí (`bn`) e inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el modelo base se distribuye en safetensors; esta variante no especifica) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Gemma 3 1B, un transformer decoder-only de 1.000 millones de parámetros. Sobre esa base, el autor aplica un preentrenamiento continuado con 4.0B tokens (~2.42B palabras) procedentes de un mix propio llamado "Strict M4", compuesto aproximadamente por un 90% de datos bengalíes (M3: Core + GigaKriya + B-CORE) y un 10% de replay en inglés de `fineweb-edu` para mitigar el olvido catastrófico del inglés.

El entrenamiento utiliza un schedule Two-Stage WSD (Warmup–Stable–Decay) con annealing de alta calidad, planificado para 15,257 pasos. En la instantánea publicada (actualizada el 2026-12-16 11:30:48), el proceso está en la etapa `stage1_stable`, con 0 pasos completados (0.0%), throughput de 0 tok/s y pérdida de entrenamiento `None`, ejecutándose sobre una NVIDIA GeForce RTX 5090 con un pico de VRAM de 6.87 GiB. La model card no detalla si hubo RLHF, DPO u otras fases de alineación; por las etiquetas (`continual-pretraining`, `base_model:google/gemma-3-1b-pt`), se trata únicamente de CPT sobre un modelo base preentrenado.

## Capacidades

- Generación de texto en bengalí e inglés (capacidad heredada del modelo base y objetivo del CPT).
- Razonamiento y comprensión de lenguaje natural en ambos idiomas, sujeto a la evaluación pendiente tras el CPT.
- Capacidades de código y matemáticas: no documentadas específicamente para esta variante; el modelo base Gemma 3 1B las tiene en grado limitado.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas a `bn` y `en` según las etiquetas del modelo.
- Capacidades especiales (modo thinking, visión, audio): no documentadas para esta variante; el modelo base es de texto.

## Casos de uso

- Investigación en preentrenamiento continuado multilingüe: replicar el mix "Strict M4" y el schedule WSD sobre modelos pequeños de 1B para estudiar el equilibrio entre adaptación al bengalí y retención del inglés.
- Prototipado de asistentes en bengalí de bajo coste: una vez finalizado el entrenamiento, desplegar en una GPU de consumo un modelo de 1B para tareas de generación de texto y resumen en bengalí.
- Educación y divulgación en bengalí: generación de explicaciones, resúmenes o preguntas de práctica en `bn` con un modelo pequeño ejecutable localmente.
- Traducción asistida bn↔en: aprovechar el replay en inglés para mantener competencia bilingüe en tareas de traducción básica, siempre que las evaluaciones finales lo confirmen.
- Fine-tuning posterior para dominios concretos: usar la variante CPT como punto de partida para ajustes supervisados en bengalí (atención al cliente, salud, legal) con menos datos que partiendo del base original.
- Evaluación comparativa de métodos de CPT: servir como referencia pública de hiperparámetros (tokens, mix, schedule) para comparar estrategias de annealing y replay en modelos de 1B.
- Despliegue en entornos con restricciones de memoria: el modelo base de 1B cabe en GPUs de consumo; la variante CPT mantiene ese tamaño y permite inferencia local con cuantización (formatos no especificados aún).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta perplejidades de validación periódica sobre subconjuntos de holdout, correspondientes a una instantánea con 0 pasos de entrenamiento completados:

| Holdout (Wiki+Txt) | `val_bcore` | `val_fineweb2` (unseen) | `val_gigakriya` | `val_indiccorp_v2` |
|---:|---:|---:|---:|---:|
| 26.724 | 28.224 | 26.345 | 33.994 | 37.524 |

Estos valores reflejan el estado del modelo base antes de que el CPT avance y no deben interpretarse como rendimiento del modelo final.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Para un modelo de 1B parámetros, en FP16 se estiman ~2 GB de pesos más overhead de activaciones y KV cache; en cuantizaciones de 4 bits, del orden de 0.7–1 GB, aunque estos cálculos son orientativos y no están confirmados por el autor.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA GeForce RTX 5090 con 6.87 GiB de VRAM pico. Para inferencia, cualquier GPU con ≥4 GB de VRAM debería ser suficiente en cuantización, aunque no hay datos oficiales.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060/4090 y similares; no confirmado por el autor.
- Opciones de despliegue: no documentadas para esta variante. El modelo base Gemma 3 1B es compatible con vLLM, llama.cpp, Ollama y TGI, pero no se ha verificado para estos pesos.
- Latencia y throughput estimados: no disponibles. El único dato de throughput es 0 tok/s durante el entrenamiento (estado inicial), no representativo de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| `sujat082002/bangla-gemma3-1b-cpt` | 1B | No disponible | bn, en | No disponible | CPT en curso (0% completado) |
| `google/gemma-3-1b-pt` | 1B | Hasta 32K (según documentación del base) | Multilingüe (incluye bn) | Gemma Terms of Use | Modelo base publicado |
| `unsloth/gemma-3-1b-pt` | 1B | Hasta 32K (según documentación del base) | Multilingüe | Gemma Terms of Use | Modelo base republicado |
| Otros modelos CPT en bengalí de ~1B | No disponible | No disponible | bn, en | No disponible | No disponible |

La comparativa se limita al modelo base y su réplica de Unsloth, ya que no se han identificado en la información proporcionada alternativas directas de CPT en bengalí del mismo tamaño con datos públicos.

## Limitaciones y advertencias

- Estado del entrenamiento: en la instantánea publicada el CPT está al 0.0% (0 de 15,257 pasos), con pérdida `None` y throughput 0 tok/s. Los pesos disponibles no reflejan ninguna adaptación al bengalí más allá del modelo base.
- Licencia no especificada: la model card no declara licencia. Al derivar de Gemma 3, es probable que apliquen los Gemma Terms of Use, pero debe verificarse antes de cualquier uso comercial.
- Sin evaluación final: no hay benchmarks ni perplejidades posteriores al entrenamiento; no se puede afirmar mejora alguna en bengalí.
- Riesgo de olvido catastrófico del inglés: aunque se usa un 10% de replay en inglés, no hay evidencia publicada de que sea suficiente.
- Sesgos: no documentados; hereda los sesgos del modelo base Gemma 3 1B y de los corpus bengalíes utilizados (M3: Core + GigaKriya + B-CORE), cuya composición y licencias no se detallan.
- Riesgo de alucinación: propio de modelos de 1B parámetros; no hay evaluación específica.
- Limitaciones de contexto e idioma: solo `bn` y `en`; la longitud de contexto efectiva no está confirmada para esta variante.
- Reproducibilidad: el mix "Strict M4" y los hiperparámetros completos del schedule WSD no se publican en detalle en la model card, lo que dificulta reproducir el entrenamiento.
- Caveat de producción: no usar en producción hasta que el entrenamiento finalice y se publiquen evaluaciones y licencia.

## Enlaces

- Hugging Face: https://huggingface.co/sujat082002/bangla-gemma3-1b-cpt
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Réplica de Unsloth del modelo base: https://huggingface.co/unsloth/gemma-3-1b-pt
- Paper de Gemma 3: no disponible en la información proporcionada
- Repositorio de código o demo: no disponible en la información proporcionada
