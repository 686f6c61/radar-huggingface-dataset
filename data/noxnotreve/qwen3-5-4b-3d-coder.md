# NoxNotreve/Qwen3.5-4B-3D-Coder

## Resumen

Qwen3.5-4B-3D-Coder (LiteRT-LM) es una conversión al formato `.litertlm` del modelo `ccore/Qwen3.5-4B-3D-Coder`, un ajuste fino de `Qwen/Qwen3.5-4B` orientado a la generación de escenas 3D interactivas en Three.js. La conversión la publica el usuario NoxNotreve usando `litert-torch` (commit 115a1360) con el parche para Qwen3.5 de `hf-to-litertlm`, y está pensada para ejecución en dispositivo (on-device) mediante el runtime LiteRT-LM de Google (versión 0.19.0). El modelo base no es un lanzamiento oficial de Qwen: es un early preview de CCORE.

La arquitectura es la de Qwen3.5-4B: 32 capas decodificadoras que repiten tres capas de atención lineal Gated DeltaNet por cada capa de atención completa, tamaño oculto de 2560, 16 cabezas de consulta y 4 de clave/valor de 256 dimensiones en las capas de atención completa, y un vocabulario ligado de 248.320 entradas. Estos ficheros contienen únicamente el decodificador de texto (la torre de visión no se ha convertido): entrada de texto, salida de texto.

El interés de esta ficha reside en que empaqueta un modelo de 4B en unos 2,7 GB con cuantización mixta int4/int8 y lo hace ejecutable en CPU y GPU de un Mac, con soporte de tool calling declarado en los metadatos. Es relevante para quien necesite generar código Three.js de forma local, sin dependencia de la nube, aceptando las limitaciones de un runtime todavía joven y de un modelo de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 32 capas con patrón 3:1 de Gated DeltaNet (atención lineal) y atención completa; tamaño oculto 2560; 16 cabezas Q y 4 KV de 256 dim en capas de atención completa |
| Parametros totales | 4B (heredados de Qwen3.5-4B; no se detalla desglose en la información disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 o 32.768 tokens según fichero (longitud de la caché KV) |
| Tipos de cuantizacion | Pesos: int4 blockwise-32 (min-max) en capas lineales, int8 per-channel en embedding y capa de salida (ligados), 48 proyecciones `in_proj_a`/`in_proj_b` de Gated DeltaNet en float32; activaciones fp32 en GPU |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); dos ficheros: `mixed_int4_ekv16384` (2.711 MB) y `mixed_int4_ekv32768` (2.768 MB) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino completo de los parámetros de lenguaje de Qwen3.5-4B, con el codificador de visión congelado, seguido de una etapa corta de LoRA. Según el informe técnico del autor original, el entrenamiento se realizó sobre el dataset `ccore/ThreeJS-3D-Scenes`: 3.933 escenas de entrenamiento (cada una con prompt, traza de razonamiento completa y respuesta HTML íntegra) y 213 escenas de validación excluidas de la actualización de pesos. La tarea objetivo es escribir un único fichero HTML autocontenido que renderice una escena 3D interactiva en Three.js a partir de una descripción.

La innovación arquitectónica relevante es el uso de Gated DeltaNet como mecanismo de atención lineal intercalado con atención completa en proporción 3:1, lo que reduce el coste de la caché KV frente a un transformer denso equivalente. La conversión a LiteRT-LM aplica cuantización mixta (int4 en lineales, int8 en embedding/salida, fp32 en las proyecciones sensibles de Gated DeltaNet) y declara activaciones fp32 en GPU. Los ficheros se distribuyen con la plantilla en modo "thinking off": el template escribe siempre el bloque de pensamiento vacío tras el aperturador del asistente, los metadatos declaran `supports_thinking: false` y `enable_thinking` no tiene efecto. El 2026-11-03 se actualizaron los metadatos para incluir el formato de tool call de LiteRT-LM v0.19.0 (`tool_call_config`, `supports_function_calling: true`), de modo que el runtime devuelve las llamadas a herramientas como tales y no como texto.

