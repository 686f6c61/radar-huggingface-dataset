# xxhama/bert-base-uncased-webattack

## Resumen

bert-base-uncased-webattack es un clasificador de texto especializado en la deteccion de payloads de ataque web, desarrollado por el usuario xxhama y publicado en Hugging Face. Se trata de un fine-tuning de google-bert/bert-base-uncased, el encoder BERT original de 110 millones de parametros, adaptado para etiquetar valores de peticiones HTTP en cinco categorias: benign, sqli (inyeccion SQL), xss (cross-site scripting), cmdi (inyeccion de comandos) y path_traversal (travesia de rutas). El modelo resuelve el problema de triaje rapido de entradas sospechosas en aplicaciones web, actuando como senal complementaria a un WAF basado en reglas.

La relevancia del modelo reside en su enfoque practico: en lugar de intentar sustituir un WAF, se posiciona como una capa adicional de deteccion que puede integrarse en Elasticsearch mediante eland, lo que facilita su despliegue en pipelines de observabilidad y seguridad ya existentes. Con 109.486.085 parametros y un repositorio de 0,4 GB, es lo bastante ligero para ejecutarse en CPU o GPUs de consumo, y su licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

El modelo esta entrenado exclusivamente en ingles y su ventana efectiva de analisis es de 512 tokens, con un maximo de 256 tokens durante el entrenamiento. No es un modelo generativo ni un LLM: es un clasificador discriminativo que devuelve una de cinco etiquetas para una entrada dada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion) |
| Parametros totales | 109.486.085 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entrenado con maximo de 256 tokens) |
| Tipos de cuantizacion | no disponible (compatible con cuantizacion estandar de transformers, pero no se documentan variantes) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Etiquetas de salida | benign, sqli, xss, cmdi, path_traversal |
| Tamano del repositorio | 0,4 GB |
| Libreria | transformers |
| Pipeline | text-classification |
| Modelo base | google-bert/bert-base-uncased |

## Arquitectura y entrenamiento

El modelo es un BERT base estandar (transformer encoder bidireccional con 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion) al que se le ha anadido una cabeza de clasificacion de secuencia para cinco clases. No incorpora innovaciones arquitectonicas propias; la aportacion esta en el dataset y en el proceso de generacion de datos de entrenamiento.

El entrenamiento se realizo sobre aproximadamente 632.000 filas (587.000 para entrenamiento), construidas mediante scripts a partir de fuentes publicas: URLs y texto de FineWeb (ODC-By), HTML de WebSight (CC-BY-4.0), comandos de tldr-pages (CC-BY-4.0), datos de synthetic_text_to_sql (Apache-2.0) y sql-create-context (CC-BY-4.0). Los payloads de ataque provienen de PayloadsAllTheThings y SecLists (ambos MIT), expandidos con payloads generados y colocados en peticiones realistas. Se entrenaron 2 epocas con learning rate 2e-5, batch size 64 y longitud maxima de 256 tokens. No se documenta uso de RLHF ni DPO, algo esperable en un clasificador discriminativo.

## Capacidades

- Clasificacion de valores de peticion HTTP en cinco categorias: benign, sqli, xss, cmdi y path_traversal.
- Deteccion de inyeccion SQL, incluidos payloads con funciones de tiempo (pg_sleep) y tautologias (1=1).
- Deteccion de XSS: etiquetas script, manejadores de eventos y enlaces javascript:.
- Deteccion de inyeccion de comandos mediante separadores (;, |, &&, backticks, $()) y llamadas de ejecucion de codigo.
- Deteccion de travesia de rutas: escapes con ../, ficheros sensibles o expuestos y wrappers de inclusion de ficheros.
- Acepta entrada URL-encoded o decodificada.
- Integracion con Elasticsearch mediante eland (importacion como modelo de text_classification).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido; es un clasificador puro.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Triaje previo a un WAF: el modelo clasifica cada valor de parametro, query string o ruta antes de que llegue a las reglas, permitiendo priorizar alertas y reducir el ruido de falsos positivos en paneles de seguridad.
- Monitorizacion de logs en Elasticsearch: mediante eland_import_hub_model se importa el modelo como tarea de text_classification y se aplica a campos de logs indexados, generando etiquetas de ataque sobre trafico historico para analisis forense.
- Deteccion de inyeccion SQL en APIs: clasificar parametros de entrada de endpoints REST antes de que lleguen a la capa de base de datos, como senal adicional a la validacion de esquemas.
- Proteccion de formularios web: clasificar cuerpos de formulario cortos (URL-encoded o decodificados) para detectar intentos de XSS o inyeccion de comandos en tiempo casi real, dado el bajo coste de inferencia del modelo.
- Analisis de rutas y ficheros: detectar intentos de path traversal en peticiones a servidores de ficheros estaticos o endpoints de descarga, complementando reglas de normalizacion de rutas.
- Enriquecimiento de datasets de seguridad: usar el modelo para etiquetar automaticamente grandes volumenes de trafico web y construir corpus etiquetados para entrenar o evaluar otros sistemas de deteccion.
- Filtrado en pipelines CI/CD de seguridad: ejecutar el clasificador sobre payloads de pruebas de penetracion o sobre entradas de fuzzing para verificar que las defensas de la aplicacion responden correctamente.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes:

