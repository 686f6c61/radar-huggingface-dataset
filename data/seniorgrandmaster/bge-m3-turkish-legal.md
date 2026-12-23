# SeniorGrandMaster/bge-m3-turkish-legal

## Resumen

bge-m3-turkish-legal es un modelo de embeddings de frases especializado en legislacion turca, obtenido mediante fine-tuning de BAAI/bge-m3. Lo desarrolla Selim Keskin (KOMPUTEK) y esta disenado para recuperacion densa a nivel de articulo: dada una consulta legal en turco, devuelve el articulo de ley correcto dentro de un corpus de 90.721 articulos. Su principal aportacion es aprender la distincion entre articulos "cercanos pero incorrectos", un fallo frecuente en el modelo base.

El modelo se apoya en la arquitectura XLM-RoBERTa de bge-m3 (24 capas, 1024 dimensiones ocultas, 16 cabezas de atencion), con 567,75 millones de parametros y una longitud maxima de 8.192 tokens, lo que permite procesar articulos legales largos y textos con multiples secciones sin truncar. La salida es un vector de 1024 dimensiones con similitud coseno y pooling CLS seguido de normalizacion L2.

Es relevante porque mejora en +10,1 puntos de Recall@1 al modelo base (0,294 a 0,395) y en +8,1 puntos al modelo competidor Whis29, situando el articulo correcto en rango mediano 1. Con licencia MIT y compatibilidad con text-embeddings-inference y endpoints, es directamente desplegable en pipelines de RAG legal en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (24 capas, 1024 hidden, 16 cabezas) |
| Parametros totales | 567.754.752 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; cuantizacion no documentada) |
| Idiomas soportados | turco (tr); hereda capacidades multilingues del base |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-m3, un encoder multilingue basado en XLM-RoBERTa con 24 capas, dimension oculta de 1024 y 16 cabezas de atencion. Se aplica pooling CLS y normalizacion L2 para producir embeddings de 1024 dimensiones comparables por similitud coseno. La longitud maxima de secuencia es de 8.192 tokens, lo que cubre articulos de ley largos y textos multi-seccion.

El fine-tuning se realizo sobre legislacion turca a nivel de articulo, con un protocolo de evaluacion denominado FREEZE-400: un conjunto held-out de 400 consultas frente a un pool de 90.721 articulos candidatos, con particion por ley (ningun paso de preprocesamiento toca el corpus de test). No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (en un modelo de embeddings de este tipo no son aplicables; el entrenamiento es tipicamente contrastivo con pares consulta-articulo). La innovacion principal es el ajuste especifico al dominio juridico turco para capturar la distincion entre articulos proximos pero incorrectos.

## Capacidades

- Generacion de embeddings de texto para recuperacion densa (dense retrieval) y similitud semantica mediante coseno.
- Recuperacion a nivel de articulo de legislacion turca: devuelve el articulo correcto en rango mediano 1 y en el top 200 en el 91,5% de las consultas.
- Manejo de articulos largos y textos multi-seccion de hasta 8.192 tokens.
- Soporte de consultas en lenguaje natural sobre normativa (preguntas legales en turco).
- Capacidad multilingue heredada del base bge-m3, aunque el ajuste esta orientado al turco juridico.
- Integracion con text-embeddings-inference y endpoints compatibles.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un modelo de embeddings, no un LLM generativo.

## Casos de uso

- Busqueda semantica sobre legislacion turca: indexar los 90.721 articulos y recuperar el articulo aplicable a una consulta en lenguaje natural, con Recall@1 de 0,395 y Hit@50 de 0,85.
- RAG legal para asistentes juridicos: usar el modelo como recuperador de candidatos (top-k) antes de pasar el contexto a un LLM generativo, aprovechando su capacidad para distinguir articulos cercanos pero incorrectos.
- Atencion al ciudadano y orientacion normativa: localizar el articulo que regula un tramite o derecho a partir de una pregunta cotidiana, con revision humana posterior.
- Sistemas de cumplimiento normativo (compliance): mapear politicas internas o clausulas contractuales a los articulos de ley que las rigen.
- Herramientas de investigacion juridica: construir indices vectoriales para explorar mevzuat por similitud, con recuperacion de hasta 8.192 tokens por articulo.
- Clasificacion y enrutamiento de consultas legales: agrupar preguntas por articulo o materia usando los embeddings como caracteristicas en un pipeline de triaje.
- Deteccion de normativa relevante en documentos largos: dividir textos legales extensos en secciones y emparejarlas con articulos mediante similitud coseno.