## Capacidades

- Generación de texto y código, con especialización en escenas 3D interactivas de Three.js: produce un HTML autocontenido a partir de una descripción de escena.
- Soporte de tool calling / function calling declarado en los metadatos (`supports_function_calling: true`) y verificado con 3 de 3 prompts de herramienta por fichero en LiteRT-LM 0.19.0 sobre CPU de Mac.
- Entrada y salida exclusivamente de texto: la torre de visión no está convertida.
- Sin modo de razonamiento: el pensamiento está desactivado de forma fija; no se genera traza de razonamiento en ninguno de los dos modos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ejecución on-device en CPU y GPU de Mac mediante LiteRT-LM.

## Casos de uso

- Generación local de prototipos Three.js: dado un prompt descriptivo, el modelo escribe un HTML autocontenido con la escena 3D, útil para iterar rápidamente en demos sin conexión a servicios en la nube.
- Herramienta de autoría en el navegador o en el escritorio: integrada mediante LiteRT-LM, permite que un editor genere escenas de ejemplo a partir de texto en máquinas sin GPU dedicada.
- Asistente de código para gráficos web: el soporte de tool calling permite que un agente invoque funciones de renderizado o validación y reciba la llamada estructurada en lugar de texto plano.
- Validación de pipelines de generación de código: las 213 escenas de validación del dataset base sirven como conjunto de pruebas para medir si el modelo produce scripts Three.js sintácticamente correctos.
- Educación y experimentación con atención lineal: el patrón Gated DeltaNet permite estudiar el comportamiento de modelos híbridos en tareas de código con contexto de hasta 32K tokens.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con pesos de ~2,7 GB, el modelo no envía prompts a servidores externos, adecuado para prototipos con datos sensibles.
- Investigación sobre cuantización: los dos ficheros (16K y 32K) permiten comparar el impacto de la longitud de caché KV y de la receta int4/int8 en la calidad del código generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). Los únicos datos de rendimiento son de velocidad de decodificación y de validación cualitativa:

| Medicion | Valor |
|---|---|
| Decodificación, fichero 16K, CPU de Mac Studio (M4 Max), `litert-lm` 0.19.0, prefill 1.024 tokens, 256 generados | 14,8 tok/s |
| Decodificación, fichero 32K, CPU de Mac, `litert-lm` 0.19.0 | 10,9 tok/s |
| Decodificación, fichero 16K, GPU de Mac mediante CLI C++ con `--sampler_handles_input=false` | 48,2 tok/s |
| Relación de velocidad 16K frente a 32K en CPU y GPU de Mac | ~1,35x más rápido el 16K |
| Chequeo de escenas, GPU de Mac vía CLI C++ | 4 de 7 escenas superadas (mismas 4 para ambos ficheros; el modelo PyTorch fp16 también 4 de 7) |
| Chequeo de escenas, fichero 32K, CPU de Mac vía paquete `litert-lm` | 3 de 6 escenas (PyTorch fp16: 4 de 6) |
| Chequeo de escenas, GPU de Mac vía paquete PyPI (ruta por defecto) | 6 de 10 respuestas del fichero 32K con error de sintaxis; 3 de 3 del 16K con error |
| Tool calls, CPU de Mac, LiteRT-LM 0.19.0 | 3 de 3 prompts por fichero devueltos como tool call |

## Requisitos de hardware

