# thurstonpowers/xll-regulations-qwen3.5-9b

## Resumen

XLL Regulations Qwen3.5-9B es un ajuste fino completo (full fine-tune) del modelo Qwen/Qwen3.5-9B desarrollado por el usuario thurstonpowers. Su tarea no es la generacion de texto libre, sino la prediccion de la estructura jerarquica de secciones de normativa estadounidense: a partir de un texto indexado con desplazamientos Unicode, el modelo devuelve un arbol JSON de spans anidados (etiquetas tipo `g:section`, `g:paragraph`, `g:num`, `g:content`) que un renderizador posterior utiliza para reconstruir la prosa legal original. El proyecto se denomina XLL y trabaja con los formatos USLM del GPO y de la Camara de Representantes de EE. UU., asi como XHTML.

El checkpoint v3.0.0, con 9.409.813.744 parametros, es relevante porque aborda un problema de extraccion estructural legal donde los modelos generalistas fallan de forma sistematica: segun la propia model card, en 108 secciones reservadas el modelo iguala 54/54 arboles federales exactos y 49/54 estatales (103/108 global, 95,4 %), frente a 0/108 del modelo comparado sin guia. La ficha se limita a describir el modelo; los datos de rendimiento proceden del autor y no han sido verificados de forma independiente.

La licencia es Apache 2.0, el idioma declarado es unicamente ingles y el repositorio ocupa 74,5 GB, lo que refleja que se distribuyen pesos en precision completa (safetensors) de un modelo de ~9,4 mil millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precision completa; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales del Hub: pipeline `text-generation`, tags `image-text-to-text`, `qwen3_5`, `regulations`, `uslm`, `xll`, `legal-structure`, `full-fine-tune`, `conversational`; modelo base Qwen/Qwen3.5-9B (revision c202236235762e1c871ad0ccb60c8ee5ba337b9a); dataset de entrenamiento thurstonpowers/xll-regulations-dataset; 198 descargas y 1 like en el momento de la consulta; creado el 2026-09-29 y actualizado el 2026-12-20.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se somete a un ajuste fino completo sobre el dataset thurstonpowers/xll-regulations-dataset. La arquitectura concreta del backbone (atencion, capas, cabezas, mecanismos de atencion lineal o decodificacion especulativa) no se detalla en la informacion disponible; el tag `qwen3_5` y la etiqueta `image-text-to-text` sugieren que el modelo base admite entrada multimodal, aunque la tarea descrita en la model card es exclusivamente textual y estructural.

La innovacion principal es el protocolo de entrada y salida. El modelo no recibe el texto crudo, sino un indice de fragmentos con desplazamientos absolutos en Unicode (`start:end|JSON-string`), donde las posiciones no listadas se interpretan como espacios ASCII. El prompt de sistema v3 instruye a devolver exclusivamente `{"tree":[tag,start,end,attributes,children]}` con spans anidados ordenados, sin emitir texto legal ni XML, y con atributos vacios. El renderizador posterior recupera la prosa original a partir de los offsets. Se distinguen prefijos de etiqueta para tres fuentes: `g:` (GPO USLM), `u:` (House USLM) y `h:` (XHTML). No se informa del numero de tokens de entrenamiento, de la composicion del dataset ni de si se aplico RLHF o DPO.

## Capacidades

- Prediccion de estructura legal jerarquica: genera arboles JSON de spans anidados con etiquetas, offsets de inicio y fin (fin exclusivo), atributos y hijos.
- Trabajo sobre texto indexado: consume fragmentos `start:end|JSON-string` y reconstruye la estructura sin emitir el texto original.
- Soporte de modo documento completo (`mode: whole`) y de fragmentos (`chunks`), completando la raiz suministrada sin reabrir ancestros.
- Manejo de tres esquemas de marcado legal: GPO USLM (`g:`), House USLM (`u:`) y XHTML (`h:`).
- Salida estrictamente estructurada en JSON, apta para validacion automatica y renderizado posterior.
- Capacidad conversacional y de generacion de texto heredada del modelo base, aunque no es el proposito declarado del checkpoint.
- Capacidad multimodal potencial heredada del modelo base (tag `image-text-to-text`), no documentada para esta tarea.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles segun el campo `language`.

## Casos de uso

- Extraccion de estructura de normativa federal de EE. UU.: el modelo convierte secciones del eCFR indexadas en arboles USLM con offsets exactos, lo que permite alimentar bases de datos juridicas estructuradas sin parseo manual de la jerarquia.
- Normalizacion de normativa estatal: con 49/54 arboles estatales exactos en la evaluacion del autor, es adecuado para pipelines que ingieren codigos estatales y necesitan una representacion homogenea de secciones, parrafos y subapartados.
- Construccion de indices de busqueda juridica: los spans anidados permiten indexar por unidad legal (seccion, parrafo, inciso) en lugar de por documento completo, mejorando la precision de recuperacion en sistemas RAG legales.
- Renderizado y conversion de formatos: el arbol generado se pasa a un renderizador que reconstruye la prosa original y puede emitir XML USLM o XHTML, facilitando la migracion entre esquemas de marcado.
- Validacion y control de calidad de corpus legales: comparar el arbol predicho con el arbol de referencia detecta secciones mal parseadas o con jerarquia incompleta antes de publicar un corpus.
- Extraccion de metadatos estructurales para cumplimiento normativo: identificar chapeau, numeracion y contenido de cada parrafo permite mapear obligaciones y referencias cruzadas en flujos de auditoria.
- Procesamiento por fragmentos de documentos largos: el modo `chunks` permite procesar secciones que exceden la ventana del modelo completando la raiz suministrada sin reabrir ancestros, util en ingestiones por lotes.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y miden la concordancia con el formato de referencia XLL sobre 108 secciones reservadas (54 federales y 54 estatales). No se han verificado de forma independiente.

