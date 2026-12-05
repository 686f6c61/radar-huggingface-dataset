# netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit

## Resumen

Qwen3.8-27B-hermes-adapted-MLX-8bit es una cuantización en 8 bits para Apple Silicon (framework MLX) del adaptador LoRA publicado por harness-hub sobre el modelo base Qwen/Qwen3.8-27B. El adaptador original se entrenó con aprendizaje por refuerzo (AsyncGRPO en TRL, LoRA de rango 32 y alpha 64, checkpoint en el paso 160 de 1000 planificados) para convertir al modelo en el motor detrás de Hermes Agent en tareas de ingeniería de software y terminal. Esta build integra el adaptador fusionado con el modelo base, conserva el codificador de visión y la capa MTP de Qwen, y cuantiza las capas lineales a 8 bits afines con grupo de 64.

El modelo resuelve un problema concreto: permitir que un LLM de 27.781 millones de parámetros ejecute flujos agénticos de código y terminal en un Mac con memoria unificada, sin depender de GPUs dedicadas. Con 30,0 GB de pesos es la variante MLX más cercana a bf16 (99,2 % de coincidencia en el siguiente token y KL de 0,0004 frente a bf16), pensada para equipos con 64 GB o más de memoria unificada.

La relevancia actual está en la combinación de tres piezas: un adaptador entrenado por RL específicamente para tareas agénticas (SWE-bench Pro hard 51 pasa del 29,4 % al 43,1 % y Terminal-Bench 2.1 del 44,7 % al 58,8 % frente al modelo base), una cuantización de alta fidelidad y un formato nativo para el stack MLX (mlx-lm, mlx-vlm, LM Studio). Todo ello bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capa MTP; adaptador LoRA fusionado; cuantización afín MLX |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; Hermes Agent requiere al menos 64.000 tokens |
| Tipos de cuantizacion | 8 bits afín, grupo 64 (esta build); la familia incluye 2.5, 3, 4, 6 y 8 bits, bf16 y adaptador LoRA |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 30,0 GB |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Modelo base | harness-hub/Qwen3.8-27B-hermes-adapted (revision 09fb741) sobre Qwen/Qwen3.8-27B (revision 3756181) |
| Fecha de creacion | 2026-11-19 |
| Descargas | 186 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal con codificador de visión y una capa MTP (multi-token prediction) que se conserva en esta conversión. Sobre ese base, harness-hub entrenó un adaptador LoRA (rango 32, alpha 64) mediante aprendizaje por refuerzo con AsyncGRPO implementado en TRL, con el objetivo de optimizar el comportamiento en tareas de ingeniería de software y uso de terminal dentro de Hermes Agent. El checkpoint publicado corresponde al paso 160 de los 1000 planificados, es decir, un entrenamiento parcial. La conversión a MLX la realiza netprojects con mlx-vlm, fusionando el adaptador en el modelo base e incluyendo tanto el codificador de visión como la capa MTP.

La cuantización aplicada es afín de 8 bits con grupo de 64 sobre las capas lineales, lo que produce un artefacto de 30,0 GB con una fidelidad muy alta respecto a bf16: el 99,2 % de los siguientes tokens coinciden con la referencia bf16 y la divergencia KL es de 0,0004. En GSM8K (50 preguntas) obtiene 45/50, idéntico al build bf16 y solo un punto por debajo del 6 bits. La model card no detalla la composición del dataset de RL ni el número de tokens de entrenamiento; remite a la card del adaptador original para el método y los datos completos.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text, codificador de visión incluido).
- Ejecución de tareas agénticas de ingeniería de software: localización de fallos, edición de código y ejecución de tests.
- Uso de terminal y herramientas de línea de comandos dentro de un harness agéntico.
- Tool calling y function calling a través del servidor compatible con OpenAI de mlx-lm.
- Razonamiento multi-paso orientado a agentes, con un modo de pensamiento (etiquetas think) que el adaptador recomienda mantener desactivado.
- Generación de código y matemáticas (GSM8K 45/50 en esta build).
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Reparación automática de tests en un repositorio local: el modelo recibe el fallo de `tests/test_parser.py`, inspecciona el código, aplica el parche y vuelve a ejecutar la suite. Es el escenario para el que se entrenó el adaptador y donde muestra la mejora de SWE-bench Pro.
- Automatización de tareas de terminal: ejecución encadenada de comandos de shell (búsqueda de logs, inspección de procesos, gestión de ficheros) con verificación del resultado en cada paso, aprovechando la mejora en Terminal-Bench 2.1.
- Agente de CI/CD en estación de trabajo: integración con Hermes Agent vía servidor OpenAI-compatible en `localhost:8000` para triar fallos de build antes de abrir un pull request.
- Asistente de código en LM Studio sobre Mac: carga directa del build MLX para autocompletado, refactorización y explicación de código sin salir del entorno local.
- Análisis de capturas y diagramas: al conservar el codificador de visión, puede recibir una imagen (error en pantalla, diagrama de arquitectura) junto con texto y razonar sobre ella.
- Prototipado de agentes de investigación: con contexto de al menos 64.000 tokens, mantiene el estado de una sesión larga de exploración de repositorio y notas intermedias.
- Evaluación de adaptadores por RL: sirve como referencia de alta fidelidad (99,2 % de coincidencia con bf16) para comparar el efecto de cuantizaciones más agresivas en pipelines de investigación.

