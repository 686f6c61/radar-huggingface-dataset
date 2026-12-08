# Vijithvs/mrl-miniilm-stsb-repro

## Resumen

Este repositorio no contiene un modelo de generacion de texto, sino un experimento de reproducibilidad sobre representaciones Matryoshka (MRL) aplicado a embeddings de frases. El autor, Vijithvs, parte de sentence-transformers/all-MiniLM-L6-v2 (384 dimensiones) y compara dos estrategias de fine-tuning: una estandar con MultipleNegativesRankingLoss y otra con MatryoshkaLoss, para comprobar si las embeddings entrenadas con MRL mantienen su calidad al truncarse a sus primeras d dimensiones.

El objetivo es verificar a pequena escala la afirmacion central del articulo de Kusupati et al. (NeurIPS 2022, arXiv:2205.13147): que el entrenamiento Matryoshka produce representaciones robustas a la truncacion. El experimento entrena sobre los primeros 100.000 triplets de all-nli durante una epoca en una unica GPU T4 y evalua sobre el split de test de STS-B (1.379 pares) con correlacion de Spearman sobre similitud coseno.

El hallazgo principal es negativo: la claim de MRL no se reproduce a esta escala. La rama Matryoshka degrada ligeramente mas despacio en dimensiones bajas (entre 0,2 y 0,4 puntos de retencion adicional), pero obtiene puntuaciones absolutas inferiores en todas las dimensiones frente al fine-tuning estandar y al modelo base sin entrenar. El modelo base ya es robusto a la truncacion por si mismo, lo que enmascara el efecto que MRL deberia aportar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base: all-MiniLM-L6-v2, 6 capas, 384 dimensiones de embedding) |
| Parametros totales | no disponible (el modelo base all-MiniLM-L6-v2 tiene aproximadamente 22,7 M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base esta orientado a ingles, dato no declarado en la model card) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio incluye scripts y resultados JSON; los pesos se alojan en repositorios separados) |

## Arquitectura y entrenamiento

El experimento utiliza como base all-MiniLM-L6-v2, un encoder Transformer de 384 dimensiones orientado a generar embeddings de frases. Se realizan dos fine-tunings independientes sobre los primeros 100.000 triplets del dataset all-nli (configuracion triplet), con MultipleNegativesRankingLoss, batch de 128, precision fp16, learning rate 2e-5, una epoca, semilla 42 y una unica GPU T4. Cada rama ejecuta 782 pasos de entrenamiento. La rama Matryoshka anade MatryoshkaLoss con dimensiones [384, 256, 128, 64, 32] y pesos de perdida uniformes, siguiendo la receta del ejemplo oficial de sentence-transformers.

La evaluacion se realiza sobre el split de test de STS-B (1.379 pares) mediante correlacion de Spearman sobre similitud coseno, con truncacion post-hoc a traves de EmbeddingSimilarityEvaluator(truncate_dim=d). No se emplea RLHF ni DPO, al tratarse de un modelo de embeddings y no de generacion. La innovacion tecnica evaluada es precisamente el front-loading de informacion en las primeras dimensiones que propone MRL, aunque el resultado del experimento indica que no se manifiesta a esta escala.

## Capacidades

- Generacion de embeddings de frases de 384 dimensiones, truncables a 256, 128, 64 y 32 dimensiones.
- Calculo de similitud semantica entre pares de frases (evaluado con correlacion de Spearman sobre STS-B).
- Recuperacion de informacion y busqueda semantica mediante similitud coseno.
- Representaciones comprimibles para reducir almacenamiento hasta un 91,7 % manteniendo entre el 93,5 % y el 94,0 % de la puntuacion a 32 dimensiones.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales.
- Capacidades multilingues: no disponibles segun la informacion proporcionada.

## Casos de uso

- Busqueda semantica con almacenamiento reducido: usar las embeddings truncadas a 128 o 64 dimensiones para indexar grandes volumenes de documentos, reduciendo el espacio de almacenamiento entre un 66,7 % y un 83,3 % con una perdida de retencion inferior al 4 %.
- Deduplicacion de corpus: calcular similitud coseno entre pares de frases para detectar duplicados o near-duplicates en pipelines de limpieza de datos, aprovechando la robustez del modelo base a la truncacion.
- Clasificacion de textos por similitud: comparar embeddings de consultas contra prototipos de categoria en tareas de enrutamiento o etiquetado zero-shot ligero.
- Reproduccion de experimentos de investigacion: el repositorio incluye el script mrl_repro.py ejecutable con uv, lo que permite replicar el experimento completo y servir como base para estudiar el efecto MRL con otros modelos base.
- Evaluacion comparativa de estrategias de fine-tuning: util como referencia metodologica para disenar experimentos que comparen MNRL frente a MatryoshkaLoss en tareas de embeddings.
- Prototipado de sistemas de recomendacion basados en contenido: representar items y usuarios como vectores truncados para calcular afinidades con bajo coste computacional en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados sobre STS-B test (Spearman x coseno), segun la model card:

