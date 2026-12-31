# thurstonpowers/xll-registers-qwen3.5-9b

## Resumen

xll-registers-qwen3.5-9b es un ajuste fino completo (full fine-tune) del modelo Qwen/Qwen3.5-9B, desarrollado por el usuario thurstonpowers, especializado en la prediccion de estructuras legales indexadas para documentos del Federal Register de EE. UU. y de registros administrativos estatales. El modelo no genera texto legal: produce arboles JSON de estructura con offsets Unicode zero-based (`{"tree":[tag,start,end,attributes,children]}`) que un renderizador determinista utiliza para reconstruir XML o HTML sin deriva de texto.

Forma parte de una familia de cinco modelos XLL (Bills, Acts, Statutes, Regulations y Registers) que comparten el mismo contrato de entrada y salida `xll-indexed-structure-v1`, aunque cada uno tiene pesos y vocabulario de etiquetas propios. Con 9.409.813.744 parametros y una licencia Apache 2.0, el modelo resuelve un problema muy concreto de la ingenieria documental: convertir publicaciones legales heterogeneas (USLM, XHTML, GPO) en arboles estructurados verificables, sin alucinacion de contenido, porque el texto se recupera por slicing del original.

Su relevancia actual radica en que demuestra un patron de uso de LLMs como "structurers" deterministas: el modelo solo predice limites y etiquetas, y el contenido verbatim se garantiza por construccion. El entrenamiento se realizo sobre 20.000 unidades de 18.369 familias (federal y estatal, documentos completos y chunks), con 5.000 actualizaciones de optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B, multimodal image-text-to-text en el modelo base) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion estandar, pero no se documenta en la ficha) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`), un modelo multimodal image-text-to-text de 9.409 millones de parametros. El ajuste fino es completo (full fine-tune) bajo el perfil `xll-indexed-structure-v1`, con los pesos de vision congelados. El entrenamiento se realizo durante 1 epoca sobre 20.000 unidades pertenecientes a 18.369 familias, distribuidas en `federal:whole=4.444`, `federal:chunk=2.223`, `state:whole=8.889` y `state:chunk=4.444`. Se ejecutaron 5.000 actualizaciones de optimizador con acumulacion de 4, tasa de aprendizaje 5e-6 y Adafactor factorizado en FP32 sobre maestros de lenguaje FP32 con computo BF16.

La innovacion tecnica clave es el contrato de entrada/salida compartido: el prompt de sistema exige devolver exclusivamente el arbol JSON con spans anidados en offsets Unicode absolutos zero-based (fin exclusivo), sin emitir texto legal ni XML. La entrada es un mensaje indexado donde cada token no espacio y cada secuencia de salto de linea aparece con sus offsets `[start, end)` exactos; las posiciones no listadas son espacios ASCII. El modelo predice etiquetas y limites, y un renderizador determinista corta `source[start:end]` para producir XML o HTML verbatim con cero deriva de texto. El vocabulario de etiquetas incluye prefijos para GPO USLM (`g:`), House USLM (`u:`) y XHTML (`h:`).

## Capacidades

- Prediccion de arboles de estructura legal indexada: devuelve `{"tree":[tag,start,end,attributes,children]}` con offsets Unicode zero-based, fin exclusivo.
- Estructuracion de documentos completos (`whole`) y de fragmentos (`chunk`) sin reabrir ancestros.
- Manejo de multiples vocabularios de marcado: GPO USLM, House USLM y XHTML.
- Salida JSON estricta y compacta, sin prosa legal ni XML crudo, lo que permite renderizado determinista.
- Procesamiento de metadatos estructurados (agencias, tipo de documento, jurisdiccion, fechas, identificadores) como contexto de entrada.
- No es un modelo conversacional general: su uso esta restringido al contrato `xll-indexed-structure-v1`.
- Capacidades de tool calling, agentes, vision o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Normalizacion de publicaciones del Federal Register: dado un documento en USLM o XHTML con su indice de offsets, el modelo devuelve el arbol de estructura que permite reconstruir el documento en un formato canonico sin alterar el texto original.
- Conversion de registros administrativos estatales a HTML estructurado: el arbol JSON se renderiza a HTML pretty con slicing verbatim, util para portales de transparencia que necesitan publicar documentos legales con marcado semantico.
- Validacion de integridad documental en pipelines de ingestion: al comparar el arbol predicho con el arbol de referencia, se detectan secciones mal delimitadas o etiquetas ausentes en corpus legales.
- Extraccion de metadatos estructurales para buscadores juridicos: los spans permiten indexar secciones, subsecciones y apartados con offsets exactos, mejorando la recuperacion por fragmento.
- Migracion de formatos legados: documentos en XHTML de agencias pueden convertirse a USLM o a un arbol JSON intermedio sin riesgo de reescritura de texto, gracias a que el modelo no emite prosa.
- Auditoria de cumplimiento en publicaciones regulatorias: el arbol generado permite verificar que cada seccion obligatoria (titulo, agencia, fecha, identificador) aparece en el documento y en la posicion esperada.
- Procesamiento por chunks de documentos extensos: el modo `chunk` permite estructurar fragmentos de registros largos sin necesidad de cargar el documento completo en contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia de evaluacion es cualitativa: el ejemplo de la Orden Ejecutiva 13915 (FR Doc. 2020-08392) se presenta como accion retenida de `eval192` con coincidencia exacta del 100 % del arbol usando `registers-standard-tree-20261224`. No se proporcionan metricas agregadas (precision, recall, F1, exact match global) ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa por tamano (9.400 millones de parametros), en BF16 requeriria aproximadamente 19 GB solo de pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits rondaria 10-11 GB y en 4 bits unos 6-7 GB, pero estos calculos no estan confirmados por el autor.
- GPU recomendadas: no disponible. Por tamano, cabria en A100 40/80 GB, H100 y en GPUs consumer de 24 GB (RTX 3090, RTX 4090) en cuantizacion; no se documenta soporte oficial.
- Cabe en consumer GPU: no confirmado por el autor; tecnicamente plausible en 24 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xll-registers-qwen3.5-9b | 9.409.813.744 | no disponible | Estructuracion de registros legales (JSON tree) | apache-2.0 | Hugging Face |
| xll-bills-qwen3.5-9b | no disponible | no disponible | Estructuracion de legislacion (Bills) | no disponible | Hugging Face |
| xll-acts-qwen3.5-9b | no disponible | no disponible | Estructuracion de Acts | no disponible | Hugging Face |
| xll-statutes-qwen3.5-9b | no disponible | no disponible | Estructuracion de Statutes | no disponible | Hugging Face |
| xll-regulations-qwen3.5-9b | no disponible | no disponible | Estructuracion de Regulations | no disponible | Hugging Face |

Los cinco modelos de la familia XLL comparten el contrato `xll-indexed-structure-v1` pero tienen pesos y vocabulario de etiquetas distintos por genero legal. No se dispone de datos de parametros, contexto ni licencia de los cuatro modelos hermanos en la informacion proporcionada. Como alternativas fuera de la familia, no se han identificado modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- El modelo solo soporta ingles (`language: en`); no se documenta soporte multilingue.
- Esta restringido al contrato `xll-indexed-structure-v1`: entradas fuera de ese formato o prompts distintos al de entrenamiento no estan garantizados.
- No genera texto legal ni XML; cualquier uso que espere prosa o marcado directo requiere un renderizador externo que aplique slicing sobre el texto fuente.
- El modelo base es multimodal (image-text-to-text), pero los pesos de vision se congelaron durante el ajuste fino y no se documenta su uso en esta tarea.
- No se han publicado benchmarks agregados ni evaluaciones de robustez fuera del ejemplo de la Orden Ejecutiva 13915, por lo que el rendimiento en corpus distintos al de entrenamiento es incierto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene sus propios terminos que deben verificarse antes de produccion.
- Riesgo de alucinacion estructural: aunque el texto se recupera por slicing, el modelo puede predecir etiquetas o limites incorrectos; se recomienda validacion contra esquemas y arboles de referencia.
- El repositorio ocupa 56,5 GB, lo que implica costes de almacenamiento y descarga considerables.
- No se documentan longitudes de contexto maximas, por lo que el procesamiento de documentos extensos depende del modo `chunk`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thurstonpowers/xll-registers-qwen3.5-9b
- Dataset de entrenamiento: https://huggingface.co/datasets/thurstonpowers/xll-registers-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Guia web y ejemplo de Registers: https://thurstonpowers.info/xll/registers/
- Modelo hermano Bills: https://huggingface.co/thurstonpowers/xll-bills-qwen3.5-9b
- Dataset Bills: https://huggingface.co/datasets/thurstonpowers/xll-bills-structure-indexed
- Guia web Bills: https://thurstonpowers.info/xll/legislation/
- Modelo hermano Acts: https://huggingface.co/thurstonpowers/xll-acts-qwen3.5-9b
- Dataset Acts: https://huggingface.co/datasets/thurstonpowers/xll-acts-structure-indexed
- Guia web Acts: https://thurstonpowers.info/xll/acts/
- Modelo hermano Statutes: https://huggingface.co/thurstonpowers/xll-statutes-qwen3.5-9b
- Dataset Statutes: https://huggingface.co/datasets/thurstonpowers/xll-statutes-dataset
- Guia web Statutes: https://thurstonpowers.info/xll/statutes/
- Modelo hermano Regulations: https://huggingface.co/thurstonpowers/xll-regulations-qwen3.5-9b
- Dataset Regulations: https://huggingface.co/datasets/thurstonpowers/xll-regulations-dataset
- Guia web Regulations: https://thurstonpowers.info/xll/regulations/
- Documento de ejemplo (Orden Ejecutiva 13915): https://www.federalregister.gov/documents/2020/04/17/2020-08392
