# thurstonpowers/xll-acts-qwen3.5-9b

## Resumen
XLL Acts Qwen3.5-9B es un ajuste fino completo del modelo Qwen/Qwen3.5-9B desarrollado por el usuario thurstonpowers, diseñado para predecir la estructura jerárquica de leyes federales y estatales de Estados Unidos a partir de texto fuente indexado sin pérdida. El modelo forma parte de una familia de cinco modelos de estructuración documental (Bills, Acts, Statutes, Regulations y Registers) que comparten un contrato de entrada/salida denominado xll-indexed-structure-v1. En lugar de generar prosa legal o XML directo, el modelo emite un árbol JSON compacto con desplazamientos Unicode absolutos y de base cero sobre el texto original, y un renderizador determinista reconstruye el XML o HTML copiando literalmente el fragmento del fuente. Este diseño elimina la deriva de texto en tareas de estructuración legal.

El checkpoint actual, etiquetado como standard-tree release, reemplaza un contrato de chat anterior para documentos completos; los checkpoints previos (acts-20261118 y acts-8000-20261202) permanecen fijados en el repositorio pero no son comparables por pares. Con 9.409.813.744 parámetros totales y licencia Apache 2.0, el modelo se presenta como una alternativa especializada para pipelines de procesamiento documental legal en inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-9B) con ajuste fino completo |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo usa 112.9 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (library: transformers) |

## Arquitectura y entrenamiento
El modelo parte de la arquitectura Qwen3.5-9B y se ha sometido a un ajuste fino completo (full fine-tune) supervisado sobre el dataset thurstonpowers/xll-acts-structure-indexed, que contiene transcripciones legales indexadas sin pérdida junto con sus árboles estructurales. La entrada es un objeto JSON con un perfil xll-indexed-structure-v1, metadatos del documento, la longitud del texto y una lista de fragmentos de texto con sus offsets Unicode absolutos [start, end) de base cero; las posiciones no listadas corresponden a espacios ASCII (0x20). La salida es un árbol JSON compacto con la forma {"tree":[tag, start, end, {}, [children...]]}, donde cada nodo referencia rangos del texto original en lugar de reproducirlo. El modelo nunca emite texto legal ni XML crudo.

El sistema utiliza un prompt de sistema compartido por los cinco modelos XLL y un mismo vocabulario de contrato de entrada/salida. Cada género legal (Bills, Acts, Statutes, Regulations, Registers) tiene sus propios pesos y su propio vocabulario de etiquetas. Se indica que el checkpoint sustituye a versiones anteriores con un contrato de chat distinto, por lo que no se puede comparar su precisión de forma emparejada con las versiones antiguas. Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades
- Predicción de la jerarquía completa de una ley federal o estatal de Estados Unidos mediante árboles JSON anidados con desplazamientos Unicode absolutos.
- Generación estructurada con contrato xll-indexed-structure-v1: entrada indexada sin pérdida y salida de árbol sin texto legal.
- Estructuración de documentos completos ("whole") o de chunks con una raíz suministrada sin reabrir ancestros.
- Extracción de atributos estructurados con etiquetas de GPO USLM, House USLM y XHTML.
- Compatibilidad con el pipeline text-generation y la API de transformers.
- Capacidades conversacionales (el pipeline figura como text-generation conversation, aunque el contrato actual está orientado a tareas de estructuración).
- Capacidad imagen-texto a texto (tag image-text-to-text en metadatos Hub) heredada del modelo base.
- Capacidades multilingües: no disponibles; el modelo card declara inglés (en).

## Casos de uso
- Estructuración automatizada de leyes federales de EE. UU.: dado un texto de una ley pública (por ejemplo, Public Law 107-199), el modelo devuelve el árbol de jerarquía que un renderizador puede convertir en HTML o XML sin introducir ni una sola modificación de texto.
- Construcción de pipelines de conversión USLM: usar el modelo para mapear transcripciones índiceadas de GPO a etiquetas USLM y generar documentos XML normativos con fidelidad textual verificable.
- Indexado y búsqueda legal estructurada: alimentar un índice de búsqueda con la jerarquía generada (secciones, capítulos, títulos) para habilitar consultas por nodo, no por texto plano.
- Auditoría de fidelidad documental: al operar sobre offsets absolutos, el modelo permite verificar de forma determinista que cada fragmento del árbol proviene del texto original, lo que facilita controles de calidad legales.
- Procesamiento de lotes legislativos históricos: estructurar corpus de actas, leyes estatales y compilaciones para su ingesta en bases de datos documentales o sistemas de gestión normativa.
- Extracción de atributos y metadatos estructurales: completar metadatos como identificador de medida, cámara, congreso, fecha de aprobación o jurisdicción a partir de la fuente.
- Fragmentación con raíz suministrada: procesar documentos muy largos divididos en chunks que completan una raíz existente sin reabrir ancestros, útil en pipelines de streaming o documentos de gran tamaño.
- Integración en el ecosistema XLL: al compartir contrato de entrada y salida con los modelos de Bills, Statutes, Regulations y Registers, este modelo puede encajarse en un flujo documental unificado sin adaptadores adicionales.

## Benchmarks y rendimiento
La model card menciona un ejemplo real de extremo a extremo: Public Law 107-199 (116 Stat. 734, 28 de junio de 2002) se procesa con un árbol exacto de coincidencia del 100 % sobre el benchmark de 200 Actas (100 % exact tree match).

