# turkishai/qwen3.5-0.8b-text2sql-tr

## Resumen

`turkishai/qwen3.5-0.8b-text2sql-tr` es un espejo (mirror) del modelo `enescobann/qwen3.5-0.8b-text2sql-tr`, un fine-tune de la familia Qwen 3.5 de 0,8 B orientado a la generacion de consultas SQL a partir de lenguaje natural en turco (texto-a-SQL). El modelo lo publica la organizacion `turkishai`, pero segun su propia model card no ha entrenado los pesos: los archivos son identicos a los de la version original y solo se anaden una ficha en turco, una imagen de portada y documentacion de una prueba manual.

La relevancia de este modelo radica en su tamano reducido: con 752.393.024 parametros (unos 0,75 B) y pesos en `safetensors`, puede ejecutarse en CPU o en GPUs de consumo, lo que lo hace atractivo para integrar un traductor de texto a SQL en aplicaciones locales de bases de datos turcas. El entrenamiento declarado usa los conjuntos de datos `AliBugra/TURSpider` (preguntas en turco sobre esquemas de bases de datos) y `seeklhy/SynSQL-2.5M` (corpus sintetico de texto-a-SQL), lo que explica su especializacion en este dominio.

La model card incluye un experimento cualitativo con una tabla ficticia `kitaplar (ad TEXT, yil INTEGER)` que comprueba si el modelo distingue entre "2020 sonrasi" (`yil > 2020`) y "2020 ve sonrasi" (`yil >= 2020`). El autor advierte que es una prueba puntual que no mide la tasa de acierto general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (`qwen3_5_text` de transformers); tipo transformer no especificado en detalle en la informacion proporcionada |
| Parametros totales | 752.393.024 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 1,5 GB |
| Modelo base | enescobann/qwen3.5-0.8b-text2sql-tr |
| Datasets de entrenamiento | AliBugra/TURSpider, seeklhy/SynSQL-2.5M |
| Fecha de creacion | 30 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Qwen 3.5 en su variante de 0,8 B para generacion de texto (`qwen3_5_text`). No se detalla en la informacion proporcionada el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea alguna innovacion concreta como atencion lineal o decodificacion especulativa; todo ello aparece como "no disponible".

Los datos de entrenamiento se indican a traves de los tags del repositorio: `AliBugra/TURSpider` (un conjunto de preguntas en turco emparejadas con consultas SQL sobre esquemas de bases de datos) y `seeklhy/SynSQL-2.5M` (un corpus sintetico de pares texto-SQL a gran escala). No se especifica el numero de tokens consumidos, la composicion exacta del dataset, ni si se aplico RLHF, DPO o alguna otra tecnica de alineacion. La model card indica que el modelo es un espejo del publicado por `enescobann` y que los pesos no fueron modificados, por lo que las decisiones de entrenamiento corresponden al autor original.

El detalle tecnico mas concreto disponible es de comportamiento: la model card describe que el modelo se probo con el modo de pensamiento desactivado, con una plantilla de chat de tipo conversacional, y con un limite de 96 tokens nuevos sin muestreo (greedy). En esa prueba genero correctamente `yil > 2020` para "despues de 2020" y `yil >= 2020` para "de 2020 en adelante".

## Capacidades

- Generacion de consultas SQL a partir de instrucciones en lenguaje natural en turco (texto-a-SQL).
- Generacion de texto de tipo conversacional con plantilla de chat, en formato de un solo turno o multi-turno (la model card menciona el mantenimiento del esquema en una segunda pregunta).
- Capacidad de razonamiento basico sobre condiciones y operadores SQL (por ejemplo, distinguir `>` de `>=` en clausulas `WHERE`).
- Presunto soporte de esquemas de bases de datos proporcionados en el prompt (la prueba de la model card introduce el `CREATE TABLE` en el mensaje y pide la consulta a continuacion).
- No se documenta soporte de tool calling, function calling, uso de agentes, modo de pensamiento activo, vision ni audio.
- No se documenta capacidad multilingue fuera del turco; el tag de idioma es unicamente `tr`.

