# rafisbm/cross-script-company-matcher

## Resumen

Cross-script company matcher es un modelo de embeddings de frases desarrollado por el usuario rafisbm, afinado a partir de `intfloat/multilingual-e5-small`, que convierte nombres de empresas en vectores para emparejar la misma organizacion escrita en distintos sistemas de escritura (latin, chino, japones, coreano, cirilico, griego, arabe, hebreo y tailandes). Resuelve un problema concreto de resolucion de entidades y linkage de registros: un nombre tecleado en alfabeto latino (por ejemplo, "Sumitomo Heavy Inds") debe recuperar el nombre registrado en su escritura original (住友重機械工業株式会社), donde la busqueda textual convencional no encuentra coincidencias.

El modelo tiene 45,84 millones de parametros (45,7 millones segun la model card), una ventana de contexto no especificada en la informacion disponible y se distribuye en safetensors y ONNX, con una copia cuantizada a 8 bits para procesadores convencionales. Su relevancia actual radica en casos de KYC, identificacion de entidades juridicas y cruce con listas de sanciones, donde el emparejamiento entre escrituras es el cuello de botella. Segun la model card, en el caso mas dificil (empresas chinas sin nombre latin en el registro) el mejor modelo sin ajustar falla aproximadamente la mitad de las veces, mientras que este modelo acierta el 63,5% en primera posicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, fine-tuning de `intfloat/multilingual-e5-small`) |
| Parametros totales | 45.840.000 (45,7 millones segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (copia cuantizada incluida); safetensors en precision original |
| Idiomas soportados | zh, ja, ko, ru, uk, bg, el, ar, he, th, en |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 45,7 millones de parametros derivado de `intfloat/multilingual-e5-small`, especializado en similitud de frases y extraccion de caracteristicas para nombres de empresas. La model card no detalla la composicion exacta del dataset de entrenamiento ni el numero de tokens; si indica que ningun nombre de empresa del conjunto de prueba ni de empresas del mismo grupo estaba en los datos de entrenamiento, y que el ajuste se realizo con pares de nombres entre escrituras (nombres latinos frente a nombres registrados en su escritura original).

La innovacion tecnica principal es el ajuste especifico para emparejamiento entre escrituras: el modelo base `multilingual-e5-small` sin entrenar obtiene un 5,2% en el caso dificil, frente al 63,5% del modelo ajustado. La model card menciona ademas un metodo alternativo sin red neuronal (`cheap.py`) basado en reglas de pronunciacion, una lista de palabras aprendida y arboles potenciados (LightGBM) como re-ranker, que alcanza el 56,6% en el caso dificil. No se mencionan tecnicas como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de embeddings de frases para similitud y recuperacion de nombres de empresas.
- Emparejamiento entre escrituras: nombres en latin frente a chino, japones, coreano, ruso, ucraniano, bulgaro, griego, arabe, hebreo y tailandes.
- Resolucion de entidades y linkage de registros (entity resolution, record linkage).
- Recuperacion del nombre registrado o identificador LEI detras de un nombre tecleado en latin.
- Busqueda de candidatos frente a listas de sanciones como una fuente mas dentro de un proceso.
- Salida de vectores compatible con pipelines de sentence-similarity y text-embeddings-inference.
- No dispone de tool calling, modo de razonamiento, vision, audio ni capacidades de agente: es un encoder de embeddings, no un modelo generativo.
- No entrenado ni probado para nombres de personas (solo organizaciones).

## Casos de uso

- KYC y alta de clientes: dado un nombre de empresa tecleado en latin, el modelo genera su embedding y lo compara contra el catalogo de nombres registrados en su escritura original; se muestran los diez primeros candidatos para que un analista confirme el registro o LEI.
- Cruce con listas de sanciones: se usan los embeddings para proponer candidatos organizativos entre la lista en latin y en su escritura nativa (la model card reporta 70,4% de acierto en primera posicion sobre 3.228 organizaciones), siempre como una fuente adicional dentro de un proceso con revision humana.
- Busqueda en registros mercantiles multilingues: indexar 112.995 nombres chinos o 19.431 japoneses en un indice vectorial y recuperar la empresa correcta a partir de una consulta en latin.
- Normalizacion de datos de fondos de inversion: los informes de fondos escriben los nombres de empresas de forma abreviada o no estandar; el modelo permite enlazarlos con su identificador de empresa (la model card reporta 69,4% en primera posicion sobre 1.404 empresas de informes de fondos).
- Deduplicacion de bases de datos de proveedores: detectar la misma organizacion registrada con variantes ortograficas y en distintos alfabetos dentro de un ERP o CRM.
- Analisis de riesgo de contrapartes: enriquecer una base de clientes con el nombre legal registrado y el LEI para informes de compliance, mostrando siempre los diez primeros candidatos.
- Procesamiento en entornos sin GPU: la copia cuantizada a 8 bits funciona en procesadores convencionales y mantiene resultados proximos al modelo completo (63,3% frente a 63,5% en el caso dificil).

## Benchmarks y rendimiento

Resultados de la model card: acierto en primera posicion sobre el split de prueba, con intervalos de confianza del 95% entre parentesis. Cada nombre se busca frente a todos los nombres registrados en su escritura (112.995 chinos, 19.431 japoneses) mas las organizaciones de las listas.

| Modelo | Caso dificil | Nombres tecleados | Nombres de registro | Listas de sanciones |
|---|---|---|---|---|
| Este modelo | 63,5% (59,2-67,9) | 69,4% (66,9-71,8) | 83,1% (81,7-84,8) | 70,4% (69,0-71,8) |
| Este modelo, copia 8 bits | 63,3% | 68,5% | 82,5% | 69,3% |
| Sin red neuronal (lecturas, lista aprendida, LightGBM) | 56,6% (52,0-61,2) | 54,2% | 64,0% | 63,5% |
| LaBSE, sin ajustar | 53,5% (48,7-57,9) | 53,8% | 60,8% | 63,1% |
| Starkdoorstep12/entity-resolution-biencoder | 43,3% | 49,9% | 63,8% | 60,4% |
| Qwen3-4B | 40,9% | 34,3% | no ejecutado | no ejecutado |
| Qwen3-Embedding-0.6B | 38,5% | 37,1% | 41,1% | 48,7% |
| multilingual-e5-large | 23,1% | 35,8% | 58,0% | 62,7% |
| Romanizar y Jaro-Winkler | 14,4% | 26,0% | 34,4% | 21,3% |
| multilingual-e5-base | 13,6% | 24,5% | 45,2% | 48,3% |
| BGE-M3 | 9,1% | 28,4% | 55,2% | 62,2% |
| multilingual-e5-small sin entrenar | 5,2% | 26,1% | 48,7% | 47,9% |

Acierto de la empresa correcta entre los diez primeros candidatos: 78,8%, 83,6%, 91,8% y 84,5% para este modelo, frente a 70,6%, 73,1%, 78,0% y 78,4% para LaBSE. Por escritura (nombres tecleados): chino 58,6% (723 empresas) frente a 48,5% de LaBSE; japones 83,7% (444 empresas) frente a 57,8% de LaBSE; coreano 80,6% (103 empresas) frente a 59,7% de LaBSE; tailandes 72,5% (40 empresas) frente a 56,2% de LaBSE, con la advertencia de que la muestra es demasiado pequena para concluir. El resto de filas por escritura no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en FP32 para 45,8 millones de parametros (unos 183 MB de pesos), mas overhead de activaciones; considerablemente menos con la copia cuantizada a 8 bits.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el modelo cabe en GPU de consumo (RTX 4090, RTX 3060 o inferiores), y la copia 8 bits permite ejecucion en CPU.
- Opciones de despliegue: sentence-transformers, ONNX Runtime, Text Embeddings Inference (el tag `text-embeddings-inference` y `endpoints_compatible` aparece en los metadatos del Hub), e integracion como endpoint compatible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Caso dificil | Nombres tecleados | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Cross-script company matcher | 45,8 M | no disponible | 63,5% | 69,4% | MIT | Hugging Face (rafisbm) |
| LaBSE | no disponible | no disponible | 53,5% | 53,8% | no disponible | Hugging Face |
| multilingual-e5-small (sin ajustar) | 45,8 M | no disponible | 5,2% | 26,1% | MIT | Hugging Face (intfloat) |
| BGE-M3 | no disponible | no disponible | 9,1% | 28,4% | no disponible | Hugging Face |
| Qwen3-Embedding-0.6B | no disponible | no disponible | 38,5% | 37,1% | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo propone candidatos para confirmacion humana; no es por si solo un sistema de deteccion de sanciones y, usado aisladamente, falla demasiado en ese caso (la model card advierte explicitamente).
- Aceptar coincidencias sin revision humana solo es aceptable si se tolera aproximadamente un error cada 15 coincidencias.
- No cubre personas: solo organizaciones, y no fue entrenado ni probado con nombres de personas.
- En nombres tailandeses LaBSE es mejor con nombres formales de registro; en nombres tal como aparecen en informes de fondos la muestra de prueba es demasiado pequena para decidir.
- Las pruebas por escritura fuera de chino y japones tienen pocas empresas (por ejemplo, 40 tailandesas, 27 en hebreo), por lo que sus intervalos son amplios.
- Riesgo de alucinacion no aplica como tal (no es generativo), pero si de emparejamientos erroneos por similitud superficial; se recomienda mostrar los diez primeros resultados y no solo el primero.
- La model card no detalla sesgos conocidos ni datos de entrenamiento; los sesgos del modelo base `multilingual-e5-small` pueden heredarse.
- El metodo alternativo sin red neuronal (`cheap.py`) requiere entrenamiento previo: sus arboles y lista de palabras no estan incluidos en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rafisbm/cross-script-company-matcher
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Paper referenciado en los tags (arXiv:2402.05672): https://arxiv.org/abs/2402.05672
- Unico resultado de busqueda web encontrado (O*NET OnLine, no relacionado con el modelo): https://www.onetonline.org/
