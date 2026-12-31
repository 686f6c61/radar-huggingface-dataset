# thurstonpowers/xll-regulations-qwen3.5-9b

## Resumen

XLL Regulations Qwen3.5-9B es un ajuste fino completo (full fine-tune) de Qwen/Qwen3.5-9B desarrollado por thurstonpowers (proyecto XLL) para predecir la estructura jerarquica anidada de secciones de normativa federal y estatal de Estados Unidos. El modelo no redacta prosa legal: recibe un texto indexado con offsets Unicode absolutos y devuelve un arbol JSON compacto de etiquetas y spans, que un renderizador determinista utiliza para reconstruir XML o HTML sin deriva textual.

Forma parte de un contrato compartido (`xll-indexed-structure-v1`) presente en cinco modelos de estructuracion documental del mismo autor (Bills, Acts, Statutes, Regulations y Registers), todos con el mismo prompt de sistema, el mismo esquema de entrada y el mismo formato de salida JSON, pero con pesos y vocabulario de etiquetas propios para cada genero legal. En la release v3.0.0, el checkpoint logro coincidencia exacta del arbol en 54 de 54 secciones federales y 49 de 54 secciones estatales de un conjunto de evaluacion de 108 secciones no vistas.

Con 9.409.813.744 parametros, licencia Apache 2.0, pesos en safetensors y una arquitectura multimodal (pipeline `image-text-to-text` segun los metadatos del Hub), el modelo resulta relevante para pipelines de legaltech, compilacion normativa y conversion a USLM, donde la exactitud de offsets y la ausencia de reescritura de texto son requisitos criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (modelo base Qwen/Qwen3.5-9B), pipeline multimodal image-text-to-text |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 74,5 GB) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un full fine-tune del checkpoint Qwen/Qwen3.5-9B (revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`), una arquitectura de tipo transformer con capacidades multimodal declaradas en el Hub (`image-text-to-text`), aunque la informacion disponible no detalla la composicion interna de capas ni el numero de activos. El entrenamiento se realizo sobre el dataset emparejado `thurstonpowers/xll-regulations-dataset` (version v3.0.0), del que no se publican en la informacion disponible el numero de tokens, la composicion detallada ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica principal es el contrato `xll-indexed-structure-v1`: el prompt de sistema entrenado instruye al modelo a devolver exclusivamente `{"tree":[tag,start,end,attributes,children]}` con spans anidados ordenados en offsets Unicode absolutos con base cero y fin exclusivo. La entrada es un mensaje JSON con un campo `indexed_text` donde cada token no blanco y cada secuencia de salto de linea aparece como `start:end|"fragmento"`, y las posiciones no listadas corresponden a espacios ASCII. El modelo nunca emite prosa legal ni XML; un renderizador determinista corta `source[start:end]` para generar XML o HTML con cero deriva. La v3.0.0 es una ruptura de compatibilidad respecto a v2.0.0, que usaba eventos locales de ventana; los cinco modelos XLL comparten contrato de entrada y salida, pero mantienen pesos separados por genero legal y vocabulario de etiquetas distinto.

## Capacidades

- Prediccion de estructura jerarquica anidada de secciones normativas (arboles de etiquetas con spans y atributos) sobre texto indexado con offsets Unicode.
- Razonamiento estructural a partir de metadatos del documento (`document_type`, `jurisdiction`, modo `whole` o por chunks) mas el texto indexado.
- Generacion de salida estricta en JSON compacto sin emitir prosa legal ni XML, lo que permite renderizado determinista posterior.
- Soporte de conversacion y modo instruct via plantilla de chat de transformers (pipeline `text-generation`, etiqueta `conversational`).
- Capacidad multimodal declarada por el modelo base (image-text-to-text) y presente en los metadatos del Hub.
- Capacidad de completar el arbol raiz de un chunk sin reabrir ancestros, segun el prompt de sistema entrenado.
- Soporte de vocabularios de etiquetas para tres esquemas de origen: `g` (GPO USLM), `u` (House USLM) y `h` (XHTML).
- No es un modelo de generacion libre de texto legal: su funcion entrenada es la estructura, no la redaccion.

## Casos de uso

- Compilacion normativa a USLM: el modelo convierte secciones del eCFR en arboles JSON con offsets exactos y un renderizador reconstruye XML USLM verbatim, evitando reescritura del texto legal en pipelines de publicacion.
- Migracion de normativa federal y estatal a formatos estructurados: con coincidencia exacta reportada en 54/54 secciones federales y 49/54 estatales en el conjunto de evaluacion, es adecuado para lotes de conversion con verificacion automatica de arboles.
- Verificacion y control de calidad de corpus legales: comparar el arbol predicho con el arbol de referencia detecta errores de anidamiento, etiquetas o limites de span en documentos ya digitalizados.
- Indexacion y recuperacion legal por estructura: los spans permiten indexar articulos, apartados y subapartados a nivel de nodo, habilitando busquedas y citas estructuradas por seccion y subseccion.
- Integracion en encadenamientos de documentos legales: formas identicas de entrada y salida para los modelos Bills, Acts, Statutes, Regulations y Registers permiten un pipeline unico con seleccion de checkpoint por `document_type`.
- Procesamiento por chunks de documentos largos: el contrato contempla completar la raiz suministrada sin reabrir ancestros, util para secciones que superan una ventana de proceso.
- Diferenciacion de documentos y diffs estructurales: al disponer de arboles con offs×ets absolutos, se pueden calcular diferencias a nivel de nodo entre versiones de un reglamento.
- Audicion de presentacion (HTML/XML): el renderizador puede producir HTML formateado desde el mismo arbol para revision humana en interfaz de usuario.

## Benchmarks y rendimiento

La model card reporta coincidencia exacta de arbol en el conjunto de evaluacion de 108 secciones no vistas (v3.0.0):

| Metrica | Resultado |
|---|---|
| Secciones federales con arbol exacto | 54/54 |
| Secciones estatales con arbol exacto | 49/54 |
| Total | 103/108 |
| Ejemplo individual | 33 CFR § 87.03, coincidencia exacta (100%) |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones numericas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9.409.813.744 parametros, en precision 16 bits rondaria los 18-19 GB solo para pesos, mas el coste de contexto y activaciones.
- El repositorio completo ocupa 74,5 GB, lo que sugiere la presencia de multiples artefactos o precisiones de pesos; conviene revisar las ramas o revisiones antes de descargar.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano de pesos, el modelo encaja en A100/H100 o GPU con al menos 24 GB de VRAM en cuantizacion, y el repo incluye metadatos `endpoints_compatible` para despliegue gestionado.
- Cabe en GPU de consumo? No confirmado en la informacion disponible; el tamano de pesos de 9,4B en 16 bits excede los 16 GB de una RTX 4090 sin cuantizacion, y los tipos de cuantizacion no estan documentados.
- Opciones de despliegue: transformers (libreria declarada), endpoints gestionados (`endpoints_compatible`) y cualquier runtime compatible con safetensors; no se documentan pesos GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XLL Regulations Qwen3.5-9B | 9,41 B | no disponible | Estructuracion de normativa US | Apache 2.0 | Hugging Face |
| XLL Statutes Qwen3.5-9B | no disponible | no disponible | Estructuracion de statutes US | Apache 2.0 | Hugging Face |
| XLL Bills Qwen3.5-9B | no disponible | no disponible | Estructuracion de proyectos de ley US | Apache 2.0 | Hugging Face |
| XLL Acts Qwen3.5-9B | no disponible | no disponible | Estructuracion de acts US | Apache 2.0 | Hugging Face |
| XLL Registers Qwen3.5-9B | no disponible | no disponible | Estructuracion de registers US | Apache 2.0 | Hugging Face |

El autor publica cinco checkpoints XLL con el mismo contrato de entrada/salida, base Qwen3.5-9B, licencia Apache 2.0 y datasets emparejados, diferenciados por genero legal. No se dispone en la informacion proporcionada de modelos comparables externos de la misma tarea con datos numericos para tabular (por ejemplo, parsers USLM generales o modelos genericos de extraccion de estructura).

## Limitaciones y advertencias

- Cobertura limitada a normativa de Estados Unidos; los metadatos del modelo declaran unicamente el idioma ingles (`en`) y las jurisdicciones `US`.
- La tarea entrenada es la prediccion de arboles estructurales: el modelo no escribe prosa legal y no debe usarse para responder preguntas ni resumir normativa.
- La v3.0.0 rompe compatibilidad con v2.0.0 (eventos locales de ventana); los pipelines existentes deben fijar la revision o adaptar el consumidor al nuevo contrato.
- En el conjunto de evaluacion, 5 de 54 secciones estatales no lograron arbol exacto: el rendimiento en normativa estatal es inferior al federal y conviene validar salidas en produccion.
- Riesgo de alucinacion en etiquetas, limites de span o atributos: el modelo puede emitir etiquetas fuera del vocabulario esperado o rangos incorrectos; se requiere validacion de offsets y renderizado determinista para detectar errores.
- El modelo no describe en la informacion disponible sesgos conocidos ni analisis de seguridad; no se documentan sesgos especificos.
- La licencia Apache 2.0 permite uso comercial sin restricciones de atribucion en el modelo, aunque el dataset y la model card deben citarse segun buenas practicas; el modelo base Qwen3.5-9B es el que fija las condiciones originales de su licencia y conviene verificarla en el repositorio base.
- No se documentan la longitud de contexto soportada ni los tipos de cuantizacion; estos datos son necesarios antes de dimensionar el despliegue.
- El repositorio de 74,5 GB frente a 9,41 B de parametros exige revisar que archivos se descargan para no consumir almacenamiento innecesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thurstonpowers/xll-regulations-qwen3.5-9b
- Dataset emparejado: https://huggingface.co/datasets/thurstonpowers/xll-regulations-dataset/tree/v3.0.0
- Revision v2.0.0 (compatibilidad con eventos locales): https://huggingface.co/thurstonpowers/xll-regulations-qwen3.5-9b/tree/v2.0.0
- Guia web y ejemplo de Regulations: https://thurstonpowers.info/xll/regulations/
- Guia web de Statutes: https://thurstonpowers.info/xll/statutes/
- Guia web de Bills: https://thurstonpowers.info/xll/legislation/
- Guia web de Acts: https://thurstonpowers.info/xll/acts/
- Guia web de Registers: https://thurstonpowers.info/xll/registers/
- Modelo similar (Statutes): https://huggingface.co/thurstonpowers/xll-statutes-qwen3.5-9b
- Modelo similar (Bills): https://huggingface.co/thurstonpowers/xll-bills-qwen3.5-9b
- Modelo similar (Acts): https://huggingface.co/thurstonpowers/xll-acts-qwen3.5-9b
- Modelo similar (Registers): https://huggingface.co/thurstonpowers/xll-registers-qwen3.5-9b
- Dataset de Statutes: https://huggingface.co/datasets/thurstonpowers/xll-statutes-dataset
- Dataset de Bills: https://huggingface.co/datasets/thurstonpowers/xll-bills-structure-indexed
- Dataset de Acts: https://huggingface.co/datasets/thurstonpowers/xll-acts-structure-indexed
- Dataset de Registers: https://huggingface.co/datasets/thurstonpowers/xll-registers-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Fuente oficial del ejemplo 33 CFR § 87.03: https://www.ecfr.gov/current/title-33/section-87.03
