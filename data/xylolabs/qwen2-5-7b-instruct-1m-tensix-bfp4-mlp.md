# Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP es una cuantizacion del modelo Qwen2.5-7B-Instruct-1M de Alibaba Qwen, adaptada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix. El modelo base es un transformer denso de 7.615.616.512 parametros (7,6 mil millones) con una ventana de contexto extendida hasta 1 millon de tokens, disenado originalmente para generacion de texto, razonamiento e instrucciones en ingles y chino. Esta version concreta aplica cuantizacion de bloque en punto flotante (block floating point, BFP) sobre las capas MLP en formato bfloat4_b y sobre la atencion en bfloat8_b, manteniendo el resto de pesos en bf16.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue especializado: permite ejecutar un modelo de 7B con contexto de 1M en hardware Tenstorrent (arquitectura Tensix) reduciendo el peso empaquetado a 6,262 GB en la variante BFP4, frente a los aproximadamente 15 GB de los pesos en bf16. La cuantizacion se realiza mediante la herramienta tensix-bfp-gptq, publicada por el mismo autor, y el repositorio incluye scripts de empaquetado y verificacion para ttnn.

El modelo conserva la licencia Apache 2.0 del modelo base, lo que facilita su uso comercial. Sin embargo, la model card solo declara soporte para ingles (aunque el modelo base Qwen2.5 soporta multiples idiomas) y no publica resultados de benchmarks de tareas, solo metricas de divergencia KL respecto a bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), cuantizado con block floating point para Tensix |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.000.000 tokens (heredada del modelo base Qwen2.5-7B-Instruct-1M) |
| Tipos de cuantizacion | bfloat4_b (MLP) + bfloat8_b (atencion) en variante BFP4; bfloat8_b (atencion y MLP) en variante BFP8; resto en bf16 |
| Idiomas soportados | en (segun model card); el modelo base soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos de cuantizacion en quant4.json y pack_tensix.py) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct-1M es un transformer decoder-only denso de 7,6 mil millones de parametros, entrenado por el equipo Qwen de Alibaba. La variante 1M extiende la ventana de contexto hasta 1 millon de tokens mediante tecnicas de entrenamiento con contexto largo descritas en el informe tecnico arXiv:2501.15383. El modelo original fue sometido a ajuste por instrucciones (instruction tuning) y optimizacion de preferencias, aunque la model card de esta version cuantizada no detalla la composicion exacta del dataset ni el numero de tokens de entrenamiento.

La innovacion de esta version es la cuantizacion BFP (block floating point) aplicada de forma selectiva: las capas MLP usan bfloat4_b (4 bits por bloque con exponente compartido) y las capas de atencion usan bfloat8_b, mientras que el resto de pesos permanece en bf16. Segun la model card, la variante BFP4 logra una divergencia KL media de 0,03451 frente a bf16 sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), mientras que la variante BFP8 reduce esa divergencia a 0,00154. El repositorio incluye scripts pack_tensix.py y verify_grid.py para empaquetar las matrices en el formato nativo de ttnn y verificar la integridad del round-trip.

## Capacidades

