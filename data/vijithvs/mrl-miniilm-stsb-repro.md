# Vijithvs/mrl-miniilm-stsb-repro

## Resumen

`Vijithvs/mrl-miniilm-stsb-repro` es un repositorio de reproduccion experimental publicado por el usuario Vijithvs que evalua la afirmacion central de Matryoshka Representation Learning (MRL, Kusupati et al., NeurIPS 2022, arXiv:2205.13147) a pequena escala sobre embeddings de texto. El objeto de estudio no es un modelo nuevo, sino un protocolo comparativo entre un fine-tuning estandar con MultipleNegativesRankingLoss y un fine-tuning con MatryoshkaLoss, midiendo si los embeddings resultantes mantienen su calidad al truncarse a sus primeras *d* dimensiones.

El repositorio documenta dos rondas: la primera sobre `all-MiniLM-L6-v2` (384 dimensiones, ya preentrenado como modelo de embeddings) y la segunda sobre `distilbert-base-uncased` (768 dimensiones, sin cabeza de embeddings preentrenada). La evaluacion se realiza sobre el split de test de STS-B (1.379 pares) con correlacion Spearman de similitud coseno tras truncado post-hoc, comparando ambas ramas contra el encoder base sin tocar como control.

Su relevancia radica en que aclara empiricamente cuando aparece el efecto MRL: se reproduce claramente cuando el encoder debe aprender su espacio de embeddings desde cero durante el fine-tuning (ronda 2), pero se diluye cuando el modelo base ya tiene un espacio de embeddings maduro y robusto al truncado (ronda 1). Es un recurso util para investigadores que quieran validar la tecnica antes de aplicarla en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (all-MiniLM-L6-v2 en ronda 1; distilbert-base-uncased en ronda 2) con mean pooling |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (secuencia de entrenamiento fijada en 128 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio contiene scripts, logs y resultados JSON) |

## Arquitectura y entrenamiento

El protocolo emplea dos encoders transformer distintos. La ronda 1 parte de `all-MiniLM-L6-v2`, un modelo de 384 dimensiones ya entrenado para similitud semantica. La ronda 2 parte de `distilbert-base-uncased`, de 768 dimensiones, sin cabeza de embeddings preentrenada, de modo que el espacio de representacion debe aprenderse durante el fine-tuning. En ambas rondas se aplica mean pooling sobre las salidas del encoder.

El entrenamiento usa los primeros 100.000 triplets del dataset `sentence-transformers/all-nli` (configuracion triplet), con MultipleNegativesRankingLoss como funcion de perdida base y MatryoshkaLoss como variante MRL. Hiperparametros comunes: batch 128, precision fp16, learning rate 2e-5, 1 epoca, longitud de secuencia 128, semilla 42, sobre una unica GPU T4. La receta se adapta del ejemplo oficial de sentence-transformers para Matryoshka NLI, con pesos de perdida uniformes y `BatchSamplers.NO_DUPLICATES`. La evaluacion se hace sobre el split de test de STS-B con truncado post-hoc mediante `EmbeddingSimilarityEvaluator(truncate_dim=d)`.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion, con dimensiones truncables (768, 512, 256, 128, 64, 32 en la ronda 2; 384, 256, 128, 64, 32 en la ronda 1).
- Fine-tuning reproducible con scripts `uv`-runnable (`mrl_repro.py` y `mrl_repro_distilbert.py`) con dependencias inline PEP 723.
- Evaluacion comparativa contra control base y contra fine-tuning estandar (MNRL).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues declaradas.
- No incluye modo thinking, vision ni audio.

## Casos de uso

- Validacion de la tecnica MRL antes de adoptarla en produccion: el repositorio permite reproducir el experimento en una T4 y comprobar si el efecto se manifiesta en el modelo base concreto que se vaya a usar.
- Seleccion de dimension de embedding en sistemas de busqueda vectorial: los resultados de la ronda 2 muestran que con MatryoshkaLoss se mantiene el 96,8% de retencion a 32 dimensiones (4% del total), lo que permite reducir almacenamiento un 95,8% con perdida minima.
- Diseno de pipelines de recuperacion con requisitos de memoria estrictos: usar truncado post-hoc sobre embeddings MRL para ajustar el coste de indice vectorial sin reentrenar.
- Investigacion academica sobre representaciones jerarquicas: comparar el comportamiento de un encoder preentrenado como embedding (MiniLM) frente a uno que aprende desde cero (DistilBERT) bajo el mismo protocolo.
- Benchmarking interno de modelos de sentence embeddings: reutilizar los scripts y el protocolo STS-B para evaluar modelos propios con truncado a distintas dimensiones.
- Formacion tecnica: el repositorio incluye logs de entrenamiento (782 pasos por rama en la ronda 2) y resultados JSON que sirven como material didactico sobre MRL y MNRL.

## Benchmarks y rendimiento

Ronda 2 — DistilBERT (768 dimensiones), Spearman x coseno en STS-B test:

