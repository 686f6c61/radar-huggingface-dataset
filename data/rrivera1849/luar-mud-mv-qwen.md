# rrivera1849/LUAR-MUD-MV-Qwen

## Resumen

LUAR-MUD-MV-Qwen es un modelo de extraccion de caracteristicas (feature-extraction) disenado para atribucion y verificacion de autoria. Lo desarrolla el usuario rrivera1849 y se construye afinando Qwen3-0.6B sobre el Million User Dataset (MUD), con 1,07 millones de autores de Reddit. Su objetivo es generar representaciones estilisticas de un autor de modo que dos muestras disjuntas escritas por la misma persona queden proximas en el espacio de embeddings.

Es la version multi-vector del modelo LUAR-MUD original, que usaba DistilRoBERTa (82M) y un unico vector por episodio. Esta version sustituye el backbone por Qwen3-0.6B con pooling de ultimo token e incorpora una cabeza multi-vector que conserva un vector por texto y compara autores mediante MaxSim (late interaction estilo ColBERT). Sobre el split de test de MUD mejora el MRR de 0,5706 a 0,6564 respecto a LUAR-MUD.

El modelo tiene 600,77 millones de parametros, contexto de 32 tokens por texto (hasta 16 textos por episodio), licencia Apache 2.0 y soporte unicamente para ingles. Su relevancia actual radica en que ofrece una alternativa mas precisa que los enfoques de vector unico para tareas de estilometria y verificacion de autoria a escala de corpus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3-0.6B) con pooling de ultimo token y cabeza multi-vector (late interaction) |
| Parametros totales | 600.774.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens por texto; hasta 16 textos por episodio |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se menciona bfloat16 para GPU) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | feature-extraction |
| Dimension del embedding | 512 |
| Modelo base | Qwen/Qwen3-0.6B |
| Tamano del repo | 2,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B como backbone y aplica pooling de ultimo token para extraer representaciones. La innovacion principal es la cabeza multi-vector: en lugar de colapsar un episodio de autor en un unico vector, mantiene un vector L2-normalizado de 512 dimensiones por cada texto del episodio. La comparacion entre dos autores se realiza con MaxSim (late interaction), promediando el mejor emparejamiento de cada texto de consulta. Tambien ofrece un modo de vector unico (media de los vectores) para indices ANN o recuperacion en dos etapas.

El entrenamiento usa el Million User Dataset (MUD) con 1,07 millones de autores de Reddit. El objetivo es contrastivo supervisado (SupCon) sobre MaxSim a nivel de episodio, con temperatura 0,02 y de forma asimetrica. Cada episodio contiene hasta 16 textos de 32 tokens, con tamano aleatorio por lote segun Beta(3,1), y 2 episodios por autor en cada paso. El lote contrastivo es de 1792 autores (256 por GPU en 7 GPUs) mediante GradCache. El calendario es de 20 epocas, learning rate 2e-5 constante sin escalado por lote, 100 pasos de warmup y decaimiento coseno.

## Capacidades

- Generacion de embeddings estilisticos de autoria a partir de episodios de varios textos.
- Atribucion de autoria (authorship attribution) y verificacion de autoria (authorship verification).
- Representacion multi-vector con comparacion MaxSim y representacion de vector unico con similitud coseno.
- Recuperacion de autores similares mediante `model.retrieve(queries, targets, k=10)`.
- Manejo de episodios de longitud variable con relleno de ceros inferido automaticamente (sin mascara explicita).
- Similitud asimetrica por defecto (orientada a consulta) y opcion simetrica tipo Chamfer.
- Soporte para recuperacion en dos etapas: vector unico para shortlist y multi-vector para reranking.
- Capacidad multilingue: no disponible (solo ingles).

## Casos de uso

