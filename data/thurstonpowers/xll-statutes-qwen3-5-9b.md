# thurstonpowers/xll-statutes-qwen3.5-9b

## Resumen
xll-statutes-qwen3.5-9b es un ajuste fino completo (full fine-tune) del modelo Qwen/Qwen3.5-9B desarrollado por el usuario thurstonpowers, especializado en la prediccion de la estructura jerarquica de secciones de estatutos de Estados Unidos (U.S. statutes). El modelo no genera texto legal: recibe un documento fuente indexado con offsets Unicode y devuelve un arbol JSON compacto con etiquetas, posiciones y atributos que un renderizador determinista usa para reconstruir XML o HTML sin desviacion textual.

Forma parte de la familia «XLL», que incluye cinco modelos de estructura de documentos legales (Bills, Acts, Statutes, Regulations y Registers) con el mismo contrato de entrada y salida denominado `xll-indexed-structure-v1`. La version actual es la 3.0.0 (publicada el 16 de septiembre de 2026 y actualizada el 31 de diciembre de 2026), que introduce pesos independientes en lugar del adaptador PEFT de la version 2.0.0. Con 9.409.813.744 parametros, licencia Apache 2.0 y un repositorio de 38,2 GB, es relevante para pipelines de ingestio de legislacion donde la fidelidad literal del texto es un requisito critico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento
El modelo se obtiene mediante un ajuste fino completo sobre Qwen/Qwen3.5-9B, en concreto sobre la revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`. La tarea es de estructura documental: el usuario envia un objeto JSON con `profile: "xll-indexed-structure-v1"`, metadatos (tipo de documento, jurisdiccion, modo) y un campo `indexed_text` con fragmentos precedidos por su rango `start:end` en offsets Unicode absolutos y en base cero, seguidos de una cadena JSON escapada. Las posiciones no listadas se interpretan como espacios ASCII (0x20).

La salida es un arbol JSON `{"tree":[tag, start, end, {}, [children...]]}` con etiquetas del vocabulario GPO USLM (`g`), House USLM (`u`) o XHTML (`h`). El modelo nunca emite prosa legal ni XML en bruto, lo que elimina las alucinaciones textuales: un renderizador determinista corta `source[start:end]` para producir el XML o el HTML final con cero deriva de texto. El entrenamiento usa el dataset `thurstonpowers/xll-statutes-dataset` (version v3.0.0). No se han publicado detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades
- Prediccion de jerarquia estructural de estatutos: identifica encabezados, apartados numerados, contenido, referencias y notas.
- Salida en arbol JSON compacto con etiquetas GPO USLM, House USLM o XHTML.
- Uso de offsets Unicode absolutos en base cero, con fin exclusivo, para reconstruccion verbatim.
- Contrato de entrada/salida comun `xll-indexed-structure-v1` compartido con los otros cuatro modelos XLL.
- Procesamiento de documentos completos (`mode: "whole"`) o de fragmentos (`chunks`) sin reabrir ancestros.
- Modo conversacional (`conversational`) y generacion de texto en sentido amplio (pipeline `text-generation`, tag `image-text-to-text` en metadatos).
- Soporte de idioma ingles unicamente.
- No dispone de capacidad documentada de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Ingestio de bases de datos legislativas federales y estatales: el modelo convierte indices planos de estatutos en arboles legalmente jerarquicos que alimentan bases de datos con estructura consultable por seccion, apartado y subapartado.
- Renderizado verbatim de XML USLM o HTML: gracias a los offsets, un renderizador determinista reconstruye el documento sin cambios en el texto original, lo que es util para sistemas publicos de publicacion legislativa que exigen fidelidad literal.
- Validacion y control de versiones de corpus legales: al generar arboles comparables entre versiones, se pueden detectar movimientos, inserciones o eliminacion de apartados en enmiendas.
- Chunking inteligente en pipelines de RAG legal: la estructura predicha permite dividir documentos en unidades semanticas correctas (seccion, articulo, apartado) en lugar de dividir por tokens, mejorando la precision de la recuperacion.
- Extraccion de referencias cruzadas: las etiquetas de referencias permiten construir grafos de citas entre secciones, utiles para analisis de impacto normativo.
- Motor de busqueda estructurada por apartados: al tener offsets de cada nodo, se puede indexar cada apartado de forma independiente y devolver resultados con la ruta jerarquica completa.
- Integracion en plataformas de cumplimiento normativo: el modelo puede procesar lotes de estatutos estatales para generar representaciones estructuradas que alimenten reglas de negocio o motores de cumplimiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la seccion de Connecticut General Statutes § 4-189h pertenece a un benchmark de 200 secciones y fue resuelta con coincidencia exacta del arbol (100 %), pero sin tabla comparativa ni metricas agregadas.

## Requisitos de hardware
- VRAM estimada: no disponible explicitamente. Por el tamano de los pesos (9,4 mil millones de parametros en FP16/bf16 serian unos 18-19 GB; en cuantizacion 4-bit alrededor de 5-6 GB), la inferencia tipica encaja en GPUs de 24 GB como RTX 4090 en FP16 y con mas margen en cuantizacion de 4 o 8 bits.
- GPU recomendadas: para produccion, A100 40/80 GB, H100 o L40S. Para entornos de desarrollo, RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Cabida en GPU de consumo: si, en RTX 4090 o RTX 3090 en FP16 con margen limitado, y con holgura en configuraciones cuantizadas de 4 u 8 bits.
- Opciones de despliegue: `transformers` (libreria declarada en la model card). No hay documentacion explicita para vLLM, llama.cpp, Ollama o TGI, aunque el modelo tiene tag `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xll-statutes-qwen3.5-9b | 9,41 mil millones | no disponible | Estructuracion de estatutos de EE. UU. | Apache 2.0 | Hugging Face |
| xll-bills-qwen3.5-9b | 9,41 mil millones (base Qwen3.5-9B) | no disponible | Estructuracion de proyectos de ley | Apache 2.0 | Hugging Face |
| xll-acts-qwen3.5-9b | 9,41 mil millones (base Qwen3.5-9B) | no disponible | Estructuracion de acts | Apache 2.0 | Hugging Face |
| xll-regulations-qwen3.5-9b | 9,41 mil millones (base Qwen3.5-9B) | no disponible | Estructuracion de reglamentos | Apache 2.0 | Hugging Face |
| xll-registers-qwen3.5-9b | 9,41 mil millones (base Qwen3.5-9B) | no disponible | Estructuracion de registros | Apache 2.0 | Hugging Face |