## Benchmarks y rendimiento

Datos publicados en la model card para esta build y la familia MLX:

| Build | Tamano | Coincidencia siguiente token vs bf16 | KL vs bf16 | GSM8K (50 preguntas) | Memoria pico con prompt de 8K | Mac recomendado |
|---|---|---|---|---|---|---|
| MLX-6bit | 23,1 GB | 98,5 % | 0,0015 | 46/50 | 23,4 GB | 36 GB+ |
| MLX-8bit (esta) | 30,0 GB | 99,2 % | 0,0004 | 45/50 | 29,7 GB | 48 GB+ |
| MLX-4bit | 16,3 GB | 96,1 % | 0,0192 | 43/50 | 17,1 GB | 32 GB+ |
| MLX-3bit | 13,8 GB | 91,7 % | 0,0824 | 45/50 | 14,6 GB | 24 GB+ |
| MLX-2.5bit | 11,8 GB | 85,4 % | 0,2461 | 44/50 | 13,8 GB | 24 GB+ |
| MLX-bf16 | 55,6 GB | referencia | referencia | 45/50 | 53,4 GB | 96 GB+ |

Resultados del adaptador frente al modelo base, publicados por harness-hub bajo Hermes Agent con pensamiento desactivado:

| Benchmark | Modelo base | Con adaptador |
|---|---|---|
| SWE-bench Pro (hard 51) | 29,4 % | 43,1 % |
| Terminal-Bench 2.1 | 44,7 % | 58,8 % |

El adaptador emplea menos del 40 % de los turnos del modelo base en las tareas que ambos resuelven y genera aproximadamente la mitad de tokens. Con pensamiento desactivado iguala al modelo base con esfuerzo máximo (xhigh) usando entre 3,5 y 4,4 veces menos tokens.

## Requisitos de hardware

- Memoria unificada recomendada: 64 GB o más para esta build de 8 bits (30,0 GB de pesos, 29,7 GB de pico con prompt de 8K).
- Macs de 48 GB: el 6 bits (23,1 GB) es la opción recomendada por el autor; el 8 bits queda justo.
- Macs de 32 GB: 4 bits (16,3 GB); Macs de 24 GB: 3 bits (13,8 GB) o 2.5 bits (11,8 GB); Macs de 16 GB: solo 2.5 bits en modo ajustado.
- GPU dedicadas: no aplica; el formato MLX está pensado para Apple Silicon. Para CUDA habría que recurrir a la variante GGUF o al modelo base en otro formato.
- Opciones de despliegue: mlx-lm (servidor compatible con OpenAI), mlx-vlm, LM Studio (MLX), Ollama y llama.cpp mediante la build GGUF de la misma familia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-hermes-adapted-MLX-8bit (esta build) | 27,78 B | no disponible | MLX safetensors 8 bits | Apache 2.0 | Específico para Apple Silicon; adaptador RL para agentes |
| Qwen3.8-27B-hermes-adapted-MLX-6bit | 27,78 B | no disponible | MLX 6 bits | Apache 2.0 | 23,1 GB, 98,5 % de coincidencia con bf16; recomendado por el autor |
| Qwen3.8-27B-hermes-adapted-GGUF (Q8_0) | 27,78 B | no disponible | GGUF 8 bits | Apache 2.0 | 29,0 GB; para llama.cpp, Ollama y LM Studio en cualquier plataforma |
| Qwen/Qwen3.8-27B (base) | 27,78 B | no disponible | safetensors | no disponible | Sin adaptador; referencia de SWE-bench Pro 29,4 % y Terminal-Bench 44,7 % |

## Limitaciones y advertencias

- El adaptador se entrenó con pensamiento desactivado; activar el modo de pensamiento (etiquetas think) puede degradar el comportamiento para el que fue optimizado.
- El checkpoint corresponde al paso 160 de 1000, por lo que el entrenamiento por RL está incompleto y el rendimiento podría no ser el máximo alcanzable.
- La build de 8 bits requiere 64 GB o más de memoria unificada para trabajar con comodidad; en 48 GB conviene usar el 6 bits.
- El formato MLX limita el despliegue a Apple Silicon; para otras plataformas hay que usar la variante GGUF o el modelo base.
- No se han publicado datos sobre sesgos, idiomas soportados ni tasa de alucinación en la información disponible.
- Los benchmarks publicados (SWE-bench Pro, Terminal-Bench 2.1, GSM8K con 50 preguntas) provienen del autor del adaptador y de la conversión, no de una evaluación independiente; el GSM8K con 50 preguntas tiene un margen de error amplio.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del adaptador original antes de producción.
- Uso en producción de agentes de terminal implica riesgo operativo: el modelo puede ejecutar comandos destructivos si el harness no impone sandboxing y confirmación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build 6 bits (recomendada): https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Build 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-4bit
- Build 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-3bit
- Build 2.5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-2.5bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-bf16
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-adapter
- Build GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-GGUF
- Hermes Agent: https://github.com/NousResearch/hermes-agent
