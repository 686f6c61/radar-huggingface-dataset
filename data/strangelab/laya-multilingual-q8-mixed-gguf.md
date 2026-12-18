# strangelab/Laya-Multilingual-Q8-mixed-GGUF

## Resumen

Laya-Multilingual-Q8-mixed-GGUF es una cuantizacion en formato GGUF del modelo convaiinnovations/laya-multilingual, publicada por el usuario strangelab. Se trata de un modelo de clasificacion de texto y enrutamiento de intenciones (intent classification / decision model) multilingue, con 321.710.593 parametros y un unico archivo de pesos de aproximadamente 283 MB en su variante mixta Q8_0 / Q5_K. Su proposito principal es servir como clasificador ligero de decisiones en pipelines de enrutamiento multilingue, ejecutable con llama.cpp y Ollama en hardware de consumo.

La relevancia de esta publicacion radica en que ofrece una alternativa cuantizada y compacta (menos de 300 MB) de un modelo de clasificacion multilingue, con evaluaciones declaradas sobre el dataset AmazonScience/massive en nueve idiomas (en, es, de, ja, ar, hi, fr, pt, tr) y nueve intenciones de programacion de citas. El autor compara tres variantes (F16, Q8_0 integrado y mezcla Q8_0/Q5_K) en precision, error de Brier y tamano de archivo, lo que permite evaluar el compromiso entre calidad y huella de memoria.

El modelo esta pensado para tareas de extraccion y decision estructurada (seleccion entre opciones, clasificacion de accion y objeto), no para generacion libre de texto. Su licencia Apache 2.0 y su compatibilidad con endpoints facilitan su integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base convaiinnovations/laya-multilingual; no se detalla en la informacion proporcionada) |
| Parametros totales | 321.710.593 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixto Q8_0 / Q5_K; variantes integradas Q8_0 y F16 |
| Idiomas soportados | multilingual, en, es, de, ja, ar, hi, fr, pt, tr |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |
| Tamano del archivo | 283.138.496 bytes (mixto Q8_0/Q5_K); 356.866.496 bytes (Q8_0 integrado); 658.414.048 bytes (F16 integrado) |
| Pipeline | text-classification |
| Modelo base | convaiinnovations/laya-multilingual |
| Descargas | 370 |
| Likes | 0 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base convaiinnovations/laya-multilingual en la documentacion proporcionada. Los metadatos indican que se trata de un modelo de 321,7 millones de parametros orientado a clasificacion de texto y extraccion de caracteristicas (feature-extraction), con capacidad de decision entre opciones (decision-model) y enrutamiento multilingue. No se especifica si emplea un transformer estandar, una arquitectura MoE u otra variante, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO.

La innovacion destacable de esta publicacion concreta es la cuantizacion mixta Q8_0 / Q5_K, que reduce el archivo a 283 MB frente a los 357 MB del Q8_0 integrado y los 658 MB del F16, manteniendo un rendimiento declarado muy cercano. El autor evalua el modelo con llama.cpp b13171 sobre Apple M4, lo que indica que el objetivo de despliegue es la inferencia local en hardware de consumo.

## Capacidades

- Clasificacion de texto multilingue en nueve idiomas (en, es, de, ja, ar, hi, fr, pt, tr).
- Enrutamiento de intenciones (intent classification) y seleccion entre opciones (decision model).
- Extraccion de caracteristicas (feature-extraction) y probabilidades por clase, evaluadas mediante el error de Brier.
- Clasificacion de acciones y objetos en tareas estructuradas (metricas action y object reportadas).
- Ejecucion local mediante llama.cpp y Ollama, con compatibilidad de endpoints.
- No se indica soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- No es un modelo generativo de texto libre; su uso previsto es la clasificacion y la decision.

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: el modelo clasifica la intencion del usuario entre un conjunto predefinido (por ejemplo, nueve intenciones de programacion de citas) en nueve idiomas, con una latencia mediana declarada de 23,79 ms por pregunta en Apple M4, lo que lo hace apto para decisiones en linea.
- Clasificacion multilingue en atencion al cliente: permite despachar tickets o consultas a la cola adecuada segun el idioma y la intencion detectada, sin necesidad de modelos generativos de mayor tamano.
- Extraccion estructurada de campos (objeto y accion): en formularios o dialogos, el modelo selecciona la accion y el objeto relevantes con metricas declaradas de acierto de accion y objeto, util para prellenar campos de un sistema de reservas.
- Filtrado previo en pipelines de RAG o busqueda: al ser un modelo de 283 MB, puede actuar como primera etapa de clasificacion para decidir que subconjunto de documentos o herramientas consultar.
- Despliegue en dispositivos de borde: su tamano reducido y su formato GGUF permiten ejecutarlo en portatiles y equipos con Apple Silicon o GPUs de consumo, sin depender de la nube.
- Evaluacion de calidad de cuantizaciones: el propio autor lo emplea para comparar F16, Q8_0 y la mezcla Q8_0/Q5_K en precision y error de Brier, util para equipos que necesitan decidir el compromiso entre tamano y exactitud.
- Moderacion o etiquetado por lotes: clasificacion de grandes volumenes de texto en varios idiomas con un coste de memoria bajo.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor en el model-index de la model card (no verificados). Se evaluan sobre AmazonScience/massive, con llama.cpp b13171 en Apple M4.

