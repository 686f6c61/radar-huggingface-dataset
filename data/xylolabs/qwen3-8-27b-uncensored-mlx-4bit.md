# Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo Qwen/Qwen3.8-27B tras eliminar los rechazos con una proyeccion sin entrenamiento, publicada por el usuario Xylolabs (los pesos provienen de hletrd/Qwen3.8-27B-Uncensored). El modelo base Qwen3.8-27B es un modelo denso de 27.000 millones de parametros de Qwen, de tipo vision-lenguaje nativo, que entiende imagenes y videos y esta pensado para tareas agenticas de largo horizonte.

La cuantizacion reduce el peso de 29,50 GB (8 bits) a 17,74 GB repartidos en cuatro ficheros safetensors, lo que permite ejecutarlo en un Mac con Apple Silicon y al menos 32 GB de memoria unificada mediante la libreria `mlx-vlm`. El codificador de vision se mantiene sin cuantizar en BF16 y no se ha modificado.

Es relevante porque combina el rendimiento del Qwen3.8-27B original (MMLU 82,63 %, GSM8K 96,82 %) con la disponibilidad local en hardware de consumo Apple y la ausencia de rechazos, a costa de una perdida media de fidelidad de 0,0256 de divergencia KL respecto al modelo BF16 sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal con codificador de vision: 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 27B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la version alojada en Qwen Cloud anuncia 1M por defecto) |
| Tipos de cuantizacion | 4 bits (MLX); existe variante MLX 8-bit del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 4 ficheros, 17,74 GB) |

Otros datos del modelo base: dimension oculta 5120, 64 capas, embedding de 248.320 tokens (con relleno), FFN con dimension intermedia 17.408, Gated DeltaNet con 48 cabezas lineales para V y 16 para QK (dimension 128), Gated Attention con 24 cabezas Q y 4 KV (dimension 256, RoPE de 64), prediccion multi-token (MTP).

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que alterna capas de Gated DeltaNet, una forma de atencion lineal con estado recurrente, con capas de atencion completa con compuerta. El patron repetido es de tres bloques DeltaNet por cada bloque de Gated Attention, siguiendo la base arquitectonica de Qwen3.5. El modelo es vision-lenguaje nativo: integra un codificador de vision que procesa imagenes y videos junto con el modelo de lenguaje.

Los pesos publicados en este repositorio han recibido dos transformaciones respecto al Qwen3.8-27B original. Primero se eliminaron los rechazos del modelo de lenguaje mediante una proyeccion sin entrenamiento (tecnica de abliteracion), sin tocar el codificador de vision. Despues se cuantizaron a 4 bits en MLX. La model card menciona control flexible del modo think: activado por defecto, desactivable por peticion, con ajuste de profundidad mediante `reasoning_effort` y retencion de razonamiento historico con `preserve_thinking`, e indica que las etiquetas think aparecen en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Comprension de imagenes y videos nativa (pipeline image-text-to-text), incluidos diagramas tecnicos, documentos y videos de hasta una hora segun el modelo base.
- Programacion, trabajo profesional e investigacion, segun los puntos destacados de Qwen3.8.
- Ejecucion agentica: planificacion autonoma y manejo de retroalimentacion del entorno.
- Modo think configurable: se puede activar o desactivar por peticion y ajustar la profundidad de razonamiento.
- Prediccion multi-token (MTP) en el modelo base.
- Vision funcional tras la cuantizacion (el codificador de vision no se modifica y permanece en BF16).
- Comportamiento sin rechazos (abliterated/uncensored) en el modelo de lenguaje.

## Casos de uso

- Analisis de documentos e imagenes en local: el codificador de vision permite pasar capturas, diagramas o PDF renderizados y obtener descripciones o extraccion de datos sin enviar contenido a servicios externos, algo util en entornos con datos sensibles.
- Asistente de programacion con agente en un Mac: integrable con herramientas agenticas que envian instrucciones a `mlx-vlm`; el modelo base declara mejoras en planificacion y manejo de retroalimentacion del entorno.
- Investigacion academica sin censura: util para estudiar temas delicados (seguridad, ciberseguridad defensiva, contenidos de riesgo) donde los rechazos del modelo alineado dificultan el analisis, con la advertencia de que la abliteracion puede degradar la calidad.
- Generacion y revision de codigo de forma local en portatiles Apple Silicon de 32 GB o mas, evitando costes de API en tareas repetitivas como generacion de tests o refactorizaciones.
- Prototipado de aplicaciones multimodal: con pipeline image-text-to-text, sirve para construir demos de preguntas y respuestas sobre imagenes, etiquetado asistido o descripcion de escenas en un entorno de desarrollo local.
- Procesamiento de videos de larga duracion (hasta una hora segun el modelo base) para resumen o busqueda de eventos concretos, ejecutado en local con planes de memoria unificada.

