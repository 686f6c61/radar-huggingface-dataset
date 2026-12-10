# tanphongsudo/qwen35-2b-vlm-ocr-exp11b-graft-dn035

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-exp11b-graft-dn035` es un modelo de vision-lenguaje (VLM) de 2.213 millones de parametros derivado de `Qwen/Qwen3.5-2B` mediante ajuste fino supervisado, orientado a la extraccion estructurada de documentos vietnamitas en JSON. Lo desarrolla el usuario independiente tanphongsudo y se publica como un merge en `bfloat16` de dos experimentos de ajuste (Exp11b y Exp10b) sobre la base Qwen3.5-2B, con una revision base fijada en el repositorio.

El modelo aborda dos tareas concretas: extraccion guiada por esquema (Part 1, Schema-Guided JSON) e induccion de esquema a partir de documentos (Part 2, Schema Induction). Es relevante para pipelines de digitalizacion de documentos en vietnamita, un idioma con menos cobertura en modelos abiertos de OCR y extraccion estructurada. El identificador del modelo indica un "graft" entre componentes de atencion y de capas DeltaNet, lo que sugiere una mezcla de subconjuntos de pesos de dos ejecuciones de ajuste.

El repositorio ocupa 4.4 GB y contiene pesos en safetensors compatibles con la libreria transformers y la arquitectura `qwen3_5` (pipeline `image-text-to-text`). No se han publicado resultados de benchmarks ni detalles del dataset de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `qwen3_5` (vision-lenguaje; mezcla de atencion y capas DeltaNet segun notas del autor) |
| Parametros totales | 2.213.241.664 (2,21 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio se distribuye en `bfloat16` merged; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (merge 16-bit en `bfloat16`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` (revision fijada `15852e8c16360a2fea060d615a32b45270f8a8fc`) y se distribuye como un merge en `bfloat16` de dos ajustes finos: Exp11b, con perdida estructurada (StructLoss) aplicada sobre 96 modulos de atencion y MLP, y Exp10b, que afecta solo a 54 capas DeltaNet disjuntas. La combinacion descrita en las notas del autor es `1.00*Exp11b + 0.35*Exp10b`, con etiqueta "S0" y "16.78MP". Esto indica una estrategia de injerto (graft) de subconjuntos de pesos mas que un ajuste fino unico end-to-end.

La arquitectura base es un transformer multimodal de la familia Qwen3.5 con torre de vision y decodificador de lenguaje, y la mencion a capas DeltaNet sugiere un diseno hibrido con mecanismos de estado lineal junto a atencion clasica. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones de decodificacion. Tampoco se detalla el proceso de alineacion del adaptador visual.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Extraccion de documentos guiada por esquema: produce JSON estructurado a partir de una imagen de documento y un esquema dado.
- Induccion de esquema: genera un esquema JSON a partir de un documento sin esquema previo.
- OCR orientado a documentos vietnamitas, con soporte secundario de ingles.
- Conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el modelo recibe la imagen y un esquema de campos (numero de factura, fecha, importe, NIF) y devuelve JSON listo para ingesta en un ERP, evitando parsers ad hoc por proveedor.
- Extraccion de datos de formularios administrativos: a partir de un esquema fijo se obtienen campos estructurados de documentos oficiales en vietnamita, con salida validable contra un JSON Schema.
- Induccion de esquema en lotes heterogeneos: cuando el tipo de documento no se conoce de antemano, el modelo propone un esquema a partir de una muestra y ese esquema se reutiliza para el resto del lote.
- Procesamiento de contratos y escrituras: extraccion de partes, fechas y clausulas clave en JSON para revision legal asistida, aprovechando el soporte nativo de vietnamita.
- Enriquecimiento de archivos documentales: conversion masiva de PDF escaneados a registros estructurados para busqueda y analitica, con el modelo como extractor en un pipeline OCR + LLM.
- Prototipado en local: al ser un modelo de 2,21 mil millones de parametros en `bfloat16` (unos 4,4 GB), puede ejecutarse en una GPU de consumo para validar esquemas y prompts antes de desplegar en produccion.
- Asistencia bilingue vi/en: extraccion de documentos vietnamitas con salida o comentarios en ingles para equipos internacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en `bfloat16`: en torno a 4,5-5 GB solo para pesos; con cache KV y procesamiento de imagen, prever 6-8 GB.
- VRAM estimada en cuantizacion de 8 bits (si se genera): aproximadamente 2,5-3 GB; en 4 bits, 1,5-2 GB. No se distribuyen variantes cuantizadas en el repositorio.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100 y H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en `bfloat16` y en 6 GB o mas con cuantizacion.
- Opciones de despliegue: transformers con `qwen3_5` y procesador de imagen; vLLM y TGI si la arquitectura esta soportada en la version desplegada; llama.cpp/Ollama solo si se generan pesos GGUF (no incluidos).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| qwen35-2b-vlm-ocr-exp11b-graft-dn035 | 2,21 mil millones | no disponible | vi, en | no disponible | VLM OCR y extraccion JSON para documentos vietnamitas |
| Qwen/Qwen3.5-2B (base) | no disponible en la informacion | no disponible | no disponible | no disponible | Modelo base multimodal general |
| Alternativas OCR/VLM de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada; la comparativa se limita al modelo base declarado.

## Limitaciones y advertencias

- El modelo esta especializado en documentos vietnamitas; el rendimiento fuera de ese dominio o en otros idiomas no esta documentado.
- No se han publicado evaluaciones cuantitativas: no hay evidencia publica de precision en extraccion, tasa de alucinacion de campos o robustez ante documentos degradados.
- Riesgo de alucinacion en campos ausentes: al generar JSON, puede inventar valores si el esquema exige campos que no aparecen en la imagen; conviene validar la salida contra JSON Schema y marcar campos nulos.
- Licencia no disponible: no se puede confirmar el uso comercial ni las obligaciones de atribucion; verificar antes de desplegar en produccion.
- El merge de pesos de dos experimentos (graft) puede introducir comportamientos inconsistentes no evaluados; el autor lo etiqueta como experimento (exp11b).
- Sin variantes cuantizadas publicadas: el despliegue eficiente requiere generar GGUF/AWQ por cuenta propia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- La fecha de creacion indicada (2026-12-10) es posterior a la consulta habitual; tratar los metadatos temporales con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp11b-graft-dn035
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revision base fijada: `15852e8c16360a2fea060d615a32b45270f8a8fc` (en el repositorio del modelo base)
- Configuracion de envio: `submission_config.json` en el repositorio del modelo
- Papers, blogs, repos y demos adicionales: no disponible
