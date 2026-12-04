# netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit

## Resumen

Qwen3.8-27B-pi-adapted-MLX-6bit es una cuantización en 6 bits para Apple Silicon del modelo Qwen3.8-27B, adaptado mediante un LoRA entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) por harness-hub para funcionar como el modelo subyacente del agente de programación pi (earendil-works/pi). La conversión a formato MLX la firma netprojects e incluye el codificador de visión y la capa MTP de Qwen, por lo que conserva la modalidad image-text-to-text del modelo original.

El modelo resuelve un problema concreto: ofrecer en un Mac con 48 GB de memoria un agente de software y terminal con calidad cercana a bf16 (99,0 % de coincidencia en el siguiente token y KL de 0,0015 frente a bf16) ocupando solo 23,1 GB. Los resultados publicados por harness-hub bajo pi y con thinking desactivado reportan una mejora en Terminal-Bench 2.1 del 39,5 % al 55,8 % y en SWE-bench Pro (hard 51) del 29,4 % al 62,7 % respecto al modelo base, con un 55-64 % menos de llamadas a herramientas por tarea.

La relevancia actual radica en que combina tres piezas poco habituales en un mismo artefacto: un adaptador RL especializado en tareas de ingeniería de software, una cuantización de 6 bits con pérdida de fidelidad muy baja y un formato MLX listo para mlx-lm, mlx-vlm y LM Studio. Con 27.781.427.952 parámetros reales y licencia Apache 2.0, es un candidato directo para flujos de agentes locales en hardware de consumo de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.8 (Qwen3.5 según tag de librería), con capa MTP y codificador de visión; cuantización MLX affine de grupo 64 en capas lineales |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2.5-bit, 3-bit, 4-bit, 6-bit (esta build), 8-bit, bf16 y adaptador LoRA (638 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (repo de 23,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B (revisión 3756181), sobre el que se fusiona el LoRA de harness-hub/Qwen3.8-27B-pi-adapted (revisión e786f84). La conversión a MLX se realizó con mlx-vlm e incluye tanto el codificador de visión como la capa MTP (multi-token prediction) de Qwen. En esta build las capas lineales se cuantizan a 6 bits en modo affine con grupo de 64, lo que produce un artefacto de 23,1 GB. El tokenizador y la plantilla de chat son los de harness-hub sin modificar, de modo que conserva el vocabulario y el formato de llamadas a herramientas de Qwen3.8.

El adaptador original se entrenó con aprendizaje por refuerzo usando AsyncGRPO en TRL para optimizar el comportamiento del agente pi en tareas de ingeniería de software y de terminal. La evaluación se hizo con thinking desactivado y contra la API Chat Completions, no la Responses API. La ficha del autor no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de DPO o RLHF más allá del RL descrito.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text): capturas de pantalla, terminales, diagramas.
- Ejecución de tareas de agente de programación: edición de código, lectura de errores, corrección de tests.
- Uso de herramientas y function calling con el formato de Qwen3.8 (compatible con Chat Completions).
- Razonamiento multi-paso orientado a terminal y flujos de ingeniería de software.
- Modo thinking disponible en la plantilla, aunque el adaptador fue entrenado y evaluado con thinking desactivado.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de corrección de tests en local: sirviendo el modelo con `mlx_lm.server` y conectándolo a pi, se le puede pedir que localice por qué falla `tests/test_parser.py` y aplique el parche, aprovechando el entrenamiento específico en SWE-bench Pro y la reducción de llamadas a herramientas.
- Automatización de tareas de terminal: interpretar la salida de comandos, diagnosticar errores de shell y proponer correcciones, con el modo thinking desactivado para minimizar latencia.
- Revisión de capturas de pantalla de errores: gracias al codificador de visión incluido, se puede pasar una imagen de una terminal o de un IDE y pedir un diagnóstico del fallo.
- Asistente de programación en LM Studio: la build de 6 bits encaja en Macs de 48 GB y se puede cargar directamente desde LM Studio con backend MLX para uso interactivo.
- Pipeline de CI/CD con modelo local: desplegar el servidor OpenAI-compatible en una máquina Apple y usarlo para tareas de triaje de fallos o generación de parches antes de la revisión humana.
- Prototipado de agentes con mlx-lm: usar la API de Python (`load` + `generate`) para integrar el modelo en scripts de automatización sin depender de servicios en la nube.
- Evaluación de adaptadores LoRA: el repositorio incluye una build de adaptador de 638 MB que permite probar el LoRA sobre cualquier build MLX de Qwen3.8-27B.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador bajo pi, con thinking desactivado:

| Benchmark | Modelo base | Adaptador pi | Mejora |
|---|---|---|---|
| Terminal-Bench 2.1 | 39,5 % | 55,8 % | +16,3 puntos |
| SWE-bench Pro (hard 51) | 29,4 % | 62,7 % | +33,3 puntos |
| Llamadas a herramientas por tarea | referencia | 55-64 % menos | reducción |

Fidelidad de la cuantización frente a bf16:

| Build | Tamano | Coincidencia siguiente token | KL vs bf16 |
|---|---|---|---|
| 6-bit (esta) | 23,1 GB | 99,0 % | 0,0015 |
| 8-bit | 30,0 GB | 99,1 % | 0,0004 |
| 4-bit | 16,3 GB | 95,6 % | 0,0201 |
| 3-bit | 13,8 GB | 91,4 % | 0,0884 |
| 2.5-bit | 11,8 GB | 85,5 % | 0,2363 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 23,1 GB de pesos; el autor recomienda un Mac de 48 GB para dejar margen a macOS y prompts largos (la descarga es como máximo el 60 % de la memoria).
- Macs de 24 GB: usar la build de 3-bit (13,1 GB) o GGUF Q3_K_M (13,5 GB).
- Macs de 32 GB: build de 4-bit (16,5 GB) o Q4_K_M (16,8 GB).
- Macs de 64 GB o más: build de 8-bit (30,0 GB) o Q8_0 (29,0 GB).
- Macs de 128 GB: build bf16 de referencia (55,6 GB).
- GPU: orientado a Apple Silicon; no se proporcionan requisitos para A100, H100 ni RTX 4090, y el formato MLX no es portable a CUDA sin conversión.
- Despliegue: mlx-lm (servidor OpenAI-compatible, `mlx_lm.server`), mlx-vlm para visión, LM Studio con backend MLX y llama.cpp/Ollama mediante las builds GGUF paralelas del mismo autor.
- Latencia y throughput: no disponibles en la información proporcionada.
- Ajuste opcional en Macs de 16 GB: `sudo sysctl iogpu.wired_limit_mb=12800` para ampliar el límite de memoria cableada de la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-adapted-MLX-6bit | 27,78 B | no disponible | Agente de código/terminal, visión, MLX 6-bit | Apache 2.0 | Hugging Face, 387 descargas |
| Qwen3.8-27B (base) | 27,78 B (aprox.) | no disponible | Modelo generalista multimodal | Apache 2.0 (según base) | Hugging Face |
| Qwen3.8-27B-pi-adapted-MLX-8bit | 27,78 B | no disponible | Misma adaptación, mayor fidelidad | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-pi-adapted-MLX-4bit | 27,78 B | no disponible | Misma adaptación, menor huella | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador fue entrenado y evaluado con thinking desactivado; activar el modo thinking puede degradar el rendimiento respecto a los números publicados.
- Debe usarse la API Chat Completions (`"api": "openai-completions"`), no la Responses API, para reproducir el comportamiento evaluado.
- La cuantización a 6 bits introduce una pérdida mínima pero no nula (KL 0,0015); para máxima fidelidad hay que recurrir a 8-bit o bf16.
- Solo es ejecutable en Apple Silicon con MLX; no hay soporte CUDA ni ROCm en esta build.
- No se documentan sesgos, idiomas soportados ni riesgos específicos de alucinación más allá de los inherentes al modelo base.
- El modelo está especializado en tareas de agente de código y terminal; su comportamiento en dominios generales puede diferir del Qwen3.8-27B original.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del adaptador original por si añaden restricciones.
- El repositorio tiene pocas descargas (387) y ningún like, por lo que la validación comunitaria es aún limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Agente pi: https://github.com/earendil-works/pi
- Build 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit
- Build 2.5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Build LayerFit MLX 2.5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2.5bit
- Build LayerFit MLX 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit
- Build LayerFit MLX 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit
- Perfil del autor: https://huggingface.co/netprojects
