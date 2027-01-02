# XiajieGuo/vyutpatti-tangut-4b-rlvr-v3.1

## Resumen

Vyutpatti-Tangut-4B v3.1 (variante GRPO con 7 verificadores) es un ajuste fino de tipo RLVR (reinforcement learning with verifiable rewards) sobre el checkpoint SFT Vyutpatti-Tangut-4b-sft-v3.1, desarrollado por XiajieGuo sobre la base Qwen3 de 4B (4.441.898.496 parametros totales). El modelo esta orientado a la filologia tangut (xixia) y a estudios budistas: traduccion, transliteracion y glosado de textos tangut frente a chino canonico e ingles.

Su relevancia es metodologica mas que de rendimiento: documenta de forma transparente un experimento de GRPO (1 epoca, 204 prompts verificables x 4 rollouts, LoRA r=16, loss 0.003) que no produjo mejoras medibles respecto al checkpoint SFT. El autor recomienda explicitamente usar `sft-v3.1` y publicar esta variante solo por reproducibilidad.

No es un modelo de proposito general: sus cifras se miden con conjuntos pequenos (80 frases budistas, 40 sondas de alucinacion, 60 terminos, 40 verbos, 150 items de Tangut-Bench) y metricas automaticas de solapamiento de caracteres, sin evaluacion humana experta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (familia Qwen3), ajuste por LoRA (r=16) sobre SFT |
| Parametros totales | 4.441.898.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors, apto para cuantizacion posterior) |
| Idiomas soportados | txg (tangut), zh (chino), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3 de 4B y pasa por dos etapas: un ajuste supervisado (`vyutpatti-tangut-4b-sft-v3.1`) y, encima, una epoca de GRPO con recompensas verificables (RLVR) usando 7 verificadores, 204 prompts verificables, 4 rollouts por prompt y adaptadores LoRA de rango 16. La loss de GRPO reportada es 0.003.

El resultado de la etapa GRPO es nulo en terminos practicos: las diferencias frente al SFT estan dentro del ruido y varias son ligeramente negativas. Destaca el caso de las 30 clausulas del *Leilin* V4 tras reparacion determinista de `\glb` (GX2024.11), donde el SFT alcanza 100% y esta variante 96.67%. Innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, RLHF/DPO) no estan documentadas en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Trabajo filologico tangut: lectura y traduccion de textos en escritura tangut, con soporte de chino canonico e ingles como lenguas puente.
- Glosado linguistico (formato Leipzig) sobre bancos de pruebas heredados, con rendimiento limitado (37-40%).
- Recuperacion aumentada en contexto (Few-Shot RAG) con ejemplos recuperados; mejora ligera sobre zero-shot.
- Comportamiento de rechazo ante alucinacion en sondas de estilo entrenado (98.25% en 40 sondas), ligado a plantilla.
- Reparacion determinista de anotaciones `\glb` en el corpus *Leilin* (post-proceso GX2024.11, no salida cruda del modelo).
- No hay soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Revision filologica asistida de manuscritos tangut: el modelo genera borradores de traduccion y glosa para textos como el *Leilin*, que un especialista verifica despues. Es adecuado porque fue ajustado especificamente sobre generos budistas y narrativos en tangut.
- Docencia universitaria de filologia tangut: generar glosas de trabajo para practicas, siempre con verificacion experta posterior, aprovechando el 61.80% en terminologia budista del SFT de referencia.
- Estudio de paralelos entre tangut y chino canonico: para sutras traducidos originalmente del chino (Avatamsaka, Lotus) el modelo reproduce con fidelidad notable el canon recibido (54.22% zero-shot en el conjunto budista de 80 items), util como primera pasada de alineacion.
- Busqueda y recuperacion en corpus tangut: usar el modelo como reranker o generador de glosas dentro de un pipeline RAG, con vecinos de recuperacion como contexto (58.25% few-shot RAG en el SFT).
- Filtrado de alucinaciones en catalogacion: las 40 sondas anti-alucinacion al 98.25% permiten usarlo como verificador de plantilla para detectar citas inventadas en fichas de catalogo, aunque solo con prompts del estilo entrenado.
- Experimentos de investigacion reproducibles sobre RLVR: como caso documentado de GRPO con 7 verificadores que no mejora al SFT, sirve para estudiar cuando las recompensas verificables aportan o no con presupuestos pequenos (204 prompts).
- Traduccion comparada de textos tibetanos al tangut (Five-Fold Dharmadhatu, Khara-Khoto Tang. 2892/2546/5116): aunque es el indicador honesto de comprension real (35-50%), puede usarse como borrador inicial con supervision intensiva.