- Verificacion de autoria en foros y redes sociales: dado un conjunto de textos de un usuario, el modelo compara episodios mediante MaxSim para determinar si dos cuentas pertenecen a la misma persona, aprovechando su MRR de 0,6564 en MUD.
- Deteccion de cuentas sockpuppet o fraude: se indexan episodios de miles de autores con el vector unico en FAISS o pgvector y se rerankean los candidatos con el modo multi-vector.
- Analisis forense de documentos: agrupar textos anonimos por estilo de escritura para atribuirlos a autores conocidos en investigaciones periciales.
- Moderacion de contenido y trazabilidad: identificar autores reincidentes que cambian de cuenta pero mantienen patron estilistico.
- Investigacion en estilometria: generar representaciones de estilo para estudios academicos sobre evolucion de la escritura de un autor a lo largo del tiempo.
- Recuperacion en dos etapas a escala de corpus: usar el vector unico para recuperar 1000 candidatos con un indice ANN y el multi-vector para el ranking final, reduciendo el coste cuadratico del late interaction.
- Agrupamiento y perfilado de autores: construir clusters de autores con estilos similares para segmentacion editorial o deteccion de contenido generado por un mismo origen.

## Benchmarks y rendimiento

Resultados en el split de test de MUD (32 tokens por texto, 25.000 consultas frente a 111.396 objetivos):

| Modelo | Readout | MRR | R@1 | R@8 | R@64 |
|---|---|---|---|---|---|
| LUAR-MUD-MV-Qwen (este modelo) | multi-vector, MaxSim | 0,6564 | 0,5792 | 0,7854 | 0,9068 |
| LUAR-MUD-MV-Qwen (este modelo) | vector unico, coseno | 0,6283 | 0,5481 | 0,7622 | 0,8974 |
| LUAR-MUD (publicado) | vector unico, coseno | 0,5706 | 0,4904 | no disponible | no disponible |

El vector unico conserva el 96% del MRR del multi-vector y, por si solo, supera ampliamente al LUAR-MUD original.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en bfloat16 para los 600,77M de parametros, mas overhead de activaciones; el repo completo ocupa 2,4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en A100, H100, RTX 4090, RTX 3090 y GPUs consumer de gama media.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: transformers con `trust_remote_code=True`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | MRR (MUD) | Licencia |
|---|---|---|---|---|---|
| LUAR-MUD-MV-Qwen | 600,77M | 32 tokens/texto, 16 textos/episodio | Multi-vector MaxSim | 0,6564 | Apache 2.0 |
| LUAR-MUD | 82M (DistilRoBERTa) | no disponible | Vector unico | 0,5706 | no disponible en la informacion |
| Qwen3-0.6B (base) | 600M | no disponible | Modelo generativo general | no aplica | Apache 2.0 |

No se dispone de datos de otros modelos comparables de atribucion de autoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: entrenado exclusivamente con datos de Reddit (MUD), por lo que puede generalizar peor a otros dominios o generos textuales.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de embeddings, pero las similitudes pueden verse afectadas por textos muy cortos (32 tokens) o atipicos.
- Limitaciones de contexto o idioma: solo ingles; cada texto se trunca a 32 tokens y cada episodio admite hasta 16 textos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B y los datos de entrenamiento (Reddit) pueden tener condiciones adicionales a revisar.
- Caveat para produccion: MaxSim es cuadratico en el numero de textos, por lo que a escala de corpus conviene usar la recuperacion en dos etapas.
- La similitud MaxSim es asimetrica por defecto; hay que pasar `symmetric=True` si se requiere simetria.
- Requiere `trust_remote_code=True` al cargar, lo que implica ejecutar codigo personalizado del autor.

## Enlaces

- Hugging Face: https://huggingface.co/rrivera1849/LUAR-MUD-MV-Qwen
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- LUAR-MUD (predecesor): https://huggingface.co/rrivera1849/LUAR-MUD
- Paper LUAR (EMNLP 2021): https://aclanthology.org/2021.emnlp-main.70.pdf