| Metrica | XLL 9B | GPT-6.3 Astra Low | GPT-6.3 Astra Low guided |
|---|---:|---:|---:|
| Arboles federales exactos | 54/54 (100,0 %) | 0/54 (0,0 %) | 54/54 (100,0 %) |
| Arboles estatales exactos | 49/54 (90,7 %) | 0/54 (0,0 %) | 12/54 (22,2 %) |
| Arboles exactos globales | 103/108 (95,4 %) | 0/108 (0,0 %) | 66/108 (61,1 %) |
| Arboles XLL validos | 106/108 (98,1 %) | 35/108 (32,4 %) | 108/108 (100,0 %) |
| Node F1 | 98,0 % | 17,6 % | 94,9 % |
| Parent-child edge F1 | 98,0 % | 10,3 % | 94,5 % |
| Jerarquia numerada exacta | 60/62 (96,8 %) | 20/62 (32,3 %) | 62/62 (100,0 %) |

Notas del autor: las tres ejecuciones usaron las mismas 108 entradas indexadas; la variante guiada empleo un esquema JSON recursivo estricto e instrucciones ampliadas sobre anidamiento, etiquetas y espacios en blanco, y no se midio el efecto individual de cada cambio. Las puntuaciones miden acuerdo con el formato de referencia XLL, no calidad juridica del contenido.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9,41 mil millones de parametros en precision completa (fp16/bf16), el peso ocupa aproximadamente 18,8 GB, por lo que se necesitan alrededor de 20-24 GB de VRAM incluyendo cache KV y overhead. En cuantizacion de 8 bits serian unos 9,4 GB y en 4 bits unos 4,7 GB, pero el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para inferencia en precision completa sin problemas de memoria; A10G o L4 con cuantizacion.
- GPU de consumo: una RTX 4090 (24 GB) puede cargar el modelo en bf16 de forma ajustada; una RTX 3090 (24 GB) tambien. Tarjetas de 16 GB requeririan cuantizacion, no distribuida por el autor.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles segun el tag `endpoints_compatible`; vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible, aunque vLLM y TGI podrian servir los pesos safetensors si el modelo base es compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XLL Regulations Qwen3.5-9B v3.0.0 | 9,41 B | no disponible | 103/108 arboles exactos; Node F1 98,0 % | Apache 2.0 | Hugging Face |
| GPT-6.3 Astra Low (sin guia) | no disponible | no disponible | 0/108 arboles exactos; Node F1 17,6 % | no disponible | no disponible |
| GPT-6.3 Astra Low (guiado con esquema) | no disponible | no disponible | 66/108 arboles exactos; Node F1 94,9 % | no disponible | no disponible |
| Qwen/Qwen3.5-9B (base) | 9,41 B | no disponible | no evaluado en la model card para esta tarea | no disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos citados por el autor; no se dispone de datos de otros sistemas de extraccion estructural legal (por ejemplo, parsers deterministas de USLM) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el modelo esta entrenado exclusivamente con normativa estadounidense y en ingles, por lo que su comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion estructural: aunque la salida es JSON validable, el modelo puede generar spans con offsets incorrectos o etiquetas inexistentes; la model card reporta 2 de 108 arboles invalidos en la evaluacion, por lo que se recomienda validacion automatica en produccion.
- Limitaciones de contexto e idioma: la longitud de contexto no se publica; el soporte multilingue es inexistente segun el campo `language: [en]`.
- Cambio incompatible: la version v3.0.0 introduce un cambio rupturista respecto a v2.0.0; quien necesite eventos locales a ventana debe fijar la revision v2.0.0.
- Dependencia del formato de entrada: el modelo espera el indice `xll-indexed-structure-v1` con desplazamientos Unicode absolutos y espacios ASCII en posiciones no listadas; desviarse del protocolo degrada la salida.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- Caveat de evaluacion: los benchmarks son autoinformados por el autor, con 108 secciones y sin verificacion independiente; las puntuaciones miden acuerdo con el formato XLL, no correccion juridica.
- Tamano del repositorio: 74,5 GB, lo que implica costes de almacenamiento y descarga elevados y ausencia de variantes cuantizadas oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thurstonpowers/xll-regulations-qwen3.5-9b
- Dataset de entrenamiento: https://huggingface.co/datasets/thurstonpowers/xll-regulations-dataset
- Dataset v3.0.0: https://huggingface.co/datasets/thurstonpowers/xll-regulations-dataset/tree/v3.0.0
- Secciones de referencia del benchmark: https://huggingface.co/datasets/thurstonpowers/xll-regulations-dataset/blob/v3.0.0/benchmark108.jsonl
- Puntuaciones por seccion (evaluation.json): https://huggingface.co/thurstonpowers/xll-regulations-qwen3.5-9b/blob/main/evaluation.json
- Prompt y esquema guiado: https://huggingface.co/thurstonpowers/xll-regulations-qwen3.5-9b/blob/main/guided-protocol.json
- Revision v2.0.0: https://huggingface.co/thurstonpowers/xll-regulations-qwen3.5-9b/tree/v2.0.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Ejemplo de seccion citada (eCFR): https://www.ecfr.gov/current/title-33/section-87.03
