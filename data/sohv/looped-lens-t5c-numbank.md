# sohv/looped-lens-t5c-numbank

## Resumen

`looped-lens-t5c-numbank` es una lente de recuperacion de palabras completas (un banco de centroides coseno) construida por el usuario sohv para el modelo `thinkingmachines/Inkling-2-Mini`, fijado a la revision `b85c3cfa615fc413cc9af3379f491b963f3b586a`. Se desarrollo para el NDIF Looped Lens Challenge, un reto de interpretabilidad orientado a modelos con capas recurrentes o "looped", donde una misma capa se ejecuta varias veces y el estado oculto se lee en distintas "visitas".

La lente lee un unico estado oculto en un sitio concreto (stream y visita) y devuelve las `k` palabras del banco mejor puntuadas como token ids del vocabulario. Todos los tokens del banco son palabras de un solo token. La variante es la coseno ("T5c") con el banco numerico no aritmetico ("numbank").

No es un modelo generativo: es un artefacto de interpretabilidad de 0,1 GB que contiene matrices de centroides y estadisticas de normalizacion, distribuido bajo licencia MIT. Su relevancia radica en que permite inspeccionar que conceptos representa el modelo en cada visita de capa sin necesidad de ejecutar el modelo completo en cada consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente de interpretabilidad (banco de centroides coseno), no es un modelo generativo |
| Parametros totales | No disponible (artefacto de 0,1 GB con matrices fp16 de 8703 x 2304 por grupo) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo objetivo Inkling-2-Mini) |
| Tipos de cuantizacion | No aplica (pesos en fp16 para centroides y fp32 para medias/desviaciones) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (`t5c_numbank.safetensors`) |

## Arquitectura y entrenamiento

El artefacto contiene tres grupos de matrices de centroides unitarios en fp16 de forma [8703, 2304]: `W.coda_out` (sitios `out` en visitas 42-46), `W.coda_moe` (sitios `moe` en visitas 42-46) y `W.loop_moe` (sitios `moe` en visitas 15, 16 y 23-28). Ademas incluye tensores `mean.<stream>.<visit>` y `std.<stream>.<visit>` en fp32 de forma [2304] para centrar y estandarizar cada sitio, y un tensor `word_token_ids` int32 [8703] que mapea cada fila de las matrices al token id correspondiente. No hay tensor de sesgo porque la puntuacion es un coseno puro.

Los centroides se construyeron a partir de 12.000 palabras de un solo token extraidas de datos publicos estructurados: Open English WordNet 2023, GeoNames, una lista de frecuencias de unigramas de Google Web, la lista de antonimos de synopedia, el modulo `calendar` de Python y los enteros 0-999. Cada centroide es la media del estado estandarizado sobre prompts con plantilla en los que la palabra debe calcularse y nunca se escribe (respuestas de un salto y puentes de dos saltos); solo se conservaron los prompts que el modelo respondio correctamente segun una compuerta top-1 barata. Los centroides numericos provienen exclusivamente de prompts no aritmeticos (recuento de letras, longitudes de listas, protones a partir de nombres de elementos, hechos de calendario, posicion alfabetica, lados de poligonos y palabras numericas escritas como digitos). Ninguna plantilla comparte un 4-grama de palabras con los prompts de WorkspaceBench. Las activaciones se recogieron con pasadas locales del checkpoint fijado en bf16, con una coincidencia mediana de coseno de al menos 0,997 respecto a NDIF.

El modelo objetivo tiene 48 visitas numeradas en orden de ejecucion: las capas 0-5 se ejecutan una vez (visitas 0-5), las capas 6-17 se ejecutan tres veces (visitas 6-41) y las capas 18-23 se ejecutan una vez (visitas 42-47). Los dos streams son `out` (`llm.layers[l].output`) y `moe` (`llm.layers[l].post_attention_layernorm.input`), ambos leidos en la ultima posicion del token, que es `<|message_model|>` en entradas de chat.

## Capacidades

- Recuperacion de palabras completas: dado un estado oculto en un sitio (stream, visita), devuelve las `k` palabras del banco mejor puntuadas como token ids, ordenadas de mejor a peor.
- Puntuacion por similitud coseno: estandariza el estado con la media y desviacion del sitio, lo normaliza y calcula el producto matricial contra los centroides.
- Cobertura de 18 sitios en tres grupos: `coda_out` (visitas 42-46), `coda_moe` (visitas 42-46) y `loop_moe` (visitas 15, 16 y 23-28).
- Banco numerico no aritmetico: los centroides de numeros se derivan de tareas no aritmeticas, lo que permite sondear representaciones numericas sin contaminacion de calculo.
- Etiquetado de capas para readouts: implementa las reglas del reto del 24 de noviembre (los sitios `moe` en visita v se etiquetan v; los `out` en visita v se etiquetan v+1 salvo las visitas 17, 29 y 47, que se etiquetan v), con la restriccion de que cada etiqueta aparezca una sola vez por pregunta.
- Implementacion de referencia en torch puro: una multiplicacion matricial por lectura.
- No dispone de generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues declaradas.

