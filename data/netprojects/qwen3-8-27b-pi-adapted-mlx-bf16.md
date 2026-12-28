# netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16

## Resumen

netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16 es una conversión a formato MLX (pesos en bf16) del modelo Qwen3.8-27B con el adaptador LoRA de harness-hub fusionado, pensado para ejecutarse en Apple Silicon. El adaptador se entrenó con aprendizaje por refuerzo (AsyncGRPO en TRL) para convertir al modelo en el motor del agente de programación pi, especializado en tareas de ingeniería de software y terminal. La conversión, realizada con mlx-vlm, incluye el codificador de visión y la capa MTP de Qwen.

El problema que resuelve es doble: ofrece un agente de código local con mejoras sustanciales en tareas de terminal y resolución de bugs frente al modelo base (según el autor, Terminal-Bench 2.1 pasa del 39,5 % al 55,8 % y SWE-bench Pro del 29,4 % al 62,7 %, con un 55-64 % menos de llamadas a herramientas), y lo empaqueta en un formato nativo para Mac con el que ejecutarlo sin nube. Es relevante ahora porque la variante bf16 es la referencia de fidelidad de toda una familia de cuantizaciones (de 2,5 a 8 bits) para Macs de 16 a 128 GB.

Esta build en concreto, de 55,6 GB, es la de máxima fidelidad: requiere Mac de 128 GB según la guía del autor. Incluye visión (pipeline image-text-to-text) y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8), con codificador de visión y capa MTP; adaptador LoRA fusionado sobre Qwen/Qwen3.8-27B (revisión `3756181`) + adapter harness-hub (revisión `e786f84`) |
| Parametros totales | La ficha indica 27B en el nombre; cuenta de parámetros no verificada |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 en esta build; familia disponible en MLX 2,5/3/4/6/8-bit y GGUF IQ2_M/Q3_K_M/Q4_K_M/Q6_K/Q8_0; adaptador LoRA MLX de 638 MB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX con safetensors (librería `mlx`, 55,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y le aplica un adaptador LoRA entrenado por harness-hub con aprendizaje por refuerzo (AsyncGRPO en TRL) para actuar como agente pi en tareas de terminal y software-engineering. El adaptador se fusiona en los pesos de Qwen y el resultado se convierte a MLX con mlx-vlm, conservando el codificador de visión y la capa MTP (multi-token prediction) del modelo Qwen. El tokenizador y la plantilla de chat son los originales de harness-hub, sin cambios, con el mismo vocabulario y formato de llamadas a herramientas XML de Qwen3.8-27B.

La innovación destacable no es arquitectónica sino de entrenamiento de adaptación: según el autor, el modelo aprende a completar tareas de agente con drásticamente menos llamadas a herramientas (55-64 % menos). El adaptador fue entrenado y evaluado con el "thinking" desactivado (etiquetas think deshabilitadas mediante `enable_thinking: false`), y usa la Chat Completions API, no la Responses API. Los detalles del método, datos y resultados completos están en la ficha del adaptador original.

## Capacidades

- Generación de texto conversacional en modo agente (coding agent y terminal).
- Razonamiento para tareas de ingeniería de software: localización y reparación de bugs, ejecución de comandos.
- Modalidad imagen-texto: con mlx-vlm puede procesar capturas de pantalla y responder sobre ellas.
- Soporte de tool calling / function calling con el formato XML de Qwen; el adaptador fue entrenado en el bucle de herramientas del agente pi.
- Aceptación opcional de modo "thinking" (desactivado por defecto; el adaptador se entrenó sin él según el autor).
- Capacidad multilingüe: no disponible en la información.
- Decodificación con capa MTP incluida en la conversión (multi-token prediction de Qwen).

## Casos de uso

- Agente de código local con pi: servir el modelo con `mlx_lm.server` (API compatible con OpenAI, `openai-completions`) y registrarlo como proveedor local en `~/.pi/agent/models.json` para tareas como "arregla los tests que fallan en tests/test_parser.py".
- Depuración de errores de terminal a partir de capturas: con mlx-vlm, pasar una imagen de la terminal y pedir diagnóstico del error sin salir del Mac.
- Asistente de reparación de bugs en repositorios privados: el modelo está optimizado (según el autor) para SWE-bench Pro y reduce llamadas a herramientas, lo que abarata bucles agénticos locales sobre código que no puede salir del equipo.
- Automatización de tareas de shell en pipelines de desarrollo: mediante tool calling y la Chat Completions API, integrar el agente en scripts de CI locales o pre-commit para inspección y corrección automática de fallos.
- Generación de código en Python desde la API de mlx-lm (por ejemplo, funciones de parseo de unidades como convertir "1.5M" a bytes) sin conexión a servicios externos.
- Investigación de agentes: la ficha del adaptador publica resultados comparativos base vs adaptado, lo que permite usar esta build bf16 como referencia de fidelidad para evaluar el efecto de cuantizaciones más agresivas (2,5-8 bits).
- Evaluación de fidelidad de cuantización: la tabla del autor da KL vs bf16 y coincidencia de siguiente token por build, útil para experimentos de compresión de modelos en Apple Silicon.

## Benchmarks y rendimiento

Resultados publicados por el autor del adaptador, con pi y "thinking" desactivado, frente al modelo base:

| Benchmark | Base | pi-adapted | Cambio |
|---|---|---|---|
| Terminal-Bench 2.1 | 39,5 % | 55,8 % | +16,3 puntos |
| SWE-bench Pro (hard 51) | 29,4 % | 62,7 % | +33,3 puntos |
| Llamadas a herramientas por tarea | referencia | 55-64 % menos | — |

Fidelidad de la familia de cuantizaciones de netprojects frente a esta build bf16:

| Build | Tamaño | Coincidencia de siguiente token | KL vs bf16 |
|---|---|---|---|
| MLX 6-bit (recomendada) | 23,1 GB | 99,0 % | 0,0015 |
| MLX 8-bit | 30,0 GB | 99,1 % | 0,0004 |
| MLX 4-bit | 16,3 GB | 95,6 % | 0,0201 |
| MLX 3-bit | 13,8 GB | 91,4 % | 0,0884 |
| MLX 2,5-bit | 11,8 GB | 85,5 % | 0,2363 |
| MLX bf16 (esta build) | 55,6 GB | referencia | referencia |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- Esta build bf16 pesa 55,6 GB y, según la guía del autor, corresponde a Macs de 128 GB (nivel "reference").
- Guía de builds por memoria del Mac (MLX): 16 GB → 2,5-bit (11,5 GB, estirado); 24 GB → 3-bit (13,1 GB); 32 GB → 4-bit (16,5 GB); 48 GB → 6-bit (23,1 GB, recomendada); 64 GB o más → 8-bit (30,0 GB); 128 GB → bf16 (55,6 GB).
- Equivalente GGUF para llama.cpp/Ollama/LM Studio: 16 GB → IQ2_M (10,2 GB); 24 GB → Q3_K_M (13,5 GB); 32 GB → Q4_K_M (16,8 GB); 48 GB → Q6_K (22,4 GB); 64 GB+ → Q8_0 (29,0 GB).
- La build de 16 GB es "estirada": el autor recomienda cerrar aplicaciones, mantener prompts de pocos miles de tokens y ampliar el límite de memoria con `sudo sysctl iogpu.wired_limit_mb=12800`.
- Despliegue: `mlx-lm>=0.32.2` (texto, servidor compatible con OpenAI mediante `mlx_lm.server`), `mlx-vlm>=0.7.11` (imagen-texto), LM Studio (MLX), o las variantes GGUF con llama.cpp/Ollama. No es compatible con CUDA/vLLM/TGI.
- Adaptador LoRA MLX de 638 MB para mlx-lm, aplicable sobre cualquier build MLX de Qwen3.8-27B.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16 | 27B (nombre) | No disponible | MLX safetensors, bf16 | Apache 2.0 | Mac 128 GB; familia con builds 2,5-8 bits y GGUF |
| harness-hub/Qwen3.8-27B-pi-adapted (adaptador LoRA) | 27B base + LoRA | No disponible | Adapter | Apache 2.0 (según esta ficha) | HF |
| Qwen/Qwen3.8-27B (base) | 27B (nombre) | No disponible | Safetensors | Apache 2.0 | HF |
| netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit | 27B (nombre) | No disponible | MLX 6-bit, 23,1 GB | Apache 2.0 | Mac 48 GB, recomendada por el autor |

Comparación de rendimiento del adaptado frente a Qwen3.8-27B base en los benchmarks del autor (Terminal-Bench 2.1 y SWE-bench Pro) recogida en la sección de benchmarks. No hay comparaciones con modelos de otros fabricantes en la información disponible.

## Limitaciones y advertencias

- El adaptador fue entrenado y evaluado con "thinking" desactivado; el autor recomienda mantenerlo así (`enable_thinking: false`). Activar el modo de razonamiento (etiquetas think) puede degradar los resultados esperados del agente.
- Usa la Chat Completions API (`"api": "openai-completions"` en pi), no la Responses API.
- Solo MLX (Apple Silicon); no ejecutable directamente en GPU NVIDIA con vLLM/TGI.
- La ficha del modelo no verifica el recuento de parámetros; el 27B proviene del nombre. No se debe inferir el tamaño real de memoria más allá de los pesos indicados (55,6 GB en bf16).
- Licencia Apache 2.0: uso comercial permitido, pero conviene revisar los términos del modelo base y del adaptador original; no se declaran restricciones adicionales en esta ficha.
- Sesgos e idiomas: no disponibles; el comportamiento multilingüe no está documentado.
- Riesgo de alucinación: no cuantificado para esta build; al ser un modelo de agente de código, cabe esperar fallos en tareas fuera del dominio de entrenamiento (terminal/software-engineering).
- Las builds de 2,5-bit y 3-bit tienen pérdida apreciable de fidelidad (85,5 % y 91,4 % de coincidencia de siguiente token frente a bf16); para producción en Macs con poca memoria puede ser preferible la GGUF IQ2_M/Q3_K_M.
- Esta build bf16 exige un Mac de 128 GB según la guía del autor; en equipos menores debe usarse otra cuantización.
- El repo tiene 0 likes y 114 descargas en el momento de la consulta: poca validación comunitaria.

## Enlaces

- Ficha del modelo: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build MLX 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Build MLX 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit
- Build MLX 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit
- Build MLX 2,5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Perfil de builds para Mac: https://huggingface.co/netprojects