- Tamaño en disco: 2.711 MB (fichero 16K) y 2.768 MB (fichero 32K); el repositorio completo ocupa 5,5 GB.
- VRAM/RAM estimada para inferencia: no se especifica un mínimo en la información disponible; por el tamaño de los ficheros, se requiere al menos ~3 GB de memoria libre más el espacio de la caché KV.
- GPU recomendadas: no se detallan modelos de GPU de escritorio; las mediciones se realizaron en un Mac Studio con Apple M4 Max (CPU y GPU).
- ¿Cabe en GPU de consumo? No hay datos para GPUs NVIDIA/AMD de consumo; el modelo está empaquetado para el runtime LiteRT-LM y se ha probado en hardware Apple.
- Opciones de despliegue: LiteRT-LM 0.19.0 (paquete `litert-lm` de PyPI, CLI C++ `litert_lm_advanced_main` compilado desde el código fuente, y paquete Swift). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Latencia y throughput: 14,8 tok/s (16K, CPU de Mac), 10,9 tok/s (32K, CPU de Mac) y 48,2 tok/s (16K, GPU de Mac vía CLI C++ con `--sampler_handles_input=false`).
- Advertencia de ejecución: en Mac, la GPU solo es fiable a través del CLI C++ con `--sampler_handles_input=false`; la ruta por defecto del paquete PyPI y del paquete Swift rompe el código largo. Con el paquete `litert-lm` en Mac se recomienda usar la CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-3D-Coder (LiteRT-LM) | 4B | 16K / 32K | `.litertlm` | Apache-2.0 | Conversión on-device; solo texto; sin benchmarks publicados |
| ccore/Qwen3.5-4B-3D-Coder | 4B | No disponible | Pesos originales (no detallado) | Apache-2.0 | Modelo base; incluye torre de visión; pensado para fine-tuning y despliegue general |
| Qwen/Qwen3.5-4B | 4B | No disponible | No detallado | No disponible en la información | Modelo original de Qwen; base del ajuste fino de CCORE |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estos modelos entre sí; la comparación se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- Modelo de nicho: el ajuste fino está orientado a escenas Three.js; su rendimiento en código general o en otras tareas no está documentado.
- Sin benchmarks publicados: no hay métricas de calidad (MMLU, HumanEval, etc.) que permitan evaluar su precisión frente a alternativas.
- Sin visión: la torre de visión del modelo base no se ha convertido; solo acepta y produce texto.
- Sin modo de razonamiento: el template fuerza el pensamiento vacío y `enable_thinking` no tiene efecto.
- Riesgo de alucinación: no documentado explícitamente, pero inherente a un modelo de 4B ajustado sobre un dataset pequeño (3.933 escenas); la validación cualitativa mostró fallos de sintaxis en varias respuestas.
- Limitación de contexto: la caché KV debe contener el prompt y la respuesta completa; 41 de las 213 escenas de validación superan los 16.384 tokens y requieren el fichero de 32K. Una respuesta que alcanza el final de la caché se trunca sin error y sin `</html>`.
- Inestabilidad del runtime: en Mac, la GPU por defecto del paquete PyPI y del paquete Swift produce código con errores de sintaxis; es necesario el CLI C++ con `--sampler_handles_input=false`. La GPU solo pasó 4 de 7 escenas en el chequeo.
- Licencia Apache-2.0: permite uso comercial, pero al derivar de Qwen3.5-4B conviene verificar las condiciones del modelo original (no disponibles en la información).
- Conversión no oficial: el autor de la conversión no es el autor del modelo base ni Qwen; los ficheros pueden contener diferencias respecto al modelo original.
- Idiomas: no se especifican; el dataset de entrenamiento parece centrado en inglés.

## Enlaces

- Repositorio Hugging Face de la conversión: https://huggingface.co/NoxNotreve/Qwen3.5-4B-3D-Coder
- Modelo base: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Informe técnico del modelo base: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder/blob/main/Qwen3.5-4B-3D-Coder_Technical_Report.pdf
- Dataset de entrenamiento: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes
- LiteRT-LM (repositorio): https://github.com/google-ai-edge/LiteRT-LM
- Configuración Qwen3.5 en LiteRT-LM v0.19.0: https://github.com/google-ai-edge/LiteRT-LM/blob/v0.19.0/models/qwen3_5/LlmMetadataProto.pbtext
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
