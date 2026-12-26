# ThakiCloud/SKILLRET-Edge-22M-int4

## Resumen

SKILLRET-Edge-22M-int4 es un bi-encoder de 22,7 millones de parametros disenado por ThakiCloud para la recuperacion de habilidades (skill retrieval) en agentes de IA: dado un catalogo de habilidades descritas en lenguaje natural, selecciona la mas adecuada para una peticion del usuario. Deriva por destilacion del modelo docente ThakiCloud/SKILLRET-Embedding-0.6B y esta empaquetado en cuantizacion int4 con granularidad de grupo de 16 pesos, lo que reduce el artefacto distribuido a 17,8 MB descargados y 17,0 MB de pesos en memoria.

El modelo esta pensado para ejecutarse en CPU junto al agente, sin GPU, con una latencia media de 22 ms por consulta en Apple M4 Pro con 4 hilos. Su relevancia actual reside en que mantiene un NDCG@10 de 75,14 en el split de test publico de ThakiCloud/SKILLRET (4.392 consultas y 6.006 habilidades), equivalente estadisticamente a la version fp16 (75,26) y al 95,7% del docente, con un coste de almacenamiento 2,7 veces menor y sin dependencias de aceleracion por hardware.

La raiz del repositorio paso en diciembre de 2026 a contener unicamente los pesos de bajo bit y un cargador propio (skillret_lowbit.py), por lo que la carga requiere trust_remote_code=True.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bi-encoder basado en BERT (sentence-transformers, custom_code) |
| Parametros totales | 22,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens anunciados en tokenizer_config.json; 256 tokens usados en evaluacion (requiere truncation=True y max_length=256) |
| Tipos de cuantizacion | int4 con grupo de 16 pesos (g16); tambien existen variantes fp16 e int8/g16 del mismo modelo base |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Packed int4: model-int4-g16.bin (17,0 MB) + model-side-fp16.safetensors (69 kB) cargados con skillret_lowbit.py; revision fp16-compat con model.safetensors fp16 (45,4 MB) |
| Bits por peso (archivo completo) | 6,02 |
| Descarga por defecto (todos los archivos) | 17,8 MB |
| Pipeline | feature-extraction (embeddings de texto) |
| Libreria | sentence-transformers, necesita trust_remote_code=True |

## Arquitectura y entrenamiento

SKILLRET-Edge-22M es un bi-encoder BERT de 22,7 millones de parametros que produce embeddings independientes para consultas y documentos (descripciones de habilidades), de modo que la similitud coseno entre ambos vectores se usa para ordenar el catalogo. Se obtuvo por destilacion del modelo docente ThakiCloud/SKILLRET-Embedding-0.6B sobre el dataset ThakiCloud/SKILLRET, siguiendo la formulacion del paper de SkillRet. La model card referencia dos articulos en arXiv (2605.05726 y 2609.16391) y detalla que experimentos como la destilacion desde un docente de 8B o el hard-negative mining se probaron en fases previas y no se volvieron a verificar bajo el contrato de evaluacion actual; no se documenta RLHF ni DPO.

La innovacion practica es el empaquetado de bajo bit y su cargador: la cuantizacion int4 con grupo de 16 sobre la base de este checkpoint reduce el consumo a 17,0 MB en memoria (frente a 90,3 MB si se descomprime a fp32), con una perdida de 0,12 puntos porcentuales de NDCG@10 respecto a fp16 (t pareada de 1,15, diferencia no significativa) y concordancia coseno entre embeddings superior a 0,999999. El cargador admite dos modos de residencia, "packed" (17,0 MB de pesos, 22,0 ms por consulta) y "fp32" (90,3 MB, 7,83 ms por consulta), lo que permite intercambiar memoria por latencia.

## Capacidades

