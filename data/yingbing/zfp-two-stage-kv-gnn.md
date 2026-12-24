# Yingbing/zfp-two-stage-kv-gnn

## Resumen

`Yingbing/zfp-two-stage-kv-gnn` es un checkpoint de investigacion publicado por el usuario Yingbing que agrupa dos componentes orientados a la gestion selectiva de la cache KV en modelos de lenguaje: un predictor de niveles (tiers) que se ejecuta antes del prefill (FastShortQ V18, congelado) y un GNN de ranking destilado de anchura 64 que ordena los bloques de contexto despues del prefill y antes de la decodificacion. El objetivo del segundo componente es ordenar chunks de 512 tokens segun su error de atencion aislado, para decidir que comprimir a tasas del 20 %, 40 %, 60 % y 80 %.

El modelo no es un LLM generativo: es un modulo auxiliar que un backend de serving debe integrar en dos fases. La primera fase necesita solo entradas de grafo de FastShortQ, los IDs de tokens del prompt y el mapeo explicito de chunks, y no requiere estados ocultos del LLM. La segunda fase requiere caracteristicas numericas (48 de KV y 32 de atencion) extraidas por el backend en las capas 0, 10, 21 y 31 del modelo servido.

Su relevancia es de investigacion: propone un esquema de compresion de cache KV guiado por grafo en dos etapas, pero el repositorio no incluye recolector de caracteristicas ni adaptador para vLLM, y solo soporta batch de tamano uno. El checkpoint ocupa 0,1 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GNN (ranking path: GNN destilado de anchura 64; stage 1: FastShortQ V18 tier predictor con tabla de embeddings de tokens) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (opera sobre prompts con chunks completos de 512 tokens; `T` = longitud del prompt) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint PyTorch (`library_name: pytorch`), tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

El checkpoint combina dos codificadores de grafo independientes. El primero es el predictor de tiers FastShortQ V18, congelado, junto con su tabla de embeddings de tokens; consume un grafo de corpus (`node_repr` de forma `[N, D]`), IDs de nodos recuperados, puntuaciones de recuperacion y caracteristicas posicionales por bloque, y produce logits y niveles originales por bloque de 16 tokens. Los niveles se resumen por chunk tomando el maximo sobre los bloques solapados (`max_over_overlapping_original_blocks`), sin presupuesto independiente por chunk.

El segundo codificador es un GNN de ranking de anchura 64, destilado y afinado. En la etapa 1 solo se ejecuta su rama de texto y las representaciones quedan cacheadas en un objeto `PrefillState`. En la etapa 2 esas representaciones se combinan con 48 caracteristicas numericas de KV (seis estadisticas sobre K y V en cuatro capas) y 32 de atencion (ocho estadisticas por capa muestreada, incluyendo masa de atencion, concentracion y magnitud de contribucion por chunk) para producir puntuaciones y un ordenamiento de chunks a cada tasa de compresion. El objetivo de entrenamiento es el error de salida de atencion completa de cada chunk aislado, por lo que las puntuaciones solo son comparables dentro de una misma tasa. No se detalla en la model card el volumen de datos, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Toma de decisiones de tier antes del prefill: clasifica bloques de 16 tokens en `0=drop`, `1=disk`, `2=CPU` y `3=GPU` a partir de entradas de grafo de FastShortQ.
- Generacion de resumenes de tier por chunk de 512 tokens mediante maximo sobre bloques solapados.
- Generacion de representaciones de ranking cacheadas durante la etapa 1 para reutilizarlas en la etapa 2.
- Ordenamiento de chunks por tasa de compresion (20 %, 40 %, 60 %, 80 %) usando caracteristicas numericas de KV y atencion.
- Salida de puntuaciones por chunk y ordenamiento intra-tasa; no produce estimaciones numericas de dano ni predicciones F1.
- Integracion con pipelines de serving mediante API explicita (`before_prefill` y `after_prefill`), sin acoplamiento directo al modelo servido.
- Soporte limitado a batch de tamano uno.
- No es un modelo de texto generativo: no tiene capacidades de chat, codigo, matematicas ni vision.