| Dim | Reduccion almacenamiento | Base (sin fine-tune) | Standard (MNRL) | MRL (MatryoshkaLoss) |
|----:|-------------------------:|---------------------:|----------------:|---------------------:|
| 384 | 0,0 % | 0,8203 | 0,8046 | 0,7940 |
| 256 | 33,3 % | 0,8189 | 0,8031 | 0,7934 |
| 128 | 66,7 % | 0,8067 | 0,7929 | 0,7835 |
| 64 | 83,3 % | 0,7921 | 0,7763 | 0,7674 |
| 32 | 91,7 % | 0,7667 | 0,7538 | 0,7467 |

Retencion respecto a la dimension completa:

| Dim | Base | Standard | MRL |
|----:|-----:|---------:|----:|
| 256 | 99,8 % | 99,8 % | 99,9 % |
| 128 | 98,3 % | 98,6 % | 98,7 % |
| 64 | 96,6 % | 96,5 % | 96,7 % |
| 32 | 93,5 % | 93,7 % | 94,0 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB para el encoder de 384 dimensiones en fp16; no se proporcionan cifras exactas en la model card.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizo en una unica T4.
- Cabe en cualquier GPU consumer (GTX 1060 o superior) e incluso en CPU para inferencia.
- Opciones de despliegue: sentence-transformers, Hugging Face Transformers; no se documentan opciones como vLLM, llama.cpp u Ollama, orientadas a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vijithvs/mrl-miniilm-stsb-repro | no disponible (base ~22,7 M) | 384 (truncable a 32) | no disponible | no disponible | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | ~22,7 M | 384 | no disponible | Apache 2.0 (segun el modelo base, no confirmado en esta ficha) | Hugging Face |
| Vijithvs/mrl-repro-miniilm-standard | no disponible | 384 | no disponible | no disponible | Hugging Face |
| Vijithvs/mrl-repro-miniilm-matryoshka | no disponible | 384 (truncable) | no disponible | no disponible | Hugging Face |

La comparativa se limita a las variantes del propio experimento y al modelo base, ya que la model card no incluye comparaciones con otros modelos de embeddings como bge-small-en-v1.5, que solo se menciona como sugerencia para futuros experimentos.

## Limitaciones y advertencias

- El resultado del experimento es negativo: la claim de MRL no se reproduce a esta escala, por lo que no debe citarse como evidencia a favor de MatryoshkaLoss.
- El fine-tuning sobre all-nli (datos que el modelo base ya habia visto) degrada la puntuacion absoluta en STS-B respecto al modelo base sin entrenar (0,8203 frente a 0,8046 y 0,7940 a 384 dimensiones).
- La evaluacion se limita a STS-B; no se han medido tareas de retrieval ni otros benchmarks, tal como sugiere el propio autor en los botones de la model card.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas no declarados: el modelo base esta orientado a ingles, pero no se confirma en la informacion disponible.
- Riesgo de alucinacion no aplica al no ser un modelo generativo; el riesgo relevante es el sesgo en las representaciones y la perdida de calidad al truncar dimensiones.
- Un unico experimento con una semilla (42) y una epoca; la variabilidad estadistica no se ha caracterizado.
- Al tratarse de un artefacto de investigacion con 0 descargas y 0 likes, no hay validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vijithvs/mrl-miniilm-stsb-repro
- Modelo estandar: https://huggingface.co/Vijithvs/mrl-repro-miniilm-standard
- Modelo Matryoshka: https://huggingface.co/Vijithvs/mrl-repro-miniilm-matryoshka
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset all-nli: https://huggingface.co/datasets/sentence-transformers/all-nli
- Dataset STS-B: https://huggingface.co/datasets/sentence-transformers/stsb
- Paper MRL: https://arxiv.org/abs/2205.13147
- Documentacion de MatryoshkaLoss: https://sbert.net/docs/package_reference/sentence_transformer/losses.html#matryoshkaloss
- Ejemplo oficial de sentence-transformers: https://github.com/huggingface/sentence-transformers/blob/main/examples/sentence_transformer/training/matryoshka/matryoshka_nli.py
- Log del job de entrenamiento: https://huggingface.co/jobs/Vijithvs/6b182903126924c4c850971a
