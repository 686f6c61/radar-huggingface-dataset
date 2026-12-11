# StillDeadcode/qwen3.8-27b-uncensored-fp8

## Resumen

Qwen3.8-27B Uncensored FP8 + DFlash2 es un contenedor `.rad` de 28,67 GiB preparado para el motor de inferencia radiance sobre GPUs AMD RDNA4 con ROCm. Empaqueta el checkpoint orcarouter/Qwen3.8-27B-Uncensored-FP8 (una versión del Qwen3.8-27B de 27.000 millones de parámetros a la que se ha aplicado "abliteration" para eliminar su dirección de rechazo) junto con la torre de visión en bf16 y el drafter de difusión por bloques z-lab/Qwen3.8-27B-DFlash2 para decodificación especulativa. Lo publica el usuario StillDeadcode y es un artefacto de despliegue, no un entrenamiento nuevo: los pesos provienen del modelo base sin modificar salvo la recuantización de ciertas capas.

El interés es doble. Por un lado, demuestra un flujo de cuantización mixta (FP8 E4M3 con escala por bloque 128×128 para los pesos principales, MXFP4 para las lineales del drafter y una cabeza de vocabulario en 2 bits con rescoring contra la cabeza FP8 del modelo) empaquetado en un único fichero. Por otro, apunta a un nicho concreto: servir un modelo multimodal de 27B con contexto de 262.144 tokens en hardware AMD de consumo profesional (Radeon AI PRO R9700), con throughput de hasta 331 tok/s agregados en cuatro streams.

Es relevante ahora porque el ecosistema de inferencia para RDNA4 con ROCm todavía tiene pocas opciones integradas, y este contenedor incluye visión, tool calling, salida estructurada y decodificación especulativa en un solo artefacto. La contrapartida es que el alineamiento de seguridad ha sido eliminado deliberadamente y que el formato `.rad` solo lo consume radiance 1.2.3 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje Qwen3.8-27B + torre de visión de 27 bloques); drafter DFlash2 de difusión por bloques para decodificación especulativa |
| Parametros totales | 27 000 millones (modelo base); tamaño del fichero 28,67 GiB |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262 144 tokens entrenados; 200 000 probados |
| Tipos de cuantizacion | Pesos principales FP8 E4M3 con escala por bloque 128×128 (escala bf16); lm_head en FP8 por bloques; drafter en OCP-MXFP4 (grupo 32, escala E8M0); cabeza de vocabulario del drafter en 2 bits con rescoring de los 32 candidatos top contra la cabeza FP8; visión en bf16; KV cache en FP8 |
| Idiomas soportados | no disponible (la model card no enumera idiomas; los prompts de prueba incluyen inglés, alemán, código y JSON) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.rad` (radiance); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de 27.000 millones de parámetros con torre de visión de 27 bloques, servido en FP8 E4M3 con escala por bloque de 128×128. Sobre él se acopla un drafter DFlash2 de difusión por bloques, cuyas lineales se recuantizan a OCP-MXFP4 y cuya cabeza de vocabulario se comprime a códigos de 2 bits; el motor rescorea los 32 candidatos más probables contra la cabeza FP8 del modelo principal. Al ser decodificación especulativa verificada, los borradores afectan a la velocidad pero no al contenido generado. El drafter fue entrenado sobre el modelo original y se reutiliza aquí sin reentrenamiento.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base. La "abliteration" consiste en eliminar la dirección de rechazo del checkpoint FP8 original, operación documentada en la model card del modelo fuente (orcarouter/Qwen3.8-27B-Uncensored-FP8), no en este repositorio. El contenedor se genera con la herramienta `rad-convert` aplicando la receta `q38-27b-fp8-df2.recipe`, que solo especifica las capas recuantizadas; el resto de pesos se copia tal cual del checkpoint.

## Capacidades

- Generación de texto y razonamiento, incluyendo prompts con cadenas de razonamiento (los tests incluyen dos prompts de razonamiento).
- Generación de código en varios lenguajes (los benchmarks internos usan Rust y código genérico).
- Comprensión de imágenes y vídeo en peticiones de chat: formatos PNG, JPEG, WebP, GIF, BMP, TIFF y AVIF para imagen; MP4, WebM, MKV, MPEG-TS y AVI con H.264, HEVC, VP8, VP9 o AV1 para vídeo.
- Tool calling y function calling a través de la API compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`).
- Salida estructurada (JSON y esquemas).
- Decodificación especulativa con profundidad elegida automáticamente (`--num-speculative-tokens N` para fijarla, `0` para desactivarla).
- Capacidades multilingües: no documentadas formalmente, aunque los prompts de prueba incluyen alemán.
- Modo "uncensored": responde a peticiones que el modelo original rechaza.

## Casos de uso