- Recuperacion de habilidades para agentes: ordena un catalogo de habilidades por relevancia ante una peticion en lenguaje natural (tarea principal, evaluada con NDCG@10).
- Generacion de embeddings de texto para busqueda densa y feature-extraction, compatible con el pipeline feature-extraction y con text-embeddings-inference.
- Ejecucion completamente en CPU y on-device, sin requisitos de GPU.
- Entrada solo en ingles.
- No es un modelo generativo: no produce texto, no soporta tool calling directo ni razonamiento multi-paso, aunque se integra como modulo de seleccion en pipelines de agentes.
- Entrada acotada a 256 tokens en el contrato de evaluacion, pese a que el tokenizador anuncie 512; los inputs mas largos deben truncarse explicitamente.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Seleccion de habilidades en agentes en produccion: el modelo recibe la peticion del usuario y el catalogo de habilidades disponibles y devuelve las K mas relevantes para que el orquestador las cargue; sus 17 MB y su ejecucion en CPU permiten desplegarlo en el mismo nodo que el agente sin coexistir con una GPU.
- Agentes en dispositivos de borde y escritorio: con 22 ms por consulta en Apple M4 Pro y 5,745 ms por elemento en lotes de 32 documentos, es viable en portatiles, equipos de desarrollo y entornos sin acelerador.
- Enrutamiento de peticiones a herramientas internas: indexando las descripciones de las herramientas de una empresa (APIs, scripts, skills de dominio) se obtiene un buscador de herramientas de bajo coste que se actualiza reindexando solo el catalogo, sin reentrenar.
- Sistemas RAG de bajo presupuesto: como encoder de recuperacion para corpus pequenos o medianos en ingles donde el coste de almacenamiento de vectores y de inferencia en CPU es el factor limitante.
- Filtrado previo en pipelines multi-etapa: uso como primera etapa de recuperacion a gran escala para reducir candidatos antes de un re-ranker mayor, aprovechando su coste minimo (17,0 MB en memoria y 6,02 bits por peso).
- Servicios de embeddings compatibles con text-embeddings-inference: con trust_remote_code=True puede servirse mediante TEI o la libreria sentence-transformers para exponer un endpoint de embeddings en un contenedor ligero.
- Categorizacion y deduplicacion de catalogos: por similitud coseno entre embeddings se pueden agrupar o detectar habilidades redundantes dentro de un catalogo.

## Benchmarks y rendimiento

Evaluacion sobre el split de test publico de ThakiCloud/SKILLRET (4.392 consultas y 6.006 habilidades), metrica principal NDCG@10:

| Variante | Tamano en disco | NDCG@10 | Respecto al docente |
|---|---|---|---|
| SKILLRET-Embedding-0.6B (docente) | 1191,6 MB | 78,48 | — |
| fp16 | 45,4 MB | 75,26 ± 0,45 | 95,9% |
| int8 / g16 | 28,4 MB | 75,27 ± 0,45 | 95,9% |
| int4 / g16 (este modelo) | 17,0 MB | 75,14 ± 0,45 | 95,7% |
| int3 / g16 | 14,2 MB | 73,82 ± 0,46 | 94,1% |
| base sin entrenar | 90,9 MB | 50,07 ± 0,58 | 63,8% |

La diferencia entre int4/g16 y fp16 es de 0,12 puntos porcentuales, con una t pareada de 1,15, es decir, no significativa. Correccion de septiembre de 2026: las versiones anteriores de la model card citaban 80,82 NDCG@10 para el docente; reevaluado bajo el contrato canonico de prefijos de consulta y la revision a050ad2 del dataset, el valor correcto es 78,48.

Latencia y memoria en CPU (Apple M4 Pro, PyTorch 2.12.0, 4 hilos, proceso limpio por configuracion; la mediana de latencia por consulta se toma sobre 50 consultas del test y la de lote sobre 32 documentos):

| Modo de carga | Pesos en memoria | Incremento de RSS tras carga | Pico de RSS | 1 consulta p50 | Lote de 32 por elemento |
|---|---|---|---|---|---|
| skillret_lowbit, resident="packed" | 17,0 MB | 53,6 MB | 774,7 MB | 22,0 ms | 5,745 ms |
| skillret_lowbit, resident="fp32" | 90,3 MB | 289,8 MB | 834,8 MB | 7,83 ms | 4,794 ms |
| sentence-transformers + trust_remote_code (packed) | 17,0 MB | 45,0 MB | 766,5 MB | 23,34 ms | 5,798 ms |

## Requisitos de hardware

