# SelimKeskin/bge-m3-turkish-legal

## Resumen

BGE-M3 Turkish Legal es un modelo de embeddings de frases derivado de BAAI/bge-m3 y ajustado por Selim Keskin (KOMPUTEK) para recuperación densa a nivel de artículo sobre legislación turca. Convierte preguntas legales en vectores de 1024 dimensiones que se comparan por similitud coseno contra un corpus de 90.721 artículos de leyes, de modo que un sistema RAG puede localizar la norma aplicable a una consulta.

El modelo se apoya en la arquitectura XLM-RoBERTa del modelo base (24 capas, 1024 de dimensión oculta, 16 cabezas de atención) y mantiene la ventana de contexto de 8.192 tokens, lo que permite indexar artículos extensos y textos con múltiples secciones sin trocearlos. Su principal aportación es aprender la distinción entre el artículo "casi correcto" y el correcto, un fallo frecuente en bge-m3 sobre jerga jurídica turca.

Es relevante porque mejora en +10,1 puntos de Recall@1 al modelo base (0,294 a 0,395) y en +8,1 puntos al modelo legal turco competidor Whis29, con el artículo correcto en rango mediano 1 y el 91,5 % de las consultas resueltas dentro del top 200. Está publicado con licencia MIT y es compatible con text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer), 24 capas, 1024 de dimension oculta, 16 cabezas |
| Parametros totales | 567.754.752 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base admite cuantizacion estandar de transformers) |
| Idiomas soportados | Turco (dominio legal) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-m3, un encoder XLM-RoBERTa multilingue de 24 capas, dimension oculta 1024 y 16 cabezas de atencion, con pooling sobre el token CLS seguido de normalizacion L2, lo que produce embeddings de 1024 dimensiones comparables por similitud coseno. La longitud maxima de entrada es de 8.192 tokens.

El ajuste se realizo sobre legislacion turca (artículos de leyes) con el objetivo de recuperacion densa a nivel de articulo, no de similitud textual generica ni de derecho jurisprudencial. La evaluacion se hizo sobre el conjunto retenido FREEZE-400 (400 consultas) frente a un pool de 90.721 articulos, con particion a nivel de ley para evitar fugas de datos entre entrenamiento y test. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (en un modelo de embeddings de este tipo no son habituales).

## Capacidades

- Generacion de embeddings de texto para busqueda semantica y recuperacion densa (dense retrieval).
- Recuperacion a nivel de articulo de legislacion turca: devuelve el articulo aplicable a una pregunta legal.
- Manejo de articulos extensos y textos multi-seccion de hasta 8.192 tokens.
- Representacion de consultas y documentos en el mismo espacio vectorial de 1024 dimensiones con similitud coseno.
- Funcionalidad de recuperacion top-K integrada en sentence-transformers (metodo `retrieve`).
- Compatibilidad con pipelines de text-embeddings-inference y endpoints compatibles.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica sobre legislacion turca: indexar los 90.721 articulos como vectores y recuperar los articulos candidatos para una consulta en lenguaje natural, con el articulo correcto en rango mediano 1.
- RAG legal en productos de asistencia juridica: usar el modelo como recuperador de primera etapa que alimenta a un LLM generador con los articulos pertinentes, reduciendo alucinaciones al anclar la respuesta en texto legal real.
- Recuperacion de candidatos para revision humana: aprovechar que el 91,5 % de las consultas tienen el articulo correcto dentro del top 200 para construir una lista corta que un abogado o sistema posterior valida.
- Sistemas de preguntas y respuestas sobre mevzuat: mapear preguntas de ciudadanos o profesionales a los articulos aplicables antes de redactar una respuesta.
- Indexacion de articulos largos sin fragmentacion: gracias a la ventana de 8.192 tokens, indexar articulos completos o secciones extensas en un unico embedding y evitar perdida de contexto por troceado.
- Deteccion de normativa relevante en flujos de cumplimiento: dada una descripcion de una situacion, recuperar los articulos que podrian regularla para revision de compliance.
- Integracion en buscadores internos de despachos: sustituir o complementar busqueda por palabras clave con busqueda semantica sobre el corpus normativo turco.

## Benchmarks y rendimiento

Protocolo: conjunto retenido FREEZE-400, pool de 90.721 articulos de leyes, 400 consultas, particion a nivel de ley, metricas Recall@k y Hit@k.

Recall@k (mayor es mejor):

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

- VRAM estimada para inferencia: el modelo tiene 567,7 millones de parametros (unos 2,3 GB en fp32 y unos 1,1 GB en fp16/bf16); en la practica cabe en GPUs consumer de gama media con amplio margen.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en fp16; para indexacion a gran escala (90.721 articulos) conviene una GPU con mayor throughput como A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, en tarjetas tipo RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: sentence-transformers (libreria nativa), text-embeddings-inference (soportado segun los tags del Hub) y endpoints compatibles; el modelo base bge-m3 tambien es desplegable con vLLM y Ollama, aunque para este fine-tune de embeddings la via documentada es sentence-transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R@1 (FREEZE-400) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selim Keskin-Türkçe Hukuk | 567,7 M | 8.192 | 0,3948 | MIT | Hugging Face (SelimKeskin/bge-m3-turkish-legal) |
| Whis29 (TR legal) | No disponible | No disponible | 0,3140 | No disponible | Hugging Face |
| BAAI/bge-m3 (base) | 567,7 M | 8.192 | 0,2936 | MIT | Hugging Face (BAAI/bge-m3) |

## Limitaciones y advertencias

- Entrenado solo sobre legislacion (articulos de leyes); no cubre jurisprudencia ni precedentes (Tribunal de Casacion, Consejo de Estado).
- Optimizado para recuperacion; no es adecuado para tareas de similitud textual semantica (STS).
- Ajustado a jerga legal turca; en turco general su rendimiento es equivalente al del modelo base, sin mejora.
- No debe usarse como sustituto de asesoramiento legal sin revision humana.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero el recuperador puede devolver articulos incorrectos; el R@1 es 0,395, por lo que en mas de la mitad de las consultas el articulo correcto no esta en primera posicion.
- Licencia MIT: permite uso comercial, copia, modificacion y distribucion con atribucion solicitada; el modelo base BAAI/bge-m3 tambien es MIT.
- Solo soporta turco; no hay capacidades multilingues verificadas en este fine-tune.
- No se han publicado datos sobre sesgos, latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SelimKeskin/bge-m3-turkish-legal
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Web del autor: https://komputek.com.tr
- GitHub del autor: https://github.com/selimkeskin
- LinkedIn del autor: https://www.linkedin.com/in/selim-keskin-9821833a0/
