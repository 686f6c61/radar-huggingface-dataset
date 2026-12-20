# Xylolabs/granite-4.2-30b-MLX-8bit

## Resumen

`Xylolabs/granite-4.2-30b-MLX-8bit` es una cuantización de 8 bits en formato MLX del modelo `ibm-granite/granite-4.2-30b` de IBM, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería `mlx` y `ml-explore/mlx-lm`. El modelo base pertenece a la familia Granite 4.2 de IBM, orientada a generación de texto y conversación, con un tamaño nominal de 30 000 millones de parámetros. Esta variante reduce el peso del modelo a 31,11 GB en disco mediante cuantización afín de 8 bits con grupo de 64 (`8-bit affine g=64`), manteniendo normas, escalas y sesgos en BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 30B en equipos Mac con memoria unificada de 48 GB o superior, algo inviable con los pesos originales en BF16. El autor reporta una divergencia KL media de 0,004315 en WikiText-2 y un 97,45 % de acuerdo top-1 frente a la referencia BF16, lo que indica una degradación muy baja respecto al modelo original. Se distribuye bajo licencia Apache 2.0 y está pensada para inferencia local en macOS con `mlx_lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Granite 4.2; no se detalla en la información proporcionada) |
| Parametros totales | 30 000 millones (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 32 000 tokens (según la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits afín con grupo de 64 (normas, escalas y sesgos en BF16); existe también una variante MLX 4-bit OBS del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx` |
| Tamano del repositorio | 31,11 GB |
| Modelo base | ibm-granite/granite-4.2-30b (relación: quantized) |
| Pipeline | text-generation |
| Librería | mlx |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna del modelo base `ibm-granite/granite-4.2-30b` (tipo de transformer, número de capas, dimensiones, uso de atención lineal o híbrida, ni si emplea mezcla de expertos). Tampoco se detallan el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Lo que sí documenta esta ficha es el proceso de cuantización: Xylolabs aplica una cuantización afín de 8 bits con tamaño de grupo 64 sobre los pesos del modelo base (revisión `9e668ce1`), manteniendo las normas, escalas y sesgos en BF16 para preservar precisión. El autor publica métricas de fidelidad frente a la referencia BF16 en WikiText-2 y en prosa reservada (held-out), con divergencia KL media y acuerdo top-1. No se mencionan innovaciones adicionales como decodificación especulativa o modos de razonamiento en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (`text-generation`, etiqueta `conversational`).
- Ejecución local en Apple Silicon mediante `mlx_lm` (comando `mlx_lm.generate`).
- Contexto de hasta 32 000 tokens según la tabla de hardware del autor.
- No se documentan en la información disponible capacidades de visión, audio, tool calling, function calling, agentes, modo de razonamiento ni etiquetas think.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede gestionar diálogos multi-turno con hasta 32 000 tokens de contexto en un Mac con 48 GB o más de memoria unificada, sin depender de servicios en la nube.
- Generación de texto en portátiles Apple Silicon: con 31,11 GB de pesos en 8 bits, cabe en un MacBook Pro de 48 GB, lo que permite prototipar aplicaciones de generación de texto en local.
- Evaluación de cuantizaciones: investigadores pueden comparar esta variante 8-bit con la 4-bit OBS del mismo autor usando las métricas de KL y acuerdo top-1 publicadas, para decidir el equilibrio entre tamaño y fidelidad.
- Procesamiento de documentos largos: el contexto de 32K tokens permite resumir o extraer información de documentos extensos en un flujo local.
- Desarrollo y depuración de pipelines MLX: sirve como referencia para validar integraciones con `ml-explore/mlx-lm` antes de desplegar en producción.
- Investigación reproducible: al estar bajo Apache 2.0 y publicarse las métricas de fidelidad frente a BF16, es adecuado para experimentos que requieren comparar resultados con el modelo original.
- Generación de contenido en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, los datos no salen del equipo.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (8-bit affine g=64, BF16 norms/scales/biases) | 31,11 GB | 0,004315 | 97,45 % | 0,002718 | 97,95 % |
| Xylolabs MLX 4-bit (OBS) | 21,52 GB | 0,05366083515804003 | 90,8970588235294 % | 0,03195471504384349 | 93,07843137254902 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 31,11 GB de pesos en 8 bits; el autor indica que cabe en equipos con 48 GB de memoria unificada o más.
- Hardware recomendado según el autor: MacBook Pro o Mac mini con 48 GB; MacBook Pro o Mac Studio con 64 GB; Mac Studio con 128 GB; Mac Studio Ultra con 256 GB. En todos los casos con contexto de 32K.
- GPU consumer: no aplica directamente, ya que el formato MLX está orientado a Apple Silicon; no se documenta soporte en GPUs NVIDIA o AMD en la información disponible.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/granite-4.2-30b-MLX-8bit --prompt "Hello"`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Tamano en disco |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-30b-MLX-8bit | 30B (nominal) | 32K | MLX 8-bit | Apache 2.0 | 31,11 GB |
| Xylolabs/granite-4.2-30b-MLX-4bit (OBS) | 30B (nominal) | 32K (según tabla del autor) | MLX 4-bit | Apache 2.0 | 21,52 GB |
| ibm-granite/granite-4.2-30b (base) | 30B (nominal) | no disponible | safetensors (BF16) | Apache 2.0 | no disponible |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría (mismo tamaño o misma tarea) con datos verificables.

## Limitaciones y advertencias

- La cuantización introduce una degradación medible: 0,004315 de KL media en WikiText-2 y un 97,45 % de acuerdo top-1 frente a BF16; no es idéntico al modelo original.
- El recuento de parámetros de 30B procede del nombre del modelo y está marcado como no verificado en la información de Hugging Face.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse también la licencia y condiciones del modelo base `ibm-granite/granite-4.2-30b`.
- El formato MLX está orientado a Apple Silicon; no se documenta compatibilidad con otros aceleradores.
- El contexto máximo documentado es de 32 000 tokens; superarlo puede degradar la calidad.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento, por lo que no deben asumirse en producción.
- El modelo tiene 344 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Variante MLX 4-bit OBS: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-4bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/granite-4.2-30b-mlx-8bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
