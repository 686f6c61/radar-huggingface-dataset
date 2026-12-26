# netprojects/Qwen4-35B-A3B-DSpine2-b8-MLX

## Resumen

Este repositorio contiene el drafter DSpine2 para el modelo Qwen4-35B-A3B, convertido al formato MLX para su uso en Apple Silicon. DSpine2 es una técnica de decodificación especulativa desarrollada por Tencent que propone 7 tokens por paso y deja que el modelo objetivo (Qwen4-35B-A3B) los verifique en una sola pasada, manteniendo una salida greedy idéntica a la decodificación estándar. El paquete lo publica netprojects (Paris Michalas) como adaptación comunitaria, no afiliada a Tencent ni a Alibaba/Qwen.

La relevancia de este lanzamiento es práctica: permite acelerar la inferencia de un modelo MoE de 35B parámetros totales (A3B indica aproximadamente 3B parámetros activos) en Macs con chip Apple Silicon, con incrementos medidos de hasta 2,1x en edición de código, 1,7x en matemáticas y 1,5x en prompts largos de 26K tokens, sin alterar la salida greedy. La versión 0.2 incorpora el drafter publicado por Tencent el 25 de diciembre de 2026, con un diseño más ligero que reporta 4,24 tokens aceptados por verificación de media, frente a 3,05 de DFlash2.

El repositorio pesa 2,3 GB y contiene los pesos bf16 originales de Tencent en `model.safetensors` (1,1 GB), que la librería `dspine2-mlx` convierte a 4 bits durante la carga. Los metadatos del Hub reportan 561.003.636 parámetros de pesos completos, coherente con el tamaño de un drafter ligero y no con el modelo objetivo completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa DSpine2 (propone 7 tokens por paso) para modelo objetivo MoE Qwen4-35B-A3B |
| Parámetros totales | 561.003.636 (pesos del drafter según metadatos del Hub) |
| Parámetros activos | no disponible (el modelo objetivo es A3B, ~3B activos; el drafter no es MoE) |
| Longitud de contexto | no disponible (depende del modelo objetivo Qwen4-35B-A3B; se han probado prompts de 26K tokens) |
| Tipos de cuantización | bf16 (pesos originales) y 4-bit (conversión en carga por `dspine2-mlx`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout MLX) |

## Arquitectura y entrenamiento

DSpine2 es un drafter de decodificación especulativa: un modelo auxiliar pequeño que propone varios tokens candidatos por paso de generación, los cuales el modelo objetivo verifica en una única pasada de forward. La versión 0.2 corresponde al drafter que Tencent publicó el 25 de diciembre de 2026, con un diseño más ligero que la versión 0.1. Según la model card, Tencent reporta 4,24 tokens aceptados por verificación de media para este drafter, frente a 3,05 para DFlash2. El drafter propone bloques de 7 tokens y el modelo objetivo Qwen4-35B-A3B los comprueba todos a la vez.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO al drafter. La model card indica que los borradores generados por esta implementación MLX coincidieron con la implementación de referencia de Tencent en 60 de 62 casos reales, y que los dos restantes solo difieren después del punto en que Qwen4 deja de aceptar el borrador. La fidelidad de la salida greedy se verificó en 20 de 20 prompts cortos: la salida con DSpine2 fue idéntica a la decodificación estándar.

## Capacidades