Los cinco modelos XLL comparten arquitectura base, contrato de entrada/salida y licencia, y difieren en el vocabulario de etiquetas y el genero documental sobre el que estan ajustados. No se han publicado comparaciones de precision entre ellos en la informacion disponible.

## Limitaciones y advertencias
- El modelo esta especializado en la tarea de estructura documental; no es un asistente conversacional ni un generador de texto legal util en otros contextos.
- Solo soporta ingles (`en`).
- El contrato de entrada exige indexado con offsets exactos en Unicode en base cero; cualquier error de indexado en el pipeline de entrada puede producir arboles incorrectos.
- No se ha publicado informacion sobre sesgos, tasas de alucinacion ni evaluacion cuantitativa de robustez.
- La version 3.0.0 introduce un cambio incompatible con la version 2.0.0 (se elimina el adaptador PEFT, se cambian entradas, mezcla de entrenamiento y pruebas); las versiones no tienen comparacion emparejada de precision.
- Aunque la licencia es Apache 2.0, el uso en produccion debe validar la exactitud del árbol generado sobre el corpus propio, ya que la model card no documenta una tasa de error agregada.
- No se documentan los limites de contexto del modelo base, por lo que los documentos largos deben trocearse segun el contrato de `chunks`.
- Requiere un renderizador determinista separado para obtener XML o HTML; el modelo por si solo no produce el documento final.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/thurstonpowers/xll-statutes-qwen3.5-9b
- Dataset: https://huggingface.co/datasets/thurstonpowers/xll-statutes-dataset
- Dataset (arbol v3.0.0): https://huggingface.co/datasets/thurstonpowers/xll-statutes-dataset/tree/v3.0.0
- Version 2.0.0 (modelo): https://huggingface.co/thurstonpowers/xll-statutes-qwen3.5-9b/tree/v2.0.0
- Version 2.0.0 (dataset): https://huggingface.co/datasets/thurstonpowers/xll-statutes-dataset/tree/v2.0.0
- Guia web (Statutes): https://thurstonpowers.info/xll/statutes/
- Modelo Bills: https://huggingface.co/thurstonpowers/xll-bills-qwen3.5-9b
- Dataset Bills: https://huggingface.co/datasets/thurstonpowers/xll-bills-structure-indexed
- Guia web (Legislation): https://thurstonpowers.info/xll/legislation/
- Modelo Acts: https://huggingface.co/thurstonpowers/xll-acts-qwen3.5-9b
- Dataset Acts: https://huggingface.co/datasets/thurstonpowers/xll-acts-structure-indexed
- Guia web (Acts): https://thurstonpowers.info/xll/acts/
- Modelo Regulations: https://huggingface.co/thurstonpowers/xll-regulations-qwen3.5-9b
- Dataset Regulations: https://huggingface.co/datasets/thurstonpowers/xll-regulations-dataset
- Guia web (Regulations): https://thurstonpowers.info/xll/regulations/
- Modelo Registers: https://huggingface.co/thurstonpowers/xll-registers-qwen3.5-9b
- Dataset Registers: https://huggingface.co/datasets/thurstonpowers/xll-registers-dataset
- Guia web (Registers): https://thurstonpowers.info/xll/registers/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Fuente oficial del ejemplo (Connecticut General Statutes): https://www.cga.ct.gov/current/pub/chap_054a.htm#sec_4-189h
