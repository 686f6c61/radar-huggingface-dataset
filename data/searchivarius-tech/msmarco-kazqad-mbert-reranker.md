# searchivarius-tech/msmarco-kazqad-mbert-reranker

## Resumen

msmarco-kazqad-mbert-reranker es un cross-encoder de recuperacion de informacion(IR) para el idioma kazajo, desarrollado por searchivarius-tech (Leonid Boytsov y colaboradores). Se construye sobre el backbone google-bert/bert-base-multilingual-cased (mBERT) y se exporta como modelo de clasificacion de texto con un wrapper envoltorio de FlexNeuCORE, que se invoca con trust_remote_code=True. Recibe pares consulta-fragmento y devuelve una puntuacion cruda: a mayor valor, mejor ranking.

Su proposito es el reranking de pasajes en kazajo: dado un conjunto de candidatos recuperados por un sistema de primera fase (BM25, DPR, etc.), reordena los fragmentos por relevancia. El entrenamiento combina datos de ranking en ingles de MS MARCO (dominio general, gran volumen) con datos especificos del dominio kazajo de KazQAD, lo que permite transferir la capacidad de ranking del ingles a un idioma de bajos recursos como el kazajo.

Es relevante porque existen muy pocos rerankers publicos especificos para kazajo. El checkpoint liberado corresponde a un estado archivado de agosto de 2023 de la segunda ronda de fine-tuning sobre KazQAD, con etiquetas de relevancia debiles basadas en respuestas anotadas (100 candidatos por pregunta durante el entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base), cross-encoder |
| Parametros totales | 177.854.209 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de mBERT, tipicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kk (kazajo) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una pila de encoders Transformer de BERT base con vocabulario multilingue (mBERT), configurada como cross-encoder para clasificacion de pares (consulta, pasaje) en una sola pasada de atencion conjunta. El modelo se entrena con FlexNeuART y se exporta mediante FlexNeuCORE, que aporta el wrapper de inferencia. La salida es una unica puntuacion logits por par, sin capa softmax necesaria para el ranking.

El procedimiento de entrenamiento consta de dos fases: primero, fine-tuning sobre datos de ranking en ingles de MS MARCO (basado en el track TREC 2019 Deep Learning, citado en la model card); despues, fine-tuning sobre el dataset KazQAD (preguntas y respuestas abiertas en kazajo). En la segunda fase se usan juicios de relevancia derivados de respuestas: los fragmentos que contienen la respuesta corta anotada se marcan como relevantes (positivos debiles). La etapa del 26 de agosto de 2023 utilizo una exportacion con 100 candidatos de entrenamiento por pregunta. No se documenta el uso de RLHF o DPO; el entrenamiento relega a los datos de ranking supervisados y a las etiquetas debiles.

## Capacidades

- Clasificacion y puntuacion de pares consulta-fragmento (cross-encoding) para reranking en kazajo.
- Puntuacion cruda por par: los valores mayores indican mayor relevancia.
- Capacidad multilingue heredada del backbone mBERT, aunque entrenado especificamente para kazajo.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), vision ni audio.
- Compatible con el ecosistema Transformers con trust_remote_code=True y con FlexNeuART/FlexNeuCORE para servidores de ranking.

## Casos de uso

