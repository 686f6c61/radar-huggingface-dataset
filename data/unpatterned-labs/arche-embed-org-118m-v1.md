# unpatterned-labs/arche-embed-org-118m-v1

## Resumen

arche-embed-org-118m-v1 es un codificador de nombres de organizaciones desarrollado por unpatterned-labs. Su tarea concreta es, dado el nombre de una empresa, proponer candidatos que correspondan a la misma entidad bajo otra denominacion: un nombre anterior, un nombre comercial, una transliteracion o su nombre en otro idioma. No decide si dos registros son la misma organizacion; solo genera candidatos que pasos posteriores del pipeline confirman o descartan.

El modelo es un fine-tuning de intfloat/multilingual-e5-small sobre arquitectura BERT, con 117.653.760 parametros (aproximadamente 118M) y pesos en safetensors. Se integra como segunda etapa del pipeline de resolucion de entidades arche, cuyo proposito es mejorar el blocking: encontrar pares de nombres que comparten pocas o ninguna palabra pero que designan a la misma organizacion, algo que los metodos clasicos como TF-IDF o el blocking por palabras no detectan.

Su relevancia reside en que ataca un cuello de botella estructural del record linkage: un par verdadero que el blocking nunca propone no puede ser recuperado por ninguna etapa posterior. Los resultados publicados muestran mejoras de +10,0 puntos de recall@10 sobre TF-IDF fuera de Africa y +7,2 en Africa, con un rendimiento especialmente marcado cuando los dos nombres no comparten ninguna palabra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (fine-tuning de intfloat/multilingual-e5-small) |
| Parametros totales | 117.653.760 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-small, un encoder multilingue de la familia BERT con unos 118M de parametros, y se fine-tunea para la tarea de similitud de nombres de organizaciones. La salida es un embedding de frase que se usa para recuperar candidatos por similitud vectorial dentro de una lista de nombres.

El entrenamiento se evaluo con tres semillas y se publica la semilla 0. Los datos de entrenamiento provienen de registros GLEIF LEI, con entidades separadas por entidad entre train y test para evitar fuga de informacion. Se realizo un control de privacidad: la AUC de pertenencia al conjunto de entrenamiento se situa en 0,51-0,52, con solo +0,015 a +0,029 atribuible al entrenamiento, por debajo del umbral de 0,60 fijado de antemano. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron RLHF o DPO; al tratarse de un modelo de embeddings, estas tecnicas no resultan aplicables en su forma habitual.

## Capacidades

- Generacion de embeddings de nombres de organizaciones para recuperacion por similitud (feature-extraction, sentence-similarity).
- Resolucion de entidades y record linkage: propone candidatos para la misma empresa bajo nombres distintos.
- Manejo de nombres anteriores, nombres comerciales, transliteraciones y nombres en otros idiomas.
- Recuperacion de pares que no comparten ninguna palabra entre si, donde TF-IDF falla.
- Capacidad multilingue heredada del modelo base.
- Integracion con text-embeddings-inference y endpoints compatibles.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Deduplicacion de bases de datos de empresas: dado un listado con nombres historicos y comerciales, el modelo genera embeddings y recupera candidatos para que un paso posterior con pesos de Fellegi-Sunter decida el match, reduciendo duplicados que el blocking clasico no detecta.
- Enriquecimiento de CRM con datos externos: al cruzar la cartera de clientes con registros publicos como GLEIF LEI, el modelo propone candidatos para empresas cuyo nombre comercial difiere del nombre legal registrado.
- Cumplimiento normativo y KYC: en la verificacion de contrapartes, el modelo ayuda a localizar la misma entidad bajo transliteraciones o nombres en otros idiomas, aportando candidatos a revisar por el equipo de compliance.
- Consolidacion de proveedores en compras: cuando un mismo proveedor aparece con razon social, marca comercial y nombre anterior en distintos sistemas, el modelo unifica candidatos antes de la decision final.
- Registros sanitarios y de servicios (caso UK care providers): busqueda de proveedores renombrados dentro de un distrito postal, donde el modelo mejora el recall@10 sobre TF-IDF de 0,395 a 0,420.
- Investigacion de mercado y analisis competitivo: agrupacion de menciones de una empresa en prensa y bases de datos cuando aparece con denominaciones variables, usando los embeddings para clustering previo.
- Limpieza de datos abiertos gubernamentales: normalizacion de registros mercantiles multilingues donde las transliteraciones impiden el matching exacto.

## Benchmarks y rendimiento

Resultados publicados en la model card. La metrica es recall@k: proporcion de nombres cuya organizacion aparece entre los k primeros candidatos. Test sobre entidades GLEIF LEI no vistas, media de 3 semillas.