- Asistente de código en producción: el modelo alcanza 177 tok/s en generación de código en un solo stream con dos R9700, y soporta tool calling y salida estructurada, lo que permite integrarlo en pipelines de CI/CD o en un IDE con llamadas a herramientas.
- Análisis de documentos con imágenes: la torre de visión en bf16 procesa capturas, escaneos y diagramas dentro de la misma ventana de 200.000 tokens que el texto, útil para extraer datos de facturas o informes mixtos.
- Procesamiento de vídeo para moderación o etiquetado: acepta MP4, WebM, MKV, MPEG-TS y AVI con códecs H.264, HEVC, VP8, VP9 y AV1, lo que cubre la mayoría de pipelines de ingesta.
- Atención al cliente multi-turno: con 200.000 tokens de contexto probados y KV cache en FP8, permite mantener historiales largos y documentación de referencia en la misma sesión.
- Investigación sobre alineamiento y negativas: al tener la dirección de rechazo eliminada, sirve para estudiar comportamiento sin filtros, comparar respuestas frente al modelo original o auditar sesgos.
- Despliegue en clústeres AMD: con `--tp 2` sobre dos Radeon AI PRO R9700 (gfx1201) se obtienen 331 tok/s agregados en cuatro streams, adecuado para servir a varios usuarios concurrentes en hardware ROCm.
- Generación de JSON para automatización: la salida estructurada combinada con el drafter (que acelera la generación repetitiva) encaja en tareas de extracción y transformación de datos por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye mediciones de velocidad propias:

| Metrica | Este fichero | Fichero anterior (1.2.2, drafter FP8) |
|---|---|---|
| Un stream, media de ocho prompts (tok/s) | 139 | 124 |
| Un stream, prosa (tok/s) | 86 | 77 |
| Un stream, código (tok/s) | 177 | 161 |
| Cuatro streams, total (tok/s) | 331 | 292 |

Condiciones: decodificación greedy, 768 tokens por prompt, ocho prompts (prosa, código, una explicación, JSON, Rust, alemán y dos con razonamiento), profundidad 7, `--max-num-seqs 8 --max-model-len 200000 --kv-cache-dtype fp8`, sobre 2× Radeon AI PRO R9700 (gfx1201) con `--tp 2`.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 28,67 GiB; con KV cache en FP8 y contexto de 200.000 tokens la huella crece de forma notable, por lo que en la práctica se necesita agregar memoria entre GPUs.
- Configuración probada: 2× Radeon AI PRO R9700 (gfx1201, RDNA4) con `--tp 2` y ROCm.
- GPUs recomendadas: Radeon AI PRO R9700 como plataforma de referencia; otras GPUs RDNA4 con ROCm podrían funcionar, pero no están documentadas.
- No cabe en una GPU de consumo convencional de 24 GB; requiere al menos dos aceleradores de gama profesional o un pool de memoria equivalente.
- Motor de despliegue: exclusivamente radiance 1.2.3 o superior (versiones anteriores rechazan el fichero). No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.rad` es propietario.
- Servidor compatible con la API de OpenAI en `/v1/chat/completions` y `/v1/completions`.
- Throughput: 139 tok/s en un stream (media de ocho prompts), 177 tok/s en código, 331 tok/s agregados en cuatro streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| StillDeadcode/qwen3.8-27b-uncensored-fp8 (este) | 27B | 262 144 (200K probados) | Apache 2.0 | `.rad` (radiance, ROCm/RDNA4) | Incluye visión, drafter DFlash2 y alineamiento eliminado |
| orcarouter/Qwen3.8-27B-Uncensored-FP8 | 27B | no disponible | Apache 2.0 | FP8 (formato estándar) | Modelo fuente sin drafter ni empaquetado para radiance |
| z-lab/Qwen3.8-27B-DFlash2 | no disponible (drafter) | no disponible | no disponible | bf16 | Drafter de difusión por bloques para decodificación especulativa |
| Qwen3.8-27B original | 27B | 262 144 | Apache 2.0 | safetensors y variantes | Modelo con alineamiento intacto; sirve como referencia de comportamiento |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El alineamiento de seguridad ha sido eliminado: el modelo responde a peticiones que el original rechaza, lo que incluye contenido potencialmente dañino. No es apto para despliegues públicos sin filtros externos.
- Riesgo de alucinación no cuantificado; no hay evaluaciones publicadas de fidelidad factual.
- Dependencia estricta de radiance 1.2.3 o superior y de hardware AMD RDNA4 con ROCm; no hay portabilidad a otros motores ni a GPUs NVIDIA.
- El formato `.rad` es propietario y no inspeccionable con herramientas estándar de safetensors o GGUF.
- Idiomas soportados no documentados; el multilingüismo más allá del inglés y el alemán no está verificado.
- El drafter se entrenó sobre el modelo original, no sobre la variante abliterated; aunque la verificación garantiza corrección del output, la tasa de aceptación podría diferir de la reportada.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de alineamiento traslada al operador toda la responsabilidad legal y ética sobre el contenido generado.
- Contexto de 262.144 tokens entrenados pero solo 200.000 probados; más allá de esa cifra el comportamiento no está validado.
- Repositorio con 0 descargas en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StillDeadcode/qwen3.8-27b-uncensored-fp8
- Modelo base (uncensored FP8): https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-FP8
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