| Conjunto | Metrica | Mezcla Q8_0/Q5_K | Q8_0 integrado | F16 integrado |
|---|---|---|---|---|
| Seis locales iniciales, nueve intenciones (810 casos) | Aciertos | 412 | 405 | 407 |
| Seis locales iniciales, nueve intenciones (810 casos) | Error de Brier | 0,641787 | 0,642681 | 0,640865 |
| Seis locales iniciales, nueve intenciones | Tamano (bytes) | 283.138.496 | 356.866.496 | 658.414.048 |
| Tres locales de confirmacion, nueve intenciones (405 casos) | Aciertos | 224 | 223 | 226 |
| Tres locales de confirmacion, nueve intenciones (405 casos) | Error de Brier | 0,584504 | 0,582428 | 0,576497 |
| Primeros 135 IDs compartidos en nueve locales (1215 casos) | Eleccion unica correcta | 636 | 628 | no disponible |
| Primeros 135 IDs compartidos en nueve locales (1215 casos) | Ambas elecciones correctas | 773 | 776 | no disponible |
| Primeros 135 IDs compartidos en nueve locales (1215 casos) | Feature correcto | 1030 | 1034 | no disponible |
| Primeros 135 IDs compartidos en nueve locales (1215 casos) | Accion correcta | 911 | 909 | no disponible |
| Primeros 135 IDs compartidos en nueve locales (1215 casos) | Latencia mediana, pregunta unica (ms) | 23,79 | 23,66 | no disponible |
| Primeros 135 IDs compartidos en nueve locales (1215 casos) | Latencia mediana, par de preguntas (ms) | 33,64 | 35,12 | no disponible |
| 54 IDs adicionales compartidos en nueve locales (486 casos) | Eleccion unica correcta | 235 | 236 | no disponible |
| 54 IDs adicionales compartidos en nueve locales (486 casos) | Ambas elecciones correctas | 284 | 284 | no disponible |
| 54 IDs adicionales compartidos en nueve locales (486 casos) | Feature correcto | 416 | 413 | no disponible |
| 54 IDs adicionales compartidos en nueve locales (486 casos) | Accion correcta | 328 | 331 | no disponible |
| 54 IDs adicionales compartidos en nueve locales (486 casos) | Latencia mediana, pregunta unica (ms) | 25,3 | 25,2 | no disponible |
| 54 IDs adicionales compartidos en nueve locales (486 casos) | Latencia mediana, par de preguntas (ms) | 34,39 | 34,13 | no disponible |

Ademas, el autor declara coincidencia entre variantes: 783 de 810 elecciones coinciden entre la mezcla y el Q8_0 integrado, y 778 de 810 entre la mezcla y el F16 en el primer conjunto; 391 de 405 y 388 de 405 en el conjunto de confirmacion. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las variantes (283 MB para la mezcla Q8_0/Q5_K, 357 MB para Q8_0, 658 MB para F16), mas el overhead del runtime de llama.cpp.
- GPU recomendadas: no se especifican; el autor evalua en Apple M4 (Apple Silicon). Por tamano, cabe en cualquier GPU de consumo con al menos 1 GB de VRAM libre, incluidas GTX 1650, RTX 3060, RTX 4090, asi como en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna y en CPU.
- Opciones de despliegue: llama.cpp (probado con b13171), Ollama (mencionado en la model card, con una evaluacion en Ollama 0.40.22 sobre Apple M4), y endpoints compatibles.
- Latencia y throughput estimados: latencia mediana declarada de 23,79 ms (mezcla) y 23,66 ms (Q8_0) por pregunta unica, y 33,64 ms / 35,12 ms por par de preguntas en Apple M4. No se proporciona throughput en tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card solo compara las tres variantes del propio modelo (F16, Q8_0 integrado y mezcla Q8_0/Q5_K), cuyos datos figuran en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento declarado |
|---|---|---|---|---|---|
| Laya-Multilingual-Q8-mixed-GGUF | 321.710.593 | no disponible | apache-2.0 | GGUF mixto Q8_0/Q5_K | 412/810 aciertos en massive (seis locales) |
| Laya-Multilingual Q8_0 integrado | 321.710.593 | no disponible | apache-2.0 | GGUF Q8_0 | 405/810 aciertos en massive (seis locales) |
| Laya-Multilingual F16 integrado | 321.710.593 | no disponible | apache-2.0 | GGUF F16 | 407/810 aciertos en massive (seis locales) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados; deben tratarse como indicativos.
- El modelo esta orientado a clasificacion y decision estructurada, no a generacion de texto libre; usarlo fuera de ese ambito puede dar resultados degradados.
- No se dispone de informacion sobre sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de robustez fuera de AmazonScience/massive.
- La longitud de contexto no esta documentada, lo que limita el diseno de entradas largas.
- El rendimiento se ha medido en Apple M4 con llama.cpp b13171; la latencia en otras plataformas puede variar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base convaiinnovations/laya-multilingual debe verificarse por si impone condiciones adicionales.
- El modelo tiene 370 descargas y 0 likes en el momento de la consulta, por lo que su adopcion y validacion comunitaria son limitadas.
- Riesgo de alucinacion: al ser un clasificador, el riesgo se manifiesta como clasificaciones erroneas o probabilidades mal calibradas (error de Brier declarado en torno a 0,58-0,64 en los conjuntos evaluados), no como texto inventado.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Laya-Multilingual-Q8-mixed-GGUF
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Dataset de evaluacion: https://huggingface.co/datasets/AmazonScience/massive
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