- VRAM: no requiere GPU; los pesos empaquetados son 17,0 MB y el pico de RSS medido en CPU es de 774,7 MB con el modo packed (el runtime de Python y PyTorch suma unos 202 MB no contabilizados en el incremento de RSS).
- GPU recomendadas: no aplica, el caso de uso es CPU; en GPU puede cargarse sin ninguna optimizacion especial por su tamano.
- Cabe en cualquier GPU de consumo y tambien en CPU; no hay umbral de VRAM relevante.
- Opciones de despliegue: sentence-transformers con trust_remote_code=True, el cargador propio skillret_lowbit (modos packed y fp32) y text-embeddings-inference; transformers.AutoModel.from_pretrained no funciona sobre la raiz actual al no haber archivos en formato transformers.
- Latencia y throughput: 22,0 ms por consulta (p50) en modo packed y 7,83 ms en modo fp32 sobre M4 Pro con 4 hilos; 5,745 ms por elemento en lotes de 32 documentos (packed) y 4,794 ms (fp32).
- Para mantener el comportamiento antiguo hay que fijar la revision fp16-compat (descarga de 46,2 MB, calidad identica).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKILLRET-Edge-22M-int4 | 22,7 M | 256 tokens en evaluacion (512 anunciados) | NDCG@10 75,14; 17,8 MB de descarga | Apache 2.0 | Hugging Face, requiere trust_remote_code |
| SKILLRET-Edge-22M (base, fp16) | 22,7 M | 256 tokens en evaluacion | NDCG@10 75,26; 45,4 MB en disco | Apache 2.0 | Hugging Face (revision fp16-compat) |
| SKILLRET-Embedding-0.6B (docente) | no disponible | no disponible | NDCG@10 78,48; 1191,6 MB en disco | no disponible | Hugging Face |
| Otros bi-encoders BERT de ~22 M para recuperacion | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos externos de la misma categoria no esta respaldada por datos de benchmark en la informacion disponible.

## Limitaciones y advertencias

- Modelo no generativo: solo produce embeddings; no responde preguntas ni ejecuta tareas, su utilidad depende de un sistema de recuperacion externo.
- Solo ingles: el tag de idioma del repositorio es en y no se documenta soporte multilingue.
- Contrato de longitud de entrada: la evaluacion usa max_length=256 con truncation=True, aunque tokenizer_config.json anuncie 512; no aplicar este truncado altera los embeddings de entradas largas.
- Ruptura de compatibilidad: desde diciembre de 2026 la raiz solo contiene pesos empaquetados; sin trust_remote_code=True la carga lanza ModuleNotFoundError y AutoModel.from_pretrained lanza OSError. Para el comportamiento anterior hay que fijar la revision fp16-compat.
- Codigo con dependencia de modulo custom (custom_code): supone ejecutar codigo del autor al cargar el modelo, lo que exige confianza en el repositorio en entornos de produccion.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero la seleccion de habilidades puede fallar si las descripciones del catalogo estan mal redactadas o fuera de dominio; el NDCG@10 de 75,14 implica un margen de error en la ordenacion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- El pico de RSS medido (774,7 MB) es notablemente mayor que el peso del modelo, por la inicializacion del runtime de PyTorch; en entornos con memoria muy ajustada debe considerarse ese pico, no los 17 MB de pesos.
- Las cifras de latencia proceden de una unica configuracion de hardware (Apple M4 Pro, 4 hilos) y no hay mediciones publicadas en x86 ni en GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/SKILLRET-Edge-22M-int4
- Modelo base: https://huggingface.co/ThakiCloud/SKILLRET-Edge-22M
- Modelo docente: https://huggingface.co/ThakiCloud/SKILLRET-Embedding-0.6B
- Dataset: https://huggingface.co/datasets/ThakiCloud/SKILLRET
- Blog tecnico (ingles): https://thakicloud.com/tech-blog/en/llmops/skillret-small-family-cpu-skill-retrieval/
- Blog tecnico (coreano): https://thakicloud.com/tech-blog/ko/llmops/skillret-small-family-cpu-skill-retrieval/
- Articulos referenciados: arXiv 2605.05726 y arXiv 2609.16391 (sin URL directa en la informacion disponible)