| Test | Metodo | recall@1 | recall@10 | recall@50 | recall@10 sin palabra compartida |
|---|---|---|---|---|---|
| Fuera de Africa (8.739 nombres) | TF-IDF de caracteres | 0,511 | 0,675 | 0,730 | 0,139 |
| Fuera de Africa | Base sin fine-tuning | 0,515 | 0,699 | 0,783 | 0,299 |
| Fuera de Africa | LinkTransformer multi | no disponible | 0,691 | no disponible | no disponible |
| Fuera de Africa | **este modelo** | **0,569** | **0,775** | **0,843** | **0,467** |
| Africa (2.200 consultas, 4.321 nombres) | TF-IDF de caracteres | 0,452 | 0,631 | 0,722 | 0,054 |
| Africa | Base sin fine-tuning | 0,414 | 0,622 | 0,751 | 0,161 |
| Africa | LinkTransformer multi | no disponible | 0,598 | no disponible | no disponible |
| Africa | **este modelo** | **0,507** | **0,702** | **0,783** | **0,236** |

Ganancia en recall@10 sobre TF-IDF: +10,0 puntos [+8,8, +11,1] fuera de Africa y +7,2 [+5,3, +9,1] en Africa. Un unico modelo sirve a ambos grupos con una diferencia de -0,35 puntos [-1,2, +0,4] en Africa y +0,1 [-0,2, +0,4] fuera respecto a modelos entrenados por separado.

Empresas britanicas renombradas (8.791 empresas, 2.981 no enlazadas por la pasada exacta, busqueda en el distrito postal):

| Top 10 candidatos en el distrito | Recall@10 |
|---|---|
| Blocking por palabras | 0,386 |
| TF-IDF de caracteres | 0,395 |
| **este modelo** | **0,420** |
| Este modelo y TF-IDF combinados | 0,439 |
| Techo: la empresa real esta registrada en ese distrito | 0,817 |

Ganancia de +2,6 puntos [+1,7, +3,5] sobre TF-IDF. En el test end-to-end de UK care providers el objetivo de +0,3 puntos de recall no se alcanzo (+0,10, precision sin cambios), resultado que el autor declara como fallo en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB en fp32 para los pesos del modelo; el consumo real depende del tamano de lote y de la longitud de las secuencias.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para lotes pequenos; A100, H100, L4 o T4 para despliegues de alto throughput.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers, text-embeddings-inference, vLLM (soporte de embeddings), llama.cpp (si se dispone de conversion a GGUF, no confirmada en la informacion disponible), Ollama (no confirmado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | recall@10 (fuera Africa / Africa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **arche-embed-org-118m-v1** | 117,6M | no disponible | 0,775 / 0,702 | Apache 2.0 | Hugging Face |
| intfloat/multilingual-e5-small (base) | ~118M | no disponible | 0,699 / 0,622 | MIT (segun modelo base) | Hugging Face |
| LinkTransformer multi (lt-wikidata-comp-multi) | no disponible | no disponible | 0,691 / 0,598 | no disponible | Hugging Face |
| TF-IDF de caracteres (baseline no neuronal) | no aplica | no aplica | 0,675 / 0,631 | no aplica | implementacion propia |

## Limitaciones y advertencias

- El modelo solo propone candidatos; no decide si dos registros son la misma organizacion. La decision corresponde a etapas posteriores (reglas, pesos de Fellegi-Sunter o revision humana).
- En el test end-to-end de UK care providers no se alcanzo el objetivo de mejora: +0,10 puntos de recall frente a los +0,3 exigidos, con precision sin cambios. El autor lo declara explicitamente como fallo.
- Las cifras del conjunto de test africano son optimistas: esos nombres se habian usado en la evaluacion de dos modelos anteriores.
- Riesgo de sesgo geografico y linguistico: el rendimiento cae en Africa (recall@10 de 0,702 frente a 0,775 fuera), aunque sigue superando a las baselines.
- Riesgo de falsos positivos en nombres genericos o muy cortos; el modelo puede proponer candidatos erroneos que el paso de decision debe filtrar.
- La longitud de contexto no esta documentada; nombres muy largos o con anotaciones extensas pueden truncarse.
- Licencia Apache 2.0: permite uso comercial y modificacion, con las obligaciones habituales de atribucion y aviso de licencia.
- El modelo se publico con solo 22 descargas y 1 like en el momento de la consulta; la validacion externa es practicamente inexistente.
- No se han publicado datos sobre cuantizacion ni sobre conversion a formatos GGUF u otros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unpatterned-labs/arche-embed-org-118m-v1
- Repositorio arche: https://github.com/unpatterned-labs/arche
- Documentacion de arche sobre mejora del matching: https://github.com/unpatterned-labs/arche/blob/main/docs-site/docs/how-it-works/improving-a-match.md
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