| Documento | Resultado |
|---|---|
| Public Law 107-199 (200-Act benchmark) | 100 % exact tree match |
| Resto de benchmarks (MMLU, HumanEval, GSM8K, etc.) | No disponibles |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware
- El repositorio ocupa 112.9 GB (pesos completos, no cuantizados), lo que hace inviable la inferencia local en una GPU de consumo si se usa el checkpoint sin cuantizar.
- No se dispone de datos específicos de VRAM estimada, GPU recomendadas ni throughput.
- Por tamaño de parámetros (9.4B) y, a título orientativo, un despliegue en precisión completa requeriría GPUs de memoria alta (A100/H100 o similares) y no cabe en GPU de consumo.
- Opciones de despliegue típicas para un modelo de 9B en formato transformers: vLLM, TGI, llama.cpp (si se convierte a GGUF), Ollama o servidores compatibles con la API de transformers. No se ha confirmado compatibilidad específica con cada backend en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
La model card declara una familia de cinco modelos XLL que comparten contrato de entrada/salida y se diferencian por género documental y vocabulario de etiquetas. Todos parten de Qwen/Qwen3.5-9B y usan licencia Apache 2.0.

| Modelo | Genero | Version actual | Repositorio | Comentarios |
|---|---|---|---|---|
| xll-acts-qwen3.5-9b | Acts | acts-standard-tree-20261222 | huggingface.co/thurstonpowers/xll-acts-qwen3.5-9b | Este modelo |
| xll-bills-qwen3.5-9b | Bills (legislación) | bills-standard-tree-20261231 | huggingface.co/thurstonpowers/xll-bills-qwen3.5-9b | Mismo contrato, distinto vocabulario |
| xll-statutes-qwen3.5-9b | Statutes | v3.0.0 | huggingface.co/thurstonpowers/xll-statutes-qwen3.5-9b | Mismo contrato |
| xll-regulations-qwen3.5-9b | Regulations | v3.0.0 | huggingface.co/thurstonpowers/xll-regulations-qwen3.5-9b | Mismo contrato |
| xll-registers-qwen3.5-9b | Registers | registers-standard-tree-20261224 | huggingface.co/thurstonpowers/xll-registers-qwen3.5-9b | Mismo contrato |

No se dispone de datos comparativos frente a otros modelos de estructuración documental en la información proporcionada.

## Limitaciones y advertencias
- El modelo está especializado en leyes de Estados Unidos y solo declara inglés; no se ha evaluado en textos legales de otras jurisdicciones ni en otros idiomas.
- La versión actual sustituye un contrato de chat anterior y no puede compararse emparejadamente con las versiones previas (acts-20261118 y acts-8000-20261202), lo que dificulta reproducir métricas antiguas.
- La salida del modelo es un árbol JSON de offsets; el renderizador y la validación son responsabilidad del usuario. Cualquier error de estructura se traduce en fallos de fidelidad.
- Riesgo de alucinación en etiquetas estructurales y en atributos cuando el texto es ambiguo, incompleto o atípico; no se han publicado curvas de error detalladas.
- La longitud de contexto no está documentada, por lo que el comportamiento con documentos muy largos (más allá de los chunks soportados con raíz suministrada) es incierto.
- Licencia Apache 2.0: uso comercial permitido; no obstante, el modelo base Qwen3.5-9B debería revisarse para asegurar que sus términos no imponen restricciones adicionales.
- El tamaño del repositorio (112.9 GB) puede suponer un coste significativo de almacenamiento y ancho de banda para la descarga y el despliegue.

## Enlaces
- Modelo: https://huggingface.co/thurstonpowers/xll-acts-qwen3.5-9b
- Dataset de entrenamiento: https://huggingface.co/datasets/thurstonpowers/xll-acts-structure-indexed
- Árbol de dataset y benchmark (acts-standard-tree-20261222): https://huggingface.co/datasets/thurstonpowers/xll-acts-structure-indexed/tree/acts-standard-tree-20261222
- Checkpoints anteriores: https://huggingface.co/thurstonpowers/xll-acts-qwen3.5-9b/tree/acts-20261118 y https://huggingface.co/thurstonpowers/xll-acts-qwen3.5-9b/tree/acts-8000-20261202
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Guía web y ejemplo de Acts: https://thurstonpowers.info/xll/acts/
- Modelos hermanos: https://huggingface.co/thurstonpowers/xll-bills-qwen3.5-9b, https://huggingface.co/thurstonpowers/xll-statutes-qwen3.5-9b, https://huggingface.co/thurstonpowers/xll-regulations-qwen3.5-9b, https://huggingface.co/thurstonpowers/xll-registers-qwen3.5-9b
- Datasets de modelos hermanos: https://huggingface.co/datasets/thurstonpowers/xll-bills-structure-indexed, https://huggingface.co/datasets/thurstonpowers/xll-statutes-dataset, https://huggingface.co/datasets/thurstonpowers/xll-regulations-dataset, https://huggingface.co/datasets/thurstonpowers/xll-registers-dataset
- Guías de modelos hermanos: https://thurstonpowers.info/xll/legislation/, https://thurstonpowers.info/xll/statutes/, https://thurstonpowers.info/xll/regulations/, https://thurstonpowers.info/xll/registers/
- Fuente oficial del ejemplo Public Law 107-199: https://www.govinfo.gov/content/pkg/PLAW-107publ199/html/PLAW-107publ199.htm
