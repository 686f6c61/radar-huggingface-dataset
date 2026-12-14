# taronaeo/Granite-Vision-5.0-4B-BE-GGUF

## Resumen

Granite-Vision-5.0-4B-BE-GGUF es una cuantizacion en formato GGUF del modelo vision-lenguaje Granite Vision 5.0 4B de IBM, publicada por el usuario taronaeo. La particularidad de esta build es que los pesos han sido convertidos a big-endian (byte-swapped) para poder ejecutarse en sistemas IBM Z (z15, z16, z17) y LinuxONE, arquitecturas s390x que no pueden consumir directamente los GGUF habituales de llama.cpp. Se distribuye ademas el proyector multimodal (mmproj) en F16, imprescindible para el procesamiento de imagenes.

El modelo base es un VLM compacto de aproximadamente 3.400 millones de parametros orientado a la comprension de documentos visuales: extraccion de datos de graficos, conversion de tablas complejas a formatos estructurados, captura de campos clave-valor en formularios y facturas, y descripcion de figuras y diagramas. Esta disenado para complementar conversores como Docling, enriqueciendo el resultado del parseo de pagina con la informacion contenida en los elementos visuales complejos.

La relevancia de esta publicacion es doble: por un lado, ofrece una via para ejecutar un VLM de documentos en hardware mainframe IBM, un nicho practicamente desatendido; por otro, la licencia Apache 2.0 y la disponibilidad de cuantizaciones desde Q2_K (1,3 GB) hasta BF16 (6,3 GB) facilitan su despliegue tanto en entornos de servidor como en estaciones de trabajo convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (modelo base Granite Vision 5.0 4B) |
| Parametros totales | 3.402.836.480 (aprox. 3,4 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_0, Q5_1, Q5_K_S, Q5_K_M, Q6_K, Q8_0, BF16; proyector multimodal mmproj-F16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF big-endian (byte-swapped para s390x); mmproj en GGUF F16 |

## Arquitectura y entrenamiento

El modelo base Granite Vision 5.0 4B sigue la estela de la familia Granite de IBM para comprension visual de documentos. La model card del repositorio cuantizado no detalla la arquitectura interna (tipo de encoder visual, numero de capas, dimension oculta) ni el volumen o composicion de los datos de entrenamiento; esta informacion corresponderia a la model card del modelo original. El dataset referenciado en los metadatos es ibm-granite/ChartNet, lo que sugiere un enfasis en comprension de graficos. Tampoco se documentan en la informacion disponible las etapas de alineacion (RLHF, DPO) ni innovaciones como decodificacion especulativa.

La contribucion tecnica concreta de esta publicacion es la conversion a big-endian de todos los tensores, incluido el proyector multimodal, para que llama.cpp pueda ejecutarse en procesadores s390x de IBM Z y LinuxONE. Se proporciona una guia de compilacion especifica para s390x en el repositorio de llama.cpp. No se dispone de informacion sobre el proceso de cuantizacion mas alla de los metodos y tamanos listados.

## Capacidades

- Comprension de imagenes y documentos: entrada image-text-to-text para responder preguntas sobre el contenido visual.
- Extraccion de datos de graficos (chart understanding): lectura de series, ejes y valores a partir de imagenes de graficos.
- Conversion de tablas complejas a formatos estructurados.
- Extraccion de pares clave-valor (KVP) en formularios y facturas.
- Descripcion de figuras, diagramas e imagenes.
- Integracion con pipelines de conversion de documentos (Docling) como enriquecedor de elementos visuales.
- Capacidades conversacionales multi-turno (tag conversational).
- Soporte multilingue en 12 idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino.
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de graficos en informes financieros: el modelo recibe la imagen de un grafico de barras o lineas y devuelve los valores y categorias en formato estructurado, lo que permite automatizar la digitalizacion de informes periodicos sin intervencion manual.
- Conversion de tablas de PDF a CSV o JSON: en combinacion con Docling, que parsea la pagina, Granite Vision se encarga de las tablas visualmente complejas (celdas combinadas, cabeceras anidadas) y devuelve una representacion estructurada.
- Procesamiento de facturas y formularios: extraccion de campos clave-valor (importes, fechas, identificadores fiscales) a partir de la imagen del documento, adecuado para pipelines de contabilidad automatizada.
- Enriquecimiento de repositorios documentales: descripcion automatica de figuras y diagramas tecnicos para mejorar la buscabilidad y generar metadatos alt-text en bibliotecas digitales.
- Despliegue en mainframe IBM Z: organizaciones con cargas reguladas en z15, z16 o z17 pueden ejecutar el modelo on-premise en la misma plataforma que aloja sus datos, evitando la exportacion de documentos sensibles a servicios externos.
- Digitalizacion de documentacion cientifica: extraccion de resultados de graficos y tablas en articulos para construir bases de datos de resultados experimentales.
- Asistencia en entornos con recursos limitados: con cuantizaciones Q4_K_M de 2,0 GB, puede ejecutarse en estaciones de trabajo modestas o contenedores con poca memoria para tareas de OCR enriquecido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye tablas comparativas de MMLU, HumanEval, GSM8K ni metricas especificas de comprension documental (DocVQA, ChartQA, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB (Q2_K), 2,0 GB (Q4_K_M), 2,6 GB (Q6_K), 3,4 GB (Q8_0) y 6,3 GB (BF16) para los pesos del modelo, mas 1,1 GB del proyector multimodal mmproj-F16 y el espacio de cache KV.
- GPUs recomendadas: cualquier GPU consumer con 6-8 GB de VRAM es suficiente para cuantizaciones Q4_K_M o superiores; para BF16 se recomienda 12 GB o mas. En entornos de servidor, A100, H100 o L40S ofrecen margen sobrado.
- Compatibilidad con GPU consumer: si, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares; las cuantizaciones Q2_K a Q4_K_M caben incluso en GPUs de 4-6 GB.
- Hardware mainframe: disenado especificamente para IBM Z (z15, z16, z17) y LinuxONE con arquitectura s390x; requiere compilar llama.cpp con el soporte big-endian descrito en la guia oficial.
- Opciones de despliegue: llama.cpp (llama-server, con soporte de descarga directa via `-hf`), y por extension cualquier frontend compatible con GGUF como Ollama o LM Studio en plataformas little-endian; en s390x, la via documentada es llama.cpp compilado para big-endian.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Granite-Vision-5.0-4B-BE-GGUF (este) | 3,4 B | no disponible | Apache 2.0 | GGUF big-endian | Unica build orientada a s390x; cuantizaciones de 1,3 a 6,3 GB |
| ibm-granite/granite-vision-5.0-4b | 3,4 B | no disponible | Apache 2.0 | safetensors | Modelo original little-endian, referencia para GPUs convencionales |
| ibm-granite/granite-docling-v2-2b | 2 B | no disponible | no disponible | no disponible | Conversor de paginas completas (texto, layout, orden de lectura, formulas, tablas); complementario, no sustituto |
| ibm-granite/granite-embedding-748m-vision-r2 | 748 M | no disponible | no disponible | no disponible | Modelo de embedding vision para busqueda multimodal; otra pieza del ecosistema documental de IBM |

## Limitaciones y advertencias

- La informacion disponible no documenta sesgos conocidos del modelo base; al tratarse de un VLM entrenado principalmente con documentos, puede presentar sesgos derivados de la composicion del corpus (idiomas, tipos de documento, dominios).
- Riesgo de alucinacion en la extraccion de valores numericos o campos de formularios: conviene validar la salida con reglas de negocio o esquemas antes de usarla en produccion.
- La longitud de contexto no esta documentada en esta ficha; para documentos de muchas paginas habra que trocear o consultar la model card original.
- Aunque soporta 12 idiomas, el rendimiento puede degradarse en idiomas distintos del ingles, especialmente en tareas de extraccion precisa.
- Esta build concreta es big-endian: no funcionara en GPUs o CPUs x86/ARM convencionales. Para esos entornos debe usarse el modelo original o una cuantizacion little-endian.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del proceso de cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base y de los datasets de entrenamiento (ChartNet) por si imponen restricciones adicionales.
- El modelo esta pensado como complemento de un conversor de documentos, no como sustituto: la calidad final depende del parseo previo de la pagina.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/taronaeo/Granite-Vision-5.0-4B-BE-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Organizacion IBM Granite: https://huggingface.co/ibm-granite
- Granite Docling v2 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Granite Docling v2 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Granite Embedding Vision: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Guia de compilacion para s390x en llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/build-s390x.md
- Docling: https://github.com/docling-project/docling