## Casos de uso

- Asistente de consultas para bases de datos internas en turco: un empleado escribe "lista los libros publicados despues de 2020" y el modelo devuelve la clausula `WHERE` correspondiente, que se valida y ejecuta contra el esquema real. Es adecuado porque el modelo es pequeno (0,75 B) y puede desplegarse cerca de la base de datos sin salida a la nube.
- Generacion de SQL en entornos educativos o de prototipado: al caber en una GPU de consumo y en CPU, permite a desarrolladores turcos crear un playground local de texto-a-SQL sin coste de API.
- Integracion en un chatbot de consulta a un catalogo bibliotecario o de producto: el modelo recibe el esquema (`CREATE TABLE`) y la pregunta en turco, y produce la sentencia que el sistema ejecuta tras validacion sintactica.
- Traduccion de preguntas analiticas a consultas de agregacion: preguntas del tipo "cuantos registros por ano..." se traducen a `GROUP BY` y funciones de agregacion, siempre que el esquema se incluya en el prompt.
- Servicio de correccion o reformulacion de SQL: dado un esquema y una consulta mal formada o una pregunta ambigua sobre limites de fechas (como el ejemplo `>` frente a `>=`), el modelo puede proponer la condicion correcta.
- Generacion de pares pregunta-SQL para ampliar un dataset turco: al estar entrenado con TURSpider y SynSQL-2.5M, puede usarse como generador debil para pre- etiquetar nuevas consultas que luego se revisan manualmente.
- Asistencia de bajo coste integrada en un IDE o en una extension de base de datos: el modelo se ejecuta en CPU o en GPU pequenas, y responde en milisegundos a segundos segun el hardware, lo que permite completar el esquema con consultas frecuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una prueba cualitativa con dos ejemplos (una tabla ficticia `kitaplar` y dos preguntas sobre el ano 2020), y advierte explicitamente de que esa prueba no representa la tasa de acierto general. No se proporcionan datos de MMLU, HumanEval, GSM8K, Spider ni de evaluacion en TURSpider.

## Requisitos de hardware

- Con 752.393.024 parametros, los pesos en `safetensors` en precision nativa ocupan aproximadamente 1,5 GB (coincide con el tamano del repositorio en el Hub); en `float16`/`bfloat16` serian unos 1,5 GB de VRAM, y en `int8` o `int4` (si se cuantiza con herramientas externas) alrededor de 0,8 GB y 0,4 GB respectivamente. Estos valores son estimaciones calculadas a partir del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: por tamano, cabe en cualquier GPU moderna. En tarjetas de consumo como RTX 3060, RTX 4060 o RTX 4090 se puede cargar en `bfloat16` con margen amplio; en una RTX 4090 el modelo ocupa una fraccion minima de los 24 GB de VRAM. Tambien cabe en GPUs de centro de datos como A100 o H100, aunque no es su caso de uso natural.
- Tambien es ejecutable en CPU: la model card indica que las pruebas se hicieron "en el procesador" ("islemcide"), con 96 tokens nuevos como limite.
- Opciones de despliegue: al ser un modelo de `transformers` con pesos `safetensors` y plantilla de chat, es compatible con `transformers` (con `AutoModelForCausalLM`), y por formato tambien puede convertirse a GGUF para usarse en `llama.cpp`, `Ollama` o `LM Studio`. La model card no menciona configuraciones de vLLM, TGI ni SGLang.
- Latencia y throughput: no disponibles. El unico dato es que la prueba en CPU genero hasta 96 tokens por entrada sin muestreo, sin tiempos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| turkishai/qwen3.5-0.8b-text2sql-tr | 752 M | no disponible | texto-a-SQL en turco | Apache 2.0 | Hub (espejo) |
| enescobann/qwen3.5-0.8b-text2sql-tr | 752 M (identico) | no disponible | texto-a-SQL en turco | Apache 2.0 | Hub (original) |
| Modelos Qwen 3.5 de 0,8 B base | 752 M aprox. | no disponible | generacion de texto general | Apache 2.0 | Hub |
| Modelos texto-a-SQL multilingues tipo CodeLlama / SQLCoder | 7 B o superior | no disponible | texto-a-SQL | varia | Hub / uso comercial segun version |