- Decodificación especulativa sin pérdida: mantiene salida greedy idéntica a la decodificación estándar del modelo objetivo.
- Aceleración de generación en Apple Silicon mediante MLX, con ganancias variables según el tipo de tarea.
- Integración con cualquier build MLX estándar de Qwen/Qwen4-35B-A3B en bf16 o cualquier bit width que cargue oMLX 0.8.7.
- Soporte de copia directa de filas del prompt (`--copy-rows 7`) para tareas de edición de código donde la respuesta repite texto del prompt.
- Servidor con API compatible con OpenAI en `http://127.0.0.1:8811/v1` (nombre de modelo `qwen4-dspine2`).
- Modo de generación por línea de comandos con comparación contra decodificación estándar (`--baseline`).
- Capacidades heredadas del modelo objetivo Qwen4-35B-A3B (generación de texto, razonamiento, código, matemáticas, tool calling): no detalladas en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Edición de código asistida en Mac: con `--copy-rows 7`, el drafter propone directamente fragmentos repetidos del prompt, lo que acelera tareas de edición de varios ficheros (medido 279 tok/s frente a 135 tok/s en un caso de 8 ficheros, 2,1x).
- Generación de código en local para desarrolladores con Apple Silicon: el modelo objetivo Qwen4-35B-A3B con DSpine2 alcanza 209 tok/s en escritura de código (1,5x sobre 136 tok/s), adecuado para asistentes de programación interactivos en un MacBook Pro M5 Max.
- Razonamiento matemático local: 227 tok/s frente a 136 tok/s (1,7x) en tareas de matemáticas, útil para resolución de problemas paso a paso sin depender de la nube.
- Procesamiento de prompts largos: con prompts de 26K tokens se midió 169 tok/s frente a 113 tok/s (1,5x), lo que permite resumir o analizar documentos extensos en local.
- Servidor local compatible con OpenAI: el comando `dspine2-serve` expone una API en `127.0.0.1:8811/v1` que se puede conectar a clientes existentes (por ejemplo, herramientas que hablan el protocolo de OpenAI) para prototipado de aplicaciones.
- Evaluación comparativa de técnicas de decodificación especulativa: el flag `--baseline` permite medir en la misma máquina la diferencia entre decodificación estándar y DSpine2 sobre el mismo prompt.
- Investigación en decodificación especulativa: el repositorio permite reproducir los resultados de fidelidad frente a la implementación de referencia de Tencent y comparar DSpine2 con DFlash2 en prompts cortos y largos.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (MacBook Pro M5 Max, 128 GB, Qwen4 LayerFit 4-bit, drafter 4-bit, thinking off, oMLX 0.8.7, mlx 0.32.5, medidos el 18 y 19 de diciembre de 2026 con el drafter v0.1):

| Tarea (una petición, greedy) | Qwen4 estándar | Con DSpine2 | Aceleración |
|---|---|---|---|
| Edición de código (8 ficheros, con copia de prompt) | 135 tok/s | 279 tok/s | 2,1x |
| Matemáticas | 136 tok/s | 227 tok/s | 1,7x |
| Escritura de código | 136 tok/s | 209 tok/s | 1,5x |
| Respuesta a prompt de 26K tokens | 113 tok/s | 169 tok/s | 1,5x |
| Respuesta a prompt de 12K tokens | 115 tok/s | 165 tok/s | 1,4x |
| Media de 20 prompts cortos | 136 tok/s | 173 tok/s | 1,3x |