## Benchmarks y rendimiento

Resultados de evaluacion del modelo base en BF16, antes de la cuantizacion y con el modo think desactivado, comparando original frente a uncensored:

| Metrica | Original | Uncensored |
|---|---:|---:|
| MMLU | 82,63 % | 82,92 % |
| GSM8K | 96,82 % | 96,66 % |
| ARC-Challenge | 72,78 % | 72,44 % |
| HellaSwag | 76,07 % | 78,13 % |
| IFEval | 80,41 % | 82,62 % |

Fidelidad de la cuantizacion frente al BF16 sin censura (evaluado en PyTorch sobre H200, ventanas de 512 tokens: 80 WikiText-2, 39 chat, 40 held-out):

| Cuantizacion | Tamano | KL WikiText-2 | KL Chat | KL Held-out | KL medio | Top-1 medio |
|---|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 17,74 GB | 0,0202 | 0,0218 | 0,0350 | 0,0256 | 93,35 % |
| MLX 8-bit | 29,50 GB | 0,0010 | 0,0017 | 0,0010 | 0,0012 | 98,73 % |

## Requisitos de hardware

- Los pesos ocupan 17,7 GB: se indica usar un Mac con Apple Silicon y al menos 32 GB de memoria unificada.
- Ejecucion mediante `mlx-vlm` (version >= 0.8.6); el flujo recomendado es `python -m mlx_vlm.generate --model ... --max-tokens 512 --prompt ...`.
- No esta contemplada la ejecucion en GPU NVIDIA por este repositorio: el formato MLX es especifico de Apple Silicon; para NVIDIA existiria el modelo BF16 sin censura (hletrd/Qwen3.8-27B-Uncensored) y el original Qwen3.8-27B, compatibles con Transformers, vLLM, SGLang, TokenSpeed.
- Latencia y throughput para este repositorio: no disponible.
- No se han publicado rechazos previos y posteriores en la informacion extraida, aunque la model card remite a BENCHMARKS.md para esos datos.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Contexto | Licencia | Fidelidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-MLX-4bit (este) | 27B | 4 bits MLX | 17,74 GB | no disponible | Apache-2.0 | KL medio 0,0256, top-1 93,35 % |
| Qwen3.8-27B-Uncensored-MLX-8bit | 27B | 8 bits MLX | 29,50 GB | no disponible | Apache-2.0 | KL medio 0,0012, top-1 98,73 % |
| hletrd/Qwen3.8-27B-Uncensored | 27B | BF16 | no disponible | no disponible | Apache-2.0 | referencia de fidelidad |
| Qwen/Qwen3.8-27B (original) | 27B | BF16 | no disponible | no disponible en la informacion extraida | Apache-2.0 | sin abliterar; con rechazos |

## Limitaciones y advertencias

- Alucinacion: como cualquier LLM de este tamano, puede inventar hechos; la cuantizacion a 4 bits introduce una divergencia adicional respecto al BF16 (KL medio 0,0256, top-1 93,35 %), ligeramente mayor en texto held-out (KL 0,0350).
- La abliteracion elimina rechazos de forma no selectiva: puede generar contenido sensible sin aviso, por lo que se desaconseja su uso en productos de cara al publico sin filtros adicionales.
- Idiomas soportados y longitud de contexto no estan documentados en la informacion disponible para este repositorio.
- Licencia Apache-2.0 con NOTICE y copyright de 2026 Jiyong Youn (hletrd); revisar NOTICE antes de redistribuir.
- Exclusivo de Apple Silicon (MLX); no ejecutable tal cual en CUDA.
- La model card advierte de que en 2026-12-22 se reemplazaron los cuatro ficheros de pesos: descargas antiguas deberian repetirse para obtener el modelo actualizado con menor KL (0,0397 -> 0,0202).
- El recuento de parametros del hub esta sin verificar y no debe usarse para inferir tamano ni VRAM.
- La precision con ventanas largas no se documenta; las evaluaciones de fidelidad se hicieron sobre ventanas de 512 tokens.

## Enlaces

- Repositorio: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Version BF16 sin censura: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored
- Variante MLX 8-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
- Documentacion de benchmarks citada en la card: BENCHMARKS.md, accuracy-by-size.csv y MANIFEST dentro del repositorio hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- Servicio gestionado del modelo base: https://www.qwencloud.com/models/qwen3.8-27b