| Dim | Reduccion almacenamiento | Base (control) | Standard (MNRL) | MRL (MatryoshkaLoss) | Retencion Standard | Retencion MRL |
|---:|---:|---:|---:|---:|---:|---:|
| 768 | 0,0% | 0,5716 | 0,7714 | 0,7762 | 100,0% | 100,0% |
| 512 | 33,3% | 0,5773 | 0,7695 | 0,7752 | 99,8% | 99,9% |
| 256 | 66,7% | 0,5493 | 0,7665 | 0,7725 | 99,4% | 99,5% |
| 128 | 83,3% | 0,5656 | 0,7594 | 0,7666 | 98,4% | 98,8% |
| 64 | 91,7% | 0,5635 | 0,7481 | 0,7603 | 97,0% | 98,0% |
| 32 | 95,8% | 0,5387 | 0,7330 | 0,7512 | 95,0% | 96,8% |

Ronda 1 — all-MiniLM-L6-v2 (384 dimensiones), Spearman x coseno en STS-B test:

| Dim | Reduccion almacenamiento | Base (control) | Standard (MNRL) | MRL (MatryoshkaLoss) |
|---:|---:|---:|---:|---:|
| 384 | 0,0% | 0,8203 | 0,8046 | 0,7940 |
| 256 | 33,3% | 0,8189 | 0,8031 | 0,7934 |
| 128 | 66,7% | 0,8067 | 0,7929 | 0,7835 |
| 64 | 83,3% | 0,7921 | 0,7763 | 0,7674 |
| 32 | 91,7% | 0,7667 | 0,7538 | 0,7467 |

## Requisitos de hardware

- Entrenamiento documentado sobre una unica GPU T4 (16 GB VRAM) con fp16, batch 128 y secuencia de 128 tokens.
- Inferencia de evaluacion: los modelos base (DistilBERT y MiniLM-L6) caben holgadamente en cualquier GPU consumer; no se reportan cifras de VRAM especificas.
- Despliegue: los scripts usan `sentence-transformers[train]>=6.3.0` y `uv` como gestor de entorno; no se documentan opciones con vLLM, llama.cpp, Ollama ni TGI (no aplica al tratarse de modelos de embeddings, no generativos).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension embedding | Contexto | STS-B test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mrl-repro-distilbert-matryoshka | No disponible | 768 (truncable) | No disponible | 0,7762 (768d) / 0,7512 (32d) | No disponible | HF: Vijithvs |
| mrl-repro-miniilm-matryoshka | No disponible | 384 (truncable) | No disponible | 0,7940 (384d) / 0,7467 (32d) | No disponible | HF: Vijithvs |
| all-MiniLM-L6-v2 (base) | No disponible | 384 | No disponible | 0,8203 | Apache 2.0 (segun model card publica) | HF: sentence-transformers |
| distilbert-base-uncased (base) | No disponible | 768 | No disponible | 0,5716 | Apache 2.0 (segun model card publica) | HF: distilbert |

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; solo scripts, logs y resultados JSON. Los modelos entrenados estan en repositorios hermanos (`mrl-repro-distilbert-standard`, `mrl-repro-distilbert-matryoshka`, `mrl-repro-miniilm-standard`, `mrl-repro-miniilm-matryoshka`).
- La licencia no esta declarada en la informacion proporcionada; verificar antes de uso comercial.
- Los resultados provienen de una unica semilla (42), una unica epoca y 100.000 triplets; no se reportan intervalos de confianza ni multiples ejecuciones.
- La evaluacion se limita a STS-B test (1.379 pares); no se evalua recuperacion, clasificacion ni otros dominios.
- En la ronda 1, el fine-tuning empeora al modelo base en todos los puntos (0,8046 vs 0,8203 a 384d en Standard), por lo que adoptar estos checkpoints de MiniLM en produccion no esta justificado por los datos.
- El efecto MRL solo se observa cuando el encoder aprende embeddings desde cero; extrapolar los resultados a modelos ya preentrenados para embeddings puede llevar a conclusiones erroneas.
- No se documentan sesgos, riesgos de alucinacion ni cobertura idiomatica porque el modelo no es generativo y la informacion no esta disponible.
- El contexto de entrenamiento es de 128 tokens; textos mas largos requeriran truncado o chunking en cualquier aplicacion practica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vijithvs/mrl-miniilm-stsb-repro
- Modelo ronda 1 (Standard): https://huggingface.co/Vijithvs/mrl-repro-miniilm-standard
- Modelo ronda 1 (Matryoshka): https://huggingface.co/Vijithvs/mrl-repro-miniilm-matryoshka
- Modelo ronda 2 (Standard): https://huggingface.co/Vijithvs/mrl-repro-distilbert-standard
- Modelo ronda 2 (Matryoshka): https://huggingface.co/Vijithvs/mrl-repro-distilbert-matryoshka
- Paper MRL: https://arxiv.org/abs/2205.13147
- Dataset all-nli: https://huggingface.co/datasets/sentence-transformers/all-nli
- Dataset STS-B: https://huggingface.co/datasets/sentence-transformers/stsb
- Ejemplo oficial Matryoshka NLI: https://github.com/huggingface/sentence-transformers/blob/main/examples/sentence_transformer/training/matryoshka/matryoshka_nli.py
- Documentacion MatryoshkaLoss: https://sbert.net/docs/package_reference/sentence_transformer/losses.html#matryoshkaloss
- Log ronda 2: https://huggingface.co/jobs/Vijithvs/6b1836e86c8590431151be31
- Log ronda 1: https://huggingface.co/jobs/Vijithvs/6b182903126924c4c850971a
