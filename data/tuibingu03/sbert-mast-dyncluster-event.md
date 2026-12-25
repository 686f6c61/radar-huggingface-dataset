# Tuibingu03/sbert-mast-dyncluster-event

## Resumen

`Tuibingu03/sbert-mast-dyncluster-event` es un modelo de embeddings de frases derivado de `bkai-foundation-models/vietnamese-bi-encoder` (arquitectura RoBERTa), afinado mediante el mecanismo MAST (pérdida contrastiva personalizada con dos ramas GCN) y un esquema de clustering selectivo dinámico para la tarea de agrupación de eventos en noticias en vietnamita. Lo publica el usuario Tuibingu03 en Hugging Face y su pipeline declarado es `sentence-similarity`.

Su interés radica en que ataca un problema concreto —la detección y agrupación de eventos repetidos en flujos informativos— con una receta de entrenamiento específica (contrastive learning con `tau=0.05` y `gamma=2.0`, umbral de similitud coseno `cos_thr=0.68`) y publica métricas de retrieval, pairwise y clustering sobre el conjunto de test del mejor checkpoint (paso 550). El repositorio ocupa 3,3 GB y los metadatos del Hub declaran 134.998.272 parámetros.

Se trata de un modelo muy reciente (creado el 16 de diciembre de 2026) con adopción incipiente: 87 descargas y 0 likes en el momento de redactar esta ficha. No hay información pública sobre licencia, y el único idioma declarado es el vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (encoder) con fine-tuning contrastivo MAST y dos ramas GCN; libreria sentence-transformers |
| Parametros totales | 134.998.272 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan versiones GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `bkai-foundation-models/vietnamese-bi-encoder`, un bi-encoder basado en RoBERTa entrenado para vietnamita, y se afina con el mecanismo que el autor denomina MAST. Según la model card, MAST combina una pérdida contrastiva personalizada (`CustomContrastiveLoss_S`) con dos ramas GCN y los hiperparámetros `tau=0.05` y `gamma=2.0`. Sobre esas representaciones se aplica además un procedimiento de Dynamic Selective Clustering con umbral de similitud coseno `cos_thr=0.68`, orientado a decidir cuándo dos fragmentos pertenecen al mismo evento.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO (poco habituales en un bi-encoder de similitud). Tampoco se especifica la dimensión del vector de embedding ni la longitud máxima de secuencia, datos que no aparecen en la información disponible. El checkpoint evaluado corresponde al paso 550.

## Capacidades

- Generación de embeddings de frases y documentos en vietnamita para similitud semántica.
- Recuperación de fragmentos relevantes (retrieval) dentro de un corpus, con métricas publicadas de MAP, MRR, P@1 y R@10.
- Clasificación pairwise de pares de textos como mismo evento o evento distinto.
- Agrupación (clustering) de noticias o fragmentos que describen un mismo evento, mediante clustering selectivo dinámico con umbral coseno de 0,68.
- Integración con el ecosistema `sentence-transformers` y compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni modo de pensamiento: es un modelo exclusivamente de representación.

## Casos de uso

- Agrupación de noticias por evento: el modelo permite clusterizar titulares y cuerpos de noticias en vietnamita que cubren el mismo suceso, usando el umbral de 0,68 y el procedimiento de clustering selectivo dinámico descrito por el autor.
- Deduplicación de contenidos en agregadores: al comparar embeddings de artículos de distintas fuentes, se pueden fusionar piezas redundantes antes de publicarlas o indexarlas.
- Seguimiento de temas en tiempo real: en un pipeline de monitorización de medios, los embeddings nuevos se asignan al clúster de evento existente o crean uno nuevo, lo que facilita el seguimiento de la evolución de una noticia.
- Búsqueda semántica en corpus vietnamitas: el modelo sirve como bi-encoder en un sistema de recuperación (por ejemplo, con un índice vectorial) para consultas en vietnamita, apoyándose en los resultados de retrieval publicados (MAP 0,9607 en test).
- Sistemas de recomendación de noticias relacionadas: la similitud coseno entre el artículo que lee el usuario y el resto del archivo permite ordenar piezas conexas.
- Análisis de redes de cobertura informativa: los clústeres de eventos permiten medir qué medios cubren cada suceso y con qué intensidad, útil en estudios de comunicación o monitorización de medios.
- Moderación y detección de campañas coordinadas: la agrupación de contenidos casi idénticos ayuda a identificar publicaciones repetidas de forma masiva en plataformas.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card sobre el conjunto de test (mejor checkpoint, paso 550):