## Benchmarks y rendimiento

Protocolo: conjunto held-out FREEZE-400, pool de 90.721 articulos candidatos, 400 consultas, particion por ley. Metricas Recall@k y Hit@k.

Recall@k (mayor es mejor; Δ = frente al base):

| Modelo | R@1 | R@5 | R@10 | R@50 | Δ R@1 |
|---|---|---|---|---|---|
| Selim Keskin-Türkçe Hukuk | 0,3948 | 0,5805 | 0,6524 | 0,7679 | +10,1 |
| Whis29 (TR legal) | 0,3140 | 0,5403 | 0,6194 | 0,7568 | +2,0 |
| BAAI/bge-m3 (base) | 0,2936 | 0,5085 | 0,6006 | 0,7371 | — |

Hit@k (probabilidad de que el articulo correcto aparezca en el top k):

| Modelo | Hit@1 | Hit@5 | Hit@10 | Hit@50 |
|---|---|---|---|---|
| Selim Keskin-Türkçe Hukuk | 0,4725 | 0,6675 | 0,7350 | 0,8525 |
| Whis29 (TR legal) | 0,3925 | 0,6175 | 0,6975 | 0,8300 |
| BAAI/bge-m3 (base) | 0,3725 | 0,5850 | 0,6800 | 0,8100 |

Techo de recuperacion:

| Metrica | Valor |
|---|---|
| Recall@100 / @200 | 0,8083 / 0,8418 |
| Hit@100 / @200 | 0,8850 / 0,9150 |
| Rango del articulo correcto (mediana / media / p90) | 1 / 11,97 / 31 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 567,75 M de parametros, aproximadamente 2,3 GB en fp32, 1,1 GB en fp16 y alrededor de 0,6 GB en cuantizacion de 8 bits (estimacion; la cuantizacion no esta documentada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o L4 para despliegue en servidor con alto throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, incluso en fp32 con holgura.
- Opciones de despliegue: sentence-transformers (libreria nativa), text-embeddings-inference (etiqueta text-embeddings-inference), endpoints compatibles; tambien exportable a ONNX o cuantizable para llama.cpp/Ollama si se convierte a GGUF (no documentado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R@1 (FREEZE-400) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bge-m3-turkish-legal | 567,75 M | 8.192 | 0,3948 | MIT | Hugging Face |
| Whis29 (TR legal) | no disponible | no disponible | 0,3140 | no disponible | Hugging Face |
| BAAI/bge-m3 (base) | 567,75 M | 8.192 | 0,2936 | MIT | Hugging Face |

El modelo supera al base bge-m3 en +10,1 puntos de R@1 y a Whis29 en +8,1 puntos en el mismo protocolo de evaluacion, manteniendo la licencia MIT y la misma arquitectura y contexto que el base.

## Limitaciones y advertencias

- Entrenado solo con legislacion (articulos de ley); no cubre jurisprudencia ni precedentes (Tribunal de Casacion, Consejo de Estado).
- Optimizado para recuperacion (retrieval), no para tareas de similitud semantica textual (STS).
- Ajustado a jerga juridica turca; el rendimiento en turco general es equivalente al del modelo base, no superior.
- Riesgo de alucinacion: no aplica como LLM generativo, pero el recuperador puede devolver articulos incorrectos en el 60,5% de los casos en R@1; se recomienda usar top-k amplio y revision humana.
- No debe usarse como asesoramiento legal sin revision humana.
- El identificador de ejemplo en la model card ("SelimKeskin/bge-m3-turkish-legal") difiere del ID del Hub ("SeniorGrandMaster/bge-m3-turkish-legal"); verificar la ruta correcta al cargar.
- El autor pide atribucion aunque la licencia MIT no la exige legalmente.
- No se documentan datos de sesgo, composicion del dataset de entrenamiento ni numero de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SeniorGrandMaster/bge-m3-turkish-legal
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Web del autor: https://komputek.com.tr
- GitHub del autor: https://github.com/selimkeskin
- LinkedIn del autor: https://www.linkedin.com/in/selim-keskin-9821833a0/
- Contacto: selimkeskin@gmail.com