La comparativa mas directa es con la version original `enescobann/qwen3.5-0.8b-text2sql-tr`: comparten los mismos pesos y, por tanto, el mismo rendimiento. Frente a modelos texto-a-SQL de 7 B o superior (SQLCoder, CodeLlama), este modelo es alrededor de un orden de magnitud menor, lo que reduce su precision en esquemas complejos pero permite ejecucion local en CPU y en GPUs de consumo. No se dispone de datos de benchmarks para hacer una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card advierte explicitamente de que la prueba con el ejemplo `kitaplar` no representa la tasa de acierto general del modelo; no hay evaluacion sistematica publicada.
- El modelo es un espejo: la organizacion `turkishai` no entrenado los pesos; cualquier problema de calidad, sesgo o licencia debe consultarse en la version original `enescobann/qwen3.5-0.8b-text2sql-tr`.
- Riesgo de alucinacion en SQL: con 96 tokens nuevos como limite, la model card senala que "este limite puede cortar la respuesta", lo que puede producir sentencias incompletas o truncadas. Ademas, en la prueba no se ejecuto la consulta contra una base de datos, solo se leyo la condicion.
- El modelo esta especializado en turco; no se documenta calidad en castellano, ingles ni otros idiomas, y el tag de idioma es unicamente `tr`.
- La generacion de SQL no valida la ejecucion: cualquier consulta producida debe revisarse sintacticamente y validarse contra el esquema antes de ejecutarse en produccion.
- La longitud de contexto no esta documentada; si el esquema de base de datos es grande, es posible que se supere la ventana efectiva del modelo.
- La licencia Apache 2.0 permite uso comercial y modificaciones, con obligacion de conservar el aviso de licencia y los avisos de atribucion. La model card indica que los conjuntos de datos (TURSpider, SynSQL-2.5M) tienen sus propias condiciones de uso, que deben revisarse por separado.
- No se documenta soporte de tool calling, function calling ni agentes: el modelo no deberia usarse en pipelines que dependan de esas capacidades.
- Al ser un espejo sin cambios, las posibles inconsistencias entre la ficha y los pesos originales deben contrastarse con el repositorio de `enescobann`.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/turkishai/qwen3.5-0.8b-text2sql-tr
- Modelo original: https://huggingface.co/enescobann/qwen3.5-0.8b-text2sql-tr
- Revision original referenciada en la ficha: https://huggingface.co/enescobann/qwen3.5-0.8b-text2sql-tr/tree/6324fbeabc9cbe5a7c92a07cc95724576471c6b7
- README original: https://huggingface.co/enescobann/qwen3.5-0.8b-text2sql-tr/blob/6324fbeabc9cbe5a7c92a07cc95724576471c6b7/README.md
- Licencia: https://huggingface.co/turkishai/qwen3.5-0.8b-text2sql-tr/blob/main/LICENSE
- Dataset TURSpider: https://huggingface.co/datasets/AliBugra/TURSpider
- Dataset SynSQL-2.5M: https://huggingface.co/datasets/seeklhy/SynSQL-2.5M
- Tarjeta web del modelo: https://turkishai-blog.static.hf.space/kartlar/qwen3-5-0-8b-text2sql-tr.html
- Articulo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-arac-secimi.html
- Indice de modelos: https://turkishai-blog.static.hf.space/modeller.html
- Documentos de la prueba (en el repositorio): `deneme.json`, `SOURCE.txt`, `KAYNAK.json`