| Grupo | Metrica | Valor |
|---|---|---|
| Retrieval | MAP | 0,9607 |
| Retrieval | MRR | 0,9889 |
| Retrieval | P@1 | 0,9825 |
| Retrieval | R@10 | 0,9711 |
| Pairwise | pair_AP | 0,9356 |
| Pairwise | pair_F1 | 0,8912 |
| Pairwise | cos(same / diff) | 0,752 / 0,044 |
| Clustering | ARI | 0,9052 |
| Clustering | NMI | 0,9854 |
| Clustering | BCubed_F1 | 0,9458 |

No se proporcionan comparaciones con otros modelos en la información disponible, ni detalles sobre el tamaño o la composición del conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: con 135 millones de parámetros en precisión FP32 se necesitan aproximadamente 540 MB solo para pesos, más overhead de activaciones; en FP16/BF16 el peso ronda los 270 MB. La longitud de secuencia máxima influye en el consumo de activaciones, pero no está documentada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer con más de 2 GB de VRAM, así como en CPU para lotes pequeños.
- Opciones de despliegue: `sentence-transformers` (librería nativa), servidores de embeddings compatibles con Hugging Face Inference Endpoints (`endpoints_compatible`), y en general cualquier stack que cargue safetensors con Transformers. No se documentan versiones GGUF para llama.cpp ni soporte explícito de Ollama o TGI.
- Latencia y throughput: no disponible; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Tuibingu03/sbert-mast-dyncluster-event` | 134.998.272 | no disponible | no disponible | Hugging Face | Afinado para clustering de eventos en vietnamita; métricas de clustering publicadas |
| `bkai-foundation-models/vietnamese-bi-encoder` | no disponible | no disponible | no disponible | Hugging Face | Modelo base del que deriva; sin fine-tuning específico de eventos |
| Otros bi-encoders vietnamitas | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas concretas en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución; conviene contactar con el autor antes de desplegarlo en producción.
- Idioma único: solo se declara vietnamita; el rendimiento en castellano u otros idiomas no está evaluado y previsiblemente será pobre.
- El modelo está especializado en agrupación de eventos y similitud de frases; no es un modelo generativo y no debe usarse para tareas de generación, razonamiento o código.
- Longitud de contexto no documentada: textos largos pueden truncarse sin que el autor indique el límite.
- Riesgo de alucinación bajo en sentido estricto (no genera texto), pero sí existe riesgo de falsos positivos o negativos en la asignación de clústeres cuando los textos comparten vocabulario pero describen eventos distintos.
- Las métricas publicadas proceden de un único conjunto de test del autor y no han sido verificadas de forma independiente; la adopción del modelo es mínima (87 descargas, 0 likes), por lo que no hay evidencia externa de robustez.
- El umbral coseno de 0,68 está calibrado para el dominio y corpus del autor; en otros dominios o volúmenes de datos puede requerir reajuste.
- No se documentan sesgos conocidos, pero al derivar de un encoder vietnamita hereda los sesgos del corpus de entrenamiento original, no especificado.

## Enlaces

- Hugging Face: https://huggingface.co/Tuibingu03/sbert-mast-dyncluster-event
- Modelo base: `bkai-foundation-models/vietnamese-bi-encoder` (referenciado en la model card; no se incluye URL explícita en la información proporcionada)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