## Casos de uso

- Gestion de memoria KV en servidores de inferencia con prompts largos: el stage 1 identifica bloques de 16 tokens con probabilidad de ser descartados o movidos a disco/CPU/GPU antes de calcular el prefill, lo que permite anticipar politicas de expulsión o offload.
- Compresion selectiva de contexto en tareas de RAG: tras el prefill, el GNN de ranking ordena chunks de 512 tokens para aplicar tasas de compresion del 20 %, 40 %, 60 % u 80 % priorizando los que menos afectan a la atencion.
- Investigacion sobre compresion de cache KV: el modelo sirve como referencia publicada para reproducir o comparar esquemas de ranking guiado por grafo con caracteristicas de atencion.
- Experimentos en entornos academicos con backends propios de PyTorch: el checkpoint expone interfaces concretas (`PrefillState`, `NumericalFeatures`) que permiten adaptadores personalizados sin modificar el modelo.
- Analisis offline de trazas de atencion: con las caracteristicas de KV y atencion de las capas 0, 10, 21 y 31, el modelo puede puntuar chunks para estudiar donde se concentra la informacion relevante de cada prompt.
- Prototipado de politicas de tiering: los niveles recomendados (`drop`, `disk`, `CPU`, `GPU`) pueden usarse en simulaciones para evaluar politicas de offload en sistemas con memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que el checkpoint cabe en practicamente cualquier GPU, pero no se detallan requisitos de memoria del backend que sirve el LLM.
- GPU recomendadas: no disponible.
- Si cabe en GPU de consumo: si por tamano del checkpoint (0,1 GB), aunque no se especifican pruebas en GPU concretas.
- Opciones de despliegue: solo PyTorch; no se incluye adapter para vLLM, ni scripts de llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible. El autor indica que el backend debe proporcionar las caracteristicas por capa, lo que anade coste no cuantificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yingbing/zfp-two-stage-kv-gnn | no disponible | no disponible | no disponible | no disponible | PyTorch, 0 descargas, 0 likes |
| Alternativas de compresion KV guiada por GNN | no disponible | no disponible | no disponible | no disponible | no disponible |
| Predictores de tier tipo FastShortQ | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay modelos comparables identificados en la informacion proporcionada.

## Limitaciones y advertencias

- No incluye recolector de caracteristicas ni adaptador para vLLM: el backend debe generar las 48 caracteristicas de KV y las 32 de atencion en las capas 0, 10, 21 y 31, con los mismos resumenes numericos que se usaron en entrenamiento.
- No acepta caracteristicas faltantes ni ceros: sustituir estadisticas ausentes invalida el ranking.
- Solo soporta batch de tamano uno, lo que limita su uso en produccion.
- Las puntuaciones solo son comparables dentro de una misma tasa de compresion; no son estimaciones de dano, predicciones F1 ni comparables entre tasas.
- El resumen de tier por chunk es un maximo sobre bloques solapados y no aplica un presupuesto independiente por chunk; no se trata de recomendaciones que el API mueva, descarte o comprima por si mismo.
- El ranking actual exige el contexto completo en su orden original de tokens; aplicar token dropping antes de recoger caracteristicas no esta validado.
- No se ofrece informacion sobre licencia, idiomas, sesgos ni alucinacion, dado que el artefacto no es un modelo generativo de texto.
- Es un artefacto de investigacion con 0 descargas y actualizado por ultima vez el 17 de diciembre de 2026: no hay evidencia de uso en produccion ni mantenimiento continuado.
- El estudiante solo-texto experimental mencionado por el autor es un modelo separado y no sustituye a este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yingbing/zfp-two-stage-kv-gnn
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