La model card indica además que, en una ejecución consecutiva sobre los 20 prompts cortos, el drafter v0.2 fue aproximadamente un 10% más rápido que el v0.1. También señala que el chat abierto y las reescrituras cortas rinden ligeramente por debajo de la velocidad estándar (129 y 109 tok/s respectivamente), y que los motores DFlash2 son más rápidos en prompts cortos de chat a fecha de la model card.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware mínimo: Mac con Apple Silicon y macOS 15 o superior; Python 3.11, 3.12 o 3.13.
- VRAM/memoria unificada: no disponible de forma explícita; las mediciones se hicieron en un MacBook Pro M5 Max con 128 GB. El repositorio del drafter ocupa 2,3 GB y el fichero de pesos 1,1 GB; el modelo objetivo Qwen4-35B-A3B en 4 bits debe caber además en memoria unificada.
- GPU recomendadas: Apple Silicon (M5 Max en las mediciones). No se mencionan GPU NVIDIA (A100, H100, RTX 4090) porque la librería es específica de MLX.
- Cabe en GPU de consumo: sí, en Macs Apple Silicon con memoria suficiente para el modelo objetivo; no se especifica el mínimo exacto.
- Opciones de despliegue: `dspine2-serve` y `dspine2-generate` del paquete `dspine2-mlx` (v0.2.0), que instala oMLX 0.8.7 y sirve una API compatible con OpenAI; también se puede usar el drafter con builds MLX estándar de Qwen4-35B-A3B.
- Latencia y throughput: 279 tok/s en edición de código, 227 tok/s en matemáticas, 209 tok/s en escritura de código, 169 tok/s con prompt de 26K tokens, 173 tok/s de media en 20 prompts cortos (valores con drafter v0.1; el v0.2 es ~10% más rápido en prompts cortos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-DSpine2-b8-MLX (este) | 561.003.636 (drafter) | no disponible | 1,3x–2,1x sobre decodificación estándar según tarea | Apache-2.0 | Hugging Face, 405 descargas |
| netprojects/Qwen3.8-27B-DSpine-b16-MLX (DSpine para Qwen3.8-27B) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| DFlash2 (motor de decodificación especulativa citado en la model card) | no disponible | no disponible | 3,05 tokens aceptados por verificación de media frente a 4,24 de DSpine2 v0.2; más rápido en prompts cortos de chat | no disponible | no disponible en la información proporcionada |

La model card menciona DFlash2 como alternativa de la misma categoría (decodificación especulativa) y DSpine para Qwen3.8-27B como trabajo relacionado del mismo autor. No se dispone de datos suficientes para comparar con otros drafters de la misma categoría.

## Limitaciones y advertencias

- El drafter debe ejecutarse junto con un modelo objetivo Qwen4-35B-A3B; por sí solo no genera texto.
- Las ganancias de velocidad dependen de la tarea: en chat abierto y reescrituras cortas la velocidad es ligeramente inferior a la decodificación estándar (129 y 109 tok/s), y los motores DFlash2 son más rápidos en prompts cortos de chat.
- Las mediciones publicadas se obtuvieron con el drafter v0.1; el v0.2 solo tiene una comparación parcial (~10% más rápido en 20 prompts cortos).
- La fidelidad frente a la implementación de Tencent se verificó en 60 de 62 casos; los dos restantes difieren tras el punto en que Qwen4 deja de aceptar el borrador.
- Requiere Apple Silicon y macOS 15 o superior; no es utilizable en GPU NVIDIA ni en otros sistemas sin adaptación.
- Las versiones 0.1 y 0.2 del drafter tienen el mismo nombre pero diseños distintos, y cada una necesita su versión correspondiente de `dspine2-mlx`; mezclarlas puede causar errores.
- La información disponible no detalla sesgos, riesgo de alucinación ni cobertura de idiomas del modelo objetivo; deben evaluarse a nivel de Qwen4-35B-A3B.
- Licencia Apache-2.0 permite uso comercial, pero el proyecto no está afiliado a Tencent ni a Alibaba/Qwen; el código DSpine2 es de Tencent (Copyright 2026) y se debe respetar su LICENSE y NOTICE.
- Los pesos del drafter se convierten a 4 bits durante la carga por defecto; usar `--bits 0` o `--draft-bits 0` mantiene bf16, con mayor consumo de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-DSpine2-b8-MLX
- Modelo base: https://huggingface.co/tencent/Qwen4-35B-A3B-DSpine2-b8
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build LayerFit 4-bit usado en las mediciones: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Repositorio del motor MLX: https://github.com/internet-projects/dspine2-mlx
- Repositorio DSpine de Tencent: https://github.com/Tencent/DSpine
- Pull requests MLX upstream: https://github.com/Tencent/DSpine/pull/3 y https://github.com/Tencent/DSpine/pull/21
- Trabajo relacionado DSpine para Qwen3.8-27B: https://github.com/internet-projects/dspine-hybrid-mlx y https://huggingface.co/netprojects/Qwen3.8-27B-DSpine-b16-MLX
- Sitio del autor: https://netprojects.com