| Prueba | Filas | Resultado |
|---|---|---|
| Conjunto de test escrito a mano, bloqueado antes de construir los datos de entrenamiento | 400 | 100% de recall en cada clase de ataque (50 filas por clase), 2 falsos positivos en 200 filas benignas |
| Conjuntos previos de inyeccion SQL escritos a mano | 186 | 100% de recall (99 filas), 5 falsos positivos en 87 filas benignas |
| Familias de ataque excluidas del entrenamiento | 759 | al menos 98,9% de recall por clase |
| URLs y texto web de FineWeb no usados en entrenamiento | 40.000 | 13 marcados (0,03%) |
| Query strings de esas URLs | 2.520 | 9 marcados (0,36%) |

El propio autor advierte que los conjuntos escritos a mano fueron redactados por la misma persona que construyo los generadores de datos, por lo que el rendimiento en trafico real sera inferior. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un clasificador de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (109 millones de parametros, ~0,44 GB de pesos); en fp16 o int8 se reduce a la mitad o menos.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en una RTX 3060, RTX 4090, A100 o H100, aunque no necesita ninguna de ellas.
- Cabe en GPU de consumo y tambien en CPU: es viable ejecutarlo en CPU para volúmenes moderados de peticiones.
- Opciones de despliegue: transformers, Text Embeddings Inference (TEI, etiqueta text-embeddings-inference), Elasticsearch via eland, y cualquier runtime compatible con safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por peticion en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xxhama/bert-base-uncased-webattack | 109,5 M | 512 tokens | Clasificacion de ataques web (5 clases) | Apache-2.0 | Hugging Face |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Modelo base generico (MLM, NSP) | Apache-2.0 | Hugging Face |
| Modelos WAF basados en reglas (ModSecurity CRS) | no aplica | no aplica | Deteccion por reglas | Apache-2.0 / GPL | Ampliamente desplegado |

No se dispone de informacion sobre otros clasificadores fine-tuned comparables de la misma categoria en la informacion proporcionada. La comparacion con modelos genericos de la misma talla no es significativa porque la tarea es distinta.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena con datos sinteticos y fuentes publicas; puede sobrerrepresentar patrones de PayloadsAllTheThings y SecLists y fallar ante tecnicas novedosas no presentes en esas fuentes.
- Riesgo de falsos positivos: SELECT pg_sleep(0.1), 1=1 dentro de una cadena y AND 1 = 1 se marcan como sqli incluso en SQL normal; cadenas de version con forma de IP (app.min.js?ver=1.8.2.1) pueden marcarse como cmdi; peticiones a ficheros de backup (index.php.bac, profile.php.orig) se marcan como path_traversal; una comilla o punto y coma suelto en una ruta suele marcarse como cmdi.
- Limitacion de contexto: el texto mas alla de 512 tokens no se procesa; un ataque colocado despues del token 512 se pierde salvo que se dividan los campos largos (la model card recomienda usar la opcion span del procesador de inferencia para campos largos).
- Fuera de alcance: template injection, XXE y SSRF no estan cubiertos y se excluyeron del entrenamiento.
- Solo ingles: no hay soporte documentado para otros idiomas.
- Advertencia de produccion: el propio autor indica que es una senal de triaje que debe usarse junto a un WAF o reglas, no como sustituto; debe validarse sobre los logs propios antes de alertar o bloquear.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las fuentes de datos tienen licencias propias (ODC-By, CC-BY-4.0, MIT, Apache-2.0) que conviene revisar si se redistribuye el modelo o los datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xxhama/bert-base-uncased-webattack
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset WebSight: https://huggingface.co/datasets/HuggingFaceM4/WebSight
- Dataset synthetic_text_to_sql: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Dataset sql-create-context: https://huggingface.co/datasets/b-mc2/sql-create-context
- PayloadsAllTheThings: https://github.com/swisskyrepo/PayloadsAllTheThings
- SecLists: https://github.com/danielmiessler/SecLists
- tldr-pages: https://github.com/tldr-pages/tldr
