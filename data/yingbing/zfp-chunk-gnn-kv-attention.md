# Yingbing/zfp-chunk-gnn-kv-attention

## Resumen

`zfp-chunk-gnn-kv-attention` es un checkpoint de red neuronal sobre grafos (GNN) desarrollado por Yingbing que predice el dano que sufrira la salida de atencion completa de un LLM cuando se aplica compresion ZFP por bloques (chunks) a la KV cache. El modelo no genera texto: actua como un predictor de ranking que asigna a cada chunk una puntuacion de error esperado para cuatro tasas de compresion (20%, 40%, 60% y 80%), de modo que un sistema de inferencia pueda ordenar los chunks y comprimir primero los menos sensibles.

El checkpoint seleccionado es `attention_gnn_43` (epoca 50, semilla 43) y alcanza un 81,32% de precision pairwise de ranking en calibracion sobre 64 preguntas, tras entrenarse con 256 preguntas. Se publica como un checkpoint PyTorch aislado (`model.pt`) que consume caracteristicas precalculadas; no incluye el backbone FastShortQ ni los pesos de Llama necesarios para construir esas caracteristicas. Su relevancia actual es acotada: propone una aproximacion aprendida al problema de seleccion de chunks para compresion de KV cache, pero no demuestra todavia aceleracion end-to-end de prefill ni evaluacion en test independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Neural Network (GNN) con atencion y caracteristicas de KV cache; inferencia en dos etapas (grafo de texto antes de prefill, etapa numerica tras procesar la pregunta) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre C chunks de una pregunta; C no se fija en la model card) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en `model.pt`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`), cargado con `torch.load(..., weights_only=True)` |

## Arquitectura y entrenamiento

El modelo es una GNN de paso de mensajes (`StagedGNN`, con parametros `text_dim`, `numeric_dim`, `width` y `message_passing` guardados en el checkpoint) que recibe tres entradas por pregunta: una matriz de texto `[C+1, 770]` con medias y maximos por chunk de embeddings FastShortQ de 256 dimensiones congelados, media de la pregunta completa, posicion normalizada y tipo de nodo; una matriz de adyacencia `[C+1, C+1]` normalizada por filas con los tres vecinos coseno mas cercanos por chunk, chunks adyacentes y aristas pregunta-a-chunk; y una matriz numerica `[C, 80]` con 48 estadisticas muestreadas de K/V y 32 estadisticas de atencion/contribucion extraidas de las capas 0, 10, 21 y 31. La salida es `[C, 4]`, con una columna por tasa ZFP `[0.2, 0.4, 0.6, 0.8]`, donde puntuaciones mas altas indican mayor dano previsto.

El entrenamiento se realizo con 256 preguntas y seleccion sobre 64 preguntas de calibracion, midiendo precision pairwise de ranking dentro de la misma tasa. La ablacion sin mensajes de grafo obtuvo un 81,16% en calibracion, por lo que la model card reconoce que el paso de mensajes no ha demostrado una mejora significativa. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documenta la evaluacion en un conjunto de test independiente, que figura como pendiente.

## Capacidades

- Prediccion de ranking de chunks: asigna a cada chunk una puntuacion de dano esperado en la salida de atencion completa para cuatro tasas de compresion ZFP.
- Inferencia en dos etapas: la etapa de grafo de texto (`encode_before_prefill`) puede ejecutarse antes del prefill del LLM principal; la etapa numerica (`rank_from_cached`) requiere las caracteristicas de KV y atencion condicionadas por la pregunta.
- Ordenacion de chunks: la salida permite obtener un orden `safest_first = scores.argsort(dim=0)` para priorizar que chunks comprimir.
- No es un modelo generativo: no produce texto, codigo, matematicas ni razonamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues declaradas.
- No dispone de modo de pensamiento, vision ni audio.

## Casos de uso

- Seleccion de chunks para compresion de KV cache en servidores de inferencia LLM: el modelo puntua cada chunk y permite comprimir primero los de menor impacto esperado sobre la salida de atencion, reduciendo el error a una tasa ZFP dada.
- Planificacion de memoria en despliegues con presupuesto de KV cache ajustado: ordenar chunks por dano previsto ayuda a decidir que porcion de la cache comprimir cuando no se puede mantener todo en precision completa.
- Investigacion en compresion de KV cache: el checkpoint sirve como linea base reproducible para comparar heuristicas de seleccion de chunks (por ejemplo, posicion, magnitud o atencion media) frente a un predictor aprendido.
- Analisis offline de sensibilidad por capa: las caracteristicas numericas usan las capas 0, 10, 21 y 31, lo que permite estudiar que capas contribuyen mas al dano de compresion en un modelo Llama concreto.
- Evaluacion de politicas de compresion en pipelines de investigacion: integrar el ranking en un bucle que aplique ZFP a distintos subconjuntos de chunks y mida el error real de atencion para validar el predictor.
- Estudio de generalizacion del ranking: al estar entrenado con 256 preguntas y calibrado con 64, puede usarse para analizar la transferencia del ranking pairwise a preguntas y tasas no vistas, siempre que se construyan las caracteristicas con el backbone exacto.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Precision pairwise de ranking | 81,32% | Calibracion (64 preguntas) | Checkpoint `attention_gnn_43`, epoca 50, semilla 43 |
| Precision pairwise de ranking (ablacion sin mensajes de grafo) | 81,16% | Calibracion (64 preguntas) | El paso de mensajes no muestra mejora significativa |
| Evaluacion en test independiente | Pendiente | no disponible | No publicada en la informacion disponible |
| Aceleracion de prefill end-to-end | No demostrada | no disponible | La model card indica explicitamente que no se ha demostrado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 0,0 GB y no se publica el numero de parametros; el checkpoint es un `model.pt` de una GNN pequena, pero no hay cifras confirmadas.
- GPU recomendadas: no disponible. Al ser un checkpoint PyTorch pequeno, es probable que quepa en GPU de consumo, pero la informacion no lo confirma.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` + `StagedGNN`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y no son aplicables a este tipo de checkpoint.
- Latencia y throughput estimados: no disponibles. La model card indica que las comprobaciones de recarga del checkpoint y de equivalencia de la etapa cacheada pasaron durante el entrenamiento, pero no se reportan tiempos.
- Dependencias externas: requiere el backbone FastShortQ congelado (SHA256 exacto registrado en `training_protocol.json`) y pesos de Llama para construir las caracteristicas; no se incluyen en el repositorio.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (predictores GNN de dano por compresion de KV cache) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El checkpoint no es un pipeline end-to-end: requiere caracteristicas construidas con el backbone FastShortQ exacto (SHA256 registrado en `training_protocol.json`); embeddings arbitrarios no son intercambiables.
- No incluye la tabla de tokens FastShortQ ni los pesos de Llama; sin ellos no se pueden generar las entradas `text`, `adj` y `numeric`.
- La evaluacion en test independiente esta pendiente; la unica cifra publicada (81,32%) corresponde a calibracion sobre 64 preguntas, por lo que puede estar sesgada por la seleccion del checkpoint.
- La ablacion sin mensajes de grafo obtiene 81,16%, practicamente identica; el beneficio del componente GNN no esta demostrado.
- No es F1 prediction ni prediccion numerica calibrada de dano: las puntuaciones solo sirven para comparar chunks dentro de la misma tasa.
- No se ha demostrado aceleracion end-to-end del prefill; la etapa numerica no puede completarse antes de procesar la pregunta.
- La exposicion del corpus de la tabla de tokens congelada no se ha auditado completamente.
- No se incluyen textos del dataset ni registros de predicciones por pregunta.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica como modelo generativo, pero el predictor puede asignar rankings erroneos fuera de la distribucion de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Yingbing/zfp-chunk-gnn-kv-attention
- Codigo fuente (scripts de entrenamiento y recoleccion de caracteristicas): https://github.com/WendyH1108/Hierarchical_KV/tree/codex/zfp-chunk-effect-ranking
- Scripts citados en la model card: `train_zfp_staged_gnn.py`, `collect_zfp_independent.py`, `zfp_staged_gnn.py` (en el repositorio de GitHub anterior)
- Fichero de protocolo: `training_protocol.json` (en el repositorio de GitHub anterior)