- Buscadores en kazajo con recuperacion en dos fases: un motor como BM25 o un retriever bi-encoder devuelve los 50-100 candidatos y el cross-encoder los reordena por relevancia, mejorando la precision de la primera pagina.
- Sitios y portales de contenido en kazajo: reordenacion de resultados de busqueda interna (documentacion, recursos publicos, noticias) entrenada con datos de KazQAD.
- Sistemas de preguntas y respuestas extractivas en kazajo: seleccion de los pasajes candidatos que mejor contienen la respuesta a una pregunta de dominio abierto.
- Pipelines de IR reproducibles para investigacion: el modelo encaja con FlexNeuART para experimentar con baselines de recuperacion en un idioma de bajos recursos.
- Servidores de ranking: FlexNeuCORE permite desplegar la puntuacion como servidor de ranking con la misma interfaz empleada en el entrenamiento.
- Evaluacion comparativa de retrieveres: usar el reranker como juez de relevancia para clasificar pasajes recuperados por distintos modelos en idiomas de bajos recursos.
- Aumentacion de sistemas de asistencia en kazajo: integracion en pipelines de RAG donde el recuperador inicial no distingue matices de relevancia del idioma local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un modelo de 177,8 millones de parametros, se necesita aproximadamente 0,7-1,4 GB en fp32 y por debajo de 1 GB en fp16, mas el overhead de activaciones para lotes moderados. Las cifras exactas no estan publicadas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090; para evaluacion en lote sobre cientos de pares se beneficia de GPUs con mas memoria como A100 u H100.
- Cabe en GPU de consumo: si, es un modelo pequeno apto para RTX 3060, RTX 4070, RTX 4090 y similares, asi como en CPU con inferencia mas lenta.
- Opciones de despliegue: Transformers con trust_remote_code=True; servidor de ranking de FlexNeuCORE/FlexNeuART; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplicables de forma estandar a cross-encoders con wrapper personalizado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| msmarco-kazqad-mbert-reranker | 177,9 M | no disponible | sin benchmarks publicados | no disponible | Hub de Hugging Face |
| google-bert/bert-base-multilingual-cased | 177,9 M | habitualmente 512 tokens | base de referencia multilingue (modelo de backbone) | Apache 2.0 | ampliamente disponible |
| rerankers mBERT/XLM-R genericos para IR (sin fine-tuning en kazajo) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con modelos especificos de kazajo no esta disponible en la informacion proporcionada. El backbone mBERT sirve como referencia estructural; el valor anadido del modelo es el fine-tuning sobre MS MARCO y KazQAD, que no aparece documentado en los datos disponibles.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite el uso comercial; debe contactarse con el autor antes de emplearlo en produccion.
- Requiere trust_remote_code=True y la dependencia flexneucore==0.1.0 (instalada por FlexNeuART 1.3.0 o por separado); no es un modelo standard de la libreria sin ese wrapper.
- Entrenado solo para kazajo (kk); su uso en otros idiomas no esta validado, aunque el backbone sea multilingue.
- Etiquetas de relevancia debiles derivadas de respuestas anotadas: la supervision es ruidosa y puede favorecer pasajes que contienen respuestas cortas a costa de otros fragmentos relevantes.
- Riesgo de alucinacion no aplica como generacion de texto, pero si hay riesgo de falsos positivos en la puntuacion de relevancia; puntuaciones crudas sin calibracion publicada.
- Longitud de contexto no documentada; heredada presumiblemente de mBERT, lo que puede truncar pasajes largos.
- Sin benchmarks publicados: no hay evidencia cuantitativa publicada de mejora frente a un retriever de primera fase.
- Creado en agosto de 2023 y publicado en diciembre de 2026: comprobar si existen versiones posteriores de KazQAD IR baselines mas nuevas.
- Datos de entrenamiento limitados en volumen comparados con dominios de altos recursos; puede degradarse en dominios muy especializados del kazajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/searchivarius-tech/msmarco-kazqad-mbert-reranker
- Backbone mBERT: https://huggingface.co/google-bert/bert-base-multilingual-cased
- Dataset KazQAD: https://huggingface.co/datasets/issai/kazqad
- Dataset MS MARCO doc v1 (referenciado): https://huggingface.co/datasets/searchivarius-tech/msmarco-doc-v1
- Dataset de baselines IR KazQAD: https://huggingface.co/datasets/searchivarius-tech/kazqad-ir-baselines-data
- FlexNeuART: https://github.com/searchivarius-tech/FlexNeuART
- FlexNeuCORE: https://github.com/searchivarius-tech/FlexNeuCORE
- Paper KazQAD (LREC-COLING 2024): https://aclanthology.org/2024.lrec-main.843/
- Paper FlexNeuART (NLP-OSS 2020): https://aclanthology.org/2020.nlposs-1.6/
- Paper TREC 2019 Deep Learning track: https://arxiv.org/abs/2003.07820