## Benchmarks y rendimiento

| Suite | sft-v3.1 | rlvr-v3.1 |
|---|---:|---:|
| 80 items budistas, zero-shot / Few-Shot RAG | 54.22% / 58.25% | 54.09% / 57.29% |
| Tangut-Bench macro, zero-shot / RAG | 41.28% / 42.02% | 41.07% / 42.09% |
| 40 sondas de alucinacion | 98.25% | 98.25% |
| 30 clausulas *Leilin* V4 tras reparacion `\glb` | 100% | 96.67% |
| 60 terminos budistas / 40 verbos | 61.80% / 60.62% | 62.03% / 59.71% |

Caveats declarados por el autor: conjuntos pequenos y una sola ejecucion greedy sin semillas repetidas (diferencias de 1-2 puntos dentro del ruido); metricas automaticas de solapamiento de caracteres o de terminos clave, sin puntuacion humana; en sutras traducidos del chino la puntuacion refleja en parte la reproduccion del canon chino visto en preentrenamiento; en RAG, los vecinos recuperados pueden ser frases adyacentes del mismo texto; las cifras de *Leilin* se miden tras post-reparacion determinista de `\glb`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un 4B en BF16 ocupa unos 8-9 GB (coherente con un repo de 8.9 GB); cuantizado a 8 bits o 4 bits cabe en tarjetas de consumo.
- GPU recomendadas: no disponible; por tamano, una GPU consumer reciente (p. ej. RTX 4090 de 24 GB) es suficiente en BF16 y cualquier GPU de 8-12 GB lo es con cuantizacion.
- Opciones de despliegue: no documentadas. Al tratarse de pesos safetensors de Qwen3, las opciones habituales son vLLM o TGI para servidor y llama.cpp u Ollama tras conversion a GGUF, pero el autor no publica recetas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---:|---|---|---|
| Vyutpatti-Tangut-4B rlvr-v3.1 | 4.44B | no disponible | Tangut-Bench macro 41.07% zero-shot | Apache 2.0 |
| Vyutpatti-Tangut-4B sft-v3.1 | 4.44B | no disponible | Tangut-Bench macro 41.28% zero-shot; terminos 61.80% | Apache 2.0 |
| Vyutpatti-Tangut v1.2 (mencionado como referencia) | no disponible | no disponible | Glosado Leipzig 49.53% (frente a 37-40% en v3.1) | no disponible |

Otros modelos comparables fuera de la familia Vyutpatti: no disponible.

## Limitaciones y advertencias

- Restauracion de lagunas manuscritas (`□`): no aprendida; `cloze_restore` se queda en 12.33% en todos los checkpoints y el modelo tiende a copiar un caracter ya presente en la linea.
- Analisis sintactico UD debil, en torno al 22%.
- Glosado Leipzig en Tangut-Bench heredado: 37-40%, por debajo del mejor resultado de v1.2 (49.53%).
- Antialucinacion atada a plantilla: el rechazo es fiable en las 40 sondas del estilo entrenado, pero prompts compuestos pueden producir paralelos tibetanos o sanscritos fabricados. El sobre-rechazo no se ha medido.
- Fuga en Few-Shot RAG: el modelo a veces copia titulos o frases de los ejemplos recuperados dentro de su traduccion.
- Interpretacion de puntuaciones: en sutras traducidos del chino pueden reflejar memorizacion del canon; los textos traducidos del tibetanos se quedan en 35-50%, que es el indicador real.
- Salidas consideradas borradores academicos que requieren verificacion filologica experta; no aptas para publicacion directa.
- Recomendacion explicita del autor: usar `sft-v3.1` en lugar de esta variante RLVR, que no aporta mejora medible.
- Licencia Apache 2.0: permite uso comercial, aunque el riesgo de alucinacion filologica desaconseja automatizar sin supervision.

## Enlaces

- Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-rlvr-v3.1
- Modelo base (SFT): https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-sft-v3.1
- Codigo y informes JSON completos: https://github.com/LeonieGUO/vyutpatti-tangut