## Casos de uso

- Auditoria de representaciones internas en modelos con capas recurrentes: la lente permite leer que palabras estan representadas en cada visita de capa de Inkling-2-Mini sin ejecutar el modelo en cada consulta, lo que facilita estudiar como evoluciona la representacion a lo largo de las pasadas repetidas de las capas 6-17.
- Investigacion de interpretabilidad mecanicista: con 18 sitios cubriendo tanto la salida del bloque (`out`) como la entrada del MoE (`moe`), se pueden comparar representaciones entre streams y entre visitas para localizar donde se forma un concepto.
- Evaluacion de tareas de recuperacion de palabras en benchmarks de workspace: las plantillas estan disjuntas a nivel de 4-gramas respecto a WorkspaceBench, por lo que la lente sirve para medir generalizacion fuera de las plantillas de entrenamiento.
- Analisis de representaciones numericas: el banco "numbank" permite sondear si el modelo representa numeros a partir de tareas no aritmeticas (recuento de letras, protones, posiciones alfabeticas), util para estudiar la separacion entre representacion numerica y calculo.
- Validacion de reproducibilidad de activaciones: la coincidencia mediana de coseno de al menos 0,997 entre pasadas locales en bf16 y NDIF permite usar la lente como comprobacion de que las activaciones remotas son consistentes.
- Integracion en pipelines de analisis de modelos: al ser un safetensors de 0,1 GB con una funcion de referencia de pocas lineas en torch, se puede cargar en un notebook o script de analisis y aplicar sobre lotes de estados ocultos con un solo producto matricial por lectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto ocupa 0,1 GB en disco; en memoria, las tres matrices fp16 de 8703 x 2304 suman aproximadamente 120 MB, mas los tensores auxiliares fp32 e int32, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. En GPU, cualquier modelo con al menos 1 GB de VRAM es suficiente, incluidas RTX 3060, RTX 4090, A100 o H100.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: carga directa con la libreria `safetensors` y torch (implementacion de referencia incluida en la model card); en NDIF, moviendo cada tensor al dispositivo y dtype de la activacion con la que se encuentra. No es un modelo que se sirva con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card solo indica que la puntuacion completa es un producto matricial por lectura.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| looped-lens-t5c-numbank | Lente de interpretabilidad (banco de centroides coseno) | 0,1 GB en disco | No disponible | MIT | Hugging Face (sohv) |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otras lentes o artefactos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo, respuestas ni acciones; solo devuelve token ids de un banco cerrado de 8703 palabras de un solo token.
- Solo cubre palabras de un solo token: cualquier concepto que requiera varios tokens queda fuera del banco.
- Cobertura de sitios limitada a 18 sitios concretos (visitas 42-46 en `coda_out` y `coda_moe`, y visitas 15, 16 y 23-28 en `loop_moe`); no permite leer el resto de visitas del modelo.
- Dependencia de la revision exacta del checkpoint: la lente esta fijada a `b85c3cfa615fc413cc9af3379f491b963f3b586a` de `thinkingmachines/Inkling-2-Mini`; cambios en el modelo objetivo invalidan las estadisticas de normalizacion y los centroides.
- Restriccion de etiquetas en readouts: cada etiqueta de capa puede aparecer una sola vez por pregunta, lo que limita que sitios se pueden reportar simultaneamente.
- Los centroides numericos provienen solo de prompts no aritmeticos, por lo que no reflejan representaciones numericas asociadas a calculo.
- Las plantillas de entrenamiento estan disjuntas de WorkspaceBench a nivel de 4-gramas, lo que puede reducir el rendimiento en prompts con solapamiento lexico con las plantillas originales.
- No se distribuyen activaciones ni prompts en el repositorio, solo los tensores de la lente.
- Licencia MIT: permite uso comercial sin restricciones, pero el artefacto no tiene utilidad productiva fuera de tareas de interpretabilidad.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion porque el artefacto no genera contenido.

## Enlaces

- Hugging Face: https://huggingface.co/sohv/looped-lens-t5c-numbank
- Modelo objetivo: https://huggingface.co/thinkingmachines/Inkling-2-Mini (revision `b85c3cfa615fc413cc9af3379f491b963f3b586a`)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