- Generacion de texto e instrucciones en ingles, heredadas del modelo base Qwen2.5-7B-Instruct-1M.
- Razonamiento multi-paso y respuesta a instrucciones complejas.
- Generacion de codigo y matematicas (capacidades del modelo base Qwen2.5).
- Soporte de contexto largo de hasta 1 millon de tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidad multilingue limitada segun la model card (solo declara en), aunque el modelo base soporta varios idiomas.
- No se documenta soporte explicito de tool calling ni function calling en esta model card, aunque el modelo base Qwen2.5-Instruct lo incluye.
- No se documenta modo thinking, vision ni audio en esta version.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar hasta 1 millon de tokens de contexto, lo que permite resumir o extraer informacion de libros completos, expedientes o bases de codigo en una sola pasada, sin necesidad de chunking.
- Despliegue en hardware Tenstorrent: la cuantizacion BFP4 reduce el peso empaquetado a 6,262 GB, lo que hace viable ejecutar un modelo de 7B con contexto de 1M en aceleradores Tensix con memoria limitada, usando ttnn y tt-metal.
- Generacion de codigo en pipelines de desarrollo: aunque la model card no detalla tool calling, el modelo base Qwen2.5-Instruct es competente en generacion de codigo; se puede integrar en asistentes de programacion o revision de parches.
- Atencion al cliente automatizada: la ventana de 1M tokens permite mantener historiales de conversacion muy largos y recuperar contexto de interacciones previas sin truncamiento.
- Investigacion en cuantizacion: el repositorio incluye metricas de divergencia KL y scripts de verificacion, lo que lo convierte en un banco de pruebas para estudiar el impacto de BFP4/BFP8 en modelos de 7B.
- Prototipado en entornos con recursos restringidos: la variante BFP8 (9,114 GB empaquetados) ofrece una alternativa de mayor fidelidad (KL 0,00154) para entornos donde la precision es critica.
- Procesamiento de corpus multilingues: aunque la model card solo declara ingles, el modelo base soporta varios idiomas; puede usarse para tareas de extraccion de informacion en textos largos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Solo se proporcionan metricas de divergencia KL respecto a bf16:

| Variante | Formato | Tamano empaquetado (GB) | KL media vs bf16 |
|---|---|---|---|
| BFP4 | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 6,262 | 0,03451 |
| BFP8 | Atencion y MLP bfloat8_b; resto bf16 | 9,114 | 0,00154 |

La KL se calcula sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante BFP4 empaquetada ocupa 6,262 GB; la BFP8, 9,114 GB. El modelo se ejecuta en aceleradores Tenstorrent Tensix, no en GPU convencionales, aunque la model card muestra un ejemplo con transformers y device_map="auto" que podria ejecutarse en GPU con suficiente memoria.
- GPU recomendadas: no especificadas en la model card; el hardware objetivo es Tenstorrent Tensix (tt-metal, ttnn, tt-forge).
- Cabe en consumer GPU: no confirmado; el peso en bf16 ronda los 15 GB, por lo que cabria en GPUs con 16 GB o mas (RTX 4090, RTX 4080), pero la cuantizacion BFP esta pensada para Tensix.
- Opciones de despliegue: ttnn (Tenstorrent), transformers (con safetensors), scripts pack_tensix.py y verify_grid.py incluidos en el repo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP | 7,6B | 1M | BFP4/BFP8 | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7,6B | 1M | bf16 | Apache 2.0 | GPU/CPU |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32K (aprox.) | bf16 | Apache 2.0 | GPU/CPU |
| Otros modelos 7B cuantizados (p. ej. GPTQ/AWQ) | ~7B | variable | 4/8 bits | variable | GPU |

No se dispone de datos de rendimiento comparativo en benchmarks de tareas para esta version cuantizada.

## Limitaciones y advertencias

- La model card solo declara soporte para ingles; el modelo base soporta mas idiomas, pero no se garantiza su calidad tras la cuantizacion.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,03451 frente a bf16, lo que puede degradar la calidad en tareas sensibles a la precision (matematicas, codigo, razonamiento complejo).
- Riesgo de alucinacion inherente al modelo base Qwen2.5-7B-Instruct-1M; la cuantizacion puede amplificarlo en contextos largos.
- El hardware objetivo es Tenstorrent Tensix; el despliegue en GPU convencional no esta documentado ni optimizado.
- No se publican benchmarks de tareas, por lo que no es posible evaluar el impacto real de la cuantizacion en MMLU, HumanEval o GSM8K.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios realizados.
- El contexto de 1M tokens puede requerir memoria significativa incluso con cuantizacion; no se documentan requisitos de memoria para contextos largos en Tensix.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Informe tecnico Qwen2.5-1M: https://arxiv.org/abs/2501.15383
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
