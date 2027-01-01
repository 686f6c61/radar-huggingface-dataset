# SLM-Records/SupraLabs__SupraNeo-4M

## Resumen

SupraNeo-4M es un modelo de lenguaje decoder-only de 4,07 millones de parámetros desarrollado por DedeProGames (publicado en el Hub bajo la organización SLM-Records) y entrenado desde cero. Su propósito es experimental: medir cuántos parámetros de un modelo diminuto deben destinarse realmente a cómputo frente a la tabla de embeddings. Para ello emplea un tokenizador BPE propio de 4.096 tokens que reduce la matriz de embeddings a unos 524k parámetros y libera el resto para una pila transformer más profunda y estrecha.

La arquitectura sigue la implementación estándar Qwen3 (`Qwen3ForCausalLM`), con 12 capas, dimensión oculta 160, 4 cabezas de atención con GQA 2:1, SwiGLU y RMSNorm con QK-Norm. El contexto es de 1.024 tokens y los pesos se distribuyen en float32 sin código de modelado personalizado. El entrenamiento se realizó sobre 5.000 millones de tokens con una mezcla predominantemente de FineWeb-Edu filtrado y DCLM-baseline.

Es relevante ahora como artefacto de investigación reproducible sobre presupuestos de vocabulario, mezclas de datos y escalado a escala sub-10M, no como modelo listo para producción. Su model card detalla explícitamente que no tiene capacidad aritmética, de código ni de seguimiento de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen3 (`Qwen3ForCausalLM`), 12 capas, hidden size 160, 4 cabezas de atención (head_dim 40), GQA 2:1 (2 KV heads), MLP SwiGLU con intermedio 432, RMSNorm + QK-Norm, embeddings atados |
| Parametros totales | 4.070.240 (3,41M no-embedding, 83,9%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

Especificaciones adicionales: vocabulario de 4.096 tokens con BPE personalizado (aproximadamente 3,2 caracteres por token), precisión float32, sin necesidad de `trust_remote_code`, ratio de aspecto d/L ≈ 13.

## Arquitectura y entrenamiento

El modelo sigue un diseño transformer decoder-only con implementación Qwen3 estándar y sin código de modelado propio. La decisión de diseño central es un tokenizador BPE de 4.096 tokens que mantiene la matriz de embeddings en 524k parámetros, de modo que el 82-84% de los parámetros se concentra en la pila transformer. El ratio de aspecto (d/L ≈ 13) se sitúa deliberadamente por debajo del empleado en la clase de 100M, siguiendo el hallazgo de MobileLLM de que la profundidad óptima aumenta a medida que los modelos se reducen. La inicialización escala las ramas residuales por 1/√(2L) y usa AdamW con β 0,9/0,95, weight decay 0,1 en parámetros 2D, clipping de gradiente 1,0 y z-loss de 1e-4.

El preentrenamiento se realizó desde cero sobre 5.000 millones de tokens (aproximadamente 1.230 tokens por parámetro) en una única NVIDIA L4. La mezcla de datos es 84% FineWeb-Edu filtrado a `int_score ≥ 4` y 16% DCLM-baseline, con un schedule WSD de pico LR 4e-3, warmup de 1.500 pasos y decaimiento 1-sqrt en el 20% final. Ese último 20% se dedicó a annealing sobre solo el subconjunto de FineWeb-Edu, extendiendo el contexto de 512 a 1.024 tokens. El batch fue de 65.536 tokens por paso. La ponderación hacia FineWeb-Edu es intencionada: el autor señala que DCLM-baseline está calibrado para benchmarks de razonamiento en el rango 1–7B y que esa ventaja no se transfiere a 4M.

## Capacidades

- Generación de texto en inglés con fluidez local y consistencia de registro a lo largo de una o dos frases.
- Continuación de texto y modelado de plausibilidad gramatical local (única categoría con señal fuerte en la evaluación del autor).
- Razonamiento lógico muy limitado, en el límite de la significancia estadística.
- Multilingüe: no; solo inglés.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Instrucciones / chat: no soportado (es un modelo base sin plantilla de chat; `apply_chat_template` falla por diseño).
- Capacidades especiales: ninguna (sin visión, audio, modo thinking ni decodificación especulativa anunciada).

## Casos de uso

- Investigación sobre presupuestos de vocabulario: el diseño con 4.096 tokens permite estudiar experimentalmente el compromiso entre tamaño del vocabulario y parámetros asignados al stack, comparando bits-per-byte frente a modelos con tokenizadores de 32k.
- Estudio de mezclas de datos a escala diminuta: replicar el experimento con distintas proporciones FineWeb-Edu/DCLM-baseline para medir qué señal es aprendible con ~4M de parámetros y 5B de tokens.
- Evaluación de metodologías de benchmark: servir como caso límite (4M) para calibrar la resolución de benchmarks como BananaMind Base Bench 1.1, donde el suelo de detección a 1,96σ se sitúa cerca del 29,5% de accuracy.
- Protocolo de entrenamiento reproducible y de bajo coste: el entrenamiento completo en una L4 con ~0,46 kg de CO₂ eq. sirve de plantilla para validar pipelines de preentrenamiento antes de escalar a modelos mayores.
- Docencia y formación en LLM: ilustra de forma tangible la Ley de Escalado, el papel de los embeddings, GQA, QK-Norm y schedules WSD sobre un modelo inspeccionable en float32 de tamaño reducido.
- Estudio de implementaciones Qwen3 sin código personalizado: permite probar infraestructura de carga e inferencia estándar de `transformers` frente a arquitecturas que requieren `trust_remote_code`.
- Medición de competencias ausentes: útil para cuantificar empíricamente dónde aparece la capacidad aritmética o de código al aumentar parámetros, comparando este modelo con variantes de 65M–100M+.

## Benchmarks y rendimiento

Resultados publicados por el autor en BananaMind Base Bench 1.1 (350 ítems, evaluación por probabilidad de continuación a 4 opciones, selección por mayor log-prob condicional media, Elo por MLE ponderado con prior de 4 partidas a 1000; ejecución oficial con checksum de dataset y esquema verificados, 0 contextos y 0 continuaciones truncados):

| Categoria | Accuracy | z vs azar | Elo | Significativo |
|---|---:|---:|---:|:--:|
| Language Completion | 56,0% | +5,06 | 963 | Sí |
| Logical Reasoning | 38,0% | +2,12 | 978 | Sí |
| World Knowledge | 34,0% | +1,47 | 820 | No |
| Context Tracking | 34,0% | +1,47 | 856 | No |
| Commonsense | 26,0% | +0,16 | 770 | No |
| Quantitative | 24,0% | −0,16 | 834 | No |
| Code Completion | 22,0% | −0,49 | 883 | No |

| Metrica agregada | Valor |
|---|---|
| Overall Elo | 868 |
| Suelo por azar | 805 |
| Margen sobre el suelo | +63 |
| Accuracy bruta | 33,4% (IC 95% 28,5–38,4%) |
| z vs azar | +3,64 (significativo) |
| Por dificultad | fácil 39,3%, medio 29,1%, difícil 31,9% |

No hay comparaciones publicadas con HellaSwag, PIQA o ARC: el autor indica que estos benchmarks se sitúan en el azar a esta escala y no se reportan. La inversión medio/difícil (29,1% frente a 31,9%) se atribuye a ruido con n≈117. El propio autor advierte que la única categoría fuertemente separada es Language Completion y que Quant y Code Completion están en el azar o por debajo.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos en float32 de ~16 MB (4,07M parámetros × 4 bytes), más overhead de activaciones y KV cache despreciable a 1.024 tokens de contexto. No se publican requisitos oficiales.
- GPU recomendadas: cualquier GPU con más de ~1 GB de VRAM es suficiente; el entrenamiento se realizó en una NVIDIA L4. No hay datos de requisitos de despliegue en producción.
- Cabida en GPU de consumo: sí, en cualquier GPU de consumo moderna (RTX 4090, RTX 3090, RTX 3060, incluso integradas compatibles con PyTorch) y también en CPU.
- Opciones de despliegue: `transformers` (vía estándar, sin `trust_remote_code`); el tag del Hub incluye `text-generation-inference` y `endpoints_compatible`. No se anuncian formatos GGUF ni cuantizaciones para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SupraNeo-4M | 4,07M | 1.024 | Apache 2.0 | Base, sin chat, vocabulario 4.096, evaluación en BananaMind Base Bench 1.1 (Elo 868) |
| Modelos de la clase 65M–100M | 65M–100M+ | no disponible | no disponible | Rango para el que se calibró BananaMind Base Bench 1.1; no hay resultados comparativos publicados en la información disponible |
| Alternativas de 4M | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

No se han proporcionado resultados de benchmarks de modelos alternativos en la misma categoría dentro de la información disponible, por lo que la comparativa cuantitativa se limita a la escala de referencia del benchmark empleado.

## Limitaciones y advertencias

- Sin fiabilidad factual: la tarjeta del modelo indica explícitamente que no tiene fiabilidad factual ni conocimiento del mundo aprovechable.
- Sin aritmética ni capacidad de código: las categorías Quantitative (24,0%) y Code Completion (22,0%) quedan en el azar o por debajo.
- Sin seguimiento de instrucciones: es un modelo base sin plantilla de chat; `apply_chat_template` falla por diseño.
- Coherencia limitada: mantiene coherencia local en una o dos frases y deriva temáticamente más allá.
- Sesgos conocidos: no se documentan análisis de sesgos en la información disponible.
- Riesgo de alucinación: alto en términos facto-relacionales; el modelo produce texto plausible sin base real.
- Limitación de idioma: solo inglés; no hay evaluación en castellano ni en otros idiomas.
- Eficiencia de tokenización: el vocabulario de 4.096 tokens comprime el texto un ~35% menos que un tokenizador estándar de 32k, lo que penaliza costes y penaliza la comparación directa por cross-entropy (usar bits-per-byte).
- Resolución limitada de los benchmarks: BananaMind Base Bench 1.1 se calibró para 65M–100M+; a 4M, con 350 ítems a 4 opciones, el suelo de detección a 1,96σ está en ~29,5% de accuracy.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribución; no obstante, el autor declara que es un artefacto de investigación y que no está destinado a despliegue.
- Caveat de producción: no usar como modelo desplegado en aplicaciones de usuario; cualquier uso debe tratarse como experimento controlado y auditado.
- Nota sobre identidad de checkpoint: el ejemplo de código de la model card carga `DedeProGames/SupraNeo-4M`, mientras que la página del Hub es `SLM-Records/SupraLabs__SupraNeo-4M`; conviene verificar la ruta a usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/SupraLabs__SupraNeo-4M
- Referencia de carga en la model card: https://huggingface.co/DedeProGames/SupraNeo-4M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset DCLM-baseline 1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Paper de MobileLLM (citado en la model card): no disponible en los enlaces proporcionados
- Paper de BananaMind Base Bench 1.1: no disponible en los enlaces proporcionados
