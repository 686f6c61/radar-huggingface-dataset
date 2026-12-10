# tanphongsudo/qwen35-2b-vlm-ocr-soup3h3-exp3-exp3b-exp5-a065

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-soup3h3-exp3-exp3b-exp5-a065` es un ajuste fino de tipo vision-lenguaje (image-text-to-text) construido sobre `Qwen/Qwen3.5-2B`. Lo desarrolla el usuario independiente tanphongsudo y esta orientado especificamente a la extraccion estructurada de documentos vietnamitas, combinando tareas de JSON guiado por esquema (Part 1 Schema-Guided JSON) e induccion de esquemas (Part 2 Schema Induction).

El modelo parte de la arquitectura Qwen3.5 en su variante de 2B parametros (2.213.241.664 parametros reales segun safetensors) y se distribuye como un merge en `bfloat16` de 16 bits, con un peso total de repositorio de 4,4 GB. La tecnica de construccion es un "Model Soup" ponderado de tres experimentos (Exp3, Exp3b y Exp5) con coeficientes 0,22 / 0,22 / 0,21 y una suma alpha de 0,65, lo que sugiere una consolidacion de pesos en lugar de un entrenamiento adicional sobre el merge.

Es relevante para quien necesite OCR y extraccion de campos en vietnamita con un modelo pequeno desplegable en hardware modesto, aunque se trata de un artefacto de investigacion con cero descargas y sin licencia declarada, lo que limita su uso en produccion sin verificacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (image-text-to-text) basado en Qwen3.5 |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en bfloat16 (16 bits); no se publican GGUF ni otras variantes |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (merged-16bit) |
| Modelo base | Qwen/Qwen3.5-2B (revision fijada 15852e8c16360a2fea060d615a32b45270f8a8fc) |
| Tipo de exportacion | merged |
| Tamano del repositorio | 4,4 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `Qwen/Qwen3.5-2B`, un transformer multimodal de 2B parametros orientado a entrada imagen-texto y salida de texto. Sobre esa base se ha realizado un ajuste fino para dos tareas de extraccion documental en vietnamita: generacion de JSON condicionada por un esquema (schema-guided) e induccion de esquemas a partir de documentos. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica documentada es el proceso de consolidacion: un Model Soup tridireccional del mismo "basin" en float32 sobre HTML3770, con pesos 0,22 para Exp3, 0,22 para Exp3b y 0,21 para Exp5, y una suma alpha de 0,65. El resultado se exporta como merge en `bfloat16`. No se especifican detalles sobre atencion lineal, decodificacion especulativa ni otras optimizaciones de inferencia.

## Capacidades

- Extraccion de texto e informacion desde imagenes de documentos (OCR) con salida estructurada.
- Generacion de JSON guiado por esquema para campos de documentos vietnamitas.
- Induccion de esquemas: inferir la estructura de campos de un documento sin esquema previo.
- Procesamiento image-text-to-text (entrada de imagen y texto, salida de texto).
- Conversacion multi-turno (tag conversational).
- Soporte de vietnamita e ingles.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y devuelve un JSON con los campos definidos por esquema, adecuado para pipelines de contabilidad automatizada.
- Extraccion de datos de formularios administrativos: con schema-guided JSON se pueden mapear campos como nombre, direccion o numero de identificacion a una estructura fija para su insercion en bases de datos.
- Induccion de esquemas en documentos desconocidos: cuando no existe un esquema previo, el modelo puede proponer la estructura de campos del documento para su posterior validacion humana.
- Procesamiento de documentos de identidad y contratos en vietnamita: el ajuste especifico en vietnamita lo hace adecuado para KYC y gestion documental en ese idioma.
- Preprocesado en pipelines RAG: convertir imagenes de documentos en JSON estructurado antes de indexar el contenido en un sistema de recuperacion.
- Prototipado rapido en entornos con recursos limitados: al ser un modelo de 2B en bfloat16 (4,4 GB de repositorio), puede ejecutarse en una sola GPU de consumo para pruebas de concepto de OCR estructurado.
- Traduccion asistida de documentos vi-en: aunque no es su objetivo principal, el soporte bilingue permite extraer y normalizar contenido en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 4,5-5 GB solo para pesos, mas memoria para el procesador de vision y el KV cache; se recomienda al menos 8 GB de VRAM.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en bfloat16; con cuantizacion a 8 bits o 4 bits (si se generan variantes) cabria en 6 GB o menos.
- Opciones de despliegue: transformers (libreria declarada), servidores compatibles con endpoints; no se publican pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| qwen35-2b-vlm-ocr-soup3h3 (este) | 2,21B | no disponible | vi, en | no disponible | OCR y extraccion documental vietnamita |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | multilingue | no disponible en esta ficha | Vision-lenguaje general |
| Qwen2.5-VL-3B | ~3B | no disponible | multilingue | Apache 2.0 (segun publicacion habitual) | Vision-lenguaje general |
| Donut (OCR documental) | ~0,2B | no disponible | multilingue | MIT (segun publicacion habitual) | OCR y extraccion de documentos |

La comparativa con alternativas especializadas en OCR documental es limitada porque no se publican metricas de rendimiento para este modelo. Frente a la base Qwen3.5-2B, la diferencia es el ajuste especifico en vietnamita y salida JSON; frente a Donut, el tamano es mayor pero el soporte de vietnamita y schema induction es el diferenciador declarado.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor o verificar el repositorio antes de desplegarlo en produccion.
- Modelo de investigacion con cero descargas y cero likes: no hay evidencia de validacion por la comunidad ni de robustez en dominios distintos al de entrenamiento.
- Riesgo de alucinacion inherente a modelos generativos de 2B, especialmente en la induccion de esquemas sin referencia.
- Cobertura limitada a vietnamita e ingles; el rendimiento en otros idiomas no esta documentado.
- No se publican datos de contexto maximo, por lo que documentos muy largos o imagenes de alta resolucion pueden exceder la ventana soportada.
- El proceso de Model Soup con suma alpha de 0,65 puede implicar pesos parcialmente promediados con posible perdida de especializacion frente a los experimentos individuales.
- No hay variantes cuantizadas oficiales (GGUF, AWQ, GPTQ); la conversion a otros formatos corre por cuenta del usuario.
- Fecha de creacion futura (2026-12-10) en los metadatos, lo que sugiere posible inconsistencia en el registro del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-soup3h3-exp3-exp3b-exp5-a065
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revision fijada del base: 15852e8c16360a2fea060d615a32b45270f8a8fc
- Metadatos de envio: `submission_config.json` dentro del repositorio
